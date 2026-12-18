# 11 · Discovery de Games — Templates de issue

> 14 templates de issue para o time **Games Discovery**, mais o padrão de títulos. Cada template é uma pergunta com prazo, uma saída escrita e um destino na Ficha de Início.
> **Processo:** [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>) · **Setup:** [10 · Discovery — Setup do Linear](<LINK-LINEAR-DISC-SETUP>) · **Projeto:** [12 · Discovery — Template de projeto e Ficha de Início](<LINK-LINEAR-DISC-PROJETO>)

## 1. Como usar

1. Em **Settings → Teams → Games Discovery → Templates**, crie um template por bloco abaixo (nome, título padrão, labels, estimativa, descrição).
2. Ao criar a issue, escolha o template, ajuste o título e preencha os campos entre `< >`.
3. Estimativa = **timebox em dias** (1, 2, 4 ou 8).
4. Troque `<Seção X>` pela seção da Ficha de Início (doc 12).
5. A issue só vai para **Pronta** quando passa na Definição de Pronta (doc 09, seção 8).

## 2. Padrão de títulos

```
<Tipo>: <assunto> — <pergunta ou entrega>
```

| Regra | Exemplo bom | Exemplo ruim |
|---|---|---|
| Comece pelo **tipo** do trabalho | `Benchmark: roguelites de luz — o que o gênero já resolve?` | `Pesquisar jogos` |
| Escreva uma **pergunta ou entrega** concreta | `Plataforma: PC vs. mobile — onde lançar primeiro?` | `Ver plataforma` |
| Máximo de 80 caracteres | `Negócio: premium vs. F2P — qual modelo fecha a conta?` | Título com 3 frases |
| Sem nome de pessoa nem data | — | `Mercado do João até sexta` |
| Um assunto por issue | `Arte: moodboard — qual direção visual?` | `Arte, áudio e narrativa` |

### Padrão por template

| # | Template | Prefixo do título | Área | Tipo | Estimativa padrão |
|---|---|---|---|---|---|
| 1 | Conceito e pilares | `Conceito:` | Conceito | Workshop | 2 |
| 2 | Benchmark de referências | `Benchmark:` | Gênero e mecânica | Benchmark | 4 |
| 3 | Core loop e mecânicas | `Loop:` | Gênero e mecânica | Documento | 2 |
| 4 | Narrativa e mundo | `Narrativa:` | Narrativa e mundo | Documento | 4 |
| 5 | Direção de arte e áudio | `Arte:` ou `Áudio:` | Arte / Áudio | Pesquisa | 4 |
| 6 | Plataforma e tecnologia | `Plataforma:` | Plataforma e tecnologia | Decisão | 4 |
| 7 | Mercado e público | `Mercado:` | Mercado e público | Pesquisa | 4 |
| 8 | Plano de negócio | `Negócio:` | Negócio | Documento | 4 |
| 9 | Escopo, equipe e estimativa | `Escopo:` | Escopo e produção | Documento | 2 |
| 10 | Protótipo greybox | `Protótipo:` | Gênero e mecânica | Protótipo | 4 |
| 11 | Teste com pessoas | `Teste:` | Mercado e público | Teste com pessoas | 4 |
| 12 | Legal e licenças | `Legal:` | Legal e licenças | Pesquisa | 2 |
| 13 | Gate Go/No-Go | `Gate:` | Escopo e produção | Gate | 1 |
| 14 | Handoff para o template | `Handoff:` | Escopo e produção | Documento | 1 |

## 3. Trilhas: quais templates são obrigatórios

| # | Template | ⚡ Rápida | 🧭 Padrão | 🔭 Completa |
|---|---|---|---|---|
| 1 | Conceito e pilares | ✅ | ✅ | ✅ |
| 2 | Benchmark de referências | opcional | ✅ | ✅ |
| 3 | Core loop e mecânicas | ✅ | ✅ | ✅ |
| 4 | Narrativa e mundo | — | opcional | ✅ |
| 5 | Direção de arte e áudio | — | ✅ | ✅ |
| 6 | Plataforma e tecnologia | ✅ | ✅ | ✅ |
| 7 | Mercado e público | — | ✅ | ✅ |
| 8 | Plano de negócio | — | ✅ | ✅ |
| 9 | Escopo, equipe e estimativa | ✅ | ✅ | ✅ |
| 10 | Protótipo greybox | opcional | ✅ | ✅ |
| 11 | Teste com pessoas | — | opcional | ✅ |
| 12 | Legal e licenças | — | opcional | ✅ |
| 13 | Gate Go/No-Go | ✅ | ✅ | ✅ |
| 14 | Handoff para o template | ✅ | ✅ | ✅ |

## 4. Os 14 templates

> **Bloco comum.** Todo template tem a seção **Prompt para o Gemini** (o ponto de partida do chat da issue) e termina com **Resultado**, **Fontes** e o bloco recolhido **Pesquisa do Gemini**, onde fica o resultado bruto do chat. Como usar o Gemini: doc 21.

---

### Template 1 · Conceito e pilares

- **Título padrão:** `Conceito: <nome provisório> — qual é a fantasia e os 3 pilares?`
- **Labels:** Conceito, Workshop · **Estimativa:** 2

```markdown
## Pergunta
Que jogo é este, que fantasia entrega ao jogador e quais são os 3 pilares?

## Por que importa
Todas as outras decisões (arte, escopo, negócio) usam os pilares como filtro.

## Hipótese
<Em uma frase: "Acreditamos que ... porque ...">

## Método
- [ ] Brainstorm de 45 min (time) e registro das ideias
- [ ] Escrever pitch em 1 frase e a fantasia do jogador
- [ ] Definir até 3 pilares e 2 anti-pilares (o que o jogo NÃO é)
- [ ] Testar cada ideia com: "isso serve a um pilar?"

## Prompt para o Gemini
> Atue como game designer. Ideia: <pitch>. Proponha 5 variações do pitch em 1 frase. Para as 2 melhores, escreva a fantasia do jogador, 3 pilares e 2 anti-pilares, e cite jogos de referência (com links) que inspiram cada uma. Não invente pilar sem relação com o pitch; o que faltar fica 'a confirmar'.

## Timebox
<1 a 2 dias>

## Saída esperada
Documento do projeto: "Conceito v1" com pitch, fantasia, pilares e anti-pilares.

## Critério de decisão
Validada se 2 pessoas fora do time explicam o jogo corretamente em 1 minuto.

## Destino na Ficha
Seções A e B.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô> — <justificativa em 2 linhas>

## Fontes
- <links ou "a confirmar">

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 2 · Benchmark de referências

- **Título padrão:** `Benchmark: <gênero ou tema> — o que os jogos de referência já resolvem?`
- **Labels:** Gênero e mecânica, Benchmark · **Estimativa:** 4

```markdown
## Pergunta
O que 5 a 8 jogos de referência fazem bem, o que fazem mal e onde há espaço para o nosso?

## Por que importa
Define o diferencial e evita copiar o que já existe.

## Hipótese
<Há espaço para um jogo que ... porque os atuais ...>

## Método
- [ ] Escolher 5 a 8 jogos (inclua 1 de sucesso grande, 1 pequeno e 1 que fracassou)
- [ ] Preencher a tabela abaixo para cada jogo
- [ ] Concluir: o que estudar, o que NÃO copiar, onde está o espaço

| Jogo | Plataforma | Preço/modelo | Loop em 1 linha | Pontos fortes | Pontos fracos | O que aprender | O que não copiar |
|---|---|---|---|---|---|---|---|

## Prompt para o Gemini
> Faça uma pesquisa aprofundada de jogos de <gênero ou tema> lançados nos últimos 5 anos em <plataformas>. Liste de 5 a 8 com: preço, plataformas, nota e número de avaliações na loja (link da Steam, SteamDB ou loja mobile), o que resolvem bem e as críticas recorrentes. No fim, aponte lacunas e o que não copiar. Marque 'estimativa' o que não tiver link.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Benchmark" com a tabela, o mapa de posicionamento (2 eixos) e o diferencial.

## Critério de decisão
Validada se existir um diferencial descrito em 1 frase que nenhum dos jogos entrega.

## Destino na Ficha
Seções B e G.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô> — <justificativa>

## Fontes
- <link de cada jogo, loja, review ou análise>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 3 · Core loop e mecânicas

- **Título padrão:** `Loop: <nome provisório> — qual é o ciclo de 30 segundos e de sessão?`
- **Labels:** Gênero e mecânica, Documento · **Estimativa:** 2

```markdown
## Pergunta
Qual é a ação principal, o loop de 30 segundos, o loop de sessão e a meta-progressão?

## Por que importa
Se o loop não é divertido, nenhum outro ponto salva o jogo. É a primeira hipótese a validar.

## Hipótese
<"O jogador vai se divertir ao ... porque ...">

## Método
- [ ] Descrever a ação principal em 1 linha
- [ ] Loop de 30 s: <ação → resultado → decisão>
- [ ] Loop de sessão: <do início ao fim de uma partida>
- [ ] Meta-progressão: <o que o jogador leva para a próxima partida>
- [ ] Listar 3 a 5 mecânicas, 1 linha cada (sem números fechados)
- [ ] Listar riscos de design conhecidos

## Prompt para o Gemini
> Com este conceito e estes pilares: <resumo>, proponha o core loop de 30 segundos, o de uma sessão e o de longo prazo, e de 3 a 5 mecânicas. Para cada mecânica, diga qual pilar ela serve e um jogo de referência que a usa bem (com link). Aponte qual hipótese do loop é a mais arriscada para o protótipo.

## Timebox
<1 a 2 dias>

## Saída esperada
Documento "Core loop v1" (texto, sem diagrama obrigatório).

## Critério de decisão
Validada depois do protótipo (Template 10) ou do teste (Template 11). Sozinha, esta issue só produz a **hipótese**.

## Destino na Ficha
Seção C.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <referências ou "a confirmar">

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 4 · Narrativa e mundo

- **Título padrão:** `Narrativa: <nome provisório> — qual é a premissa, o mundo e o tom?`
- **Labels:** Narrativa e mundo, Documento · **Estimativa:** 4

```markdown
## Pergunta
Qual é a premissa, quem são os personagens principais, como é o mundo e qual é o tom?

## Por que importa
A narrativa influencia arte, áudio, escopo de texto e a classificação indicativa.

## Hipótese
<A história serve ao pilar ... porque ...>

## Método
- [ ] Premissa em 3 linhas
- [ ] 2 a 4 personagens: papel, voz (como fala), arco
- [ ] Regras do mundo e localizações principais
- [ ] Tom e limites de escrita (humor, violência, temas sensíveis)
- [ ] Como a história é contada (diálogo, itens, ambiente, cutscene)
- [ ] Estimar volume de texto (ordem de grandeza)

## Prompt para o Gemini
> Proponha 3 premissas narrativas para <conceito>, cada uma com tom, mundo e 3 personagens principais. Estime o volume de texto (palavras), se exige localização e o custo de produção relativo. Indique a que combina melhor com os pilares.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Narrativa v1" (1 a 2 páginas).

## Critério de decisão
Validada se um leitor externo entende a premissa e o tom em 2 minutos e o volume de texto cabe no escopo.

## Destino na Ficha
Seção D.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <referências ou "a confirmar">

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 5 · Direção de arte e áudio

- **Título padrão:** `Arte: <nome provisório> — qual é a direção visual e sonora?` (ou `Áudio:` se for só som)
- **Labels:** Arte (e/ou Áudio), Pesquisa · **Estimativa:** 4

```markdown
## Pergunta
Qual é a direção visual (3 palavras, paleta, resolução) e sonora (clima, música, SFX), e quem produz?

## Por que importa
Arte e áudio costumam ser o maior custo e o maior risco de prazo.

## Hipótese
<Pixel art de alto contraste dá identidade e cabe na equipe porque ...>

## Método
- [ ] Moodboard com 8 a 12 imagens de referência (com link; só inspiração)
- [ ] 3 palavras de direção visual e paleta inicial em HEX
- [ ] Resolução, tamanho de tile/sprite e estilo de UI
- [ ] Direção sonora: clima, instrumentação, referências
- [ ] Quem produz (equipe, freelancer, banco de assets, IA) e custo estimado
- [ ] Lista aproximada de assets necessários (contagem por tipo)

## Prompt para o Gemini
> Para <conceito>, com equipe de <tamanho e perfis>, sugira 3 direções visuais (estilo, paleta, resolução, referências com links) e 2 direções sonoras. Estime a contagem de assets do MVP e o esforço relativo de cada direção. Diga quais assets prontos (com licença comercial) poderiam reduzir o esforço.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Direção de arte e áudio v1" com moodboard, paleta e lista de assets.

## Critério de decisão
Validada se o estilo é produzível pela equipe disponível no prazo e no orçamento.

## Destino na Ficha
Seção E.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <referências e licenças dos assets citados>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 6 · Plataforma e tecnologia

- **Título padrão:** `Plataforma: <nome provisório> — qual engine e onde lançar primeiro?`
- **Labels:** Plataforma e tecnologia, Decisão · **Estimativa:** 4

```markdown
## Pergunta
Quais plataformas, qual engine e quais requisitos técnicos (incluindo online) o jogo precisa?

## Por que importa
Engine e plataforma definem custo, prazo, distribuição e o nível do template.

## Hipótese
<Godot 4 em PC primeiro, depois web, porque ...>

## Método
- [ ] Listar plataformas candidatas e escolher a primeira
- [ ] Comparar 2 a 3 engines nos critérios abaixo
- [ ] Requisitos técnicos: online, save, mobile, performance
- [ ] Riscos técnicos e como reduzi-los (spike se necessário)

| Critério | Engine A | Engine B | Engine C |
|---|---|---|---|
| Experiência da equipe | | | |
| Plataformas suportadas | | | |
| Custo e licença | | | |
| Suporte a vibe coding (IA gera código bem?) | | | |
| Multiplayer / rede | | | |
| Tamanho da comunidade | | | |

## Prompt para o Gemini
> Compare as engines <lista, ex.: Godot, Unity, Unreal, GameMaker> para um jogo <gênero> em <plataformas>: licença e custos (link da página oficial), exportação para as plataformas, curva de aprendizado, comunidade e exemplos de jogos parecidos. Liste os requisitos de publicação das lojas alvo. Recomende 2 opções com prós e contras; a decisão é nossa.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Plataforma e tecnologia" com a recomendação e um **ADR** (decisão, alternativas, consequências).

## Critério de decisão
Validada se a engine escolhida entrega o loop (protótipo ou spike) na plataforma alvo.

## Destino na Ficha
Seções F e L (respostas D1, D2 e pontuação C3).

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <documentação, preços e termos de licença com data de consulta>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 7 · Mercado e público

- **Título padrão:** `Mercado: <nome provisório> — quem joga e quanto o mercado comporta?`
- **Labels:** Mercado e público, Pesquisa · **Estimativa:** 4

```markdown
## Pergunta
Quem é o público, onde ele joga, que concorrentes existem e há espaço para o nosso jogo?

## Por que importa
Sem público claro, o negócio e a comunicação não fecham.

## Hipótese
<"Fãs de ... entre ... anos pagam ... porque ...">

## Método
- [ ] Persona principal (1) e secundária (1): idade, hábitos, plataformas, o que valorizam
- [ ] Concorrentes diretos e indiretos (use o Benchmark, se existir)
- [ ] Tendências do gênero e da plataforma
- [ ] Onde o público está (comunidades, lojas, redes)
- [ ] Tamanho aproximado do mercado (com fonte)

## Prompt para o Gemini
> Faça uma pesquisa aprofundada sobre o público de <gênero> em <plataformas>: perfil, tamanho do nicho, tendências recentes e jogos parecidos que venderam bem e mal. Use SteamDB, páginas das lojas e relatórios públicos, com links. Marque 'estimativa' os números sem fonte e diga a data de cada dado.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Mercado e público" com personas, concorrentes e tamanho do mercado.

## Critério de decisão
Validada se existir um público nomeável, alcançável e com sinais de interesse (ex.: comunidade ativa, jogos similares com tração).

## Destino na Ficha
Seção G.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <links; dado sem fonte = "estimativa" (label)>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 8 · Plano de negócio

- **Título padrão:** `Negócio: <nome provisório> — qual modelo de receita e qual custo?`
- **Labels:** Negócio, Documento · **Estimativa:** 4

```markdown
## Pergunta
Como o jogo gera receita (ou por que não precisa), quanto custa fazer e quando se paga?

## Por que importa
Define a pontuação C4 (publicação e monetização) e o escopo máximo.

## Hipótese
<Premium a R$ ..., vender ... cópias paga o custo em ... meses>

## Método
- [ ] Objetivo do projeto: lucro, portfólio, validação, diversão?
- [ ] Modelos candidatos: grátis, premium, F2P, assinatura, DLC, anúncios
- [ ] Escolher um modelo e justificar com o Benchmark
- [ ] Custos: pessoas (horas), assets, ferramentas, taxas de loja, marketing, servidor
- [ ] Receita: cenários pessimista, realista e otimista (premissas explícitas)
- [ ] Ponto de equilíbrio e prazo
- [ ] Canais de lançamento (loja, itch.io, web) e taxa de cada um

| Cenário | Unidades vendidas / MAU | Preço ou ARPU | Receita | Custo total | Resultado |
|---|---|---|---|---|---|
| Pessimista | | | | | |
| Realista | | | | | |
| Otimista | | | | | |

## Prompt para o Gemini
> Para <conceito> em <plataformas>, compare modelos de receita (premium, F2P, demo + premium, DLC). Liste preços de jogos similares (com links), as taxas oficiais das lojas, os impostos que se aplicam no Brasil e os custos de assets e marketing. Monte cenários pessimista, base e otimista e o ponto de equilíbrio. Marque o que for estimativa.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Plano de negócio" com modelo, custos, cenários e ponto de equilíbrio.

## Critério de decisão
Validada se o cenário realista cobre o custo no prazo aceito pelo decisor (ou se o objetivo declarado não é lucro).

## Destino na Ficha
Seção H e pontuação C4.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <taxas de loja, benchmarks de preço, com data>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 9 · Escopo, equipe e estimativa

- **Título padrão:** `Escopo: <nome provisório> — o que cabe no MVP, com quem e em quanto tempo?`
- **Labels:** Escopo e produção, Documento · **Estimativa:** 2

```markdown
## Pergunta
O que entra e o que fica fora do MVP, quem faz o quê e qual é o prazo realista?

## Por que importa
Escopo é a principal causa de jogos que nunca terminam.

## Hipótese
<O MVP "jogar uma corrida completa na Ilha 1" cabe em ... semanas com ... pessoas>

## Método
- [ ] Objetivo do MVP em 1 frase (o que o jogador faz e sente)
- [ ] Lista **dentro** e lista **fora** (seja rígido no fora)
- [ ] Ordem de corte se atrasar
- [ ] Equipe: pessoas, papéis (design, código, arte, áudio, QA) e horas por semana
- [ ] Estimativa por bloco (grande, médio, pequeno) e margem de 30%
- [ ] Marcos e datas (a confirmar o que não for certo)
- [ ] Respostas de **pontuação C1, C2 e C5** (doc 09 e Ficha seção L)

## Prompt para o Gemini
> Com estas decisões: <resumo da Ficha>, proponha o MVP (o mínimo que entrega a fantasia), o que fica fora do escopo, marcos de 2 semanas e uma estimativa de horas por área para uma equipe de <n> pessoas. Aponte o que mais costuma estourar o prazo nesse gênero.

## Timebox
<1 a 2 dias>

## Saída esperada
Documento "Escopo do MVP" com dentro, fora, ordem de corte, equipe e marcos.

## Critério de decisão
Validada se a estimativa com margem cabe no prazo e a equipe tem horas disponíveis.

## Destino na Ficha
Seção I e pontuação C1, C2, C5.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <issues relacionadas, benchmarks de prazo>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 10 · Protótipo greybox

- **Título padrão:** `Protótipo: <mecânica ou loop> — o loop é divertido em <X> minutos?`
- **Labels:** Gênero e mecânica, Protótipo · **Estimativa:** 4

```markdown
## Pergunta
O core loop (ou a mecânica principal) é divertido e tecnicamente viável?

## Por que importa
Valida a hipótese mais arriscada com o menor investimento.

## Hipótese
<"Se o jogador ..., ele vai ... em menos de ... minutos">

## Método
- [ ] Definir **uma** coisa a validar (loop, controle, câmera, performance)
- [ ] Construir com formas geométricas, sem arte final
- [ ] Rodar com 3 a 5 pessoas (ou o time) e anotar reações
- [ ] Decidir: manter a ideia, ajustar ou descartar

## Prompt para o Gemini
> Escreva o plano de um protótipo greybox para testar esta hipótese do loop: <hipótese>. Diga o que construir, o que não construir, o critério de sucesso, um roteiro de teste de 10 minutos e a ferramenta sugerida. O protótipo é descartável; não proponha arquitetura de produção.

## Timebox
<1 a 4 dias. Corte o protótipo quando o prazo acabar.>

## Saída esperada
Vídeo curto (até 2 min) ou build jogável + 1 página: o que testamos, o que vimos, o que decidimos.

## Critério de decisão
Validada se <critério mensurável: ex. 4 de 5 pessoas querem jogar outra partida>.

## Destino na Ficha
Seções C e J.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <link do vídeo ou do protótipo>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 11 · Teste com pessoas

- **Título padrão:** `Teste: <o que queremos descobrir> — <método> com <N> pessoas`
- **Labels:** Mercado e público, Teste com pessoas · **Estimativa:** 4

```markdown
## Pergunta
<O que queremos saber do público ou do protótipo?>

## Por que importa
Opinião do time não é evidência; reação do público é.

## Hipótese
<Pelo menos X de Y pessoas ...>

## Método
- [ ] Tipo: entrevista, enquete, teste de conceito ou playtest do protótipo
- [ ] Participantes: perfil e quantidade (mínimo 5 para qualitativo)
- [ ] Roteiro (5 a 8 perguntas abertas; sem induzir a resposta)
- [ ] Registro (nota, áudio com consentimento, formulário)
- [ ] Consolidar: padrões, citações curtas, número de pessoas por achado

## Prompt para o Gemini
> Crie um roteiro de playtest ou entrevista de 15 minutos para validar <hipótese> com <perfil>. Use perguntas sem viés, sobre o que a pessoa fez e sentiu (não 'você gostou?'), e um modelo de tabela de registro. Não colete dados pessoais.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Resultados do teste": amostra, achados, citações curtas e o que muda na Ficha.

## Critério de decisão
Validada se <limite mínimo definido ANTES do teste>.

## Destino na Ficha
Seções B, C ou G (conforme o assunto).

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <roteiro, planilha, gravações>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 12 · Legal e licenças

- **Título padrão:** `Legal: <nome provisório> — há impedimento de nome, IP, licença ou classificação?`
- **Labels:** Legal e licenças, Pesquisa, Risco: legal · **Estimativa:** 2

```markdown
## Pergunta
Há restrição de nome, marca, propriedade intelectual, licença de assets/engine ou classificação indicativa?

## Por que importa
Problema legal descoberto no fim custa o projeto inteiro.

## Hipótese
<Nome livre, assets com licença comercial, classificação provável: ...>

## Método
- [ ] Busca do nome (lojas, INPI ou registro de marca local, domínio, redes)
- [ ] Licença da engine e das ferramentas para uso comercial
- [ ] Licença dos assets e bibliotecas previstos (comercial? atribuição?)
- [ ] Classificação indicativa provável (violência, linguagem, compras)
- [ ] Dados pessoais: o jogo coleta algo? (LGPD, política de privacidade)
- [ ] Encaminhar dúvidas para o jurídico, se houver

## Prompt para o Gemini
> Levante, para o jogo <nome> em <plataformas>: conflito de nome nas lojas e no INPI, licença comercial da engine e dos assets previstos, critérios da classificação indicativa (gov.br) e exigências de privacidade das lojas. Organize em checklist com links e indique o que precisa de advogado. Não dê parecer jurídico.

## Timebox
<1 a 2 dias>

## Saída esperada
Checklist legal preenchido, com dúvidas para o jurídico.

## Critério de decisão
Validada se não há impedimento ou se cada ponto tem plano. Dúvida jurídica abre issue com label `dependência-externa`.

## Destino na Ficha
Seção K.

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <links dos termos, data de consulta>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 13 · Gate Go/No-Go

- **Título padrão:** `Gate: <nome provisório> — Go, Pivot, Pausar ou No-Go?`
- **Labels:** Escopo e produção, Gate, precisa-decisor · **Estimativa:** 1

```markdown
## Pergunta
Vamos desenvolver este jogo?

## Pré-requisitos
- [ ] Issues obrigatórias da trilha concluídas (ou lacunas aceitas abaixo)
- [ ] Ficha de Início preenchida (seção O: checklist)
- [ ] Pontuação de complexidade calculada (seção L)

## Critérios (sim / não / parcial + evidência)
| # | Critério | Resposta | Evidência |
|---|---|---|---|
| 1 | Fantasia e pilares claros | | |
| 2 | Core loop validado | | |
| 3 | Tecnologia viável na plataforma alvo | | |
| 4 | Escopo do MVP cabe no prazo e na equipe | | |
| 5 | Modelo de negócio faz sentido | | |
| 6 | Riscos críticos com plano ou aceitos | | |
| 7 | Legal e licenças sem impedimento | | |
| 8 | Pessoas disponíveis no primeiro marco | | |

## Lacunas aceitas
<O que ficou "a confirmar" e por que aceitamos o risco>

## Decisão (preenchida pelos decisores)
- Decisão: <Go / Go com condições / Pivot / Pausar / No-Go>
- Condições: <se houver>
- Decisores e data: <nomes, data>
- Motivo: <2 a 4 linhas>

## Prompt para o Gemini
> Com esta Ficha de Início: <cole a Ficha>, monte a tabela dos 8 critérios do Gate com as evidências das issues, proponha C1 a C5 com justificativa e o nível sugerido, e liste as lacunas. Não preencha a decisão nem as condições.

## Resultado
<Marque a label de projeto `decisao:*` e atualize a seção N da Ficha>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

---

### Template 14 · Handoff para o template

- **Título padrão:** `Handoff: <nome provisório> — repositório criado e startup rodado`
- **Labels:** Escopo e produção, Documento · **Estimativa:** 1

```markdown
## Pré-requisito
Gate com **Go** ou **Go com condições**.

## Checklist
- [ ] Ficha de Início **congelada** (versão 1.0, data, decisores) e baixada em `.md`
- [ ] Máquina conferida (doc 26, seção 1) e time Games montado (doc 06)
- [ ] Nome do repositório definido (`game-` ou `jam-` + nome curto, até 40 caracteres)
- [ ] Repositórios criados: `game-<nome>` (`ai-game-framework`) e, se houver arte, `art-<nome>` (`ai-art-pipeline`)
- [ ] `/startup ficha.md` rodado e diagnóstico aprovado; nível conferido com a Ficha
- [ ] `build-0` aberto com metas da seção C
- [ ] 9 arquivos obrigatórios do build 0 preenchidos (doc 26, seção 6)
- [ ] Initiative do jogo criada e projeto `· build 0` sincronizado no Linear
- [ ] Direção de arte iniciada no repo `art-` (se houver)
- [ ] Projeto de Discovery marcado como Completed e update final postado

## Links
- Repositórios: <links>
- Initiative e projeto `· build 0`: <links>
- Diagnóstico do startup: `ARTEFATO/_logs/diagnostico-startup.md`

## Prompt para o Gemini
> Com a Ficha congelada: <cole a Ficha>, prepare as respostas do startup do ai-game-framework na ordem das rodadas 1 e 2 (mapa do doc 12, seção 7.1), mostrando a seção de origem de cada resposta e os campos vazios. Não altere a Ficha e não rode o startup.

## Resultado
<Concluída quando todos os itens estiverem marcados>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
```

## 5. Dicas de qualidade

- **Hipótese primeiro.** Pesquisa sem hipótese vira leitura sem fim.
- **Critério antes do teste.** Escreva "validada se ..." antes de olhar os dados.
- **Uma pergunta por issue.** Se aparecerem duas, crie uma sub-issue.
- **Saída curta.** Uma a duas páginas bastam; o resto vai como anexo.
- **Atualize a Ficha no Google Docs ao concluir.** É o requisito da Definição de Concluída; o notebook sincroniza sozinho.
- **Ajuste o prompt antes de colar no Gemini.** Troque os `< >` pelos dados reais; quanto mais contexto, melhor a resposta.
- **Link que ninguém abriu não é fonte.**

## 6. Links

- Processo: [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>)
- Setup: [10 · Discovery — Setup do Linear](<LINK-LINEAR-DISC-SETUP>)
- Projeto e Ficha: [12 · Discovery — Template de projeto e Ficha de Início](<LINK-LINEAR-DISC-PROJETO>)
- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
