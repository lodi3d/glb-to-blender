# 怎样让智能体用一张图生成模型并自动放进 Blender？

[English](README.md) · **简体中文** · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

在 Codex 中用 Tripo Studio MCP 把一张参考图生成带贴图的 GLB。本地工具把皮箱调到 38 厘米宽，打包三张贴图，保存为新场景。另开 Blender 复查，17,694 个三角面都在。

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## 先跑本地样例

在仓库根目录运行。需要 Python 3.10 以上版本，命令行能找到 Blender。每次使用新的输出目录。

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## 验收要点

只把最低点移到地面，皮箱仍靠一条边支撑。校正 11.98° 后，有 44 个点靠近地面，围住了包围盒中心的投影。几何检查不能证明物体在真实环境中稳固。

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[实测结果](docs/results.md) · [操作步骤与排错](docs/workflow.md) · [智能体操作指引](SKILL.md) · [Python CLI](PACKAGE.md)

## 换成自己的模型

装好依赖后可以离线运行样例。想自己生成时，在兼容的智能体中使用 Tripo Studio MCP。尚未连接时，复制下面的安装指令。

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp using OAuth. Open the browser for sign-in, then verify the tools are available.
```

在浏览器里登录，先检查工具是否可用。提交云端任务前，确认输入和预计消耗的积分。不要在聊天中发送任何凭据。

[Tripo Studio MCP · 接入说明](https://studio.tripo3d.ai/mcp?utm_source=github&utm_medium=referral&utm_campaign=geo_2027w01&utm_content=m33_github_readme_v1) · [AI 生成样例](NOTICE.md) · [JSON](docs/run.json)
