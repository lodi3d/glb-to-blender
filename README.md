# How can an agent turn one image into a Blender scene?

**English** · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

In Codex, Tripo Studio MCP generated a textured GLB from a single picture. This local tool set the case to 38 cm wide, packed three maps, saved a new Blender scene and opened it again to check all 17,694 triangles.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Run the sample locally

Run from the repository root with Python 3.10+ and Blender on your PATH. Use a new output directory for every run.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## What to check

Just moving the lowest vertex to the floor left the case balanced on an edge. A tilt of 11.98° brought 44 points close to the floor. Their outline now contains the footprint centre. Check physical stability separately.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Measured results](docs/results.md) · [Workflow and troubleshooting](docs/workflow.md) · [Agent instructions](SKILL.md) · [Python CLI](PACKAGE.md)

## Check your own model

From the project root, replace `model.glb` with a trusted static GLB. Set the width in metres and choose a new output directory.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[AI-generated sample](NOTICE.md) · [JSON](docs/run.json)
