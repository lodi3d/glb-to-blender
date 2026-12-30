"""Run Blender twice without injecting paths into Python expressions."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile

WORKER = Path(__file__).with_name("scene.py")


def preflight(path: Path, require_pbr: bool = False) -> dict:
    """Check the narrow subset this importer is meant to accept."""
    if path.suffix.lower() != ".glb" or not path.is_file():
        raise ValueError("Expected a local .glb file.")
    size = path.stat().st_size
    if not 28 <= size <= 512 * 1024**2:
        raise ValueError("Input must be a complete GLB up to 512 MiB.")
    with path.open("rb") as stream:
        magic, version, total, n, kind = struct.unpack("<4sIII4s", stream.read(20))
        if (magic, version, total, kind) != (b"glTF", 2, size, b"JSON"):
            raise ValueError("Invalid GLB 2 header or inconsistent file length.")
        if n % 4 or not 0 < n <= min(size - 28, 32 * 1024**2):
            raise ValueError("Invalid or oversized JSON chunk.")
        doc = json.loads(stream.read(n).decode("utf-8"))
        length, kind = struct.unpack("<I4s", stream.read(8))
        if kind != b"BIN\0" or length % 4 or length + n + 28 != total or not length:
            raise ValueError("Expected a single embedded, aligned BIN chunk.")
    if not isinstance(doc, dict) or doc.get("asset", {}).get("version") != "2.0":
        raise ValueError("Expected a glTF 2.0 document.")
    if doc.get("animations") or doc.get("skins") or doc.get("cameras"):
        raise ValueError("Use a static prop. Remove animation, skin data and cameras first.")
    if doc.get("extensions", {}).get("KHR_lights_punctual"):
        raise ValueError("Remove lights before importing a prop.")
    if not doc.get("buffers") or not doc.get("meshes"):
        raise ValueError("No embedded mesh data.")
    for chunk in doc.get("buffers", []) + doc.get("images", []):
        if "uri" in chunk:
            raise ValueError("External and data URIs are unsupported. Export a self-contained GLB.")
    if any("bufferView" not in im for im in doc.get("images", [])):
        raise ValueError("Expected every image inside the GLB buffer.")
    mats = doc.get("materials", [])
    count = 0
    for mesh in doc["meshes"]:
        for prim in mesh["primitives"]:
            if prim.get("targets") or prim.get("mode", 4) != 4:
                raise ValueError("Expected static triangles without morph targets.")
            acc = prim["indices"] if "indices" in prim else prim["attributes"]["POSITION"]
            n = doc["accessors"][acc]["count"]
            if type(n) is not int or n <= 0 or n % 3:
                raise ValueError("Incomplete triangle list.")
            count += n // 3
            if require_pbr:
                idx = prim.get("material")
                if type(idx) is not int or not 0 <= idx < len(mats):
                    raise ValueError("A primitive has no material.")
                mat = mats[idx]
                pbr = mat.get("pbrMetallicRoughness", {})
                for name, container in (("baseColorTexture", pbr),
                                        ("metallicRoughnessTexture", pbr),
                                        ("normalTexture", mat)):
                    ref = container.get(name, {})
                    i = ref.get("index")
                    if type(i) is not int or not 0 <= i < len(doc.get("textures", [])):
                        raise ValueError(f"A used material lacks {name}.")
                    index = doc["textures"][i].get("source")
                    if type(index) is not int or not 0 <= index < len(doc.get("images", [])):
                        raise ValueError(f"Missing embedded image for {name}.")
                    uv = 'TEXCOORD_' + str(ref.get("texCoord", 0))
                    if uv not in prim["attributes"]:
                        raise ValueError(f"Missing UV channel for {name}.")
    if count == 0:
        raise ValueError("No triangles to import.")
    return {"source_triangles": count, "source_images": len(doc.get("images", []))}


def fingerprint(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def execute(args: argparse.Namespace) -> dict:
    path = Path(args.input).expanduser().resolve(strict=True)
    out = Path(args.out).expanduser().absolute()
    if out.exists() or out.is_symlink():
        raise ValueError("Output already exists. Pick a new directory.")
    if not math.isfinite(args.width_m) or not 0.001 <= args.width_m <= 100:
        raise ValueError("Supply a width between 0.001 and 100 metres.")
    if not math.isfinite(args.yaw_deg) or abs(args.yaw_deg) > 360:
        raise ValueError("Supply a rotation in the range -360 to 360 degrees.")
    if not 1 <= args.timeout <= 7200:
        raise ValueError("Timeout must be 1 to 7200 seconds per process.")
    info = preflight(path, args.require_pbr)
    blender = shutil.which(args.blender)
    if not blender:
        raise ValueError("Install Blender and set --blender to its executable.")
    digest = fingerprint(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent, prefix=".glb-stage-") as tmp:
        output = Path(tmp) / "delivery"
        output.mkdir()
        request = {**info, "source_sha256": digest, "input": str(path),
                   "output": str(output), "width_m": args.width_m, "yaw_deg": args.yaw_deg,
                   "require_pbr": args.require_pbr, "preview": args.preview,
                   "level_base": args.level_base, "require_support": args.require_support}
        config = Path(tmp) / "request.json"
        config.write_text(json.dumps(request), encoding="utf-8")
        for phase in ("assemble", "reopen"):
            cmd = [blender, "--background", "--factory-startup", "--disable-autoexec"]
            if phase == "reopen":
                cmd.append(str(output / "asset.blend"))
            cmd += ["--python-exit-code", "7", "--python", str(WORKER), "--", phase, str(config)]
            proc = subprocess.run(cmd, capture_output=True, text=True, errors="replace", timeout=args.timeout)
            if proc.returncode:
                logs = (proc.stdout + "\n" + proc.stderr).strip()
                raise RuntimeError(f"{phase} failed ({proc.returncode}). {logs[-1000:]}")
        report = json.loads((output / "report.json").read_text(encoding="utf-8"))
        if not report.get("ok") or fingerprint(path) != digest:
            raise RuntimeError("Verification failed or input changed during import.")
        if args.preview and not (output / "preview.png").is_file():
            raise RuntimeError("Preview missing.")
        if out.is_symlink() or out.exists():
            raise FileExistsError("Output appeared during verification. Pick another path.")
        output.rename(out)
    return report


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Save a grounded static prop and reopen it to check the result.")
    p.add_argument("input", help="Self-contained local GLB")
    p.add_argument("--width-m", required=True, type=float, help="World X span after rotation in metres")
    p.add_argument("--yaw-deg", type=float, default=0, help="Rotation about Blender Z before resizing")
    p.add_argument("--out", required=True, help="A directory that does not yet exist")
    p.add_argument("--level-base", action="store_true", help="Tilt onto a support plane by at most 15 degrees")
    p.add_argument("--require-support", action="store_true", help="Check if near-floor points surround the bounds centre")
    p.add_argument("--preview", action="store_true", help="Render an independent product shot with Cycles")
    p.add_argument("--require-pbr", action="store_true", help="Require color, metallic/roughness and normal maps")
    p.add_argument("--blender", default="blender", help="Blender executable")
    p.add_argument("--timeout", type=int, default=300, help="Seconds per Blender process")
    args = p.parse_args(argv)
    try:
        info = execute(args)
    except (OSError, RuntimeError, ValueError, KeyError, IndexError, TypeError, AttributeError,
            subprocess.SubprocessError, OverflowError, struct.error) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 1
    print(json.dumps(info, sort_keys=True))
    return 0
