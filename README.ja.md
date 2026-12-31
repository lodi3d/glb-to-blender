# 1枚の画像からモデルを作り、Blender に自動で取り込むには？

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · **日本語** · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Codex から Tripo Studio MCP を使い、画像をテクスチャ付き GLB に変換しました。ローカルツールで鞄の幅を 38 cm に調整し、3 枚のマップを埋め込んで新しいシーンを保存。Blender を再起動し、三角形が 17,694 枚あることを確認しました。

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## サンプルをローカルで実行

Python 3.10 以上と、コマンドラインから起動できる Blender が必要です。リポジトリのルートで実行し、毎回新しい出力先を指定してください。

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## 確認する項目

最下点を床に合わせるだけでは鞄の片側しか接地しません。11.98° 傾けると床に近い 44 点が外接枠の中心を囲みます。物理的な安定性は別途確認してください。

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[測定結果](docs/results.md) · [手順とトラブル対処](docs/workflow.md) · [エージェント向け手順](SKILL.md) · [Python CLI](PACKAGE.md)

## 手元のモデルを確認する

プロジェクトのルートで `model.glb` を手元のファイルのパスに置き換え、出力先には新しいディレクトリを指定してください。

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[AI 生成サンプル](NOTICE.md) · [JSON](docs/run.json)
