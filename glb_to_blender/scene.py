"""Executed only by Blender, once to assemble and once to verify."""
import hashlib
import json
import math
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils.geometry import convex_hull_2d
from mathutils import Vector


def require(ok, message):
    if not ok:
        raise ValueError(message)


def meshes():
    result = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    require(result, "The active scene contains no mesh.")
    return result


def bounds():
    bpy.context.view_layer.update()
    low = [math.inf] * 3
    high = [-math.inf] * 3
    for obj in meshes():
        matrix = obj.matrix_world.copy()
        for vertex in obj.data.vertices:
            for axis, coord in enumerate(matrix @ vertex.co):
                require(math.isfinite(coord), "Non-finite geometry.")
                low[axis] = min(low[axis], coord)
                high[axis] = max(high[axis], coord)
    require(all(math.isfinite(v) for v in low + high), "Empty mesh.")
    return Vector(low), Vector(high)



def world_vertices():
    for obj in meshes():
        matrix = obj.matrix_world.copy()
        for vert in obj.data.vertices:
            yield matrix @ vert.co


def level(root, centre):
    """Use the lower hull below the bounding centre as an approximate support plane."""
    count = sum(len(o.data.vertices) for o in meshes())
    require(4 <= count <= 250_000, "Levelling accepts 4 to 250,000 vertices.")
    hull = bmesh.new()
    try:
        for point in world_vertices():
            hull.verts.new(point - centre)
        bmesh.ops.convex_hull(hull, input=list(hull.verts))
        hull.normal_update()
        # The hull is the intersection of the inward half-spaces. Downward
        # normals give lower bounds along the centre line. Pick the highest.
        planes = [(f.normal.dot(f.verts[0].co) / f.normal.z, f.normal.copy())
                  for f in hull.faces if f.normal.z < -1e-5]
        require(planes, "No hull face beneath centre. Check the orientation.")
        _, normal = max(planes, key=lambda pair: pair[0])
    finally:
        hull.free()
    tilt = normal.rotation_difference(Vector((0, 0, -1)))
    angle = math.degrees(tilt.angle)
    require(angle <= 15.0, "Base tilt exceeds 15 degrees. Orient the asset manually.")
    rotation = root.rotation_euler.to_quaternion()
    root.rotation_mode = "QUATERNION"
    root.rotation_quaternion = tilt @ rotation
    return angle


def support(width, base_z):
    """A geometric check of centred contact, without any assumptions about mass."""
    tol = width * 0.001
    contacts = {(v.x, v.y) for v in world_vertices() if v.z - base_z <= tol}
    points = [Vector(p) for p in sorted(contacts)]
    inside = False
    if len(points) >= 3:
        edge = [points[i] for i in convex_hull_2d(points)]
        cross = [a.x * b.y - a.y * b.x for a, b in zip(edge, edge[1:] + edge[:1])]
        eps = 1e-9 * width**2
        inside = len(edge) >= 3 and (min(cross) > eps or max(cross) < -eps)
    return {"band_m": round(tol, 9), "contact_points": len(points), "centre_inside": inside}


def image_chain(socket, visited=None):
    visited = set() if visited is None else visited
    for link in socket.links:
        node = link.from_node
        if node in visited:
            continue
        visited.add(node)
        if node.type == "TEX_IMAGE":
            require(node.image and min(node.image.size) > 0, "Texture did not decode.")
            yield node.image
        else:
            for upstream in node.inputs:
                yield from image_chain(upstream, visited)


def check_maps(objects, strict):
    material_set = set()
    for obj in objects:
        used = {face.material_index for face in obj.data.polygons}
        for idx in used:
            mat = obj.data.materials[idx] if idx < len(obj.data.materials) else None
            if strict:
                require(mat is not None, "Missing material slot.")
            if mat is not None:
                material_set.add(mat)
    maps = {}
    for mat in sorted(material_set, key=lambda item: item.name):
        nodes = mat.node_tree.nodes if mat.node_tree else []
        shaders = [node for node in nodes if node.type == "BSDF_PRINCIPLED" and
                   any(link.to_node.type == "OUTPUT_MATERIAL" for link in node.outputs[0].links)]
        if strict:
            require(len(shaders) == 1, "Expected one Principled surface on each used material.")
        if not shaders:
            continue
        for field in ["Base Color", "Metallic", "Roughness", "Normal"]:
            imgs = list(image_chain(shaders[0].inputs[field]))
            if strict:
                require(imgs, f"Unconnected shader image for {field}.")
            for img in imgs:
                require(img.packed_file is not None, "External texture dependency.")
            if imgs:
                maps[field] = maps.get(field, 0) + 1
    return len(material_set), maps


def measure(cfg):
    items = meshes()
    low, high = bounds()
    span = high - low
    centre = (low + high) * 0.5
    tol = max(1e-6, cfg["width_m"] * 1e-5)
    require(abs(span.x - cfg["width_m"]) <= tol, "World X span differs from requested size.")
    require(max(abs(centre.x), abs(centre.y), abs(low.z)) <= tol, "Off-centre or floating geometry.")
    triangles = sum(len(o.data.loop_triangles) for o in items)
    require(triangles > 0, "No rendered triangles.")
    contact = support(cfg["width_m"], low.z)
    if cfg["require_support"]:
        require(contact["centre_inside"], "Contact patch misses the footprint centre. Try --level-base or inspect manually.")
    mats, bindings = check_maps(items, cfg["require_pbr"])
    textures = []
    for image in bpy.data.images:
        if not image.users or image.source != "FILE":
            continue
        require(image.packed_file is not None and min(image.size) > 0, "Texture missing or unreadable.")
        textures.append({"pixels": list(image.size),
                         "sha256": hashlib.sha256(image.packed_file.data).hexdigest()})
    textures.sort(key=lambda t: t["sha256"])
    return {
        "contact": contact, "tilt_deg": round(bpy.context.scene["tilt_deg"], 5),
        "meshes": len(items), "triangles": triangles, "materials": mats, "image_bindings": bindings,
        "packed_images": textures, "xyz_m": [round(v, 7) for v in span],
        "floor_z_m": round(low.z, 7), "center_xy_m": [round(centre[i], 7) for i in (0, 1)],
    }


def assemble(cfg, dest):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1
    result = bpy.ops.import_scene.gltf(filepath=cfg["input"])
    require("FINISHED" in result, "glTF import failed.")
    original = list(bpy.context.scene.objects)
    require(all(o.type in {"EMPTY", "MESH"} for o in original), "Unsupported scene object.")
    root = bpy.data.objects.new("Grounded asset", None)
    bpy.context.scene.collection.objects.link(root)
    for item in original:
        if item.parent is None:
            item.parent = root
    root.rotation_euler.z = math.radians(cfg["yaw_deg"])
    lo, hi = bounds()
    bpy.context.scene["tilt_deg"] = level(root, (lo + hi) / 2) if cfg["level_base"] else 0.0
    lo, hi = bounds()
    width = hi.x - lo.x
    require(width > 1e-9, "Cannot infer scale from a zero-width prop.")
    scale = cfg["width_m"] / width
    root.scale = (scale,) * 3
    lo, hi = bounds()
    root.location = (-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)
    for i, image in enumerate(bpy.data.images):
        if image.source == "FILE" and image.users:
            if not image.packed_file:
                image.pack()
            extension = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}.get(image.file_format, ".bin")
            image.filepath_raw = f"//packed/texture_{i:02d}{extension}"
    bpy.ops.object.select_all(action="DESELECT")
    root.select_set(True)
    bpy.context.view_layer.objects.active = root
    snapshot = measure(cfg)
    (dest / "before.json").write_text(json.dumps(snapshot), encoding="utf-8")
    saved = bpy.ops.wm.save_as_mainfile(filepath=str(dest / "asset.blend"), relative_remap=False)
    require("FINISHED" in saved, "Could not save scene.")


def preview(dest):
    """Light and photograph the reopened file in memory. Never save these extra objects."""
    scene = bpy.context.scene
    low, high = bounds()
    size = max(high - low)
    focus = (low + high) * 0.5

    def aim(obj, point):
        obj.rotation_euler = (point - obj.location).to_track_quat("-Z", "Y").to_euler()

    scene.world = bpy.data.worlds.new("Soft studio")
    scene.world.color = (0.20, 0.26, 0.31)
    if scene.world.node_tree:
        for node in scene.world.node_tree.nodes:
            if node.type == "BACKGROUND":
                node.inputs["Color"].default_value = (0.20, 0.26, 0.31, 1)
    bpy.ops.mesh.primitive_plane_add(size=500 * size)
    floor = bpy.context.object
    floor.location.z = -size * 0.002
    matte = bpy.data.materials.new("Backdrop")
    matte.diffuse_color = (0.10, 0.15, 0.21, 1)
    if matte.node_tree is None:
        matte.use_nodes = True
    if matte.node_tree:
        surface = next(node for node in matte.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
        surface.inputs["Base Color"].default_value = (0.065, 0.115, 0.16, 1)
        surface.inputs["Roughness"].default_value = 0.9
    floor.data.materials.append(matte)
    for point, power, radius, color in [
        ((-2.5, -3, 4.2), 400, 3.0, (1.00, 0.89, 0.76)),
        ((3.2, -1, 2.4), 190, 3.5, (0.74, 0.85, 1.0)),
        ((-0.6, 2.0, 2.1), 260, 2.1, (1.0, 0.91, 0.80)),
    ]:
        bpy.ops.object.light_add(type="AREA", location=focus + Vector(point) * size)
        light = bpy.context.object
        light.data.energy = power * size * size
        light.data.shape = "DISK"
        light.data.size = radius * size
        light.data.color = color
        aim(light, focus)
    bpy.ops.object.camera_add(location=focus + Vector((1.12, -3.1, 1.20)) * size)
    cam = scene.camera = bpy.context.object
    cam.data.type = "ORTHO"
    cam.data.clip_start = 0.001 * size
    cam.data.clip_end = 500 * size
    aim(cam, focus)
    bpy.context.view_layer.update()
    projected = [cam.matrix_world.inverted() @ Vector((x, y, z))
                 for x in (low.x, high.x) for y in (low.y, high.y) for z in (low.z, high.z)]
    cam.data.ortho_scale = 2.3 * max(max(abs(v.x), abs(v.y) * 1.3) for v in projected)
    scene.view_settings.look = "AgX - Medium High Contrast"
    # Blender includes file paths in PNG metadata even when the text overlay is off.
    for prop in dir(scene.render):
        if prop.startswith("use_stamp"):
            setattr(scene.render, prop, False)
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 20
    scene.cycles.use_denoising = True
    scene.cycles.seed = 37
    scene.render.resolution_x = 1170
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = str(dest / "preview.png")
    require("FINISHED" in bpy.ops.render.render(write_still=True), "Render failed.")


def reopen(cfg, dest):
    require(Path(bpy.data.filepath).resolve() == (dest / "asset.blend").resolve(), "Unexpected file.")
    snapshot = dest / "before.json"
    previous = json.loads(snapshot.read_text(encoding="utf-8"))
    now = measure(cfg)
    require(now == previous, "Mesh, bounds or material inventory changed after reopening.")
    snapshot.unlink()
    result = dict(ok=True, verified_in_fresh_process=True, blender=bpy.app.version_string,
                  **{k: cfg[k] for k in ("source_sha256", "width_m", "yaw_deg",
                                         "source_triangles", "source_images", "require_pbr")},
                  **now)
    if cfg["preview"]:
        preview(dest)
    (dest / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    action, path = sys.argv[sys.argv.index("--") + 1:]
    request = json.loads(Path(path).read_text(encoding="utf-8"))
    {"assemble": assemble, "reopen": reopen}[action](request, Path(request["output"]))
