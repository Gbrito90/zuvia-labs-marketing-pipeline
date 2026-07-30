# ENTREGA — SEMANA 1
### Output do Agente 5 (Editor)

**Recebido:** pasta `Marketing/assets/` (Agente 4) + tabelas de roteiro (Agente 3) + [estratégia](../../Marketing/estrategia_conteudo_zuvia_labs.md) (Agente 1, calendário de lançamento).

**Entregue:** 3 posts prontos para publicar — imagem por imagem, na ordem certa, com a legenda já pareada. Sem interpretação necessária de quem for postar.

---

## Nota sobre escopo (por que não usei OpenMontage/Remotion/Clipify)

Esses três repositórios resolvem **edição de vídeo programática** — corte, reenquadramento, timing de legenda em cima de um clipe. Nossa Semana 1 é 100% carrossel estático (Instagram): não existe corte, não existe timing de fala, não existe frame a cortar. O trabalho real do "editor" aqui é outro: conferir integridade dos 18 PNGs, casar cada imagem com sua legenda e ordem de publicação, e empacotar no formato que quem posta vai usar sem precisar abrir cada arquivo.

Isso muda quando a Zuvia migrar para Reels/vídeo (o próprio guia de marca já prevê "demonstrações em vídeo" como formato). Nesse momento, a linha do Remotion (edição programática, regras de timing/áudio/legenda) e do Clipify (recorte 9:16 de vídeo longo) passam a valer a pena — hoje, aplicá-los custaria mais tempo do que economiza, exatamente como você descreveu no critério de quando usar.

---

## QA executado

- **v2 (atual):** design refeito pelo Agente 4 com a skill `insta-carrossel` (HTML + Playwright) — a v1 (Pillow, estática) foi reprovada pelo usuário e substituída. Preview de cada carrossel foi revisado e aprovado antes da exportação, seguindo a Review Flow da skill.
- 18/18 arquivos verificados: PNG íntegro, **1080×1350px** (proporção 4:5 — mudou do 1080×1440/3:4 da v1), sem corrupção.
- Sequência de cada carrossel conferida contra a tabela do Agente 3 (slide 1 = capa, ..., slide 6 = fechamento com CTA).
- Legenda de cada post pareada com o carrossel certo (`legenda.txt` dentro de cada pasta — copiar e colar direto no Instagram).
- Nenhum ajuste de conteúdo foi feito nesta etapa — se algo precisar mudar, o ajuste é a montante (copy → Agente 3, visual → Agente 4), não aqui.

---

## Pacote de publicação

| Carrossel | Pasta | Pilar | Estágio | CTA final |
|---|---|---|---|---|
| 1 — Agente de IA não é chatbot | `carrossel-01-agente-de-ia-nao-e-chatbot/` | IA Aplicada | Awareness | "Fale com a Zuvia →" |
| 2 — Mais ferramentas vs. processos | `carrossel-02-mais-ferramentas-vs-processos/` | Automação de Processos | Awareness | "Fale com a Zuvia para mapear seu primeiro processo →" |
| 3 — Site trabalha pela empresa? | `carrossel-03-site-trabalha-pela-empresa/` | Sites e Conversão | Consideration | "Solicite um diagnóstico →" |

Ordem de publicação sugerida (calendário do Agente 1, semana 1): **Carrossel 1 → Carrossel 3 → Carrossel 2**, um a cada 2-3 dias.

Cada pasta contém: `slide-01...png` a `slide-06...png` (ordem de upload no carrossel) + `legenda.txt` (caption pronto).

## Reaproveitamento no LinkedIn

Guia de marca (seção 22) recomenda reaproveitar 1x/semana no LinkedIn com tom mais analítico. Sugestão: Carrossel 2 é o mais forte para isso (o "mapeamento antes da ferramenta" rende bem como texto consultivo) — mas a adaptação do texto para o tom do LinkedIn ainda não foi feita; é um novo pedido ao Agente 3, não parte desta entrega.

---

## Pendências / não incluído nesta entrega

- Alt text de acessibilidade para cada imagem (Instagram permite, ainda não escrito).
- Os 13 tópicos restantes da estratégia de 16 (só a semana 1 foi processada pelo pipeline completo até aqui).
- Versão adaptada para LinkedIn.
