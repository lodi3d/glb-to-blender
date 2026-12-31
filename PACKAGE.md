# GLB to Blender

`glb-to-blender` turns a local GLB into a new `asset.blend`, then starts a second Blender process to check what survived. It can also make a product preview and a JSON report for an agent.

[Example and complete source](https://github.com/lodi3d/glb-to-blender/tree/v1.0.1) · [Contact test](https://github.com/lodi3d/glb-to-blender/blob/v1.0.1/docs/results.md) · [17 languages](https://github.com/lodi3d/glb-to-blender/blob/v1.0.1/README.md)

## Use a local asset

Python 3.10+ and Blender on PATH are required. Blender 5.2.2 LTS was tested. Install the wheel in a fresh environment or use `python -m pip install .` from the source checkout. Download Blender and the sample media separately.

```sh
glb-to-blender prop.glb --width-m 0.38 --preview --out out/first
```

The output directory must be new. Review the preview and the report. Try `--yaw-deg -90` for an object facing away. If the prop should stand on a flat surface, try `--level-base --require-support`. Use `--require-pbr` to require base color, a metallic/roughness map and a normal map. Specify `--blender` for a particular executable or `--timeout` in seconds per process. The tool runs locally and does not control a live Blender session.

For the [single-image sample](https://github.com/lodi3d/glb-to-blender/tree/v1.0.1/examples) download `case.glb` and try the following.

```sh
glb-to-blender case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --out out/case
```

In that run the tool corrected 11.98° of tilt. The near-floor region contained 44 points instead of two. Blender reopened 17,694 triangles and three packed images. This is a geometric check only.

## When the model rocks on an edge

Try two different output folders. Import once in its original orientation, then try `--level-base` only if the base is meant to sit flat. Compare `report.json` and the preview in both folders. Keep the original mesh when the correction changes the intended pose.

[Workflow and limits](https://github.com/lodi3d/glb-to-blender/blob/v1.0.1/docs/workflow.md)
