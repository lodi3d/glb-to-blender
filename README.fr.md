# Comment passer d’une image à une scène Blender avec un agent ?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · **Français** · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Dans Codex, Tripo Studio MCP a créé un GLB texturé à partir d’une image. L’outil local a réglé la largeur de la sacoche à 38 cm et intégré trois textures dans une nouvelle scène. En rouvrant le fichier, Blender a retrouvé les 17 694 triangles.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Lancer l’exemple en local

À la racine du dépôt, utilisez Python 3.10 ou plus et une version de Blender accessible en ligne de commande. Choisissez un nouveau dossier de sortie à chaque essai.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## Points à vérifier

En posant le point le plus bas au sol, la sacoche restait sur une arête. Une rotation de 11,98° amène 44 points près du sol autour du centre de l’emprise. La stabilité physique reste à vérifier.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Résultats mesurés](docs/results.md) · [Procédure et dépannage](docs/workflow.md) · [Consignes pour l’agent](SKILL.md) · [Python CLI](PACKAGE.md)

## Vérifier votre modèle

À la racine du projet, remplacez `model.glb` par le chemin de votre fichier.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[Exemple généré par IA](NOTICE.md) · [JSON](docs/run.json)
