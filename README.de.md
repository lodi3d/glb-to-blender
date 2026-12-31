# Wie kommt ein einzelnes Bild als 3D-Modell in eine Blender-Szene?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Deutsch** · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

In Codex erzeugte Tripo Studio MCP aus einem Bild ein texturiertes GLB. Das lokale Werkzeug setzte die Breite der Tasche auf 38 cm, bettete drei Texturen ein und speicherte eine neue Szene. Beim erneuten Öffnen in Blender waren alle 17.694 Dreiecke vorhanden.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Beispiel lokal ausführen

Im Projektverzeichnis mit Python ab 3.10 ausführen. Blender muss über die Kommandozeile erreichbar sein. Jedes Mal einen neuen Ausgabeordner wählen.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## Was du prüfen solltest

Mit dem tiefsten Punkt am Boden stand die Tasche noch auf einer Kante. Nach einer Neigung um 11,98° umschließen 44 bodennahe Punkte das Zentrum der Grundfläche. Die physische Stabilität ist gesondert zu prüfen.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Messwerte](docs/results.md) · [Ablauf und Fehlerbehebung](docs/workflow.md) · [Anleitung für den Agenten](SKILL.md) · [Python CLI](PACKAGE.md)

## Eigenes Modell prüfen

Im Projektstamm `model.glb` durch den Pfad zur eigenen Datei ersetzen.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[KI-generiertes Beispiel](NOTICE.md) · [JSON](docs/run.json)
