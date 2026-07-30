# Zuvia Labs — Pipeline de Marketing com Agentes

Este repositório documenta o pipeline de marketing de conteúdo da **Zuvia Labs** (agência de tecnologia e IA), construído como uma sequência de 5 agentes especializados. Cada agente lê o que o anterior deixou pronto, faz uma coisa só, e entrega num formato fixo para o próximo — sem um orquestrador automático por trás, só um contrato de handoff escrito (ver [pipeline.md](pipeline.md)).

Não existe cron nem automação rodando isso sozinho: cada etapa é acionada sob demanda, e o que faz a cadeia funcionar como um sistema — em vez de cinco ferramentas soltas — é que cada entrega tem local e formato combinados de antemão.

## Os 5 agentes

| # | Agente | Recebe | Entrega |
|---|---|---|---|
| 1 | **Estrategista de Conteúdo** | [briefing da marca](briefings/briefing_estrategico_zuvia_labs.md) + [guia de marca](Marca/guia_completo_marca_zuvia.md) | [estratégia de conteúdo](Marketing/estrategia_conteudo_zuvia_labs.md): pilares, tópicos priorizados, calendário |
| 2 | **Diretor de Criação** | estratégia + guia de marca | [direção visual escrita](Marketing/direcao_visual_zuvia_labs.md) + [moodboard](Marketing/moodboard_zuvia_labs.html) |
| 3 | **Copywriter** | estratégia + direção visual + tom de voz | [copy em tabela](Marketing/copy_carrosseis_semana1_zuvia_labs.md): texto exato por slide + legenda |
| 4 | **Designer** | direção visual + tabela de copy | preview HTML navegável (`Marketing/carrossel-preview/`) → PNGs 1080×1350 (`Marketing/assets/`) |
| 5 | **Editor** | assets prontos + copy + calendário | pacote final em [Entregas/semana-1/](Entregas/semana-1/): imagens + legenda + ordem de publicação |

Cada linha da tabela acima é, na prática, uma pasta ou arquivo real neste repositório — não uma abstração.

## Estrutura de pastas

```
briefings/    → briefing estratégico da marca (fonte, não se mexe)
Marca/        → guia de marca: paleta, tipografia, tom de voz (fonte, não se mexe)
Marketing/    → trabalho em progresso dos Agentes 1-4
Entregas/     → pacote final pronto para publicar (Agente 5)
skills/       → as duas skills customizadas usadas no pipeline (ver abaixo)
pipeline.md   → o contrato de handoff entre os 5 agentes
```

## Skills customizadas

- **`skills/insta-carrossel/`** — gera carrosséis de Instagram como HTML navegável (moldura de app, progress bar, swipe) e exporta cada slide em PNG 1080×1350 via Playwright. É a ferramenta real do Agente 4 nesta versão do pipeline.
- **`skills/canvas-design/`** — gera arte autoral (poster/peça única com filosofia visual própria). Instalada, mas **não usada** neste pipeline: ela é feita para arte com liberdade criativa, não para entrega de marca já travada (paleta, copy e layout fixos). A própria skill documenta essa ressalva de escopo.

Para reusar qualquer uma das duas em outro projeto Claude Code: copie a pasta para `~/.claude/skills/`.

## Como rodar de novo para um tópico novo

Repita a sequência 1 → 2 → 3 → 4 → 5, cada agente lendo o arquivo que o anterior deixou pronto. Se um tópico novo entrar na tabela do Agente 1, os Agentes 2 e 3 não precisam rodar de novo do zero — só o 3, 4 e 5 para esse tópico específico, reaproveitando a direção visual já validada.

Detalhe do contrato entre cada etapa (o que bloqueia o próximo agente de começar) está em [pipeline.md](pipeline.md).
