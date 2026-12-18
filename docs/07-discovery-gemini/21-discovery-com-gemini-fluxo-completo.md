# 21 · Discovery com Gemini — Fluxo completo (Games e SaaS)

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> Como uma ideia de jogo ou uma hipótese de SaaS vira um projeto pronto para o startup do setup, usando o **Linear** para gestão, o **Gemini** para pesquisa e a **Ficha** para consolidar as decisões.
> **Games:** [09 · Discovery — Processo](<LINK-LINEAR-DISC-PROCESSO>) · [10 · Setup](<LINK-LINEAR-DISC-SETUP>) · [11 · Templates de issue](<LINK-LINEAR-DISC-ISSUES>) · [12 · Template de projeto](<LINK-LINEAR-DISC-PROJETO>)
> **SaaS:** [17 · Discovery SaaS — Processo](<LINK-LINEAR-SAAS-DISC-PROCESSO>) · [18 · Setup](<LINK-LINEAR-SAAS-DISC-SETUP>) · [19 · Templates de issue](<LINK-LINEAR-SAAS-DISC-ISSUES>) · [20 · Template de projeto](<LINK-LINEAR-SAAS-DISC-PROJETO>)
> **Contextos do Gemini:** `22-contexto-gemini-discovery-games.md` · `23-contexto-gemini-discovery-saas.md` · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
> **Versão:** revisão 4 · setup de SaaS v5.7 e setup de jogos v1.0 (Ficha no Google Docs; histórico na seção 8).

## 1. Visão geral

O Discovery responde, com evidência e prazo curto, se uma ideia merece virar projeto. Cada ferramenta tem um papel só:

| Ferramenta | Papel | O que **não** faz |
|---|---|---|
| **Linear** | Gestão: projeto, issues, status, prazos, decisão | Não guarda a pesquisa bruta |
| **Gemini (notebook)** | Pesquisa, comparação, ideias, rascunhos | Não decide, não é a fonte oficial |
| **Ficha** (Google Docs no Drive) | Consolida tudo o que foi decidido; é fonte do notebook e sincroniza sozinha | Não guarda opinião sem destino |
| **Google Drive** | Guarda as fontes do notebook e a Ficha até o fim do Discovery | Não substitui o Linear na gestão |
| **Pessoas** | Conferem fontes, escrevem a síntese, decidem | — |
| **Setup** (`ai-game-framework` + `ai-art-pipeline`, ou `ai-saas-template`) | Recebe a Ficha no startup, depois do Go (no jogo, a Ficha também gera o build 0 e a lista de assets) | Não participa do Discovery |

A regra que amarra tudo: **o Linear é a lista de tarefas, o Gemini é a bancada de pesquisa, a Ficha é o resultado.**

## 2. As peças e onde ficam

| Peça | Onde | Quantas |
|---|---|---|
| Time | Linear: `Games Discovery` (`GDS`, subtime de Games) ou `SaaS Discovery` (`SDS`, subtime de SaaS) | 1 por área |
| Projeto de Discovery | Linear, no time | 1 por ideia ou hipótese |
| Issues | Linear, no projeto (templates dos docs 11 ou 19) | 4 a 14, conforme a trilha |
| Ficha | **Google Docs** na pasta do projeto no Drive (link no projeto do Linear) | 1 por projeto |
| Relatório de decisão | Google Docs na pasta do projeto no Drive | 1 por projeto |
| Notebook | Gemini | 1 por projeto |
| Pasta de fontes | `Discovery · Fontes` no Drive (importada no notebook) | 1 por time |
| Chat | Dentro do notebook | 1 por issue |

### Estrutura no Google Drive

```
Discovery/
├── Discovery · Fontes/            (uma vez por time; Google Docs)
│   ├── 21 · Discovery com Gemini — Fluxo completo
│   ├── 22 ou 23 · Contexto do Gemini
│   ├── Processo, Setup, Templates de issue, Template de projeto (09–12 ou 17–20)
│   ├── CONTEXTO-FRAMEWORKS
│   └── MODELO · Ficha (de Início ou da Hipótese)
└── Projetos/
    └── Discovery · <nome>/        (uma por projeto)
        ├── Ficha · <nome>          (Google Docs, cópia do modelo)
        ├── Relatório de decisão · <nome>  (Google Docs, criado no Gate)
        └── _arquivo/               (Ficha congelada depois do Go)
```

| Arquivo | Games | SaaS |
|---|---|---|
| Contexto do Gemini (principal) | `22 · Contexto do Gemini · Discovery de Games` | `23 · Contexto do Gemini · Discovery de SaaS` |
| Este fluxo | `21 · Discovery com Gemini` | `21 · Discovery com Gemini` |
| Processo | `09` | `17` |
| Setup (statuses e labels) | `10` | `18` |
| Templates de issue | `11` | `19` |
| Template de projeto e Ficha | `12` | `20` |
| Visão dos setups | `CONTEXTO-FRAMEWORKS` | `CONTEXTO-FRAMEWORKS` |
| Ficha do projeto | `Ficha · <nome>` | `Ficha · <nome>` |

**Regras:**
- As fontes e a Ficha ficam como **Google Docs** no Drive. Converta os `.md` uma vez (abra no Google Docs e salve como Google Docs) — o import do Drive para o notebook aceita Google Docs, e as fontes do Drive **sincronizam sozinhas em poucos minutos**.
- **A Ficha vive no Drive até o fim do Discovery.** O projeto do Linear guarda só o link. Não há mais exportação nem reupload a cada issue.
- Quando um doc do processo mudar, atualize o Google Doc em `Discovery · Fontes`; todos os notebooks recebem a mudança.
- O cabeçalho da Ficha tem `Atualizada em · Última issue` e uma tabela de **Aprendizados** (1 linha por issue). O Gemini confere os dois no início de cada chat.
- **Depois do Go**, a Ficha é congelada: versão 1.0, somente leitura, movida para `_arquivo/` e baixada em `.md` para o Linear e o repositório.

## 3. Fluxo de ponta a ponta

```
1 Registrar ─> 2 Preparar ─> 3 Montar notebook ─> 4 Ciclo das issues (repete) ─> 5 Fim de fase
                                                         │
                                  6 Gate Go/No-Go <──────┘
                                         │
                       Go ─> 7 Handoff ─> startup do setup ─> projeto "<slug> · v0" no time principal
```

### Etapa 1 · Registrar a ideia

| Ação | Onde | Resultado |
|---|---|---|
| Criar o projeto pelo template do Discovery | Linear | Projeto em **Backlog** |
| Escrever a ideia em 1 frase (games: pitch · SaaS: "e se existisse um produto que faz X para Y?") | Descrição do projeto | Ideia registrada |

### Etapa 2 · Preparar o Discovery

| Ação | Onde | Resultado |
|---|---|---|
| Escolher trilha, dono, decisor e data do Gate | Projeto | Status **Planned** |
| Gerar as issues da trilha | Projeto (templates) | Issues em **Backlog** |
| Criar a pasta `Discovery · <nome>` no Drive, copiar o modelo da Ficha, preencher a seção A e colar o link no projeto | Drive + Linear | Ficha versão "rascunho" |
| Revisar cada issue: pergunta, hipótese, timebox | Issues | Issues **Pronta** |

### Etapa 3 · Montar o notebook no Gemini

1. Crie um notebook com o nome do projeto (ex.: `Discovery · Cobrança Simples`).
2. Em **Adicionar fontes → Google Drive**, importe os Google Docs de `Discovery · Fontes` e a Ficha do projeto. Não faça upload do computador: só fontes do Drive sincronizam.
3. Se o notebook tiver campo de instruções, cole a "Instrução curta para o notebook" (seção 12 do contexto do Gemini).
4. Faça um teste: pergunte "Qual é o fluxo de um chat?" e confira se ele responde com Plano da sessão, item por item, síntese e entrega.

### Etapa 4 · Ciclo de uma issue

É a etapa que mais se repete. Cada issue passa por estes 9 passos. Os statuses são **os mesmos nos dois times**:

| # | Passo | Onde | Quem | Status no Linear |
|---|---|---|---|---|
| 1 | Escolher a issue e conferir a Definição de Pronta | Linear | Dono | Pronta → **Em estudo** |
| 2 | Criar o chat `<ID> · <título curto>` e colar a issue inteira | Gemini | Dono | Em estudo |
| 3 | Aprovar ou ajustar o **Plano da sessão** (inclui o aviso se a Ficha estiver velha) | Gemini | Dono | Em estudo |
| 4 | Pesquisar item por item, a partir do **Prompt para o Gemini** da issue; discutir; pedir `/opcoes`, `/desafiar`, `/comparar` | Gemini | Dono + Gemini | Em estudo |
| 5 | Pedir `/sintese`; abrir e conferir as **3 fontes** que sustentam o resultado | Gemini + navegador | Dono | **Em síntese** |
| 6 | Pedir `/fechar`; colar os blocos na issue (bruto em `+++ Pesquisa do Gemini`); escrever a síntese final com suas palavras; anotar as sessões usadas | Linear | Dono | Em síntese |
| 7 | Atualizar a seção da Ficha, a linha de **Aprendizados** e o cabeçalho **no Google Docs** (colar o Bloco 2 ou pedir ao Gemini do Docs) | Drive | Dono | Em síntese |
| 8 | Revisor confere fontes e conclusão | Linear | Revisor | **Em revisão** |
| 9 | Marcar `resultado:*` e `fonte:*` e concluir | Linear | Dono | **Concluída** |

Se a issue depender de alguém decidir (ex.: escolher a engine ou o provedor de cobrança), mova para **Aguardando decisão** e marque `precisa-decisor`.

> **Por que o passo 7 é obrigatório:** cada chat começa do zero. O único jeito de o chat da issue 5 saber o que a issue 2 concluiu é a Ficha atualizada. Como ela é fonte do Drive, o notebook enxerga a versão nova em poucos minutos; se o chat seguinte começar logo depois, confira o aviso de Ficha desatualizada no Plano da sessão.

### Etapa 5 · Fim de cada fase

| Ação | Onde |
|---|---|
| Update do projeto: o que aprendemos, o que mudou, o que falta | Linear (update do projeto) |
| Chat `Fase <n> · revisão` no Gemini com `/revisar`: conflitos, lacunas e issue sugerida para cada lacuna | Gemini |
| Decidir se alguma issue nova é necessária | Linear |

### Etapa 6 · Gate Go/No-Go

1. Antes do Gate, abra o chat `Desafio · <nome>` e peça `/desafiar` sobre a Ficha completa. Riscos novos entram na Ficha.
2. Abra o chat da issue de Gate e cole a issue. Use `/startup` para o Gemini montar a pontuação C1 a C5 e as respostas do startup **a partir da Ficha**.
3. Confira a pontuação e as lacunas.
4. Reunião com os decisores: passem pelos critérios do Gate (doc 09 ou 17).
5. Registre decisão, motivo e decisores no **relatório de decisão** e na seção de decisão da Ficha.

| Decisão | Efeito |
|---|---|
| Go | Etapa 7 |
| Go com condições | Etapa 7; condições viram `a confirmar` no startup |
| Pivot | Volta para a fase indicada, no mesmo projeto e no mesmo notebook |
| Pausar | Projeto em Backlog com data de revisão |
| No-Go | Projeto Canceled; notebook arquivado |

### Etapa 7 · Handoff para o setup

> **SaaS, v5.7:** o startup instala as skills pelo contexto da Ficha, preenche a **Hipótese de negócio**, cria o repositório no GitHub e o `BACKLOG.md` por fatias (use a tabela *Primeiras fatias* da seção D). Acompanhe pelo `/cockpit`. O Linear depois do Go é opcional. Detalhes no doc 03.

1. Congele a Ficha no Google Docs (`Versão 1.0 · data · decisores`), deixe o arquivo somente leitura, mova para `_arquivo/` e baixe em `.md` (Arquivo → Fazer download → Markdown).
2. Crie o repositório pelo setup (Use this template).
3. Coloque o `.md` da Ficha na pasta, abra o agente de código e digite `/startup ficha.md` (setups atuais). O agente valida a Ficha (`python tools/startup.py ficha`), pergunta **só os bloqueios** e monta o diagnóstico a partir dela (mapa no doc 12 ou 20). O `/startup` do Gemini continua útil para conferir a pontuação **antes** do Gate.
4. Aprove o diagnóstico (nível da Ficha × calculado, divergência registrada). O agente guarda a Ficha em `ARTEFATO/_logs/discovery/`, pré-preenche o SOURCE e faz a rodada de equipamento.
5. No time principal: crie a Initiative e, em **SaaS**, o projeto `<slug> · v0` (doc 16); em **Games**, o projeto `· build 0` sincronizado pelo `/ciclo-abrir 0` (docs 06 e 08). Anexe o `.md` da Ficha e o link do Google Docs. Antes do startup de um jogo, siga o doc 26.
6. No Discovery: projeto **Completed**, update final com links. O notebook fica como histórico (não é usado no desenvolvimento).

## 4. Diferenças entre Games e SaaS

| Item | Games | SaaS |
|---|---|---|
| Time | `GDS` (subtime de Games) | `SDS` (subtime de SaaS) |
| Projeto | `Discovery · <nome>` | `Discovery · <nome>` |
| Statuses e labels comuns | Iguais nos dois (9 statuses; grupos `Resultado`, `Fonte`; flags) | Iguais nos dois |
| Fases | 5 (F1 a F5) | 4 (F1 a F4) |
| Trilhas | Rápida, Padrão, Completa | Rápida, Padrão |
| Templates de issue | 14 (Gate e Handoff separados), com prompt para o Gemini | 9 (Gate e Handoff juntos), com prompt para o Gemini |
| Ficha | Ficha de Início (A a O) | Ficha da Hipótese (A a I) |
| Prova principal | Protótipo greybox e playtest | Benchmark, planos e conversa com usuários |
| Códigos provisórios | Nomes ou `M-01` | `F-01`, `F-R01` |
| IDs do setup (não usar no Discovery) | `MEC`, `EVT`, `NIV`, `ECO`, `UX` | `RF`, `RNF`, `RN`, `API`, `DAD`, `INF` |
| Fontes típicas | Steam, SteamDB, itch.io, lojas mobile | Páginas de preço, G2, Capterra, Reclame Aqui, ANPD |

## 5. Regras de qualidade da pesquisa com IA

1. **Hipótese antes de pesquisar.** O Plano da sessão existe para isso.
2. **Link que ninguém abriu não é fonte.** Abra pelo menos as 3 fontes que sustentam o resultado.
3. **Separe `[fato]`, `[estimativa]` e `[proposta]`.** Nada de número sem marca.
4. **A síntese final é escrita pela pessoa**, mesmo que parta do rascunho do Gemini.
5. **O Gemini sugere o resultado; a pessoa marca.**
6. **Uma issue por chat.** Pergunta nova vira issue nova.
7. **Não cole dado pessoal** (de entrevistados ou clientes) no Gemini. Use rótulos como Pessoa 1.
8. **Toda conclusão tem destino na Ficha** ou vira risco.

## 6. Checklists

### Montar o notebook
- [ ] Notebook criado com o nome do projeto
- [ ] Fontes importadas do Drive (`Discovery · Fontes`) + Ficha do projeto
- [ ] Instrução curta colada (se houver campo)
- [ ] Teste do fluxo feito

### Abrir um chat
- [ ] Issue em **Em estudo** no Linear
- [ ] Chat nomeado `<ID> · <título curto>`
- [ ] Ficha no Google Docs com cabeçalho e Aprendizados da última issue
- [ ] Issue colada inteira como primeira mensagem

### Fechar uma issue
- [ ] Plano da sessão cumprido (ou desvio explicado)
- [ ] 3 fontes principais abertas e conferidas
- [ ] Blocos do `/fechar` colados na issue
- [ ] Síntese final escrita pela pessoa
- [ ] Seção da Ficha, linha de Aprendizados e cabeçalho atualizados no Google Docs
- [ ] Passou por Em revisão (ou motivo registrado)
- [ ] Labels `resultado:*`, `fonte:*` e `ai-assistida` aplicadas; sessões anotadas

### Gate
- [ ] Chat `Desafio · <nome>` feito e riscos novos na Ficha
- [ ] Todas as issues obrigatórias da trilha concluídas ou com lacuna aceita por escrito
- [ ] Pontuação e respostas do startup conferidas
- [ ] Relatório de decisão preenchido e decisores registrados

## 7. Quem faz o quê

| Atividade | Dono da hipótese | Decisor | Revisor | Gemini |
|---|---|---|---|---|
| Criar e preparar o projeto | Faz | Aprova trilha e prazo | — | — |
| Pesquisar | Conduz | — | — | Pesquisa e propõe |
| Conferir fontes | Faz | — | Confere (benchmark e Gate) | Lista as fontes |
| Escrever síntese e Ficha | Faz | — | Lê | Rascunha |
| Marcar resultado | Faz | — | Confirma quando houver | Só sugere |
| Decidir o Go | Apresenta | **Decide** | Opina | Organiza as respostas |
| Handoff | Faz | Acompanha | — | Prepara respostas do startup |

---

## 8. Histórico de mudanças

### Revisão 3 · 2026-11-26 (Ficha e fontes no Google Drive)

Testado e aprovado: a Ficha passa a ser um **Google Docs no Drive até o fim do Discovery**, importado no notebook e sincronizado automaticamente. As fontes do notebook vêm da pasta `Discovery · Fontes` no Drive. Acabam a exportação e o reupload a cada issue. No Go, a Ficha é congelada (somente leitura) e baixada em `.md` para o Linear e o repositório. Docs alterados: 09, 11, 12, 17, 18, 19, 20, 21, 22 e 23.

### Revisão 2 · 2026-11-23 (incongruências resolvidas)

| # | Mudança | Onde |
|---|---|---|
| 1 | Games passou a usar o **Gemini** como ferramenta de pesquisa (Cowork saiu da seção de IA e do template de projeto; o agente de código fica só no handoff) | 09 §12, 12 §8 |
| 2 | Os 14 templates de Games ganharam **Prompt para o Gemini**; o bloco "Notas para o agente" virou `+++ Pesquisa do Gemini` (mesmo nome no SaaS) | 11, 19 |
| 3 | Ficha com cabeçalho `Atualizada em · Última issue`, tabela de **Aprendizados** e exportação obrigatória para o notebook na Definição de Concluída | 09, 12, 17, 20 |
| 4 | **9 statuses iguais** nos dois times: Backlog, Pronta, Em estudo, Em síntese, Em revisão, Aguardando decisão, Concluída, Descartada, Duplicada | 09, 10, 17, 18 |
| 5 | **Labels comuns**: `resultado:validada/invalidada/inconclusiva/pivo`, `fonte:gemini/entrevista/dados-proprios/site-oficial`, flags `ai-assistida`, `estimativa`, `timebox-estourado`, `precisa-decisor`; labels de projeto `trilha:*` e `decisao:*` | 10, 18 |
| 6 | Mesma regra de fontes: **3 fontes que sustentam o resultado** abertas por uma pessoa | 09, 17, 19 |
| 7 | Contextos do Gemini numerados (22, 23), com versão no topo e regenerados a partir dos docs | 22, 23 |
| 8 | Regra de **conta e privacidade** do Gemini | 09 §12, 17 §9 |
| 9 | `GDS` virou subtime de Games | 10 |
| 10 | Projetos dos dois times nomeados `Discovery · <nome>` | 17, 20 |
| 11 | Numeração: 21 (este fluxo), 22 e 23 (contextos) | Série |
| A | Chat **`Fase <n> · revisão`** com o comando `/revisar` | 09, 12, 17, 20, 22, 23 |
| B | Linha de **Aprendizados** na Ficha | 12, 20, 22, 23 |
| C | Chat **`Desafio · <nome>`** antes do Gate | 09, 12, 17, 20, 22, 23 |
| D | **Sessões de chat** anotadas no fechamento da issue | 17, 19, 22, 23 |
| E | Ficha em Google Docs no Drive (virou padrão na revisão 3) | 21 §2 |

### Revisão 4 · 2026-11-27 (startup lê a Ficha)

Desde a v4.2, o handoff não transcreve mais a Ficha: `/startup ficha.md` valida e mapeia a Ficha automaticamente (bloqueios × pendências), guarda a Ficha em `ARTEFATO/_logs/discovery/` e pré-preenche o SOURCE. **Os nomes dos campos da Ficha viraram contrato** com o `config/<repo>.json` → `ficha` da factory. Docs alterados: 05, 08, 09, 12, 13, 16, 17, 20 e 21.

### Revisão 5 · 2026-11-27 (jogos na ai-game-factory)

Jogos passam para a `ai-game-factory`: o handoff cria `game-<nome>` (`ai-game-framework`) e, se houver arte, `art-<nome>` (`ai-art-pipeline`). A Ficha continua sendo a entrada dos dois startups; a seção C gera as metas do build 0 e a seção E a direção e a lista de assets. **Atualize no Drive (`Discovery · Fontes`):** 09, 11, 12, 21, 22 e CONTEXTO-FRAMEWORKS.

### Revisão 6 · 2026-11-27 (história e direção de arte no handoff)

A seção D da Ficha passa a gerar a história do projeto (`historia-e-lore.md`) e as seções B e E o moodbook da direção de arte. Guarde no Drive, na pasta do projeto, as **imagens de moodboard**: elas vão para `ARTEFATO/direcao/referencias/` no repositório de arte. **Atualize no Drive:** 09, 12, 21 e CONTEXTO-FRAMEWORKS.

### Revisão 7 · 2026-11-27 (requisitos antes do build 0)

Novo doc 26 com tudo que é obrigatório antes do primeiro build; setup do Linear de Games refeito (docs 06 a 08). **Atualize no Drive:** 09, 11, 12, 21 e CONTEXTO-FRAMEWORKS.

### Ainda em aberto

- **Índice 00:** incluir os docs 17 a 23 (o índice não está nesta pasta).
- **Gerador único dos docs de Discovery:** os contextos 22 e 23 já são gerados por script; os docs 09 a 12 e 17 a 20 ainda são editados à mão. Vale gerar todos de uma configuração por time quando o processo estabilizar.
