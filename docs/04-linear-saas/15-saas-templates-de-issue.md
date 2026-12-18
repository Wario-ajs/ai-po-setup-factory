# 15 · SaaS — Templates de issue

> Templates de issue do time **SaaS**. Cada issue segue o **contrato** do setup e serve de prompt: você cola no agente (`/issue`) e ele devolve um relatório para colar como comentário.
> **Setup:** https://github.com/Wario-ajs/ai-saas-template · **Guia do setup:** [03 · ai-saas-template — Guia de uso](<LINK-LINEAR-SAAS>) · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
> **Série:** [13 · SaaS — Processo no Linear](<LINK-LINEAR-SAAS-PROCESSO>) · [14 · SaaS — Setup do Linear](<LINK-LINEAR-SAAS-SETUP>) · [16 · SaaS — Template de projeto](<LINK-LINEAR-SAAS-PROJETO>)
> Versão do processo: **setup v5.7** (ciclo de versões, trabalho por tarefa; Linear opcional).

> **v5.7 — o Linear é opcional.** A fonte das tarefas passou a ser o `BACKLOG.md` do repositório, entregue em **fatias** com os épicos stack, features e interface, e priorizado pela skill `priorizar-backlog` (doc 03, §0.4). Use este time como **espelho**: uma issue por tarefa `TSK-nnn`, com a chave no título. A sincronização ainda é manual. O processo de ciclos e IDs abaixo continua valendo.

## 1. Como usar

1. Crie cada template em **Settings → Teams → SaaS → Templates** (nome, título, labels, estimativa e o bloco de descrição).
2. Preencha os campos `{...}`. **Refs** = IDs do SOURCE (`RF`, `RNF`, `RN`, `API`, `DAD`, `INF`) e caminhos dos arquivos.
3. Só cole no agente quando a issue estiver **Pronta** (checklist no doc 13, seção 11).
4. O bloco **Notas para o agente** fica recolhido (`+++`) e vai junto ao colar.
5. Copie o relatório do agente como **comentário** da issue.

## 2. Padrão de títulos

```
<Tipo>: <área ou arquivo> — <resultado observável>
```

| Regra | Bom | Ruim |
|---|---|---|
| Comece pelo tipo | `Feature: 01 Design — pulso de luz carregável` | `Pulso` |
| Termine com o resultado | `Bug: Save — progresso mantido ao fechar o jogo` | `Arrumar save` |
| Até 80 caracteres, sem pessoa nem data | `Planejar: core-loop.md — loops de 30 s e de sessão` | `Core loop do João até sexta` |
| ID do SOURCE vai em **Refs**, não no título | Refs: `RF-04` | `RF-04 Pulso` |

**Branch:** `feat/SAS-123-slug` · `fix/SAS-123-slug` · `source/SAS-123-arquivo` (planejamento) · `chore/SAS-123-slug`.
**Commit:** `tipo(escopo): resumo (SAS-123)`.

## 3. Mapa dos templates

| Template | Prefixo | Tipo | Fase | Estimativa |
|---|---|---|---|---|
| Épico de pasta | `Épico:` | Épico | todas | — |
| Startup do projeto | `Startup:` | Startup | PLANEJAMENTO | 1 |
| Planejar SOURCE | `Planejar:` | Planejar SOURCE | PLANEJAMENTO | 2 |
| Feature | `Feature:` | Feature | EXECUÇÃO | 3 |
| Alteração | `Alteração:` | Alteração | todas | 3 |
| Bug | `Bug:` | Bug | EXECUÇÃO | 2 |
| Técnico | `Técnico:` | Técnico | EXECUÇÃO | 3 |
| Spike | `Spike:` | Spike | todas | 2 |
| Pergunta do agente | `Pergunta:` | (do assunto) | EXECUÇÃO | 1 |
| Proposta de SOURCE | `Proposta:` | Proposta de SOURCE | todas | 1 |
| Feedback de review | `Review:` | Feedback de review | REVIEW | 1 |
| Gate de cobertura | `Gate:` | Gate | PLANEJAMENTO | 1 |
| Review do ciclo | `Review do ciclo:` | Review do ciclo | REVIEW | 5 |
| Hotfix | `Hotfix:` | Hotfix | EXECUÇÃO | 2 |

## 4. Templates

### 4.1 Épico de pasta

- **Quando:** um por pasta do SOURCE, no início de cada ciclo
- **Título padrão:** `Épico: {área} — {resultado da pasta no ciclo vN}`
- **Labels:** Tipo: Épico, Área, Origem: Planejamento · **Estimativa:** —

````markdown
## Pasta do SOURCE
`SOURCE/{pasta}/` · Ciclo: {vN}

## Objetivo da pasta neste ciclo
{2 a 3 linhas}

## Sub-issues de planejamento (um arquivo cada)
- [ ] {chave} Planejar: {arquivo}

## Sub-issues de execução (IDs desta pasta)
- [ ] {chave} {título} — Refs: {IDs}

## Roteiro de review da pasta
1. {passo de validação}

## Fechar o épico quando
- [ ] Sub-issues concluídas com label `review:*`
- [ ] IDs da pasta cobertos na matriz

+++ Notas para o agente
Use para propor sub-issues (título no padrão + Refs). Não crie issues nem mude status.
+++
````
### 4.2 Startup do projeto

- **Quando:** uma vez, no projeto v0
- **Título padrão:** `Startup: {slug} — estrutura do nível aplicada`
- **Labels:** Tipo: Startup, Área: ARTEFATO e build, Origem: Startup · **Estimativa:** 1

````markdown
## Checklist
- [ ] Pasta criada a partir do `ai-saas-template`
- [ ] `startup` executado e **diagnóstico aprovado** (nível: {SIMPLES/MÉDIO/COMPLEXO})
- [ ] `startup.py concluir`: pasta renomeada para `{slug}`, `modo: PLANEJAMENTO`, `ciclo: v0`
- [ ] `ARTEFATO/_logs/matriz-cobertura.md` criada
- [ ] Pendências de `ARTEFATO/_logs/pendencias-startup.md` copiadas para as sub-issues de planejamento
- [ ] Repositório no GitHub (depois do planejamento ou já, privado) e integração com o Linear

## Links
Diagnóstico: `ARTEFATO/_logs/diagnostico-startup.md` · Repositório: {link}

+++ Notas para o agente
Siga STARTUP.md. Nada é criado antes do diagnóstico aprovado.
+++
````
### 4.3 Planejar SOURCE (a issue é o prompt)

- **Quando:** uma por arquivo do SOURCE; a lista do v0 por nível está no doc 16
- **Título padrão:** `Planejar: {arquivo} — {o que decidir}`
- **Labels:** Tipo: Planejar SOURCE, Área, Origem: Planejamento (ou Review/Agente no ciclo seguinte) · **Estimativa:** 2

````markdown
**Modo exigido:** PLANEJAMENTO · **Chave:** {chave} · **Épico:** {pasta}

## Refs
- Arquivo: `SOURCE/{caminho}`
- IDs existentes afetados: {lista ou "nenhum"}
- Origem (ciclos seguintes): {propostas, achados de review}

## Objetivo
{o que este arquivo precisa passar a dizer neste ciclo}

## Decisões e dados que já tenho
{números, nomes, regras, prioridades; cole aqui tudo que você sabe}

## Pesquisa
{concorrentes, referências, links — com o que pegar e o que evitar}

## Perguntas que a IA deve me fazer
- {dúvida}

## Fora do escopo
- {o que não mexer}

## Pronto quando
- [ ] Arquivo sem `< >` nem "a confirmar" nos itens do ciclo
- [ ] Itens a construir com ID (`RF`, `RNF`, `RN`, `API`, `DAD`, `INF`), sem renumerar os existentes
- [ ] `changelog-source.md` registrado
- [ ] Sugestões de issues de execução listadas no relatório

+++ Notas para o agente
Siga SOURCE/03-agentes/skills/trabalhar-issue.md. Edite só o arquivo dos Refs, siga o template do arquivo, não invente (use 'a confirmar'), dê IDs novos com `python tools/cobertura.py proximo TIPO`. Termine com o relatório.
+++
````
### 4.4 Feature

- **Quando:** construir um ID do SOURCE
- **Título padrão:** `Feature: {área} — {o que passa a funcionar}`
- **Labels:** Tipo: Feature, Área, Origem: Planejamento, risco:* se houver, pronta-para-agente · **Estimativa:** 3

````markdown
**Modo exigido:** EXECUÇÃO · **Chave:** {chave} · **Épico:** {pasta}

## Refs
- IDs: {ex.: RF-04}
- Arquivos: `SOURCE/{caminho}`

## Objetivo
{1 a 3 frases}

## Fora do escopo
- {lista}

## Critérios de aceite
- [ ] {verificável: dado/quando/então}
- [ ] {caso de erro ou borda}

## Como testar
1. {passo}

## Skill
{escrever-codigo}

## Riscos
`risco:dados-de-cliente` · `risco:cobrança` · `risco:autenticação` · `risco:schema` · `risco:contrato-de-api` · `risco:breaking-change` — marque os que se aplicam

+++ Notas para o agente
Leia contexto-master (mapa) e só os Refs. Altere somente ARTEFATO/. Teste automatizado obrigatório em issues com label `risco:*`; o diff dessas issues é revisado por uma pessoa antes do merge. Toda consulta respeita o isolamento por tenant; migrações versionadas e compatíveis para trás. Dúvida: pare e pergunte. Termine com o relatório. Não marque concluída.
+++
````
### 4.5 Alteração

- **Quando:** mudar algo existente (passa antes por Planejar SOURCE)
- **Título padrão:** `Alteração: {área} — {novo comportamento}`
- **Labels:** Tipo: Alteração, Área, Origem: Review (ou outra), risco:* · **Estimativa:** 3

````markdown
**Modo exigido:** EXECUÇÃO, com o SOURCE já ajustado no PLANEJAMENTO · **Chave:** {chave}

## Refs
- IDs alterados: {lista} · Proposta/issue de origem: {link}

## Antes (o que o SOURCE dizia)
{trecho}

## Agora (o que o SOURCE diz, versão source-vN.M)
{trecho}

## Critérios de aceite
- [ ] {novo comportamento}
- [ ] {o que deve continuar funcionando}

## Como testar
{passos}

## Compatibilidade
{dados, saves ou contratos existentes afetados; migração}

+++ Notas para o agente
Se o SOURCE ainda não reflete a mudança, pare: a issue volta para Planejando. Não altere o SOURCE.
+++
````
### 4.6 Bug

- **Quando:** o artefato não faz o que o SOURCE diz
- **Título padrão:** `Bug: {área} — {comportamento correto esperado}`
- **Labels:** Tipo: Bug, Área, Origem: Review, risco:* · **Estimativa:** 2

````markdown
**Chave:** {chave} · **Ciclo:** {vN}

## Refs
- ID violado: {ID} · Issue original: {link}

## O que acontece / o que deveria acontecer
{atual} → {esperado, conforme o SOURCE}

## Como reproduzir
1. {passo}
Ambiente/versão: {…}

## Gravidade
crítico · alto · médio · baixo

## Critérios de aceite
- [ ] Não reproduz mais
- [ ] Teste de regressão cobre o caso

+++ Notas para o agente
Siga a skill de correção de bug: reproduza, isole, corrija o mínimo, teste. Se a correção muda o comportamento do SOURCE, pare e proponha.
+++
````
### 4.7 Técnico

- **Quando:** refatoração, pipeline, ferramenta
- **Título padrão:** `Técnico: {área} — {melhoria interna observável}`
- **Labels:** Tipo: Técnico, Área, Origem, sem-id se não houver ID · **Estimativa:** 3

````markdown
## Refs
{arquivos de código e do SOURCE técnico; ID se houver}

## Problema e proposta
{o que está ruim} → {mudança interna}

## Fora do escopo
- comportamento visível não muda

## Critérios de aceite
- [ ] Testes existentes passam
- [ ] Ganho observável: {métrica}

+++ Notas para o agente
Sem mudança de comportamento. Se contrariar a arquitetura do SOURCE, pare e proponha.
+++
````
### 4.8 Spike

- **Quando:** dúvida técnica antes de planejar
- **Título padrão:** `Spike: {área} — {pergunta técnica}`
- **Labels:** Tipo: Spike, Área, Origem: Planejamento · **Estimativa:** 2 (timebox em dias)

````markdown
## Pergunta e por que importa
{pergunta} — decide {o quê no SOURCE}

## Hipótese, método e timebox
{…}

## Saída
Recomendação com alternativas, prós e contras. Código descartável em ARTEFATO/_rascunhos/.
A decisão vira ADR no próximo Planejar SOURCE.

+++ Notas para o agente
Entregue dados e recomendação; a decisão é humana.
+++
````
### 4.9 Pergunta do agente

- **Quando:** dúvida do agente que depende de decisor
- **Título padrão:** `Pergunta: {área} — {dúvida em uma frase}`
- **Labels:** Tipo do assunto, Origem: Agente, precisa-decisor · **Estimativa:** 1

````markdown
> Use **só** quando a pergunta do chat depender de outra pessoa. Pergunta que você mesmo responde fica no chat.

## Issue bloqueada
{chave}

## Pergunta e opções
{pergunta}
1. {A} — {consequência}  2. {B} — {consequência}
Recomendação do agente: {…}

## Resposta (decisor)
{decisão} — {pessoa}, {data}

## Depois
- [ ] Resposta colada no chat do agente
- [ ] Proposta de SOURCE criada, se o SOURCE precisar mudar

+++ Notas para o agente
Não escolha por conta própria; aguarde a resposta.
+++
````
### 4.10 Proposta de SOURCE

- **Quando:** o SOURCE precisa mudar (vem da execução ou do review)
- **Título padrão:** `Proposta: {arquivo} — {mudança}`
- **Labels:** Tipo: Proposta de SOURCE, Área, Origem: Agente ou Review · **Estimativa:** 1

````markdown
**Status inicial:** Triage

## Origem
{chave da issue / pergunta / review vN} · arquivo em `ARTEFATO/_propostas-source/`: {nome}

## Arquivo e IDs
`SOURCE/{caminho}` · IDs: {lista ou "novo"}

## Texto atual → proposto
{trecho} → {trecho}

## Motivo e impacto
{evidência} · issues afetadas: {links}

## Decisão (no PLANEJAMENTO do próximo ciclo)
- [ ] Entra no ciclo {vN+1} → criar "Planejar: {arquivo}"
- [ ] Backlog  - [ ] Cancelada: {motivo}

+++ Notas para o agente
Não altere o SOURCE; registre o mesmo conteúdo em ARTEFATO/_propostas-source/.
+++
````
### 4.11 Feedback de review

- **Quando:** achado rápido durante o review
- **Título padrão:** `Review: {área} — {o que foi observado}`
- **Labels:** Origem: Review, Área (Tipo definido na triagem) · **Estimativa:** 1

````markdown
**Status inicial:** Triage

## Item validado
{chave da issue ou ID}

## O que vi / o que esperava
{…} / {…}

## Passos e evidência
{passos} · {print, vídeo, link}

## Sugestão
Bug · Alteração · Feature nova · Dúvida — gravidade: {…}

+++ Notas para o agente
—
+++
````
### 4.12 Gate de cobertura

- **Quando:** fim do PLANEJAMENTO de cada ciclo
- **Título padrão:** `Gate: {slug} · vN — SOURCE pronto para execução`
- **Labels:** Tipo: Gate, Área: ARTEFATO e build, Origem: Planejamento, precisa-decisor · **Estimativa:** 1

````markdown
## Checklist
- [ ] Sub-issues "Planejar SOURCE" do ciclo concluídas
- [ ] `python tools/nivel.py verificar` sem erros
- [ ] `python tools/cobertura.py checar` sem erros (colar a saída abaixo)
- [ ] Itens "a confirmar" restantes: {lista} — aceitos por {pessoa}
- [ ] Issues de execução com `pronta-para-agente`
- [ ] Tag `source-vN.M` · `modo: EXECUCAO` (pessoa) · projeto In Progress + `fase:execucao`

## Saída do checar
```
{colar}
```

+++ Notas para o agente
Rode os comandos e cole a saída; não altere MODO.md.
+++
````
### 4.13 Review do ciclo

- **Quando:** fim da EXECUÇÃO de cada ciclo
- **Título padrão:** `Review do ciclo: {slug} · vN — validar e fechar`
- **Labels:** Tipo: Review do ciclo, Origem: Planejamento · **Estimativa:** 5

````markdown
## Sistema em validação
{link da build/ambiente} · commit {hash} · SOURCE `source-vN.M`

## Roteiro (prompt PREV)
{colar ou link do documento do projeto}

## Checklist do review
- [ ] Sistema no ambiente de teste (staging) com usuários e dados fictícios
- [ ] Cada ID da matriz conferido no sistema rodando (RF, RN, API, DAD, INF)
- [ ] Permissões por papel e isolamento entre tenants (um cliente não vê dados de outro)
- [ ] Segurança e LGPD: segredos fora do código, exportar e excluir dados do titular
- [ ] Cobrança no ambiente de teste do provedor; backup e restauração (se `INF` existir)
- [ ] Issues com label `risco:*` têm teste automatizado e diff revisado por pessoa
- [ ] Todas as issues do ciclo com `review:*`; matriz atualizada e `checar` sem pendências

## Achados
Bugs {n} (críticos {n}) · Alterações {n} · Features novas {n} · Reprovadas {n}

## Fechamento
- [ ] Release/tag `vN` · relatório de fechamento · projeto Completed + `fase:fechado`
- [ ] Triagem feita e projeto `· v(N+1)` criado
- [ ] `modo: PLANEJAMENTO` e `ciclo: v(N+1)` no MODO.md (pessoa)

+++ Notas para o agente
Prepare o roteiro a partir da matriz. Não marque resultados.
+++
````
### 4.14 Hotfix

- **Quando:** cliente afetado agora
- **Título padrão:** `Hotfix: {área} — {serviço restaurado}`
- **Labels:** Tipo: Hotfix, Área, Origem: Cliente, risco:* · **Estimativa:** 2

````markdown
**Projeto:** `{slug} · operação`

## Impacto
Quem · desde quando · gravidade

## Mitigação imediata
{rollback, flag, aviso}

## Correção mínima e critérios
- [ ] Resolvido em produção  - [ ] Teste de regressão  - [ ] Clientes avisados

## Depois
- [ ] Post-mortem curto
- [ ] Proposta de SOURCE, se o comportamento mudou

+++ Notas para o agente
Mudança mínima; diff revisado por pessoa antes de publicar; nunca altere o SOURCE.
+++
````

## 5. Prompts do ciclo

**PI — trabalhar uma issue**
```
/issue
{cole a issue inteira}
```
Sem Claude Code: `Siga SOURCE/03-agentes/skills/trabalhar-issue.md com esta issue:` + issue.

**PL — propor as issues de execução (fim do PLANEJAMENTO)**
```
Modo PLANEJAMENTO. Leia o mapa do contexto-master e os arquivos com IDs (RF, RNF, RN, API, DAD, INF).
Proponha um épico por pasta e sub-issues de execução no padrão do doc 15: título, Tipo, Área,
Refs (IDs), objetivo, fora do escopo, critérios de aceite, como testar, skill e riscos.
Não crie nada e não edite o SOURCE. Liste IDs sem issue e itens "a confirmar".
```

**PREV — roteiro de review**
```
Monte o roteiro de review do ciclo {vN} a partir de ARTEFATO/_logs/matriz-cobertura.md:
como subir o sistema, ordem por épico, passos de cada ID e o checklist do review. Não marque resultados.
```

**PNEXT — abrir o próximo ciclo**
```
Modo PLANEJAMENTO, ciclo {vN+1}. Leia ARTEFATO/_propostas-source/, as linhas reprovadas ou com ressalvas
da matriz e os achados que vou colar. Para cada item: entra no ciclo, backlog ou cancelar; se entrar,
o arquivo e o trecho do SOURCE a mudar (com o ID). Não edite até eu aprovar.
```

## 6. Qual template usar

| Situação | Template |
|---|---|
| Começar o produto | Startup do projeto |
| Organizar uma pasta do SOURCE | Épico de pasta |
| Escrever ou corrigir um arquivo do SOURCE | Planejar SOURCE |
| Construir um ID do SOURCE | Feature |
| Mudar algo que existe | Alteração (+ Planejar SOURCE antes) |
| Algo quebrado | Bug / Hotfix (produção) |
| Melhoria interna | Técnico |
| Não sei se é viável | Spike |
| O agente travou e a resposta depende de alguém | Pergunta do agente |
| O SOURCE precisa mudar | Proposta de SOURCE |
| Vi algo no review | Feedback de review |
| Fechar o planejamento / o ciclo | Gate de cobertura / Review do ciclo |
