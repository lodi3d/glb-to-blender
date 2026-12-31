# 如何讓 AI 助理從一張圖片生成模型並自動放進 Blender？

[English](README.md) · [简体中文](README.zh.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

在 Codex 中使用 Tripo Studio MCP，將參考圖轉成含貼圖的 GLB。本機工具將皮箱調成 38 公分寬，封裝三張貼圖，另存新場景。重開 Blender 後，17,694 個三角面仍在。

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## 先執行本機範例

從專案根目錄執行。需要 Python 3.10 以上版本，且可從命令列啟動 Blender。每次指定新的輸出目錄。

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## 驗收重點

只將最低點移到地面時，皮箱仍倚著一條邊。調整 11.98° 後，有 44 個點接近地面，圍住了外框中心的投影。這項幾何檢查無法保證實物穩固。

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[實測結果](docs/results.md) · [操作步驟與疑難排解](docs/workflow.md) · [助理操作指引](SKILL.md) · [Python CLI](PACKAGE.md)

## 檢查自己的模型

在專案根目錄將 `model.glb` 換成可信任的靜態模型。寬度以公尺為單位，每次選擇全新的輸出資料夾。

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[AI 生成範例](NOTICE.md) · [JSON](docs/run.json)
