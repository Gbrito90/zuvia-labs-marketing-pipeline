# ASSETS — CARROSSÉIS SEMANA 1
### Output do Agente 4 (Designer)

**v2 — refeito com a skill `insta-carrossel`** (HTML + Playwright), substituindo a v1 (renderização estática com Pillow). Motivo da troca: a v1 ficou com aparência de gráfico solto, não de peça de Instagram — a v2 gera o carrossel como HTML real (moldura de app, progress bar, seta de swipe) e exporta cada slide via Chromium headless, o mesmo pipeline usado por quem produz carrossel em escala.

**Recebido:** [estratégia](../estrategia_conteudo_zuvia_labs.md) (Agente 1) + [direção visual](../direcao_visual_zuvia_labs.md) (Agente 2) + [copy em tabela](../copy_carrosseis_semana1_zuvia_labs.md) (Agente 3).

**Entregue:** 18 arquivos `.png`, prontos para publicar, um por slide, em 3 pastas (uma por carrossel). Preview HTML navegável (swipeable) de cada carrossel em `Marketing/carrossel-preview/`.

## Specs técnicas

- **Dimensão:** 1080×1350px (proporção 4:5 — padrão atual de carrossel do Instagram). Muda a spec anterior de 3:4/1080×1440 documentada no guia de marca seção 23 — vale atualizar aquele documento se a mudança for definitiva.
- **Ferramenta:** HTML/CSS + Playwright (Chromium headless), viewport 420×525 com `device_scale_factor` 2.5714 para sair em 1080×1350 sem redesenhar o layout.
- **Tipografia:** Sora (título, peso 600/700) e Inter (corpo/label, peso 400/500/600) — fontes reais embutidas em base64, carregadas via `@font-face`.
- **Cores:** exatamente os hex do guia de marca (Midnight Navy `#060B2D`, Deep Blue `#0D1B5E`, Electric Blue `#36B8FF`, Neon Violet `#7B5CFF`, Soft Magenta `#C05CFF`).
- **Adaptação de marca:** a skill `insta-carrossel` assume um fundo claro (`LIGHT_BG`) alternando com um escuro. Como a Zuvia é dark-only, substituímos por duas superfícies escuras (Midnight Navy / Deep Blue) — mesma lógica de ritmo, sem contradizer a regra da marca.
- **Glow:** só aparece nos slides de capa e fechamento de cada carrossel — cor do glow varia por pilar (regra do Agente 2): Carrossel 1 e 3 (Pilares 1 e 3) → Neon Violet; Carrossel 2 (Pilar 2) → Electric Blue.

## Estrutura de pastas

```
assets/
├── carrossel-01-agente-de-ia-nao-e-chatbot/     (Pilar 1 · glow Violet)
├── carrossel-02-mais-ferramentas-vs-processos/  (Pilar 2 · glow Electric Blue)
└── carrossel-03-site-trabalha-pela-empresa/     (Pilar 3 · glow Violet)
```

Cada pasta tem 6 arquivos, numerados na ordem de publicação (`slide-01-...png` a `slide-06-...png`), com slug descritivo — não é preciso abrir o arquivo para saber o que ele é.

## Padrões de série (não repetição — sistema)

- **Slide-lista** (checklist): mesmo layout nos 4 usos (Carrossel 1 slide 3, Carrossel 2 slides 3-4, Carrossel 3 slides 2 e 4). Checkbox vazio = "antes/mapeamento"; checkbox marcado = "depois/solução aplicada".
- **Slide-citação:** mesmo layout nos 3 carrosséis (slide 5) — barra vertical Neon Violet à esquerda, frase em Sora SemiBold, sem ícone.
- **Slide-capa e slide-fechamento:** único momento com glow; uma palavra/expressão do título sempre em gradiente Magenta → Violet → Electric Blue (gradiente oficial da marca).

## O que NÃO precisa de revisão manual

Texto, quebras de linha, cores e proporções já saíram exatamente como especificado nas tabelas do Agente 3 e nas regras do Agente 2 — script determinístico, sem interpretação criativa solta. Se algo precisar mudar, o ajuste é no arquivo de copy ou de direção visual, não neste asset.

## Regenerar / ajustar

Fonte de cada carrossel: `Marketing/carrossel-preview/carrossel-0N-preview.html` (o HTML é a fonte da verdade — abrir, ajustar o slide específico, reexportar). Export via Playwright, viewport 420×525, `device_scale_factor` 2.5714, um screenshot por posição do carrossel.

`render_slides.py` (Pillow) é a v1 anterior, mantida em `Marketing/scripts/` só como histórico — não usar para novas peças.
