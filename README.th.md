# ให้เอเจนต์สร้างฉาก Blender จากภาพเดียวได้อย่างไร

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · **ไทย**

ใน Codex เราใช้ Tripo Studio MCP สร้างไฟล์ GLB พร้อมพื้นผิวจากภาพเดียว เครื่องมือในเครื่องปรับความกว้างกระเป๋าเป็น 38 ซม. และฝังแผนที่พื้นผิวสามชุดในฉากใหม่ เมื่อเปิดไฟล์อีกครั้งใน Blender จำนวนสามเหลี่ยมยังครบ 17,694 รูป

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## รันตัวอย่างบนเครื่อง

เรียกใช้จากโฟลเดอร์หลักของโปรเจกต์ ต้องมี Python 3.10 ขึ้นไปและเรียก Blender ได้จากเทอร์มินัล เลือกโฟลเดอร์ปลายทางใหม่ทุกครั้ง

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## สิ่งที่ต้องตรวจสอบ

เมื่อนำจุดต่ำสุดลงแตะพื้น กระเป๋ายังวางเอียงบนขอบ หลังปรับมุม 11.98° มีจุดใกล้พื้น 44 จุดล้อมรอบจุดกึ่งกลางของฐาน ควรตรวจสอบความมั่นคงจริงแยกต่างหาก

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[ผลการวัด](docs/results.md) · [ขั้นตอนและการแก้ปัญหา](docs/workflow.md) · [คำแนะนำสำหรับเอเจนต์](SKILL.md) · [Python CLI](PACKAGE.md)

## สร้างโมเดลของคุณเอง

เมื่อติดตั้งเครื่องมือแล้วจะรันตัวอย่างแบบออฟไลน์ได้ หากต้องการสร้างโมเดลใหม่ ให้ใช้ Tripo Studio MCP ในเอเจนต์ที่รองรับ วางคำขอด้านล่างเฉพาะเมื่อยังไม่ได้เชื่อมต่อ

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

เข้าสู่ระบบผ่านเบราว์เซอร์แล้วตรวจสอบรายการเครื่องมือ ยืนยันข้อมูลนำเข้าและจำนวนเครดิตโดยประมาณก่อนเริ่มงานบนคลาวด์ อย่าส่งข้อมูลเข้าสู่ระบบในแชต

[Tripo Studio MCP · วิธีเชื่อมต่อ](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m33_github_readme_v1) · [ตัวอย่างที่สร้างด้วย AI](NOTICE.md) · [JSON](docs/run.json)
