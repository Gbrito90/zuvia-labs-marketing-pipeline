# PIPELINE.md
### Contrato de handoff — Marketing da Zuvia Labs

Este arquivo existe para uma coisa só: garantir que o bastão passe de um agente para o outro sem cair. Cada agente abaixo tem um contrato de três partes — **o que ele lê**, **o que ele entrega** e **onde ele salva** — e uma regra de bloqueio: se o que ele deveria receber não existe no formato combinado, ele para e avisa, não inventa um formato novo por conta própria.

Convenção de pastas do projeto:

```
briefings/    → briefing estratégico da marca (fonte, não se mexe)
Marca/        → guia de marca: paleta, tipografia, tom de voz (fonte, não se mexe)
Marketing/    → todo o trabalho em progresso dos Agentes 1-4
Entregas/     → só o que já está pronto para publicar (Agente 5)
```

Convenção de identificação: todo tópico de conteúdo tem um **número** (o `#` da tabela de priorização do Agente 1) e um **slug** derivado do título (ex.: tópico `#1` "Agente de IA não é apenas um chatbot" → slug `agente-de-ia-nao-e-chatbot`). Esse slug é reaproveitado por todos os agentes seguintes no nome da pasta/arquivo — ninguém inventa um nome novo no meio do caminho. Se o slug mudar, o agente que mudou avisa explicitamente, porque quebra a rastreabilidade de todos os outros.

---

## Agente 1 — Estrategista de Conteúdo

**Recebe:** `briefings/briefing_estrategico_zuvia_labs.md` + `Marca/guia_completo_marca_zuvia.md`. Se esses dois arquivos não existirem, ele para e pergunta o contexto de negócio na mão — não inventa posicionamento.

**Entrega:** `Marketing/estrategia_conteudo_zuvia_labs.md` — pilares de conteúdo, tabela de tópicos prioritários numerados (`#1`, `#2`...), mapa de cluster e calendário de lançamento por semana.

**Gatilho para o Agente 2:** o Diretor de Criação só começa quando essa tabela de tópicos numerados existir. Ele lê os números, não decide sozinho quais tópicos existem.

---

## Agente 2 — Diretor de Criação

**Recebe:** `Marketing/estrategia_conteudo_zuvia_labs.md` (Agente 1) + `Marca/guia_completo_marca_zuvia.md` (paleta, tipografia, tom de voz já definidos — ele refina, não substitui).

**Entrega:** `Marketing/direcao_visual_zuvia_labs.md` (a direção escrita — toda regra tem que caber numa frase que instrui, tipo "um glow por slide, cor X, raio Y") + `Marketing/moodboard_zuvia_labs.html` (a mesma direção expressa visualmente).

**Gatilho para o Agente 3:** o Copywriter só começa quando o arquivo de direção visual existir **e** toda regra de layout nele estiver escrita como instrução executável — não como adjetivo solto ("moderno", "clean"). Se a direção só tiver adjetivo, o Copywriter não tem como saber quantas linhas cabem por slide, e volta para o Agente 2.

---

## Agente 3 — Copywriter

**Recebe:** `Marketing/estrategia_conteudo_zuvia_labs.md` (quais tópicos, em que ordem) + `Marketing/direcao_visual_zuvia_labs.md` (quantas linhas cabem, onde entra o CTA) + tom de voz do guia de marca (seções 12-13).

**Entrega:** `Marketing/copy_carrosseis_semana-N_zuvia_labs.md` — uma tabela por carrossel (slide / tempo de leitura alvo / texto exato de tela / direção visual daquele slide) + legenda pronta para publicar logo abaixo de cada tabela. Quebra de linha marcada com `\n` é intencional, não é o designer quem decide onde a frase quebra.

**Gatilho para o Agente 4:** o Designer só começa quando a tabela existir com as três colunas preenchidas para todo slide. Se faltar a coluna de direção visual num slide, o Designer não improvisa layout — devolve para o Agente 3.

---

## Agente 4 — Designer

**Recebe:** `Marketing/direcao_visual_zuvia_labs.md` (paleta, tipografia, regras de glow/textura/ritmo) + `Marketing/copy_carrosseis_semana-N_zuvia_labs.md` (texto exato, slide a slide).

**Entrega:** `Marketing/assets/carrossel-NN-<slug>/slide-01-....png` até `slide-06-....png` + `Marketing/assets/README.md` com as specs técnicas (dimensão, fontes, hex, regra de glow por pilar).

**Gatilho para o Agente 5:** o Editor só começa quando todas as pastas de carrossel da semana tiverem o mesmo número de slides que a tabela de copy previa, com nomes de arquivo numerados na ordem de publicação. Se um slide estiver faltando, o Editor não publica com buraco — devolve para o Agente 4.

---

## Agente 5 — Editor

**Recebe:** `Marketing/assets/` (imagens finais) + `Marketing/copy_carrosseis_semana-N_zuvia_labs.md` (legendas) + `Marketing/estrategia_conteudo_zuvia_labs.md` (calendário/ordem de publicação).

**Entrega:** `Entregas/semana-N/carrossel-NN-<slug>/` com as imagens na ordem de upload + `legenda.txt` pronto para colar + `Entregas/semana-N/README.md` (QA feito, ordem de publicação, o que ficou de fora).

**Regra deste papel:** ele não corrige copy nem redesenha imagem. Se algo estiver errado, o ajuste volta para o agente de origem (copy → Agente 3, visual → Agente 4) — o Editor só monta, confere integridade e empacota. Isso só vale para conteúdo estático (carrossel); quando a Zuvia tiver vídeo/Reels, esse papel ganha uma segunda seção de contrato (roteiro com marcação de tempo, corte, legenda sincronizada).

---

## O que quebra o contrato

- Um agente decidir sozinho um valor que já foi definido a montante (cor nova, tópico novo, tom de voz diferente) em vez de usar o que já existe.
- Entregar num arquivo/pasta fora do combinado — o próximo agente não vai procurar em outro lugar.
- Pular a tabela/estrutura combinada e escrever em prosa livre "explicando" o que era pra ser uma tabela — o próximo agente perde tempo reinterpretando.
- Renomear o slug de um tópico no meio do pipeline sem avisar os agentes seguintes.
- O Editor (ou qualquer agente de entrega) publicar com uma etapa anterior incompleta, só para "não travar" — travar e avisar é o comportamento certo.
