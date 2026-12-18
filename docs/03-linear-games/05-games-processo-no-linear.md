# 05 · Games — Processo no Linear

> Como o time Games usa o Linear com o `ai-game-framework` e o `ai-art-pipeline`: **um projeto por build**, metas como issues, burocracia por script.
> **Série Games:** [04 · Guia avançado](<LINK-LINEAR-GAME>) · [05 · Processo](<LINK-LINEAR-GAMES-PROCESSO>) · [06 · Setup](<LINK-LINEAR-GAMES-SETUP>) · [07 · Templates de issue](<LINK-LINEAR-GAMES-ISSUES>) · [08 · Template de projeto](<LINK-LINEAR-GAMES-PROJETO>) · **Índice:** [00](<LINK-LINEAR-INDICE>)
> Versão: **ai-game-factory v1.0** (27/11/2026) — jogo em ciclos de build semanais.

## 1. Resumo em 1 minuto
1. **1 jogo = 1 Initiative. 1 build (ciclo de 7 dias) = 1 projeto** `<slug> · build N`.
2. **Issues = metas jogáveis** (3 a 7 por build). No `/ciclo-abrir`, o agente gera as metas a partir do **objetivo da build** e `tools/linear.py` cria **sozinho** o projeto, os **5 marcos** do ciclo e uma issue por meta com o **passo a passo** (código + processo de design). Ninguém digita issue.
3. O ciclo: **Abrir → Produção (código | arte) → Build candidata → Playtest → Fechar**.
4. O agente não usa conector do Linear: um **script** (`linear.py sincronizar`) envia o estado do `CICLO.md` para o Linear na abertura, no playtest e no fechamento. O `CICLO.md` é a fonte da verdade.
5. No Linear, pessoas **escolhem, priorizam, aprovam e registram o playtest**.

## 2. Princípios
| Princípio | Na prática |
|---|---|
| A build é a unidade | O projeto do Linear termina quando a build N fecha, com tag `build-N` |
| Meta = resultado jogável | Título descreve o que dá para **jogar** ("o jogador derrota o chefe da fase 1") |
| SOURCE é a verdade | Decisões viram SOURCE (núcleo na abertura, camada viva a qualquer momento) |
| Burocracia por script | Criação e status das issues vêm do `ciclo.py linear-csv` |
| Gosto é humano | Playtest e aprovação de estilo não são delegados |

## 3. Modelo no Linear
| Elemento | Uso |
|---|---|
| Time `Games` (`GAM`) | Statuses, labels e templates comuns |
| Subtime `Games Discovery` (`GDS`) | Discovery (docs 09 a 12); termina na Ficha |
| **Initiative** | O jogo (todas as builds); sem Initiatives: label `produto:<slug>` |
| **Projeto** `<slug> · build N` | Um ciclo de 7 dias; datas = período do `CICLO.md` |
| **Projeto fixo** `<slug> · operação` | Hotfix e suporte entre builds (após lançamento) |
| **Issue** | Uma meta `M<N>-<nn>` |
| **Sub-issue** | Pedido de arte `A<N>-<nn>` da meta (opcional; label `trilha:arte`) |
| **Documento do projeto** | Playtest da build (cópia de `playtest.md`) e fechamento |
| **Update do projeto** | Abertura (objetivo + metas) e fechamento (feitas/reprovadas) |

## 4. Repositórios × Linear
| No repositório | No Linear |
|---|---|
| `game-<nome>` e `art-<nome>` | Initiative `<slug>` (links dos dois repos na descrição) |
| `MODO.md` → `ciclo: build-N`, `modo: PLANEJAMENTO` (abertura) | Projeto `· build N` em **Planned** |
| `modo: EXECUCAO` (produção) | Projeto **In Progress** |
| `ciclo.py fechar` OK + tag `build-N` | Projeto **Completed** |
| Meta `M<N>-<nn>` (`CICLO.md`) | Issue (labels `meta`, `trilha:*`) |
| Status da meta (`ciclo.py marcar`) | Status da issue (tabela da seção 7) |
| `pedidos-arte.csv` | Sub-issues `trilha:arte` (opcional) |
| `playtest.md` | Documento "Playtest" do projeto |
| `_propostas-source/` | Issue **Proposta de núcleo** no Triage (decidida na abertura seguinte) |
| `nivel:` | Label de projeto `nivel:*` |

## 5. Fase 0 — Handoff e Build 0
1. Gate **Go** no Discovery; Ficha congelada e baixada em `.md`.
1b. No repo de arte, logo após o startup: `/direcao` (referências, moodbook, teste das ferramentas, opções, escolha) e `python tools/direcao.py linear`.
2. `/startup ficha.md` no `ai-game-framework` (e no `ai-art-pipeline`, se houver arte). O startup abre o `build-0` com 3 metas tiradas da seção C da Ficha.
3. No repo do jogo: `python tools/ciclo.py linear-csv`.
4. No Linear: crie a Initiative, crie o projeto `<slug> · build 0` e importe o CSV (Settings → Import → CSV; confira o mapeamento de colunas na primeira vez).
5. Projeto de Discovery → **Completed** com os links.

**Build 0 (diferenças):** o ciclo já vem aberto com 3 metas; `/ciclo-abrir 0` não cria metas novas. Para passar a EXECUÇÃO bastam os 9 arquivos do greybox (doc 26). O projeto no Linear é criado pelo `sincronizar`; ligue-o à Initiative e aplique labels e status à mão.

## 6. Ciclo semanal
| Dia | No repositório | No Linear |
|---|---|---|
| 1 · Abrir | `/ciclo-abrir N "objetivo"`: metas, pedidos e sincronização automática | Projeto, marcos e issues **já criados**; o diretor revisa, corta o que não cabe, publica o update de abertura |
| 1-5 · Produção | `/meta`, `/build`, `/fechar` | Ninguém precisa mover nada; quem quiser acompanha pelo `ciclo.py status` (ou reimporta o CSV no meio do ciclo) |
| 6 · Playtest | `/playtest` | Documento "Playtest" do projeto; issues de feedback no Triage |
| 7 · Fechar | `/ciclo-fechar` (sincroniza status), tag `build-N` | Projeto **Completed**; update de fechamento |

## 7. Status da issue (meta)
| Status no Linear | Status no `CICLO.md` | Quem decide |
|---|---|---|
| Triage | `reprovada` (com `review:reprovada`) ou ideia nova | humano no playtest / qualquer pessoa |
| Backlog | — | diretor |
| Planejando | — (manual) | quem detalha |
| Pronta | `pendente` | abertura do ciclo |
| Em execução | `em-andamento` | agente dev (pela ferramenta) |
| Aguardando resposta | — (manual) | quem pegou |
| Aguardando review | `aguardando-review` | build roda e revisor ok |
| Em review | — (manual) | quem testa |
| Concluída | `feita` (`review:aprovada`) | **humano no playtest** |
| Cancelada | `cortada` | diretor |
| Duplicate (do sistema) | — | diretor |

## 7.1 Revisor, história e direção de arte
- **Revisor ao fim de toda etapa** (abertura, história, meta, build, playtest, fechamento), registrado no `CICLO.md`. O ciclo não fecha sem as revisões de abertura e playtest; cada marco do projeto tem o item do revisor.
- **História:** na abertura, `/historia` faz o incremento (LOR, PER, MIS) que as metas pedem; os pedidos de arte citam esses IDs.
- **Direção de arte:** primeira milestone do repo de arte (projeto próprio no Linear). Até a aprovação, o jogo usa placeholders.

## 8. Contrato da meta (pronta para o agente)
- [ ] Título = critério jogável, verificável em 1 minuto de jogo
- [ ] Refs (IDs do SOURCE) que existem; trilha (`codigo`, `arte`, `ambos`)
- [ ] Cabe na build (se não cabe, `/opcoes` para recortar)
- [ ] Arte necessária pedida (ou placeholder aceito)

## 9. Rituais
| Ritual | Quando | Duração | Saída |
|---|---|---|---|
| Abertura | dia 1 | 30 min | metas, pedidos, núcleo aprovado |
| Check rápido | dias 2-4 | 5 min | `ciclo.py status` lido em voz alta |
| Playtest | dia 6 | 30-60 min | `playtest.md` + decisão por meta |
| Fechamento | dia 7 | 15 min | tag, CSV, update |

## 10. Peso do processo por nível
| | Simples (jam, protótipo) | Médio | Complexo |
|---|---|---|---|
| Linear | opcional (só o CSV como registro) | 1 projeto por build | 1 projeto por build + operação |
| Repo de arte | opcional (placeholders) | recomendado | obrigatório |
| Playtest | o próprio time | o time + 1 pessoa de fora | roteiro + pessoas de fora + métricas |

## 11. Problemas comuns
| Problema | Solução |
|---|---|
| Metas viraram tarefas técnicas ("criar classe X") | Reescreva como resultado jogável; tarefa técnica fica dentro da meta |
| Build com 12 metas | Corte para 7; o resto vai para Backlog |
| Playtest pulado | O `fechar` não fecha sem `playtest.md`; marque como meta reprovada se não deu para jogar |
| Status divergente entre Linear e `CICLO.md` | O `CICLO.md` vale; reimporte o CSV |
