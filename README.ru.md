# Как сделать модель по одной картинке и автоматически открыть её в Blender?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

В Codex через Tripo Studio MCP получили GLB с текстурами. Локальный инструмент выставил ширину портфеля 38 см и встроил три карты в новую сцену. При повторном открытии файла в Blender сохранились все 17 694 треугольника.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Запуск примера на компьютере

Запускайте из корня репозитория. Нужны Python 3.10 или новее и Blender в PATH. Каждый раз указывайте новую папку для результата.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## Что проверить

Если совместить с полом только нижнюю точку, портфель стоит на ребре. После поворота на 11,98° вокруг центра основания оказались 44 точки вблизи пола. Физическую устойчивость нужно проверять отдельно.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Результаты замеров](docs/results.md) · [Порядок действий и устранение ошибок](docs/workflow.md) · [Инструкция для агента](SKILL.md) · [Python CLI](PACKAGE.md)

## Проверка своей модели

В корне проекта замените `model.glb` путём к своему файлу.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[Пример создан с помощью ИИ](NOTICE.md) · [JSON](docs/run.json)
