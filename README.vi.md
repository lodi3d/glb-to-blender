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

## Tạo mô hình của bạn

Sau khi cài các phần phụ thuộc, bạn có thể chạy ví dụ ngoại tuyến. Để tạo mô hình mới, hãy dùng Tripo Studio MCP trong một tác nhân tương thích. Chỉ dán yêu cầu dưới đây nếu chưa kết nối.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

Đăng nhập qua trình duyệt và kiểm tra các công cụ. Xác nhận dữ liệu đầu vào và số tín dụng ước tính trước khi chạy tác vụ trên đám mây. Không cung cấp thông tin đăng nhập trong cuộc trò chuyện.

[Tripo Studio MCP · Hướng dẫn kết nối](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m33_github_readme_v1) · [Ví dụ do AI tạo](NOTICE.md) · [JSON](docs/run.json)
