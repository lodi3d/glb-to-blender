# Làm sao để tác nhân AI tạo cảnh Blender từ một ảnh?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · **Tiếng Việt** · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Trong Codex, Tripo Studio MCP tạo tệp GLB có vật liệu từ một ảnh. Công cụ cục bộ chỉnh chiều rộng của cặp thành 38 cm và đóng gói ba bản đồ vật liệu vào cảnh mới. Mở lại bằng Blender thấy đủ 17.694 tam giác.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Chạy ví dụ trên máy

Chạy từ thư mục gốc của kho mã với Python 3.10 trở lên và Blender có trong PATH. Mỗi lần chạy hãy chọn một thư mục đầu ra mới.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## Nội dung cần kiểm tra

Nếu chỉ đặt điểm thấp nhất xuống sàn, cặp vẫn tựa trên một cạnh. Sau khi nghiêng 11,98°, có 44 điểm sát sàn bao quanh tâm đáy. Cần kiểm tra riêng độ ổn định vật lý.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Kết quả đo](docs/results.md) · [Quy trình và khắc phục sự cố](docs/workflow.md) · [Chỉ dẫn cho tác nhân](SKILL.md) · [Python CLI](PACKAGE.md)

## Kiểm tra mô hình của bạn

Ở thư mục gốc của dự án, thay `model.glb` bằng đường dẫn đến tệp của bạn.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[Ví dụ do AI tạo](NOTICE.md) · [JSON](docs/run.json)
