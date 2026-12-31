# Bir yapay zekâ asistanıyla tek görselden Blender sahnesi nasıl oluşturulur?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Codex içinde Tripo Studio MCP ile tek görselden dokulu bir GLB ürettik. Yerel araç çantanın genişliğini 38 cm yaptı ve üç dokuyu yeni sahneye gömdü. Blender dosyayı tekrar açtığında 17.694 üçgenin tamamı korundu.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Örneği yerel olarak çalıştırın

Komutu depo kökünde çalıştırın. Python 3.10 veya üstü ve komut satırından erişilebilen Blender gerekir. Her çalıştırmada yeni bir çıktı klasörü seçin.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## Kontrol edilecek noktalar

Yalnızca en alt noktayı zemine taşıyınca çanta kenarı üzerinde kaldı. 11,98° düzeltmeden sonra zemine yakın 44 nokta taban merkezini çevreledi. Fiziksel dengeyi ayrıca kontrol edin.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Ölçüm sonuçları](docs/results.md) · [İş akışı ve sorun giderme](docs/workflow.md) · [Ajan talimatları](SKILL.md) · [Python CLI](PACKAGE.md)

## Kendi modelinizi kontrol edin

Proje kökünde `model.glb` yerine kendi dosyanızın yolunu yazın.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[Yapay zekâ ile üretilen örnek](NOTICE.md) · [JSON](docs/run.json)
