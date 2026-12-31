# Como criar uma cena do Blender a partir de uma imagem com um agente?

[English](README.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [Tiếng Việt](README.vi.md) · [Polski](README.pl.md) · [Bahasa Indonesia](README.id.md) · [ไทย](README.th.md)

No Codex, o Tripo Studio MCP transformou uma imagem em um GLB com texturas. A ferramenta local ajustou a largura da pasta para 38 cm e incorporou três mapas em uma nova cena. Ao reabrir o arquivo no Blender, os 17.694 triângulos foram preservados.

| [PNG](examples/case.png) | [GLB](examples/case.glb) → [Blender](docs/level.png) |
|:--:|:--:|
| ![Single image](examples/case.png) | ![Blender render](docs/level.png) |

## Executar o exemplo localmente

Execute na raiz do repositório com Python 3.10 ou superior e Blender disponível no terminal. Escolha uma nova pasta de saída a cada execução.

```sh
python -m glb_to_blender examples/case.glb --width-m 0.38 --yaw-deg -90 --level-base --require-support --require-pbr --preview --out out/case
```

`out/case/asset.blend` · [`report.json`](docs/level.json) · [`preview.png`](docs/level.png)

## O que verificar

Ao alinhar apenas o ponto mais baixo ao chão, a pasta ficou sobre uma aresta. Com uma inclinação de 11,98°, 44 pontos próximos ao chão cercam o centro da base. A estabilidade física exige uma verificação separada.

| [0° · 2](docs/baseline.json) | [11.98° · 44](docs/level.json) |
|:--:|:--:|
| ![0°](docs/baseline.png) | ![11.98°](docs/level.png) |

`380 × 249.9 × 333.4 mm` · `3 × 2048²` · `17,694 △` · `Blender 5.2.2`

[Resultados medidos](docs/results.md) · [Etapas e solução de problemas](docs/workflow.md) · [Instruções para o agente](SKILL.md) · [Python CLI](PACKAGE.md)

## Verifique seu modelo

Na raiz do projeto, substitua `model.glb` pelo caminho do seu arquivo.

```sh
python -m glb_to_blender model.glb --width-m 0.38 --preview --out out/my-model
```

`out/my-model/asset.blend` · `out/my-model/preview.png` · `out/my-model/report.json`

[Exemplo gerado por IA](NOTICE.md) · [JSON](docs/run.json)
