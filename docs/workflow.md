# From a reference image to a local Blender file

## Already have a model?

Run the [command in the README](../README.md) with your own self-contained, static GLB. No login, network access or running Blender window is needed. This uses the Blender executable. It creates a separate file and leaves your current project alone. To use the result in an existing scene, choose **File → Append**, open `asset.blend` and append the collection containing the grounded prop. Inspect a copy before saving.

## Start from a picture or text in Codex

Ask an MCP-capable client with local shell access to do the following. The first step spends credits only after you approve. The [agent skill](../SKILL.md) has the tool sequence.

```text
Use my approved reference picture to make one textured static prop with Tripo Studio MCP. Check the estimate with me before uploading or spending credits. Export GLB. Inspect it in Blender at 38 cm wide, show the front and report the triangles and missing maps. Leave my existing project untouched.
```

1. Check whether the tools are available. If the connection is missing, use the installation request in the [main guide](../README.md) with your assistant. Follow the browser sign-in. Confirm discovery with a read-only call. Access depends on the client and account.
2. To use an image, ask for an upload grant, transfer only the approved file as specified, then submit its object key to `tripo_image_to_model`. A path alone is not a cloud input. For a new design from words, use `tripo_text_to_model` instead. The bundled case used only one image.
3. Retain the task ID privately. Wait for success, select the intended model, export GLB and save it in a fresh local path. Never paste signed addresses or credentials into an issue. A timeout is a reason to look up the task before submitting another.
4. Start without auto-levelling when the intended orientation is unknown. Review the front and bottom. `--yaw-deg -90` works for the sample. Use the correct rotation for your prop. Use `--level-base` only when a shallow change in tilt is appropriate.
5. Open `out/case/asset.blend` and switch to Material Preview. The CLI renders a temporary studio setup after reopening the file. Lights, floor and preview camera are excluded from the saved asset. Check broad shapes and the back by eye.

## Why can a model sit on one edge?

The lowest vertex can be at Z = 0 even on a narrow edge. The optional levelling pass finds the lower convex-hull face below the bounding centre and aligns its outward normal with negative Z. It refuses a correction above 15°. It then scales uniformly to the requested X extent, centres X/Y and sets the lowest Z to zero. The source mesh stays untouched.

The support check looks at unique projected vertices within 0.1% of the requested width above the floor. Their 2D convex hull must contain the projected centre strictly inside. A bevel, protruding bolt or disconnected component can change the result.

| Symptom | Next step |
|---|---|
| Blender cannot be found | Add Blender to PATH or supply `--blender` with the full path to the executable. |
| Unsupported format, animation, shape key or light | Export a static triangle mesh in one GLB. Pack all images. |
| The contact check fails | Inspect the orientation or test `--level-base` on a fresh output. Avoid auto-levelling objects meant to lean. |
| A map is missing | Check the source material. Omit `--require-pbr` only if the intended finish does not need those maps. |
| Requested directory exists | Choose a new one. No overwrite mode is provided. |
| The image is close but the back is wrong | Rotate the asset and inspect the hidden surfaces. Use better views or edit the mesh before production. |

## Limits

Use trusted files. The GLB preflight checks compatibility. No sandbox is provided. The tool starts Blender in background mode with factory settings and automatic script execution disabled. It does not install an add-on, expose a port or send usage data. Inputs are limited to 512 MiB, including a JSON chunk up to 32 MiB. Levelling is limited to 250,000 vertices. The two Blender processes have a configurable timeout. See [the package guide](../PACKAGE.md) for flags.
