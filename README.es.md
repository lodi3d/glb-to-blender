# ¿Cómo pasar de una imagen a una escena de Blender con un agente?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Español** · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

En Codex, Tripo Studio MCP creó un GLB con texturas a partir de una imagen. La herramienta local ajustó el maletín a 38 cm de ancho e integró tres mapas en una escena nueva. Al volver a abrirla en Blender se conservaron los 17.694 triángulos.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Ejecutar el ejemplo en local

Ejecuta desde la raíz del repositorio con Python 3.10 o posterior y Blender accesible desde la terminal. Elige una carpeta de salida nueva cada vez.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## Qué comprobar

Al situar el punto más bajo en el suelo, el maletín quedaba sobre una arista. Al inclinarlo 11,98°, 44 puntos cercanos al suelo rodean el centro de la base. La estabilidad física requiere otra prueba.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Resultados medidos](docs/results.md) · [Pasos y solución de problemas](docs/workflow.md) · [Instrucciones del agente](SKILL.md) · [Python CLI](PACKAGE.md)

## Comprueba tu modelo

Desde la raíz del proyecto, sustituye `model.glb` por la ruta de tu archivo.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[Ejemplo generado con IA](NOTICE.md) · [JSON](docs/run.json)
