# 04 · Guia avançado — `ai-game-factory` (jogo + arte)

> Referência completa de como o framework de jogos funciona, passo a passo: do handoff do Discovery ao ciclo de build, no **template do jogo** (`ai-game-framework`) e no **template de arte** (`ai-art-pipeline`). Escrito para analisar o funcionamento e sugerir melhorias: a seção 16 lista limitações conhecidas e pontos de extensão.
> **Série Games:** [04 · Guia avançado](<LINK-LINEAR-GAME>) · [05 · Processo](<LINK-LINEAR-GAMES-PROCESSO>) · [06 · Setup](<LINK-LINEAR-GAMES-SETUP>) · [07 · Templates de issue](<LINK-LINEAR-GAMES-ISSUES>) · [08 · Template de projeto](<LINK-LINEAR-GAMES-PROJETO>) · **Índice:** [00](<LINK-LINEAR-INDICE>)
> Versão: **ai-game-factory v1.0** (27/11/2026) — jogo em ciclos de build semanais.
> Substitui o guia do `ai-game-template` (v4.x), guardado em `02-guias-frameworks/_historico/`.

## 1. As peças

| Peça | O que é | Onde |
|---|---|---|
| `ai-game-factory` | Repositório de manutenção: gera os dois templates (`python build.py`) | zip `01-frameworks/ai-game-factory-v1.0.zip` |
| `ai-game-framework` | Template do **jogo**. Vira o repositório `game-<nome>` (ou `jam-<nome>`) | zip `ai-game-framework-v1.0.zip` |
| `ai-art-pipeline` | Template da **arte e áudio**. Vira o repositório `art-<nome>`, par do jogo | zip `ai-art-pipeline-v1.0.zip` |
| Ficha de Início | Saída do Discovery (doc 12). Entrada dos **dois** startups | Google Docs → `.md` |
| Linear | Gestão enxuta: 1 projeto por build, metas como issues | docs 05 a 08 |

**Ideia central:** a unidade de trabalho é a **build jogável do ciclo** (7 dias), não a issue. O humano é o **diretor** (escolhe metas, joga, decide gosto); agentes padronizados executam e organizam; scripts fazem o repetitivo a custo zero de tokens.

```
Discovery (GDS) --Go--> Ficha .md
                          |                         |
                 /startup ficha.md          /startup ficha.md
                          v                         v
                game-<nome>  (build 0)      art-<nome>  (direção + lista de assets)
                          |   pedidos-arte.csv  --->  |
                          |   <--- entregas/build-N   |
                 ciclos: build 1, 2, 3 ...  (mesmo ritmo nos dois repositórios)
```

## 2. Pré-requisitos e preenchimentos obrigatórios

> **Lista completa, com como instalar e conferir: doc 26** (e `ANTES-DE-COMECAR.md` dentro de cada template).

| Obrigatório antes de começar | Detalhe |
|---|---|
| Python 3.10+ no PATH | `python --version`; o atalho da Microsoft Store não serve |
| Git e Git LFS | `git lfs install` antes do clone |
| Claude Code | extensão do VS Code ou terminal |
| CLI da engine | no PATH, ou `GODOT_PATH` / `UNITY_PATH` |
| Ficha congelada com Go | §A (tipo, nome, repositório, pitch), §F (engine), §L (C1 a C5), §N |
| Linear (opcional) | time `GAM` (doc 06) e `LINEAR_API_KEY` |

| Preenchido **à mão** (ou com o agente, revisado) | Quando |
|---|---|
| Respostas aos bloqueios, "aprovado" e escolha do equipamento | startup |
| 9 arquivos do SOURCE: contexto-master, game-concept, core-loop, mecanicas, engine-e-stack, arquitetura-de-codigo, mapa-cenas-nodos, contrato-de-eventos, guardrails | **antes de `modo: EXECUCAO` no build 0** |
| `MODO.md` (`alterado_por`, histórico, `modo:`, `ciclo:`) | a cada mudança |
| Todos os outros obrigatórios do nível | até a abertura do **build 1** |

**Gate por build.** No `build-0`, `nivel.py verificar` e o CI só bloqueiam esses 9 arquivos; os demais aparecem como aviso. A partir do `build-1`, todos os obrigatórios do nível bloqueiam em EXECUCAO. Configurado em `config/ai-game-framework.json` → `gate_por_ciclo`.

## 3. Passo a passo — startup do jogo (Build 0)

| # | Você faz | O agente / script faz | Resultado |
|---|---|---|---|
| 1 | Extrai `ai-game-framework-v1.0.zip` numa pasta e coloca a Ficha `ficha.md` nela | — | Template em `modo: STARTUP` |
| 2 | Abre o Claude Code na pasta e digita `/startup ficha.md` | Lê `STARTUP.md` + `STARTUP-FICHA.md`; roda `python tools/startup.py ficha ficha.md` | Respostas mapeadas, nível pela Ficha, **bloqueios** e **pendências** |
| 3 | Responde **só os bloqueios** (uma rodada) | Confere coerência (prazo × escopo, engine × plataforma) | Bloqueios resolvidos ou liberados por escrito |
| 4 | Lê o **diagnóstico** e responde "aprovado" | Mostra nível da Ficha × calculado, arquivos, premissas | Autorização humana |
| 5 | — | `startup.py aplicar --nivel <N> --nome game-<nome> --ficha ficha.md` | Estrutura do nível; `MODO.md` em PLANEJAMENTO, `ciclo: build-0`; Ficha em `ARTEFATO/_logs/discovery/`; pendências em `pendencias-startup.md`; **ciclo build-0 aberto com 3 metas da seção C** |
| 6 | Revisa o pré-preenchimento | Preenche o SOURCE pelo mapa Ficha → SOURCE, um arquivo por vez, com origem `ficha §X` | SOURCE inicial |
| 7 | Escolhe o equipamento | Rodada `equipar-projeto`: pesquisa MCP/skills **da engine da Ficha** + catálogo (`EQUIPAMENTO.md`) | Itens escolhidos instalados no escopo do projeto |
| 8 | — | `startup.py concluir` | Pasta renomeada para `game-<nome>` |
| 9 | Reabre o Claude Code na pasta nova | Hooks passam a valer (resumo no início, guarda) | Pronto para o build 0 |

**Campos da Ficha que o jogo usa** (o startup procura pelo nome do campo):

| Campo | Seção | Bloqueia? |
|---|---|---|
| Tipo de projeto | §A | **sim** |
| Nome provisório | §A | **sim** |
| Nome do repositório | §A | **sim** |
| Pitch em 1 frase | §A | **sim** |
| Objetivo do projeto | §A | não |
| Público principal | §G | não |
| Prazo e primeiro marco | §I | não |
| Engine e versão | §F | **sim** |
| Plataformas | §F | não |
| Gênero e perspectiva | §B | não |
| Fora do MVP | §I | não |
| Regras inegociáveis | §M | não |
| Métrica de sucesso | §I | não |
| Aprovadores | §A | não |
| Fantasia do jogador | §B | não |
| Loop de 30 segundos | §C | não |
| Jogos de referência | §B | não |

Também bloqueiam: Ficha não congelada (v1.0), decisão do Gate diferente de Go / Go com condições, pontuação C1 a C5 incompleta. Para o build 0, o startup lê ainda: **loop de 30 segundos** e **ação principal do jogador** (§C).

**Pontuação (nível):**

| # | Pergunta | 0 | 1 | 2 |
|---|---|---|---|---|
| C1 | Duração e escopo | Jam ou protótipo, até 2 semanas | Jogo curto, 1 a 3 meses | Mais de 3 meses ou conteúdo extenso |
| C2 | Sistemas e conteúdo | 1 mecânica central e poucas fases | Vários sistemas (economia, loot, progressão) | Muitos sistemas, meta-progressão ou conteúdo procedural grande |
| C3 | Online | Nenhum | Ranking ou leaderboard simples | Co-op, multiplayer ou servidor próprio |
| C4 | Publicação e monetização | Grátis (ex.: itch.io) | Premium em loja (Steam, mobile) | Free-to-play, compras no app ou várias plataformas |
| C5 | Equipe | 1 pessoa + IA | 2 a 3 pessoas | 4 ou mais, ou papéis separados (arte, áudio, design) |

Faixas: 0 a 3 Simples · 4 a 7 Médio · 8 a 10 Complexo; pisos e "três respostas 2 = Complexo" valem como no `NIVEIS.md`.

## 4. Passo a passo — startup do pipeline de arte

Faça depois do jogo, quando houver produção de arte (pode ficar para o build 1).

| # | Você faz | O agente / script faz | Resultado |
|---|---|---|---|
| 1 | Extrai `ai-art-pipeline-v1.0.zip`, coloca a **mesma** Ficha | — | Template em STARTUP |
| 2 | `/startup ficha.md` | `startup.py ficha`: lê a **seção E** e o nome do jogo | Bloqueia só se nome do jogo ou direção visual estiverem vazios |
| 3 | Aprova o diagnóstico | `aplicar --nome art-<nome> --ficha ficha.md` | Estrutura; Ficha guardada; **lista de assets** iniciada pela contagem da §E (`03-producao/lista-de-assets.csv`) |
| 4 | Confirma direção | Pré-preenche `art-bible.md` (3 palavras, paleta), `convencoes-de-assets.md` (resolução, formato), `contrato-com-o-jogo.md` (nome do repo do jogo) | Núcleo da arte |
| 5 | Escolhe equipamento | Pesquisa a integração da **ferramenta de produção** (ex.: Aseprite CLI, Blender em modo background, gerador com API) e licenças | Ferramenta registrada |
| 6 | — | `concluir` | Pasta `art-<nome>` |

**Campos da Ficha que a arte usa:**

| Campo | Seção | Bloqueia? |
|---|---|---|
| Nome do jogo | §A | **sim** |
| Direção visual | §E | **sim** |
| Paleta | §E | não |
| Resolução e tile/sprite | §E | não |
| Quem produz arte e áudio | §E | não |
| Contagem de assets | §E | não |
| Licenças de assets externos | §E | não |

## 5. Estrutura do projeto do jogo

```
game-<nome>/
├── AGENTS.md · CLAUDE.md · MODO.md        → regras do agente (lidas toda sessão; curtas)
├── PROCESSO.md · NIVEIS.md · EQUIPAMENTO.md · PROMPTS-PLANEJAMENTO.md · NOMENCLATURA.md   → humanos
├── SOURCE/                                → núcleo + camada viva (tabela abaixo)
├── ARTEFATO/
│   ├── jogo/                              → projeto da engine
│   ├── ciclos/build-N/                    → CICLO.md, pedidos-arte.csv, playtest.md, linear-build-N.csv
│   ├── arte/importados/build-N/           → entregas do repo de arte + manifesto
│   ├── arte/manifesto-de-assets.csv       → todo asset (origem + licença)
│   ├── _logs/                             → estado-da-build, bugs-conhecidos, changelogs, sessoes, discovery/
│   ├── _propostas-source/                 → mudanças de núcleo pedidas durante a produção
│   └── _rascunhos/                        → greybox e testes descartáveis
├── .claude/  agents/ (designer, dev, revisor, produtor) · commands/ · skills/ · settings.json (hooks)
├── tools/    startup.py (só no template) · ciclo.py · contexto.py · conformidade.py · cobertura.py · nivel.py
└── .github/workflows/verificar-nivel.yml  → CI: nível, cobertura (informativa), proteção do núcleo
```

**SOURCE por nível** (SIMPLES: 18 · MEDIO: 35 · COMPLEXO: 39 arquivos obrigatórios). ✅ obrigatório · ➖ opcional · — não existe.

| Arquivo | 🟢 Simples | 🟡 Médio | 🔴 Complexo | Camada |
|---|:-:|:-:|:-:|---|
| `00-conceito/game-concept.md` | ✅ | ✅ | ✅ | núcleo |
| `00-conceito/pilares-e-experiencia.md` | — | ✅ | ✅ | núcleo |
| `00-conceito/publico-e-mercado.md` | — | ➖ | ➖ | núcleo |
| `01-design/controles-e-ux.md` | — | ✅ | ✅ | núcleo |
| `01-design/core-loop.md` | ✅ | ✅ | ✅ | núcleo |
| `01-design/mecanicas.md` | ✅ | ✅ | ✅ | núcleo |
| `01-design/narrativa-e-personagens.md` | — | ➖ | ➖ | núcleo |
| `01-design/niveis-e-mundo.md` | — | ✅ | ✅ | núcleo |
| `01-design/progressao-e-economia.md` | — | ✅ | ✅ | núcleo |
| `02-direcao-arte-audio/art-bible.md` | — | ✅ | ✅ | núcleo |
| `02-direcao-arte-audio/convencoes-de-assets.md` | — | ✅ | ✅ | núcleo |
| `02-direcao-arte-audio/direcao-de-audio.md` | — | ➖ | ➖ | núcleo |
| `02-direcao-arte-audio/ui-style-guide.md` | — | ➖ | ➖ | núcleo |
| `03-tecnico/arquitetura-de-codigo.md` | ✅ | ✅ | ✅ | núcleo |
| `03-tecnico/contrato-de-eventos.md` | ✅ | ✅ | ✅ | núcleo |
| `03-tecnico/engine-e-stack.md` | ✅ | ✅ | ✅ | núcleo |
| `03-tecnico/mapa-cenas-nodos.md` | ✅ | ✅ | ✅ | núcleo |
| `03-tecnico/multiplayer-e-rede.md` | — | ➖ | ➖ | núcleo |
| `03-tecnico/performance-e-plataformas.md` | — | ✅ | ✅ | núcleo |
| `03-tecnico/pipeline-de-build.md` | — | ✅ | ✅ | núcleo |
| `04-dados-de-design/README.md` | — | ✅ | ✅ | **viva** |
| `04-dados-de-design/entidades.json` | ✅ | ✅ | ✅ | **viva** |
| `04-dados-de-design/habilidades.csv` | — | ✅ | ✅ | **viva** |
| `04-dados-de-design/inimigos.csv` | — | ✅ | ✅ | **viva** |
| `05-agentes/guardrails.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/papeis-e-fluxo.md` | — | ➖ | ➖ | núcleo |
| `05-agentes/skills/conduzir-playtest.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/skills/corrigir-bug.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/skills/criar-conteudo-narrativo.md` | — | ➖ | ➖ | núcleo |
| `05-agentes/skills/gerar-asset-brief.md` | — | ➖ | ➖ | núcleo |
| `05-agentes/skills/implementar-feature.md` | — | ✅ | ✅ | núcleo |
| `05-agentes/skills/juice-e-feel.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/skills/projetar-mecanica.md` | — | ✅ | ✅ | núcleo |
| `05-agentes/skills/prototipar-greybox.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/skills/revisar-entrega.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/skills/rodar-build.md` | ✅ | ✅ | ✅ | núcleo |
| `05-agentes/skills/trabalhar-issue.md` | ✅ | ✅ | ✅ | núcleo |
| `06-qualidade/checklist-revisao.md` | — | ✅ | ✅ | núcleo |
| `06-qualidade/definicao-de-pronto.md` | ✅ | ✅ | ✅ | núcleo |
| `06-qualidade/playtest-e-balanceamento.md` | — | ✅ | ✅ | núcleo |
| `07-producao/escopo-mvp.md` | — | ✅ | ✅ | núcleo |
| `07-producao/roadmap-e-marcos.md` | — | — | ✅ | núcleo |
| `08-referencias/exemplos-de-saida/exemplo-gdd-feature.md` | — | — | ➖ | núcleo |
| `08-referencias/jogos-referencia.md` | — | — | ✅ | núcleo |
| `08-referencias/templates/template-asset-brief.md` | — | — | ✅ | núcleo |
| `08-referencias/templates/template-gdd-feature.md` | — | — | ✅ | núcleo |
| `09-decisoes/ADR-000-modelo.md` | — | ✅ | ✅ | núcleo |
| `09-decisoes/ADR-001-exemplo.md` | — | — | ➖ | núcleo |
| `contexto-master.md` | ✅ | ✅ | ✅ | núcleo |

**IDs do SOURCE** (referência das metas; cobertura **não** é obrigatória no jogo):

| Prefixo | O que identifica | Onde |
|---|---|---|
| `MEC-nn` | Mecânica | `01-design/mecanicas.md` |
| `EVT-nn` | Evento ou sinal | `03-tecnico/contrato-de-eventos.md` |
| `NIV-nn` | Nível, fase ou bioma | `01-design/niveis-e-mundo.md` |
| `ECO-nn` | Recurso ou sistema de economia | `01-design/progressao-e-economia.md` |
| `UX-nn` | Ação de controle ou elemento de UX | `01-design/controles-e-ux.md` |

### Núcleo × camada viva
| | Núcleo | Camada viva (`SOURCE/04-dados-de-design/`) |
|---|---|---|
| Conteúdo | Conceito, pilares, mecânicas (regras sem números), contrato de eventos, arquitetura, cenas, art bible, guardrails, qualidade | Números, curvas, entidades, habilidades, inimigos (CSV/JSON) |
| Muda quando | Só na **abertura** do ciclo (`modo: PLANEJAMENTO`) | **A qualquer momento**, inclusive no playtest |
| Proteção | Hook `guarda` bloqueia em EXECUÇÃO; CI bloqueia PR em EXECUÇÃO | Liberada; exige linha em "Decisões durante o ciclo" (`CICLO.md`) e no `changelog-source.md` |
| Mudança desejada em EXECUÇÃO | Proposta em `ARTEFATO/_propostas-source/` | Edição direta |

## 6. Estrutura do pipeline de arte

```
art-<nome>/
├── AGENTS.md · CLAUDE.md · MODO.md · PROCESSO.md (fluxo de arte) · EQUIPAMENTO.md
├── SOURCE/   00-direcao/ · 01-pipeline/ · 02-agentes/ · 03-producao/ (camada viva) · 04-qualidade/ · 05-decisoes/
├── ARTEFATO/ pedidos/build-N.csv · briefs/<pedido>.md · producao/ (+ manifesto) · entregas/build-N/ · _logs/ · _propostas-source/
├── .claude/  agents/ (diretor-assistente, gerador, produtor) · commands/ (/pedidos, /brief, /produzir, /entregar)
└── tools/    conformidade.py · contexto.py · cobertura.py · nivel.py
```

**SOURCE por nível** (SIMPLES: 12 · MEDIO: 16 · COMPLEXO: 19 arquivos obrigatórios):

| Arquivo | 🟢 Simples | 🟡 Médio | 🔴 Complexo | Camada |
|---|:-:|:-:|:-:|---|
| `00-direcao/art-bible.md` | ✅ | ✅ | ✅ | núcleo |
| `00-direcao/personagens-e-model-sheets.md` | — | — | ✅ | núcleo |
| `00-direcao/referencias-visuais.md` | — | ✅ | ✅ | núcleo |
| `00-direcao/ui-style-guide.md` | — | — | ✅ | núcleo |
| `01-pipeline/animacao.md` | — | — | ✅ | núcleo |
| `01-pipeline/audio.md` | — | ➖ | ➖ | núcleo |
| `01-pipeline/contrato-com-o-jogo.md` | ✅ | ✅ | ✅ | núcleo |
| `01-pipeline/convencoes-de-assets.md` | ✅ | ✅ | ✅ | núcleo |
| `01-pipeline/ferramentas-e-geracao.md` | — | ✅ | ✅ | núcleo |
| `02-agentes/guardrails.md` | ✅ | ✅ | ✅ | núcleo |
| `02-agentes/skills/conferir-e-entregar.md` | ✅ | ✅ | ✅ | núcleo |
| `02-agentes/skills/escrever-brief.md` | ✅ | ✅ | ✅ | núcleo |
| `02-agentes/skills/produzir-asset.md` | ✅ | ✅ | ✅ | núcleo |
| `02-agentes/skills/revisar-entrega.md` | ✅ | ✅ | ✅ | núcleo |
| `02-agentes/skills/trabalhar-issue.md` | ✅ | ✅ | ✅ | núcleo |
| `03-producao/lista-de-assets.csv` | ✅ | ✅ | ✅ | **viva** |
| `04-qualidade/checklist-revisao.md` | — | ✅ | ✅ | núcleo |
| `04-qualidade/definicao-de-pronto.md` | ✅ | ✅ | ✅ | núcleo |
| `05-decisoes/ADR-000-modelo.md` | — | ✅ | ✅ | núcleo |
| `contexto-master.md` | ✅ | ✅ | ✅ | núcleo |

| Prefixo | O que identifica | Onde |
|---|---|---|
| `EST-nn` | Regra de estilo | `00-direcao/art-bible.md` |
| `CAT-nn` | Categoria de asset | `01-pipeline/convencoes-de-assets.md` |

## 6.1 Revisor padrão e história (vale em todo ciclo)

**Revisor ao fim de toda etapa.** O subagente `revisor` (modelo leve) tem um checklist por etapa e registra o veredito:

| Repo | Etapas revisadas | Registro | Trava |
|---|---|---|---|
| jogo | abertura, historia, meta, build, playtest, fechamento | `ciclo.py revisao <etapa> ok\|ajustar` no `CICLO.md` | `fechar` exige abertura e playtest `ok` |
| arte | moodbook, opcoes, pedidos, brief, core, variacoes, entrega | `ARTEFATO/_logs/revisoes.md` | checklist do processo |

**História.** `00-conceito/historia-e-lore.md` (`LOR`), `01-design/narrativa-e-personagens.md` (`PER`) e `roteiro-e-missoes.md` (`MIS`) pautam arte e features. A cada abertura, `/historia` propõe o incremento que as metas pedem; só o diretor torna canon; os IDs vão nos Refs das metas e dos pedidos de arte. Detalhes e documento por documento: **doc 24**.

## 7. Passo a passo — o ciclo de build (jogo)

Ciclo padrão de **7 dias**. O build 0 segue o mesmo roteiro, já aberto pelo startup.

### Dia 1 · Abrir o ciclo (automático a partir do objetivo)
| # | Você faz | Agente / script (sem pedir confirmação a cada passo) | Arquivos |
|---|---|---|---|
| 1 | No `MODO.md`: `ciclo: build-N` e `modo: PLANEJAMENTO` (+ linha no histórico) | — | `MODO.md` |
| 2 | `/ciclo-abrir N "objetivo da build"` | **produtor** roda `ciclo.py abrir`; lê o fechamento anterior e as propostas | `ARTEFATO/ciclos/build-N/` |
| 3 | — | **designer** gera de 3 a 7 **metas jogáveis** a partir do objetivo, das reprovadas e dos Refs e cria cada uma (`ciclo.py meta`) | `CICLO.md` |
| 4 | — | Um **pedido de arte por asset core** para metas `arte`/`ambos` (`ciclo.py pedido-arte`) | `pedidos-arte.csv` |
| 5 | — | **Linear** (`python tools/linear.py sincronizar`, com `LINEAR_API_KEY`): cria o projeto `<projeto> · build N`, os **5 marcos** do ciclo (Abertura, Produção, Build candidata, Playtest, Fechamento, cada um com checklist e data) e **uma issue por meta** com o passo a passo de código e, se houver arte, o **processo de design**. Sem chave: `ciclo.py linear-csv` | `linear.json` (mapa meta → issue) |
| 6 | Revisa no Linear: corta ou ajusta metas (`/opcoes` e `/desafiar` ajudam) | Lista as mudanças de núcleo que o objetivo exige, **sem aplicar** | — |
| 7 | Aprova as mudanças de núcleo | **designer** aplica, com log | `SOURCE/` (núcleo) |
| 8 | Muda `modo: EXECUCAO` (no build 0, com os 9 obrigatórios sem `<...>`) | — | `MODO.md` |

Os marcos e os checklists das issues são o **roteiro do humano**: conferir o processo é ir marcando-os. Rodar `linear.py sincronizar` de novo (no playtest e no fechamento, os comandos já fazem isso) atualiza status e descrição sem duplicar.

### Dias 1 a 5 · Produção (uma meta por vez)
| # | Você faz | Agente / script |
|---|---|---|
| 1 | `/meta M<N>-02` | **dev** marca `em-andamento`, lê só os Refs (`contexto.py refs`), planeja em 3 a 6 linhas, implementa o menor recorte jogável |
| 2 | — | Skill `rodar-build`: engine headless; registra em `estado-da-build.md` com `build-N`; build quebrada = corrige só o que quebrou |
| 3 | — | Precisa de número novo? edita a **camada viva** com registro. Precisa mudar regra do núcleo? grava **proposta** |
| 4 | — | Precisa de arte? `pedido-arte` + **placeholder** marcado no manifesto |
| 5 | Lê o relatório curto | **revisor** (modelo leve) confere o diff: critério, número fixo no código, eventos, manifesto, escopo → `REVISÃO: ok/ajustar` |
| 6 | Ajusta ou segue | **Freio:** 2 tentativas no mesmo erro, depois diagnóstico |
| 7 | Fim do dia: `/fechar` | Nota de passagem em `ARTEFATO/_logs/sessoes.md` (a próxima sessão começa por ela) |

A meta **não** é marcada como feita pelo agente: isso acontece no playtest.

### Dia 5 · Build candidata
`/build`: roda a build, confere `ARTEFATO/arte/importados/build-N/` com `conformidade.py`, mostra metas ainda não jogáveis (`ciclo.py status`).

### Dia 6 · Playtest (humano)
| # | Você faz | Agente |
|---|---|---|
| 1 | `/playtest` | Confirma que a build roda; gera o roteiro (`ciclo.py roteiro`) |
| 2 | Joga sem explicação prévia | — |
| 3 | Responde por meta: funcionou? o que sentiu? o que mudaria? + impressão geral | Registra **com as suas palavras** em `playtest.md` |
| 4 | Decide cada meta | `ciclo.py marcar <meta> feita|reprovada|cortada --nota ...` |
| 5 | Ajuste fino combinado (números) | Aplica na camada viva com registro |

### Dia 7 · Fechar
`/ciclo-fechar`: **produtor** roda `ciclo.py fechar`. Só fecha se: toda meta tem decisão; `playtest.md` tem quem jogou; `estado-da-build.md` registra a build-N rodando; todo pedido de arte está `entregue` ou `cortado`. Escreve o fechamento no `CICLO.md`, gera o CSV do Linear e sugere `git tag build-N`. Você muda `ciclo: build-(N+1)` e `modo: PLANEJAMENTO`.

## 7.9 Primeira milestone da arte: direção de arte

Depois do startup da arte e **antes de qualquer pedido**:

| # | Você faz | Agente / script | Saída |
|---|---|---|---|
| 1 | Coloca imagens (Pinterest, jogos, paletas) em `ARTEFATO/direcao/referencias/<categoria>/` | `/direcao` → `direcao.py referencias` cataloga; vocês anotam fonte, o que pegar e o que evitar | `referencias.csv` |
| 2 | Comenta o rumo | **diretor-assistente** lê as imagens, `direcao.py paleta` extrai cores, preenche o moodbook (pré-preenchido pela Ficha) | `moodbook.md` |
| 3 | Fornece chaves/contas das ferramentas | Uma amostra por ferramenta; `direcao.py ferramenta <nome> ok\|falhou` | `testes-de-ferramenta/` |
| 4 | Dirige as amostras | `direcao.py opcao A/B/C`; **gerador** produz personagem, cenário e item por opção, com ficha de estilo; `conferir` + revisor | `opcoes/opcao-X/` |
| 5 | **Escolhe** (ou pede ajuste/mistura) | `direcao.py escolher <X> --por <nome>`: amostras viram **bases (core)**; art bible, categorias e fluxo atualizados | `direcao.json`, manifesto |
| 6 | `modo: EXECUCAO` | Liberados `/pedidos`, `/produzir`, `/entregar` | Produção |

Bloqueios: os três comandos rodam `direcao.py exigir`; `conformidade.py --entrega` recusa sem direção aprovada. Linear: `direcao.py linear` (projeto com 5 issues). O jogo segue com placeholders até lá.

## 8. Fluxo de produção da arte: core e variações

**Toda arte é criada com um humano junto.** Cada asset tem um **core**, a versão de referência que define identidade, silhueta, proporção, paleta e materiais, e **só um humano aprova** (`/aprovar`). **Variações** (animações, direções, poses, estados, recolors, LODs, skins) nascem do core aprovado e **não** precisam de aprovação individual: o estilo vem do core e é conferido pela conformidade, com amostragem do diretor de arte. Variação que muda identidade vira **novo core**.

O fluxo é escolhido no **startup do pipeline de arte** (pergunta "Tipo de arte") e fica em `SOURCE/01-pipeline/fluxo-de-producao.md`:

| Tipo | Etapas antes do core | Core (aprovação humana) | Variações (sem aprovação individual) | Checagem automática |
|---|---|---|---|---|
| **A · Pixel art 2D** | 2-3 silhuetas no tamanho final | Quadro principal com a paleta do core | Quadros de animação, direções, estados, recolors | tamanho, nome, manifesto **e só cores do core** (`--paleta-do-core`) |
| **B · 2D ilustrado/vetorial** | 3-5 thumbnails | Arte final de referência (traço, cores, luz) | Poses, expressões, cortes de UI, partes para rig | tamanho, nome, manifesto, ligação ao core |
| **C · 3D** | Blockout em escala | Modelo base + materiais de referência | LODs, skins, recolors de material, animações no rig | formato, nome, manifesto, ligação ao core |

**Manifesto:** `tipo` (`core` ou `variacao`), `core_de` (id do core), `status` (core: `rascunho` → `aprovado`; variação: `rascunho` → `pronto`), `aprovado_por` (nome do humano, só no core). `conformidade.py --entrega` recusa core sem aprovação humana e variação de core não aprovado.

## 8.1 Passo a passo — a trilha de arte dentro do ciclo

| Dia | Jogo (`game-`) | Arte (`art-`) |
|---|---|---|
| 1 | Designer abre pedidos (`ciclo.py pedido-arte`) | `/pedidos`: **produtor** copia `pedidos-arte.csv` para `ARTEFATO/pedidos/build-N.csv`, atualiza a lista de assets e propõe a ordem |
| 1-2 | — | `/brief A<N>-01`: **diretor-assistente** escreve o brief (≤ 12 linhas) com `CAT` e `EST`; diretor de arte aprova |
| 2 | Usa placeholders | `/produzir A<N>-01` (**core**): o **gerador** mostra 2-3 opções da etapa inicial, o humano escolhe e corrige; core salvo com `tipo=core` |
| 2-3 | — | `/aprovar <id>`: **humano** aprova o core (nome registrado em `aprovado_por`) ou pede ajuste |
| 3-4 | — | `/produzir` (variações): gerador ou artista produz a partir do core; `conformidade.py` confere (pixel art: paleta do core); humano revisa uma amostra |
| 4-5 | — | `/entregar N`: **produtor** copia para `entregas/build-N/` + manifesto; `conformidade.py --entrega` obrigatória; atrasado = placeholder |
| 5 | **dev** copia para `ARTEFATO/arte/importados/build-N/`, roda `conformidade.py checar`, marca os pedidos `entregue` no `pedidos-arte.csv` | — |
| 6 | Playtest inclui a arte na build | Diretor de arte anota retrabalho como pedido do próximo ciclo |

**Conformidade (`tools/conformidade.py checar <pasta>`):** nome `prefixo_nome_vNN` (prefixos spr, ui, bg, fx, sfx, mus, mdl, anm, ico, tex); arquivo no manifesto; `origem` e `licenca` preenchidos; asset de IA com prompt; PNG com o tamanho do manifesto (ou múltiplo de `--tamanho-base`); arquivo listado e não entregue.

## 9. Referência das ferramentas

| Comando | Faz | Escreve em |
|---|---|---|
| `python tools/ciclo.py abrir N --objetivo "..." [--dias 7] [--diretor nome]` | Cria `ARTEFATO/ciclos/build-N/` | `ciclos/` |
| `ciclo.py meta "critério jogável" --refs MEC-01 --trilha codigo\|arte\|ambos [--dono]` | Nova meta `M<N>-<nn>` | `CICLO.md` |
| `ciclo.py marcar M<N>-<nn> pendente\|em-andamento\|aguardando-review\|feita\|cortada\|reprovada [--nota]` | Muda status | `CICLO.md` |
| `ciclo.py pedido-arte M<N>-<nn> "descrição" [--categoria CAT-nn] [--tamanho 64x64]` | Pedido `A<N>-<nn>` | `pedidos-arte.csv` |
| `ciclo.py status` · `roteiro` · `fechar` · `linear-csv` | Resumo · roteiro de playtest · fechamento com checagem · CSV para o Linear | `ciclos/` |
| `python tools/contexto.py resumo` · `mapa` · `refs ID...` · `orcamento` · `sessao "..."` · `guarda` | Estado barato · mapa · trecho dos IDs · tokens por arquivo · nota de passagem · hook | `_logs/sessoes.md` |
| `python tools/conformidade.py checar <pasta> [--manifesto csv] [--tamanho-base N] [--entrega] [--paleta-do-core]` | Conformidade: nome, tamanho, manifesto, licença; `--entrega` exige core aprovado por humano; `--paleta-do-core` confere cores das variações de pixel art | — |
| `python tools/linear.py teste` · `sincronizar [--build N] [--simular]` | Cria/atualiza no Linear o projeto da build, os 5 marcos e uma issue por meta com checklist (`LINEAR_API_KEY`, `LINEAR_TEAM_KEY`) | `build-N/linear.json` |
| `python tools/startup.py ficha · aplicar · concluir · status · checar` | Startup | estrutura |
| `python tools/nivel.py verificar · promover · podar · proteger` | Nível, placeholders (gate por build) e proteção do núcleo no CI | — |
| `python tools/cobertura.py ids · proximo TIPO · matriz` | IDs do SOURCE (informativo no jogo) | `_logs/matriz-cobertura.md` |

## 10. Agentes, comandos, skills e hooks

**Subagentes** (`.claude/agents/`, modelo fixo para todos):

| Repo | Agente | Modelo | Papel | Pode editar |
|---|---|---|---|---|
| jogo | designer | sonnet | metas, camada viva, propostas de núcleo | núcleo só em PLANEJAMENTO; camada viva |
| jogo | dev | sonnet | implementa meta, roda build | `ARTEFATO/` |
| jogo | revisor | haiku | confere diff antes do humano | nada |
| jogo | produtor | haiku | ciclo, roteiro, pedidos, CSV | `ARTEFATO/ciclos/`, logs |
| arte | diretor-assistente | sonnet | briefs, conflitos de estilo | `ARTEFATO/briefs/` |
| arte | gerador | sonnet | produz asset | `ARTEFATO/producao/` |
| arte | produtor | haiku | pedidos, conformidade, entrega | `pedidos/`, `entregas/` |

**Comandos:** arte `/direcao` · jogo `/historia`, `/ciclo-abrir`, `/meta`, `/build`, `/playtest`, `/ciclo-fechar` · arte `/pedidos`, `/brief`, `/produzir`, `/aprovar`, `/entregar` · ambos `/desafiar`, `/opcoes`, `/status`, `/fechar`, `/manter-contexto`, `/equipar`, `/issue`, `/startup`.

**Skills do SOURCE (jogo):** trabalhar-issue (trabalhar meta), rodar-build, conduzir-playtest, prototipar-greybox, juice-e-feel, corrigir-bug, revisar-entrega (+ projetar-mecanica e implementar-feature no Médio; narrativa e asset brief opcionais). **Arte:** escrever-brief, produzir-asset (core e variações), aprovar-core, conferir-e-entregar, revisar-entrega.

**Hooks** (`.claude/settings.json`): `SessionStart` → `contexto.py resumo` (modo, nível, ciclo, metas, pedidos, pendências, última sessão); `PreToolUse` (Edit/Write) → `contexto.py guarda` (núcleo bloqueado em EXECUÇÃO; `MODO.md`, `AGENTS.md`, `CLAUDE.md`, `niveis.json`, `tools/` sempre).

## 11. Regras e proteções

| Regra | Onde é garantida |
|---|---|
| Só humanos mudam `modo:` e `ciclo:`, decidem meta, aprovam estilo | `AGENTS.md`, hook `guarda` (arquivos de controle), skills |
| Núcleo congelado na produção | hook `guarda` + CI (`nivel.py proteger`, ignora a camada viva) |
| Build roda ao fim de cada meta | skill `rodar-build` + `ciclo.py fechar` exige registro |
| Nenhum número de balanceamento no código | `AGENTS.md` + subagente revisor |
| Asset com origem e licença | `conformidade.py` nos dois repositórios |
| Freio de 2 tentativas | `AGENTS.md` e todos os subagentes |
| Modelo adequado | `model:` de cada subagente |

## 12. Economia de tokens: o que cada sessão lê

| Leitura | Quando | Custo aproximado |
|---|---|---|
| `AGENTS.md` + `MODO.md` + resumo do hook | toda sessão | ~2 mil tokens |
| Mapa (`contexto.py mapa`) | ao escolher o que ler | algumas centenas |
| Refs da meta (`contexto.py refs`) | por meta | só as linhas dos IDs |
| Guias, `PROCESSO.md`, Ficha, `EQUIPAMENTO.md` | nunca, sem pedido | 0 |
| Rotina (status, roteiro, fechamento, CSV, conformidade) | scripts | 0 |
| Revisão e rotina de ciclo | subagentes haiku | baixo |

Meça com `python tools/contexto.py orcamento`; enxugue com `/manter-contexto`.

## 13. Linear (resumo)
1 projeto por build (`<slug> · build N`) com 5 marcos do ciclo e issues = metas (3 a 7), criados pela API no `/ciclo-abrir` (`tools/linear.py`; sem chave, `ciclo.py linear-csv`). Configure `LINEAR_API_KEY` e `LINEAR_TEAM_KEY` como variáveis de ambiente, nunca no repositório. Pedidos de arte como sub-issues (label `trilha:arte`) ou só no CSV. Detalhes: docs **05** (processo), **06** (setup), **07** (templates), **08** (template de projeto).

## 14. Níveis e promoção
Jogo: Simples para jam e protótipo; Médio para jogo curto com economia e loja; Complexo para online, F2P e conteúdo extenso. Arte: pelo volume, tipos, quem produz, exigência de estilo e licenças. Promover: `python tools/nivel.py promover --nivel MEDIO --origem <zip do template>` (copia os arquivos novos), voltar a `modo: PLANEJAMENTO` na abertura do próximo ciclo e preencher os arquivos novos.

## 15. Problemas comuns
| Sintoma | Causa | Solução |
|---|---|---|
| `ciclo.py` diz "MODO.md sem ciclo: build-N" | campo `ciclo:` com outro valor | corrigir para `build-N` |
| Agente não consegue editar `04-dados-de-design/` | arquivo fora da camada viva ou modo inválido | conferir `camada_viva` no `niveis.json` e o `modo:` |
| `fechar` não fecha | meta sem decisão, playtest sem quem jogou, build não registrada, pedido aberto | resolver a lista que o comando mostra |
| Hooks não rodam | Python não está no PATH como `python` | trocar o comando no `.claude/settings.json` |
| Startup bloqueia a Ficha | campo renomeado, Ficha não congelada, sem Go | manter os nomes do modelo (doc 12); congelar; Gate |
| Conformidade reprova asset bom | nome fora do padrão ou tamanho divergente do manifesto | renomear `prefixo_nome_vNN`; ajustar largura/altura no manifesto |

## 16. Limitações conhecidas e pontos de extensão (para sugerir melhorias)

| # | Hoje | Ideia de evolução | Onde mexer na factory |
|---|---|---|---|
| 1 | Linear pela API cria e atualiza projeto, marcos e issues; o caminho volta (status mudado no Linear) **não** é lido | ler o status do Linear no `sincronizar` e propor `ciclo.py marcar` | `comum/linear.py` |
| 2 | Entrega da arte copiada **à mão** para o jogo | script `importar` (copia, roda conformidade, marca pedidos) ou submódulo | `comum/ciclo.py` |
| 3 | Build 0 com 3 metas fixas a partir da §C | gerar metas também a partir das mecânicas (§C) e do escopo do MVP (§I) | `config` → `build0` |
| 4 | Conformidade confere PNG (tamanho, paleta do core em pixel art) e a ligação core → variação; 2D ilustrado e 3D só por manifesto | similaridade de cor para 2D ilustrado; contagem de polígonos e escala em glTF; áudio | `comum/conformidade.py` |
| 5 | Playtest registrado em texto | formulário (Linear ou página) e métricas automáticas da build | `conduzir-playtest.md` |
| 6 | Sem medição de tokens por meta | coluna de custo no `CICLO.md` (via `/cost` ou statusline) | `ciclo.py`, skill |
| 7 | Revisor não roda sozinho | hook ao fim de `/meta` chamando o revisor | `bases/.../commands/meta.md` |
| 8 | Revisão é registrada por quem chama o subagente (nada impede registrar sem revisar) | hook que chama o revisor ou assinatura da saída dele | comandos / `ciclo.py` |
| 9 | Cobertura por ID só informativa | relatório "IDs nunca tocados por meta" no fechamento | `ciclo.py fechar` |
| 10 | Modo exploração (sem núcleo congelado) não existe | nível "jam" com tudo na camada viva até validar o loop | `config` → `camada_viva` por nível |
