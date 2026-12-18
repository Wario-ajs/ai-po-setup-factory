# 12 · Discovery de Games — Template de projeto e Ficha de Início

> Template do projeto de Discovery e a **Ficha de Início do jogo**: o formulário que reúne todas as informações necessárias para começar o desenvolvimento e responder ao startup do `ai-game-framework`.
> **Processo:** [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>) · **Setup:** [10 · Discovery — Setup do Linear](<LINK-LINEAR-DISC-SETUP>) · **Issues:** [11 · Discovery — Templates de issue](<LINK-LINEAR-DISC-ISSUES>) · **Template de jogos:** [04 · ai-game-framework — Guia de uso](<LINK-LINEAR-GAME>)

## 1. Como usar

1. Em **Settings → Templates → Project templates**, crie o template com as propriedades (seção 2), a descrição (seção 3) e os milestones (seção 5).
2. Ao iniciar um Discovery, crie o projeto pelo template e escolha a **trilha** (label de projeto).
3. Crie a **Ficha de Início como Google Docs** na pasta do projeto no Drive (cópia do modelo `MODELO · Ficha de Início`, seção 4) e cole o link na descrição do projeto do Linear. Ela fica no Drive **até o fim do Discovery**.
4. Crie as issues de kickoff da trilha (seção 6) com os templates do doc 11.
5. A cada issue concluída, atualize a seção da Ficha indicada em "Destino na Ficha", preencha a linha de **Aprendizados** e o cabeçalho. A Ficha é fonte do notebook importada do Drive e sincroniza sozinha (doc 21).
6. Crie o notebook do projeto no Gemini importando do Drive a pasta de fontes e a Ficha (doc 21, seção 2).

## 2. Propriedades do projeto

| Propriedade | Valor |
|---|---|
| Nome | `Discovery · <nome provisório do jogo>` |
| Time | Games Discovery (`GDS`) |
| Status inicial | Planned (ou Backlog, se ainda sem prioridade) |
| Líder | Líder do Discovery |
| Membros | Pesquisadores e revisor |
| Data de início | Dia do kickoff |
| Data alvo | Rápida: +3 dias · Padrão: +2 semanas · Completa: +4 semanas |
| Label de projeto | `trilha:rapida`, `trilha:padrao` ou `trilha:completa` |
| Resumo (campo curto) | `<Pitch em 1 frase> · Trilha <x> · Gate em <data>` |
| Documentos | Ficha de Início e Relatório de decisão como **Google Docs** na pasta do projeto no Drive (links na descrição do projeto) |

## 3. Descrição do projeto (cole no template)

```markdown
## Objetivo
Decidir, com evidência, se vamos desenvolver <nome provisório> e deixar a Ficha de Início pronta para o startup do ai-game-framework.

## Ideia em 1 frase
<Pitch>

## Trilha
<Rápida / Padrão / Completa> — prazo: <data do Gate>

## Time
- Líder do Discovery: <nome>
- Pesquisadores: <nomes>
- Revisor: <nome>
- Decisores do Gate: <nomes>

## Entregas
- [ ] Ficha de Início preenchida e congelada (Google Docs no Drive; `.md` final anexado ao Linear)
- [ ] Relatório de decisão (Gate)
- [ ] Repositório criado e startup rodado (Handoff)
- [ ] Initiative do jogo e projeto `· build 0` criados no time Games (doc 08)

## Fora do escopo do Discovery
- Código de produção
- Arte final e áudio final
- Planejamento detalhado de sprints (isso é do PLANEJAMENTO do jogo)

## Links
- Ficha de Início (Google Docs): <link do Drive>
- Processo: [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>)
- Projeto de jogo (após o Go): <link>
- Repositório (após o Go): <link>
```

## 4. Ficha de Início do jogo (formulário)

> **Cole este formulário no Google Docs `MODELO · Ficha de Início`** (uma vez) e faça uma cópia por projeto. Cada campo tem **Status**: ✅ confirmado, ❔ a confirmar, ➖ não se aplica. O campo **Fonte** aponta a issue ou o documento que sustenta a resposta. Os códigos **[C1..C5]** e **[D1..D3]** são as perguntas do startup (doc 04, seção 4).

```markdown
# Ficha de Início — <nome provisório>
Versão: rascunho · Data: <data> · Líder: <nome> · Trilha: <x>
Status da ficha: Rascunho / Em revisão / **Congelada v1.0** (preencher no Go)
**Atualizada em:** <data> · **Última issue:** <GDS-n>   ← atualize a cada issue (o notebook sincroniza do Drive)

## Aprendizados (1 linha por issue concluída)
| Issue | Resultado | Aprendizado em 1 frase |
|---|---|---|
| GDS-n | | |

---
## A. Identidade
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Nome provisório | | | |
| Nome do repositório (`game-` ou `jam-` + nome, minúsculas, sem acento, até 40 caracteres) | | | |
| Tipo de projeto (jogo, jam ou protótipo) | | | |
| Pitch em 1 frase | | | |
| Objetivo do projeto (lucro, portfólio, validação, diversão, outro) | | | |
| Responsável pelo jogo (dono do produto) | | | |
| Aprovadores de mudança no SOURCE e de ações sensíveis | | | |

## B. Conceito
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Gênero e perspectiva [D3] | | | |
| Fantasia do jogador | | | |
| Diferencial | | | |
| Pilar 1 | | | |
| Pilar 2 | | | |
| Pilar 3 | | | |
| Anti-pilares (o que o jogo NÃO é) | | | |
| Emoções-alvo (até 3) | | | |
| Modo de jogo (solo, co-op, online) | | | |
| Duração típica de uma sessão | | | |
| Jogos de referência (3) e o que pegar de cada | | | |

## C. Game design (resumo)
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Ação principal do jogador | | | |
| Loop de 30 segundos | | | |
| Loop de sessão | | | |
| Meta-progressão | | | |
| Mecânicas principais (3 a 5, 1 linha cada) | | | |
| Sistemas previstos (economia, loot, crafting, progressão) | | | |
| Estado da validação do loop (protótipo ou teste) | | | |

## D. Narrativa e mundo
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Premissa em 3 linhas | | | |
| Personagens principais (papel, voz, arco) | | | |
| Mundo e localizações | | | |
| Tom e limites de escrita | | | |
| Volume estimado de texto | | | |

## E. Arte e áudio
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Direção visual (3 palavras) | | | |
| Paleta inicial (HEX) | | | |
| Resolução e tamanho de tile/sprite | | | |
| Direção sonora | | | |
| Quem produz arte e áudio (equipe, freelancer, banco, IA) | | | |
| Contagem aproximada de assets (por tipo) | | | |
| Origem e licença dos assets externos já escolhidos | | | |

## F. Plataforma e tecnologia
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Engine e versão [D1] | | | |
| Plataformas (primeira e depois) [D2] | | | |
| Linguagem e ferramentas | | | |
| Online / multiplayer / servidor próprio | | | |
| Salvamento e dados (local, nuvem) | | | |
| Requisitos de performance (FPS, memória, tamanho de build) | | | |
| ADR de engine (link) | | | |

## G. Mercado e público
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Público principal (persona) | | | |
| Público secundário | | | |
| Concorrentes diretos | | | |
| Onde o público está (lojas, comunidades) | | | |
| Tamanho do mercado (com fonte) | | | |

## H. Negócio
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Modelo de receita (grátis, premium, F2P, DLC, outro) | | | |
| Preço ou ARPU alvo | | | |
| Canais de lançamento e taxa de cada um | | | |
| Custo total estimado | | | |
| Cenário realista de receita | | | |
| Ponto de equilíbrio e prazo | | | |
| Plano de marketing e comunidade (resumo) | | | |

## I. Escopo, equipe e produção
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Objetivo do MVP (1 frase) | | | |
| Dentro do MVP | | | |
| **Fora** do MVP | | | |
| Ordem de corte se atrasar | | | |
| Equipe, papéis e horas por semana | | | |
| Prazo total e data do primeiro marco | | | |
| Marcos previstos | | | |
| Métrica de sucesso do jogo | | | |

## J. Riscos e premissas
| # | Risco ou premissa | Tipo (mercado, técnico, escopo, legal, equipe) | Probabilidade | Impacto | Plano | Dono |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |

## K. Legal e licenças
| Campo | Resposta | Status | Fonte |
|---|---|---|---|
| Disponibilidade do nome (marca, lojas, domínio) | | | |
| Licença da engine e ferramentas para uso comercial | | | |
| Classificação indicativa provável | | | |
| Coleta de dados pessoais (sim/não e como) | | | |
| Pendências para o jurídico | | | |

## L. Pontuação de complexidade (entrada do startup)
Cada resposta vale 0, 1 ou 2 pontos (tabela completa no doc 04, seção 4.1).

| # | Pergunta | Resposta (0, 1 ou 2) | Justificativa | Fonte |
|---|---|---|---|---|
| C1 | Duração e escopo | | | |
| C2 | Sistemas e conteúdo | | | |
| C3 | Online | | | |
| C4 | Publicação e monetização | | | |
| C5 | Equipe | | | |
| | **Total** | | | |

- Faixa: 0 a 3 Simples · 4 a 7 Médio · 8 a 10 Complexo
- Ajustes: C3 = 2 ou C4 = 2 → no mínimo Médio; três ou mais respostas 2 → Complexo
- **Nível sugerido pela Ficha:** <Simples / Médio / Complexo>
- Nível do diagnóstico do startup (preencher no Handoff): <nível> — diverge? <sim/não e motivo>

## M. Regras e guardrails para o agente
| Campo | Resposta |
|---|---|
| Regras inegociáveis (3 a 5) | |
| Nunca fazer (ex.: apagar assets, publicar sem aprovação) | |
| Exige aprovação (ex.: trocar engine, mudar monetização) e quem aprova | |
| Dados sensíveis ou restritos | |
| Estilo de jogo que o agente deve respeitar (pilares como filtro) | |

## N. Decisão (Gate)
| Campo | Resposta |
|---|---|
| Decisão | Go / Go com condições / Pivot / Pausar / No-Go |
| Condições | |
| Decisores e data | |
| Motivo | |
| Link do relatório de decisão | |

## O. Checklist de prontidão para o handoff
- [ ] Seções A a I e M sem campos ❔ (ou com ❔ aceitos no Gate)
- [ ] Seção L preenchida, com nível sugerido
- [ ] Seção J com ao menos os 3 maiores riscos
- [ ] Seção K revisada (ou pendências com dono)
- [ ] Seção N preenchida pelos decisores
- [ ] Ficha congelada (versão 1.0), somente leitura no Drive e `.md` final baixado
```

### Relatório de decisão (criado no Gate)

Documento curto (1 página), gerado a partir da issue do Gate:

```markdown
# Relatório de decisão — <nome provisório>
Data: <data> · Decisores: <nomes> · Decisão: <Go / ... >

## Resumo
<3 linhas: o que é o jogo, a recomendação e o motivo>

## Critérios do Gate
<tabela da issue de Gate>

## Riscos aceitos
<lista com dono>

## Condições para o início do PLANEJAMENTO
<lista de issues obrigatórias nas primeiras semanas>

## Próximos passos
- Repositório: <link> · Projeto de jogo: <link>
```

## 5. Milestones

Crie 5 milestones no template (as datas se ajustam pela trilha).

| Milestone | Fase | Descrição (cole) | Datas (Padrão) |
|---|---|---|---|
| F1 · Ideia e conceito | F1 | Conceito, pilares, benchmark e core loop. Saída: Ficha A, B, C. | Dias 1 a 3 |
| F2 · Mundo, arte e áudio | F2 | Narrativa, direção de arte e áudio. Saída: Ficha D, E. | Dias 3 a 6 |
| F3 · Mercado e negócio | F3 | Público, concorrentes, modelo de receita e custos. Saída: Ficha G, H. | Dias 4 a 8 |
| F4 · Técnico, escopo e validação | F4 | Plataforma, escopo, protótipo, legal e riscos. Saída: Ficha F, I, J, K. | Dias 6 a 10 |
| F5 · Decisão e handoff | F5 | Pontuação, Gate, Ficha congelada, repositórios e build 0 do jogo. Saída: Ficha L, M, N, O. | Dias 10 a 12 |

Na trilha **Rápida**, use só F1, F4 e F5. Na **Completa**, estenda as datas proporcionalmente.

## 6. Issues de kickoff (com descrição)

Crie as issues pelos templates do doc 11. As descrições abaixo vão no campo de contexto (primeira seção) de cada issue.

| # | Milestone | Template (doc 11) | Título | Descrição curta | Trilhas |
|---|---|---|---|---|---|
| 1 | F1 | 1 | `Conceito: <nome> — qual é a fantasia e os 3 pilares?` | Reunir o time, definir pitch, fantasia, pilares e anti-pilares. É a base de todas as outras issues. | ⚡🧭🔭 |
| 2 | F1 | 2 | `Benchmark: <gênero> — o que os jogos de referência já resolvem?` | Comparar 5 a 8 jogos para achar o diferencial e o que não copiar. | 🧭🔭 (⚡ opcional) |
| 3 | F1 | 3 | `Loop: <nome> — qual é o ciclo de 30 segundos e de sessão?` | Escrever o core loop e as mecânicas principais como hipótese para o protótipo. | ⚡🧭🔭 |
| 4 | F2 | 4 | `Narrativa: <nome> — qual é a premissa, o mundo e o tom?` | Premissa, personagens, mundo e tom; estimar volume de texto. | 🔭 (🧭 opcional) |
| 5 | F2 | 5 | `Arte: <nome> — qual é a direção visual e sonora?` | Moodboard, paleta, resolução, direção sonora, quem produz e contagem de assets. | 🧭🔭 |
| 6 | F3 | 7 | `Mercado: <nome> — quem joga e quanto o mercado comporta?` | Personas, concorrentes, tendências e tamanho do mercado com fontes. | 🧭🔭 |
| 7 | F3 | 8 | `Negócio: <nome> — qual modelo de receita e qual custo?` | Modelo, custos, cenários de receita e ponto de equilíbrio; define a pontuação C4. | 🧭🔭 |
| 8 | F4 | 6 | `Plataforma: <nome> — qual engine e onde lançar primeiro?` | Comparar engines, escolher plataforma e registrar o ADR. Define D1 e D2. | ⚡🧭🔭 |
| 9 | F4 | 9 | `Escopo: <nome> — o que cabe no MVP, com quem e em quanto tempo?` | MVP, fora do escopo, equipe, prazo e marcos. Define C1, C2 e C5. | ⚡🧭🔭 |
| 10 | F4 | 10 | `Protótipo: <loop> — o loop é divertido em <X> minutos?` | Greybox descartável para validar a hipótese mais arriscada. | 🧭🔭 (⚡ opcional) |
| 11 | F4 | 11 | `Teste: <tema> — <método> com <N> pessoas` | Entrevista, enquete ou playtest com pessoas fora do time. | 🔭 (🧭 opcional) |
| 12 | F4 | 12 | `Legal: <nome> — há impedimento de nome, IP, licença ou classificação?` | Nome, licenças, classificação indicativa e dados pessoais. | 🔭 (🧭 opcional) |
| 13 | F5 | 13 | `Gate: <nome> — Go, Pivot, Pausar ou No-Go?` | Reunião de decisão com os 8 critérios, evidências e lacunas aceitas. | ⚡🧭🔭 |
| 14 | F5 | 14 | `Handoff: <nome> — repositório criado e startup rodado` | Congelar a Ficha, criar os repositórios, rodar o startup e abrir o build 0 no Linear. | ⚡🧭🔭 |

Defina como `bloqueia-gate` as issues 1, 3, 8, 9 (todas as trilhas) e 7 (Padrão e Completa).

## 7. Da Ficha para o template (mapa)

> **ai-game-factory v1.0:** a Ficha alimenta **dois** startups. No `ai-game-framework`, além do formulário, a **seção C** (loop de 30 segundos e ação principal) vira as metas do ciclo `build-0`. No `ai-art-pipeline`, a **seção E** vira a direção (art bible, paleta, resolução, quem produz, licenças) e a contagem estimada de assets vira a lista inicial (`SOURCE/03-producao/lista-de-assets.csv`). Bloqueia na arte: nome do jogo e direção visual vazios.
>
> **Requisitos antes do startup: doc 26.** Não é preciso transcrever a Ficha. No handoff, digite `/startup ficha.md`: o comando `python tools/startup.py ficha` lê a Ficha com este mapa, separa **bloqueios** (perguntados antes de começar) de **pendências** (`a confirmar`) e, depois do diagnóstico aprovado, guarda a Ficha em `ARTEFATO/_logs/discovery/` e pré-preenche o SOURCE pela tabela 7.2. Bloqueiam: decisão diferente de Go, Ficha não congelada, tipo, nome provisório, nome do repositório inválido, pitch, engine (F) e pontuação L incompleta. **Mantenha os nomes dos campos da Ficha** (o comando procura por eles); se mudar, atualize `config/ai-game-framework.json` → `ficha` na factory.

### 7.1 Respostas do startup

| Pergunta do startup | Onde está na Ficha |
|---|---|
| Tipo do projeto | A |
| Identidade: nome, objetivo, quem usa, prazo | A, I |
| Pontuação C1 a C5 | L |
| Contexto técnico D1, D2, D3 | F, F, B |
| Rodada 2: fora do escopo | I |
| Rodada 2: regras inegociáveis | M |
| Rodada 2: métrica de sucesso | I |
| Rodada 2: aprovadores | A, M |

### 7.2 Arquivos do SOURCE que a Ficha alimenta

| Seção da Ficha | Arquivo do SOURCE (doc 04) |
|---|---|
| A, B, M | `contexto-master.md`, `00-conceito/game-concept.md`, `05-agentes/guardrails.md` |
| B (pilares) | `00-conceito/pilares-e-experiencia.md` |
| C | `01-design/core-loop.md`, `01-design/mecanicas.md` |
| D | `01-design/narrativa-e-personagens.md` |
| E | `02-direcao-arte-audio/art-bible.md`, `direcao-de-audio.md`, `convencoes-de-assets.md` |
| F | `03-tecnico/engine-e-stack.md`, `performance-e-plataformas.md`, `multiplayer-e-rede.md`, `09-decisoes/ADR-001-*` |
| G | `00-conceito/publico-e-mercado.md` |
| H | `00-conceito/publico-e-mercado.md` (modelo e preço), `07-producao/roadmap-e-marcos.md` |
| I | `07-producao/escopo-mvp.md`, `07-producao/roadmap-e-marcos.md`, `06-qualidade/definicao-de-pronto.md` |
| J | `07-producao/roadmap-e-marcos.md` (riscos) |
| K | `02-direcao-arte-audio/convencoes-de-assets.md` (licenças), `ARTEFATO/manifesto-de-assets.csv` |
| L | Diagnóstico do startup (`ARTEFATO/_logs/diagnostico-startup.md`) |
| C (loop, ação principal) | Metas do ciclo `build-0` (`ARTEFATO/ciclos/build-0/CICLO.md`) |
| D (premissa, mundo, personagens) | `00-conceito/historia-e-lore.md` (`LOR`) e `01-design/narrativa-e-personagens.md` (`PER`) |
| B (jogos de referência) e E (direção, paleta), no repo `art-` | `ARTEFATO/direcao/moodbook.md`, ponto de partida da **direção de arte** |
| E (no repo `art-`) | `00-direcao/art-bible.md`, `01-pipeline/convencoes-de-assets.md`, `01-pipeline/ferramentas-e-geracao.md`, `03-producao/lista-de-assets.csv` |

## 8. Chats de projeto no Gemini

Além do chat de cada issue, use estes chats no notebook do projeto (o comportamento do Gemini está no doc 22):

| Chat | Quando | O que pedir |
|---|---|---|
| `Fase <n> · revisão` | Fim de cada fase | `Leia a Ficha atual e aponte conflitos (ex.: plataforma × orçamento × prazo × equipe), campos ❔ e qual issue do doc 11 resolve cada um.` |
| `Desafio · <nome>` | Antes do Gate | `/desafiar` sobre a Ficha completa: 5 motivos para o jogo dar errado e o teste mais barato para cada um. |
| Issue de Gate | F5 | `/startup` para propor C1 a C5 e a tabela de critérios; a decisão fica em branco. |
| Issue de Handoff | Depois do Go | `/startup` para preparar as respostas do startup na ordem do formulário (mapa da seção 7.1). |

O agente de código (Claude Code, Cowork ou outro) entra só no handoff, quando você abre o repositório e digita `startup`.

## 9. Template de update semanal

```markdown
## Update — Discovery <nome>
Saúde: 🟢 No prazo / 🟡 Em risco / 🔴 Atrasado
Fase atual: <F1 a F5> · Gate previsto: <data>

**Concluído esta semana**
- <issue> — resultado: <Validada / Invalidada / Inconclusiva / Pivô>

**Em andamento**
- <issue> — <responsável> — <o que falta>

**Descobertas que mudam a ideia**
- <o que aprendemos e o impacto>

**Riscos e bloqueios**
- <risco> — <plano ou pedido de decisão>

**Ficha de Início**
- Seções completas: <A, B, ...> · Campos ❔ restantes: <n>

**Próxima semana**
- <foco>

**Decisões que precisamos**
- <decisão> — <quem> — <até quando>
```

## 10. Checklist do projeto de Discovery

- [ ] Projeto criado pelo template, com trilha e data alvo
- [ ] Líder, pesquisadores, revisor e decisores definidos
- [ ] Ficha de Início criada como Google Docs na pasta do projeto no Drive (seção 4) e link no projeto
- [ ] Notebook do Gemini criado com a pasta de fontes (doc 21, seção 2)
- [ ] 5 milestones (ou 3, na trilha Rápida) criados
- [ ] Issues de kickoff da trilha criadas e estimadas (timebox)
- [ ] Issues `bloqueia-gate` marcadas
- [ ] Updates semanais agendados
- [ ] Gate marcado no calendário com os decisores

## 11. Links

- Processo: [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>)
- Setup: [10 · Discovery — Setup do Linear](<LINK-LINEAR-DISC-SETUP>)
- Templates de issue: [11 · Discovery — Templates de issue](<LINK-LINEAR-DISC-ISSUES>)
- Template de jogos: [04 · ai-game-framework — Guia de uso](<LINK-LINEAR-GAME>)
- Projeto de jogo (depois do Go): [08 · Games — Template de projeto](<LINK-LINEAR-GAMES-PROJETO>) (projeto `· v0`)
- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
