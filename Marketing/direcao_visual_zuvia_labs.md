# DIREÇÃO VISUAL — ZUVIA LABS
### Output do Agente 2 (Diretor de Criação)

**Recebido:** [estratégia de conteúdo do Agente 1](estrategia_conteudo_zuvia_labs.md) (16 tópicos, formato carrossel/Instagram, objetivo de autoridade) + [briefing estratégico](../briefings/briefing_estrategico_zuvia_labs.md) + [guia de marca](../Marca/guia_completo_marca_zuvia.md).

**Validação técnica:** paleta e sistema tipográfico foram checados contra a base de padrões `ui-ux-pro-max` (estilo "Modern Dark Cinema", que valida fundo nunca preto puro + cards com borda hairline + glow discreto, e confirma Sora/Inter como pareamento coerente com a categoria "dark tech premium"; o padrão "Cyberpunk" da mesma base foi usado como referência negativa — é exatamente o que a Zuvia não é).

---

## 1. A frase que instrui (resumo executivo da direção)

> Fundo Midnight Navy quase sem textura, um único elemento com glow por tela, ícones lineares finos, título Sora à esquerda com muito espaço negativo ao redor, zero pessoas sorrindo para câmera, zero robôs, zero cérebros digitais.

Se uma instrução desta direção não puder ser resumida numa frase deste tipo, ela não está pronta para ir para o Agente de Design.

---

## 2. Paleta — uso e proporção (não só a lista de cores)

| Cor | Hex | Papel no carrossel | Regra de uso |
|---|---|---|---|
| Midnight Navy | #060B2D | Fundo em 100% dos slides | Nunca substituir por preto puro (#000) — achata a profundidade e teria efeito "smear" em tela OLED. |
| Deep Blue | #0D1B5E | Blocos/cards de destaque dentro do slide | Só aparece quando há necessidade de separar um bloco de texto do fundo (ex: citação, dado). Máx. 1 bloco por slide. |
| Electric Blue | #36B8FF | Ícones, linhas, palavra-chave em destaque | Nunca em texto corrido — só em elementos gráficos ou 1-3 palavras por slide. |
| Neon Violet | #7B5CFF | Glow, gradiente do botão de CTA, símbolo Z | É a cor "de marca". Deve aparecer em todo carrossel pelo menos uma vez (ex: no slide final), mas nunca como fundo chapado. |
| Soft Magenta | #C05CFF | Ponto de atenção pontual (1 palavra, 1 ícone) | Se usada, é a única cor de destaque daquele slide — nunca junto com Electric Blue no mesmo elemento. |

**Regra de proporção por slide:** 70-80% Midnight Navy visível, 10-15% branco/cinza (texto), 10-15% gradiente/cor de destaque. Se o gradiente ocupar mais que 20% da área do slide, é sinal de que o slide está "gritando" — reduzir.

**Por que funciona (validação técnica):** fundo escuro não-preto + acento único de cor por elemento é o padrão que a base de design identifica como "dark tech premium" (categoria "Modern Dark Cinema"); paletas com múltiplas cores neon simultâneas cobrindo grandes áreas caem na categoria "Cyberpunk" — é o oposto do posicionamento sofisticado/premium que a Zuvia quer.

---

## 3. Tipografia — regra de uso, não só a fonte

- **Título (capa e destaques):** Sora SemiBold ou Bold, alinhado à esquerda (nunca centralizado), máximo 2 linhas por slide, tamanho grande o suficiente para ocupar entre 1/4 e 1/3 da altura do slide.
- **Corpo:** Inter Regular, máximo 3 linhas visíveis por bloco, sempre com respiro (line-height 1.4-1.5) — nunca parágrafo denso.
- **Nunca:** duas famílias além de Sora+Inter no mesmo carrossel; caixa alta em frases longas (só em labels curtos, ex: "CASE", "MITO 1"); tracking exagerado.
- **Alternativa de fallback** (se Sora não estiver disponível na ferramenta de design): usar Inter para título e corpo no mesmo sistema, com hierarquia por peso — título Inter 700 com tracking -1.5%, corpo Inter 400. Essa combinação foi validada como "Modern Dark Cinema (Inter System)" — mood "dark, cinematic, technical, precision, premium" — coerente com o que a Zuvia busca, então funciona como plano B sem quebrar a percepção de marca. Evitar Space Grotesk/DM Sans como substituto direto — é o pareamento típico de "tech startup" genérica, mais próximo do que concorrentes de automação já usam.

---

## 4. Textura, luz e "fotografia" (o equivalente, em conteúdo gráfico, a "luz dura lateral")

Como o conteúdo é majoritariamente gráfico (não fotografia de produto), a instrução equivalente é sobre **como a luz e a textura aparecem nos elementos digitais**:

- **Glow:** raio de 20-30px, opacidade 15-20%, uma cor por elemento (Electric Blue OU Neon Violet, nunca as duas sobrepostas). Simula profundidade sem parecer neon de vitrine.
- **Fundo:** gradiente radial sutil (Neon Violet a 12-18% de opacidade) no canto superior direito, transicionando para Midnight Navy sólido em menos de 40% da altura do slide — nunca gradiente cobrindo o slide inteiro.
- **Textura:** grain/ruído discreto (2-4% de opacidade) sobre o fundo escuro, para tirar o aspecto "chapado" de gradiente 100% digital — mas sem ficar visível a ponto de parecer "sujeira" ou compressão de imagem ruim.
- **Linhas e partículas:** no máximo 3 elementos decorativos (linhas finas, pontos de luz) por slide, sempre posicionados nas bordas/cantos — nunca atravessando ou competindo com o bloco de texto principal.
- **Quando houver foto real de pessoa** (Pilar 5 — cases/bastidores): luz ambiente de escritório real, plano médio ou close em tela/mão trabalhando — nunca still de banco de imagens com pessoa sorrindo para câmera, nunca mãos segurando holograma, nunca robô humanoide.
- **Ícones:** sempre lineares (outline), espessura constante de 1.5-2px, sem preenchimento sólido nem gradiente interno, cor branca ou Electric Blue.

**O que nunca aparece (herdado do guia de marca, mas reforçado em termos de execução gráfica):** robôs humanoides, cérebros digitais/circuitos, excesso de glassmorphism (blur pesado em múltiplas camadas), neon saturado cobrindo grandes áreas, composições sem espaço negativo.

---

## 5. Enquadramento e ritmo do carrossel

Estrutura fixa para os 16 tópicos da estratégia (referência: guia de marca, seção 18-19), com ritmo definido slide a slide:

1. **Capa** — 1 frase (até 12 palavras), altíssimo contraste, uma palavra-chave em gradiente, resto em branco. 70%+ de espaço negativo.
2. **Contexto** (slide 2) — situa o problema em 1-2 frases curtas.
3. **Desenvolvimento** (slides 3-5, no máximo) — uma ideia por tela, listas curtas (3-5 itens no máximo), nunca dois blocos de texto densos na mesma tela.
4. **Fechamento** — resumo em 1 frase + CTA num botão com gradiente Neon Violet → Electric Blue.

**Regra de ritmo:** carrossel nunca deve passar de 6 slides. Cada slide deve poder ser entendido em menos de 3 segundos de leitura — se precisar de mais que isso, o conteúdo daquele slide deve ser dividido em dois.

**Variação por pilar** (para o feed não parecer repetitivo):
- **Pilar 1 (IA Aplicada) e Pilar 4 (Estratégia):** tratamento mais abstrato/gráfico — glow, linhas, ícones, sem fotografia.
- **Pilar 2 (Automação) e Pilar 3 (Sites):** pode incluir mockups de tela/interface estilizados (dashboards, formulários) como elemento central, sempre em moldura minimalista, nunca "print de tela" cru.
- **Pilar 5 (Cases/Bastidores):** único pilar que pode usar fotografia real de pessoas/ambiente de trabalho, seguindo a regra da seção 4.

---

## 6. Do / Don't rápido

| Fazer | Evitar |
|---|---|
| 1 elemento com glow por slide | Glow em múltiplos elementos ao mesmo tempo |
| Ícone linear, 1.5-2px | Ícone com sombra 3D ou preenchimento gradiente |
| Espaço negativo generoso (mín. 40% do slide) | Slide "cheio", com texto e elementos gráficos disputando espaço |
| Uma cor de destaque por slide | Electric Blue + Soft Magenta no mesmo elemento |
| Foto real de trabalho (só Pilar 5) | Banco de imagem genérico, robô, cérebro digital |
| Título curto, alinhado à esquerda | Título centralizado, caixa alta, mais de 2 linhas |

---

## 7. Moodboard

Ver moodboard visual em [Marketing/moodboard_zuvia_labs.html](moodboard_zuvia_labs.html) — referência de paleta aplicada, tipografia, tratamento de glow/textura e mockup de composição de slide de capa.

---

## 8. Handoff (próximo agente do pipeline)

Este documento + o moodboard são o brief para o **Agente de Design** (produção real dos 16 carrosséis) e para o **Agente de Copywriting** (que já recebeu a estratégia do Agente 1 — este documento define como o texto dele deve se encaixar visualmente: título curto/Sora à esquerda, corpo Inter com no máximo 3 linhas por bloco).

Qualquer elemento visual proposto pelo Agente de Design que não puder ser descrito numa frase como a da seção 1 deve voltar para revisão — é sinal de que a direção não foi seguida com precisão suficiente.
