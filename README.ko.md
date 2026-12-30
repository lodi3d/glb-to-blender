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

## 내 모델 만들기

필요한 도구를 설치하면 예제는 오프라인으로 실행됩니다. 새 모델을 만들 때는 호환되는 에이전트에서 Tripo Studio MCP를 사용하세요. 아직 연결하지 않았다면 아래 요청을 붙여넣으세요.

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

브라우저에서 로그인하고 도구 목록부터 확인하세요. 클라우드 작업 전에는 입력과 예상 크레딧을 확인하세요. 채팅에 인증 정보를 올리지 마세요.

[Tripo Studio MCP · 연결 가이드](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m33_github_readme_v1) · [AI 생성 예제](NOTICE.md) · [JSON](docs/run.json)
