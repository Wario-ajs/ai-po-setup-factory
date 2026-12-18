# 13 · SaaS — Processo no Linear

> Como o time SaaS usa o Linear com o setup `ai-saas-template`: do startup à versão v0, e de versão em versão. A gestão no Linear e o SOURCE são **humanos**; o agente trabalha com a issue colada no chat.
> **Setup:** https://github.com/Wario-ajs/ai-saas-template · **Guia do setup:** [03 · ai-saas-template — Guia de uso](<LINK-LINEAR-SAAS>) · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
> **Série:** [14 · SaaS — Setup do Linear](<LINK-LINEAR-SAAS-SETUP>) · [15 · SaaS — Templates de issue](<LINK-LINEAR-SAAS-ISSUES>) · [16 · SaaS — Template de projeto](<LINK-LINEAR-SAAS-PROJETO>)
> Versão do processo: **setup v5.7** (ciclo de versões, trabalho por tarefa; Linear opcional).

> **v5.7 — o Linear é opcional.** A fonte das tarefas passou a ser o `BACKLOG.md` do repositório, entregue em **fatias** com os épicos stack, features e interface, e priorizado pela skill `priorizar-backlog` (doc 03, §0.4). Use este time como **espelho**: uma issue por tarefa `TSK-nnn`, com a chave no título. A sincronização ainda é manual. O processo de ciclos e IDs abaixo continua valendo.

## 1. Resumo em 1 minuto

1. **1 produto = 1 repositório = 1 Initiative no Linear. 1 ciclo (versão) = 1 projeto** `<produto> · vN` (ex.: `saas-agenda-clinica · v0`).
2. Cada ciclo passa por **PLANEJAMENTO → EXECUÇÃO → REVIEW**. Os achados do review abrem o ciclo seguinte. Antes do v0 existe o **STARTUP**, feito no repositório.
3. **O SOURCE é a fonte de verdade; a issue é o prompt.** Você detalha a issue no Linear, cola no agente e ele trabalha só no que a issue pede.
4. **No PLANEJAMENTO**, cada pasta do SOURCE vira um **épico** e cada arquivo vira uma **sub-issue "Planejar SOURCE"**. A issue detalhada é o prompt para o agente editar o arquivo.
5. **Na EXECUÇÃO**, cada item do SOURCE (com **ID**, ex.: `RF-04`) tem pelo menos uma issue de Feature, Alteração, Bug ou Técnico. A issue colada é o prompt para o agente construir em `ARTEFATO/`.
6. **No REVIEW**, uma pessoa valida o sistema issue por issue e marca o resultado (Aprovada, Ressalvas, Reprovada). Cada achado vira uma issue nova.
7. **O agente não acessa o Linear.** Ele devolve um relatório que você cola como comentário. Quem cria, move, aprova e fecha issues é sempre uma pessoa.

## 2. Princípios

| Princípio | Na prática |
|---|---|
| Gestão humana | Status, prioridade, responsáveis e aprovação são decididos por pessoas no Linear. |
| SOURCE é a verdade | Decisão tomada numa issue só vale depois de escrita no SOURCE. A issue fecha; o SOURCE fica. |
| Issue = prompt | A descrição da issue segue um contrato fixo (seção 11) para servir de prompt sem retrabalho. |
| Tudo no SOURCE tem issue | Cada ID do SOURCE aparece no campo **Refs** de pelo menos uma issue. A matriz de cobertura prova isso. |
| Uma mudança por vez | Uma issue = um resultado observável. Issue grande vira sub-issues. |
| Economia de tokens | O agente lê só o mapa do `contexto-master.md` e os **Refs**. Sem conector do Linear no dia a dia. |

## 3. Modelo no Linear

| Elemento do Linear | Uso |
|---|---|
| Time `SaaS` (`SAS`) | Statuses, labels e templates comuns a todos os produtos SaaS |
| **Initiative** | Um produto (todas as versões). Sem Initiatives no plano: label de projeto `produto:<slug>` |
| **Projeto** | Um ciclo: `<slug> · v0`, `<slug> · v1`... |
| **Projeto fixo** | `<slug> · operação`: hotfix e suporte entre ciclos |
| **Milestones** | As fases do ciclo: Planejamento, Execução, Review (doc 16) |
| **Issue-épico** | Uma pasta do SOURCE (label de Área) |
| **Sub-issue** | Um arquivo do SOURCE (planejamento) ou um item com ID (execução) |
| **Documentos do projeto** | Matriz de cobertura (cópia ou link), roteiro de review, relatório de fechamento |
| **Updates do projeto** | Resumo semanal (modelo no doc 16) |

## 4. Repositório × Linear

| No repositório | No Linear |
|---|---|
| Pasta criada no startup (`saas-agenda-clinica`) | Initiative `saas-agenda-clinica` |
| `MODO.md` → `modo: PLANEJAMENTO`, `ciclo: vN` | Projeto `· vN` em **Planned**, label `fase:planejamento` |
| `MODO.md` → `modo: EXECUCAO` | Projeto em **In Progress**, label `fase:execucao` |
| Review (o `MODO.md` continua em `EXECUCAO`) | Projeto em **In Progress**, label `fase:review` |
| Ciclo fechado | Projeto **Completed**, label `fase:fechado` |
| `nivel:` no `MODO.md` | Label de projeto `nivel:simples`, `nivel:medio` ou `nivel:complexo` |
| Pasta do SOURCE | Issue-épico + label de **Área** |
| Arquivo do SOURCE | Sub-issue "Planejar SOURCE" |
| ID do SOURCE (`RF`, `RNF`, `RN`, `API`, `DAD`, `INF`) | Campo **Refs** da issue |
| `ARTEFATO/_logs/matriz-cobertura.md` | Documento "Matriz de cobertura" do projeto (link ou cópia) |
| `ARTEFATO/_propostas-source/` | Issues **Proposta de SOURCE** |
| `ARTEFATO/_logs/changelog-source.md` / `changelog-ia.md` | Relatório do agente colado como comentário |
| Tag `source-vN.M` | Milestone Planejamento concluído |
| Release/tag `vN` | Milestone Review concluído |
| Branch `feat/SAS-123-slug` | Vínculo automático com a issue (integração GitHub) |

### IDs do SOURCE neste setup

| Prefixo | O que identifica | Onde é definido no SOURCE |
|---|---|---|
| `RF-nn` | Requisito funcional | `00-produto/requisitos.md` |
| `RNF-nn` | Requisito não funcional | `00-produto/requisitos.md` |
| `RN-nn` | Regra de negócio | `01-dominio/regras-de-negocio.md` |
| `API-nn` | Endpoint ou webhook | `02-tecnico/contratos-de-api.md` |
| `DAD-nn` | Entidade de dados | `02-tecnico/modelo-de-dados.md` |
| `INF-nn` | Item de infraestrutura e operação | `02-tecnico/infra-e-observabilidade.md` |

Regras: ID na 1ª coluna da tabela ou no título do item; único; nunca reaproveitado. Próximo livre: `python tools/cobertura.py proximo RF`.

## 5. Fase 0 — STARTUP (no repositório)

1. Crie a pasta a partir do setup (`Use this template` ou ZIP), abra o agente e digite `startup` (Claude Code: `/startup`). **Veio do Discovery?** Coloque o `.md` da Ficha congelada na pasta e digite `/startup ficha.md` (v4.2).
2. **Com Ficha:** o agente roda `python tools/startup.py ficha ficha.md`, mostra as respostas já mapeadas e pergunta **só os bloqueios** (Ficha sem Go, não congelada, sem nome válido, sem pontuação, campo obrigatório ❔). Pendências viram `a confirmar`. **Sem Ficha:** responda o formulário (até 2 rodadas).
3. **Aprove o diagnóstico** (com Ficha, ele mostra o nível da Ficha × o calculado). O agente cria a estrutura do nível, guarda a Ficha em `ARTEFATO/_logs/discovery/`, pré-preenche o SOURCE pelo mapa Ficha → SOURCE, cria a matriz, faz a **rodada de equipamento** (você escolhe skills, plugins e MCP para o projeto; registro em `EQUIPAMENTO.md`) e renomeia a pasta. Resultado: `modo: PLANEJAMENTO`, `ciclo: v0`.
4. No Linear: crie a **Initiative** (ou label `produto:`) e o **projeto `· v0`** pelo template do doc 16, com o link da Ficha na descrição.
5. Crie as **issues de kickoff do v0** (doc 16, seção 6): épicos por pasta + sub-issues "Planejar SOURCE" do nível. Em cada uma, cite a seção da Ficha no campo **Fonte do Discovery** (label `origem:discovery`).
6. Feche a issue `Startup: <slug> — estrutura do nível aplicada` com o link de `ARTEFATO/_logs/diagnostico-startup.md`.

## 6. Fase 1 — PLANEJAMENTO

**Objetivo:** escrever a primeira (ou a próxima) versão de cada arquivo do SOURCE, com pesquisa e decisões, até que tudo que será construído tenha ID e issue.

### 6.1 Planejar um arquivo (a issue é o prompt)
1. Abra a sub-issue `Planejar: <arquivo> — ...` e mova para **Planejando**.
2. Preencha a descrição (template **Planejar SOURCE**, doc 15): o que decidir, os dados que você já tem, links de pesquisa (concorrentes, referências) e as perguntas que a IA deve te fazer. Pronta? Mova para **Pronta**.
3. Mova para **Em execução**, cole a issue no agente (`/issue` + issue, ou o prompt **PI**). Ele confere o modo, edita só o arquivo dos Refs, numera os IDs e registra o changelog do SOURCE.
4. A IA pergunta no chat quando falta algo. Responda ali mesmo.
5. Cole o **relatório** do agente como comentário. Mova para **Aguardando review**, revise o diff do arquivo e mova para **Concluída** (ou peça ajustes).
6. Se o relatório sugerir novas issues de execução, crie-as no épico da pasta.

### 6.2 Gerar as issues de execução
1. Com os arquivos planejados, rode o prompt **PL** (doc 15, seção 5). O agente **propõe** a lista: um épico por pasta e sub-issues com Refs (IDs), objetivo, fora do escopo, critérios e como testar.
2. Revise e crie as issues no Linear com os templates (Feature, Técnico...). O agente não cria nada.
3. No repositório: `python tools/cobertura.py matriz`. Copie a chave de cada issue para a coluna **Issue(s)** (ou exporte o CSV do Linear e rode `checar --csv`).

### 6.3 Gate de cobertura (fim do PLANEJAMENTO)
- [ ] Todas as sub-issues "Planejar SOURCE" do ciclo **Concluídas**
- [ ] `python tools/nivel.py verificar` sem erros e `python tools/cobertura.py checar` sem erros (todo ID com issue)
- [ ] Nenhum `< >` nem `a confirmar` nos itens deste ciclo (ou aceito por escrito na issue do Gate)
- [ ] Issues de execução com label `pronta-para-agente` (checklist da seção 11)
- [ ] Commit + tag `source-vN.M`; uma pessoa muda `modo: EXECUCAO` no `MODO.md`
- [ ] Projeto → **In Progress**, label `fase:execucao`; milestone **Planejamento** concluído

## 7. Fase 2 — EXECUÇÃO

**Objetivo:** o agente constrói o sistema em `ARTEFATO/`, uma issue por vez, sem tocar no SOURCE.

1. Pegue a próxima issue da view **Fila do agente** (status **Pronta** + label `pronta-para-agente`). Mova para **Em execução**.
2. Cole a issue no agente. Ele lê só os Refs, constrói, testa e devolve o relatório (feito, arquivos, como testar, critérios, perguntas, commit sugerido).
3. **Pergunta do agente:** responda no chat. Se a resposta muda o que o SOURCE diz, o agente grava a proposta em `ARTEFATO/_propostas-source/` e **você** cria uma issue **Proposta de SOURCE** (Triage). Se a pergunta depender de outra pessoa, mova a issue para **Aguardando resposta** e marque `precisa-decisor`.
4. Cole o relatório como comentário, confira a branch/PR e mova para **Aguardando review**.
5. Atualize a coluna **Status** da matriz (ou deixe para o fechamento do ciclo, com o CSV).

**Regras específicas do time**
- Teste automatizado **obrigatório** em issues com label `risco:*`; o diff dessas issues é revisado por uma pessoa antes do merge.
- Toda consulta respeita o isolamento por tenant; migrações versionadas e compatíveis para trás.
- Segredos só em variáveis de ambiente; nenhum dado pessoal em log.

## 8. Fase 3 — REVIEW (humano)

**Objetivo:** validar o sistema contra o SOURCE, issue por issue, e transformar cada achado em issue.

1. Marque o projeto com `fase:review`. Abra a issue **Review do ciclo** (template no doc 15) e gere o roteiro (prompt **PREV**).
2. Na view **Fila de review**, para cada issue: siga "Como testar", confira o SOURCE dos Refs e aplique **uma** label de resultado:

| Resultado | Label | O que fazer |
|---|---|---|
| Atende | `review:aprovada` | Mover para **Concluída** |
| Atende com detalhes | `review:ressalvas` | **Concluída** + criar issue(s) ligadas (Alteração ou Bug, origem Review) |
| Não atende | `review:reprovada` | Voltar para **Triage**; vai para o próximo ciclo |

3. Achou algo fora de uma issue? Template **Feedback de review** (rápido; cai no Triage).
4. Checklist do review:
   - [ ] Sistema no ambiente de teste (staging) com usuários e dados fictícios
   - [ ] Cada ID da matriz conferido no sistema rodando (RF, RN, API, DAD, INF)
   - [ ] Permissões por papel e isolamento entre tenants (um cliente não vê dados de outro)
   - [ ] Segurança e LGPD: segredos fora do código, exportar e excluir dados do titular
   - [ ] Cobrança no ambiente de teste do provedor; backup e restauração (se `INF` existir)
   - [ ] Issues com label `risco:*` têm teste automatizado e diff revisado por pessoa
5. Atualize a coluna **Review** da matriz e rode `python tools/cobertura.py checar`: nenhum ID sem resultado.
6. **Fechar o ciclo:** release/tag `v{N}`, relatório de fechamento (doc do projeto), projeto **Completed** + `fase:fechado`, update final.

## 9. Fase 4 — Próximo ciclo (volta ao PLANEJAMENTO)

1. **Triagem** do Triage (Feedback de review, Reprovadas, Propostas de SOURCE, Cliente): cada item entra no próximo ciclo, vai para Backlog ou é cancelado.
2. Crie o projeto `<slug> · v(N+1)` pelo template **Evolução** (doc 16) e mova as issues que entram.
3. Uma pessoa muda `modo: PLANEJAMENTO` e `ciclo: v(N+1)` no `MODO.md` (registra no histórico).
4. Rode o prompt **PNEXT**: o agente indica, para cada item, o arquivo e o trecho do SOURCE a mudar. Para cada arquivo afetado, crie uma sub-issue **Planejar SOURCE** (não precisa replanejar o SOURCE inteiro).
5. Alteração, Bug e Feature nova só vão para execução depois que o SOURCE estiver ajustado (status **Planejando** até lá).
6. Repita a seção 6 (gate de cobertura vale para IDs **novos e alterados**; os antigos entram no roteiro de regressão do review).

## 10. Ciclo de vida da issue

```
Triage -> Backlog -> Planejando -> Pronta -> Em execução -> Aguardando review -> Em review -> Concluída
                                                  |                                  |
                                                  v                                  v
                                       Aguardando resposta               review:reprovada -> Triage
```

| Status | Significado | Quem move |
|---|---|---|
| **Triage** | Novo, ainda não avaliado (achado, proposta, pedido) | Qualquer pessoa |
| **Backlog** | Aprovado, fora do ciclo atual | Triagem |
| **Planejando** | Detalhando a issue ou esperando o SOURCE mudar | Responsável |
| **Pronta** | Cumpre o contrato (seção 11); pode ser colada no agente | Responsável |
| **Em execução** | Agente ou pessoa trabalhando | Quem pegou |
| **Aguardando resposta** | Bloqueada por pergunta que depende de alguém | Quem pegou |
| **Aguardando review** | Relatório colado; falta validar | Quem pegou |
| **Em review** | Pessoa validando | Revisor |
| **Concluída** | Validada, com label de resultado | **Só o revisor** |
| **Cancelada / Duplicada** | Fora de escopo ou repetida | Líder do ciclo |

O mesmo fluxo vale para issues de planejamento ("Em execução" = o agente editando o SOURCE) e de execução.

## 11. Contrato da issue, Pronta e Concluída

**Contrato (campos que o agente lê):** Chave · Tipo · **Refs** (IDs e arquivos) · Objetivo · Fora do escopo · Critérios de aceite · Como testar · Skill · Notas para o agente (bloco recolhido `+++`).

### Pronta (label `pronta-para-agente`)
- [ ] Título no padrão (doc 15, seção 2) e 1 label de **Tipo**, 1 de **Área**, 1 de **Origem**
- [ ] Refs com IDs e caminhos que existem; trechos usados sem `< >` nem `a confirmar`
- [ ] Objetivo em 1 a 3 frases e **fora do escopo** dito
- [ ] Critérios de aceite verificáveis (passou ou falhou) e "Como testar"
- [ ] Skill indicada (implementar-endpoint · criar-migracao · escrever-codigo · escrever-documento · revisar-entrega), quando houver
- [ ] Riscos marcados (labels `risco:*`)
- [ ] O tipo combina com o modo do repositório (Planejar SOURCE só em PLANEJAMENTO; construção só em EXECUÇÃO)

### Concluída
- [ ] Relatório do agente colado como comentário
- [ ] Critérios conferidos por uma pessoa e label `review:*` aplicada
- [ ] PR mesclado ou arquivo do SOURCE revisado; logs do `ARTEFATO/_logs/` atualizados
- [ ] Matriz de cobertura atualizada (Status e Review)
- [ ] Sugestões de issues do relatório criadas ou descartadas

## 12. Rastreabilidade

```
ID no SOURCE (RF-04) -> issue (SAS-123, Refs: RF-04) -> branch/PR -> relatório (comentário) -> review:aprovada -> release vN
```

- Issue sem ID precisa da label `sem-id` e de uma origem justificada (Agente, Review, Cliente). Se mudar o comportamento, passa antes por **Proposta de SOURCE**.
- `python tools/cobertura.py checar --csv export.csv` usa o CSV do Linear (Exportar → CSV) e acusa IDs sem issue e issues com IDs que não existem.

## 13. Peso do processo por nível

| Item | 🟢 Simples | 🟡 Médio | 🔴 Complexo |
|---|---|---|---|
| Arquivos do SOURCE (sub-issues "Planejar SOURCE" no v0) | 11 | 25 | 30 (+ opcionais) |
| Épicos de planejamento | um por pasta | um por pasta | um por pasta |
| Milestones de execução | 1 | 1 | 1 por grupo de épicos (opcional) |
| Review | roteiro curto, 1 pessoa | roteiro por épico | roteiro por épico + revisor independente |
| Update do projeto | sob demanda | semanal | semanal + riscos |

No **Simples**, as sub-issues de planejamento podem ser agrupadas numa só issue por pasta (o prompt único de `PROMPTS-PLANEJAMENTO.md`).

## 14. Rituais

| Ritual | Quando | Quem | O quê |
|---|---|---|---|
| Triagem | 2× por semana | Líder do ciclo | Esvaziar o Triage |
| Gate de cobertura | Fim do PLANEJAMENTO | Líder + revisor | Seção 6.3 |
| Sessão de review | Fim da EXECUÇÃO | Revisor(es) | Seção 8 |
| Update do projeto | Semanal | Líder do ciclo | Modelo do doc 16 |
| Retro do ciclo | Ao fechar | Time | O que o SOURCE deixou aberto? Que perguntas o agente repetiu? |

## 15. Tokens e conectores

> **v5:** o setup também instala skills e subagentes pelo contexto, cria o repositório privado no GitHub (`versionar`) e traz o cockpit (`/cockpit`) com kanban e métricas de fluxo; veja o doc 03.

> **v4.2:** no Claude Code o projeto já traz hooks e skills que cortam leitura repetida: o hook de início de sessão roda `python tools/contexto.py resumo` (modo, nível, ciclo, cobertura, pendências e a nota da última sessão); o agente lê só o trecho dos IDs dos Refs (`contexto.py refs`); `/fechar` grava a nota de passagem; `/manter-contexto` enxuga o SOURCE; um hook bloqueia edição do SOURCE fora de PLANEJAMENTO. Detalhes no `PROCESSO.md` §8 e no `EQUIPAMENTO.md` do projeto.

- O dia a dia **não usa** o conector do Linear: colar a issue custa centenas de tokens; buscar pelo conector custa milhares e polui o contexto.
- Conector (MCP) só para **operações em lote pontuais**: por exemplo, criar de uma vez as issues propostas pelo prompt PL, depois de revisadas. Templates de issue e de projeto são criados pela interface.
- Quem economiza de verdade é o SOURCE: mapa "leia quando" curto, Refs precisos, um assunto por issue.

## 16. Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| O agente pergunta demais | Refs com `a confirmar` | Volte a issue para **Planejando** e ajuste o SOURCE |
| O agente mexe em arquivos fora do pedido | Issue sem "Fora do escopo" ou Refs vagos | Reforce o contrato; um resultado por issue |
| Review não termina | Issues grandes | Quebre em sub-issues com critérios claros |
| ID sem issue no gate | Item novo no SOURCE | Crie a issue ou marque `n/a (motivo)` na matriz |
| Projeto diferente do `MODO.md` | Mudou o modo sem atualizar o Linear | Atualize status e label `fase:*` junto com o `MODO.md` |
| Decisão perdida | Ficou só no comentário da issue | Proposta de SOURCE e próximo ciclo |

## 17. Prompts (resumo)

| # | Uso | Prompt |
|---|---|---|
| **PI** | Trabalhar uma issue | `/issue` + issue colada, ou: `Siga SOURCE/03-agentes/skills/trabalhar-issue.md com esta issue:` + issue |
| **PL** | Propor issues de execução | ver doc 15, seção 5 |
| **PREV** | Roteiro de review | ver doc 15, seção 5 |
| **PNEXT** | Abrir o próximo ciclo | ver doc 15, seção 5 |

## 18. Links

- [14 · SaaS — Setup do Linear](<LINK-LINEAR-SAAS-SETUP>) · [15 · SaaS — Templates de issue](<LINK-LINEAR-SAAS-ISSUES>) · [16 · SaaS — Template de projeto](<LINK-LINEAR-SAAS-PROJETO>)
- Guia do setup: [03 · ai-saas-template — Guia de uso](<LINK-LINEAR-SAAS>)
- No repositório: `PROCESSO.md`, `MODO.md`, `NOMENCLATURA.md`, `SOURCE/03-agentes/skills/trabalhar-issue.md`
