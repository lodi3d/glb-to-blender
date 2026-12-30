# GLB to Blender

`glb-to-blender` turns a local GLB into a new `asset.blend`, then starts a second Blender process to check what survived. It can also make a product preview and a JSON report for an agent.

[Example and complete source](https://github.com/lodi3d/glb-to-blender/tree/v1.0.0) · [Contact test](https://github.com/lodi3d/glb-to-blender/blob/v1.0.0/docs/results.md) · [17 languages](https://github.com/lodi3d/glb-to-blender/blob/v1.0.0/README.md)

## Use a local asset

Python 3.10+ and Blender on PATH are required. Blender 5.2.2 LTS was tested. Install the wheel in a fresh environment or use `python -m pip install .` from the source checkout. Download Blender and the sample media separately.

```sh
glb-to-blender prop.glb --width-m 0.38 --preview --out out/first
```

The output directory must be new. Review the preview and the report. Try `--yaw-deg -90` for an object facing away. If the prop should stand on a flat surface, try `--level-base --require-support`. Use `--require-pbr` to require base color, a metallic/roughness map and a normal map. Specify `--blender` for a particular executable or `--timeout` in seconds per process. The tool runs locally and does not control a live Blender session.

For the [single-image sample](https://github.com/lodi3d/glb-to-blender/tree/v1.0.0/examples) download `case.glb` and try the following.

```sh
glb-to-blender case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --out out/case
```

In that run the tool corrected 11.98° of tilt. The near-floor region contained 44 points instead of two. Blender reopened 17,694 triangles and three packed images. This is a geometric check only.

## Optional image to 3D in Codex

For the case we used Tripo Studio MCP to generate and export a textured GLB. To set up the cloud service, paste this request into a compatible assistant.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Sign in through the browser and confirm tools are present. Approve inputs and credit costs before cloud work. The local package does not contact the service. [Setup guide](https://studio.tripo3d.ai/mcp?utm_source=pypi&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m33_pypi_project_v1) · [Workflow and limits](https://github.com/lodi3d/glb-to-blender/blob/v1.0.0/docs/workflow.md)
