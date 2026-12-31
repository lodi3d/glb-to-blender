# 이미지 한 장으로 모델을 만들어 Blender에 자동으로 넣으려면?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · **한국어** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

Codex에서 Tripo Studio MCP로 텍스처가 있는 GLB를 만들었습니다. 로컬 도구로 가방 너비를 38cm로 맞추고 맵 세 장을 포함한 새 장면을 저장했습니다. Blender를 다시 열어 삼각형 17,694개를 확인했습니다.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## 로컬에서 예제 실행

Python 3.10 이상과 명령줄에서 실행 가능한 Blender가 필요합니다. 저장소 루트에서 실행하고 매번 새 출력 폴더를 지정하세요.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## 확인할 항목

최저점만 바닥에 맞추면 가방이 한쪽 모서리에 걸칩니다. 11.98° 기울이면 바닥 가까운 44개 점이 경계 상자의 중심을 둘러쌉니다. 실제 안정성은 따로 확인하세요.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[측정 결과](docs/results.md) · [작업 순서와 문제 해결](docs/workflow.md) · [에이전트 지침](SKILL.md) · [Python CLI](PACKAGE.md)

## 내 모델 검사하기

프로젝트 루트에서 `model.glb`를 실제 파일 경로로 바꾸고 새 출력 폴더를 지정하세요.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[AI 생성 예제](NOTICE.md) · [JSON](docs/run.json)
