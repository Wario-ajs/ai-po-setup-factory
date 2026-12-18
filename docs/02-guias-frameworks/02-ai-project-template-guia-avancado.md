# 02 · Guia avançado do setup genérico (`ai-project-template` v5.7)

> Referência de cada pasta e arquivo do setup para automações, agentes de IA, trabalho com documentos no Cowork e ferramentas internas: para que serve, como preencher, exemplo e prompt. Vale **com ou sem** Linear: a fonte da verdade é o SOURCE, e este guia é onde conferir como e por que cada arquivo é preenchido.
> **Repositório:** https://github.com/<ORG>/ai-project-template · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>) · **Contexto geral:** `CONTEXTO-FRAMEWORKS.md`

## 0. Novidades (leia primeiro)

> **v5.7:** a factory agora se chama `ai-po-setup-factory` e os templates são chamados de **setups**. As novidades da v5 (catálogo de skills e subagentes, backlog por fatias, GitHub obrigatório, cockpit e aba Produto) estão **só no setup de SaaS** por enquanto (doc 03); este template continua com o processo da v4.3 até receber o núcleo do catálogo.

> v4.3: o template de jogos saiu desta factory; correções em `nivel.py` (Windows e verificação em EXECUÇÃO).

> Este guia descreve o SOURCE arquivo por arquivo. A v4.2 mudou **como o projeto começa** e **quanto o agente lê**; o conteúdo do SOURCE é o mesmo.

### 0.1 Startup a partir da Ficha de Início (briefing)
O genérico ainda não tem Discovery padronizado: qualquer briefing em Markdown com campos `- Campo: valor` (nome provisório, nome do repositório, objetivo, quem usa, prazo, ferramenta, linguagem, sistemas, fora do escopo, regras) serve como Ficha.
**Requisitos:** Python 3.10+ no PATH (não o atalho da Microsoft Store), Git e Claude Code.

1. Coloque o `.md` da Ficha congelada na pasta do template e digite `/startup ficha.md` (Claude Code) ou `startup com a ficha ficha.md`.
2. O agente roda `python tools/startup.py ficha ficha.md` e mostra: respostas do formulário já tiradas da Ficha, pontuação e nível, **bloqueios** e **pendências**.
3. **Bloqueios** são perguntados **antes** de começar, numa rodada só: nome provisório e objetivo vazios. Ficha não congelada ou sem Go só segue com liberação explícita sua.
4. **Pendências** (campos ❔, condições do Go, campos não obrigatórios vazios) viram `a confirmar` em `ARTEFATO/_logs/pendencias-startup.md`.
5. Depois do "aprovado": a Ficha vai para `ARTEFATO/_logs/discovery/` (histórico, o agente não relê), o SOURCE é pré-preenchido pelo mapa Ficha → SOURCE (`STARTUP-FICHA.md`) e cada trecho registra a origem `ficha §X` no `changelog-source.md`.

Sem Ficha, o startup continua com as perguntas da seção 4.

### 0.2 Rodada de equipamento (no startup e a cada ciclo)
Antes de concluir o startup, o agente propõe até 8 itens (skills, plugins, conexões MCP, hooks, CLIs) para **este** projeto, partindo do catálogo do template (`EQUIPAMENTO.md` §2) e de pesquisa na fonte oficial. Você escolhe; ele instala só o escolhido (MCP em `.mcp.json` sem segredos, hooks em `.claude/settings.json`) e registra em `EQUIPAMENTO.md` §3. Repita com `/equipar` ao abrir um ciclo novo.

Catálogo generalista deste template:

| Item | Tipo | Para que |
|---|---|---|
| anthropic-skills:docx / xlsx / pdf / pptx | skill (plugin) | Entregas de cowork em documentos, planilhas e apresentações |
| Conector do Google Drive ou Docs | mcp (conector) | Ler fontes e entregar documentos onde o time trabalha |
| Playwright MCP | mcp | Automação e teste de fluxos web |
| MCP ou CLI da plataforma de automação (n8n, Make, Power Automate) | mcp/cli | Criar e conferir fluxos sem colar JSON no chat |
| engineering:documentation | skill (plugin) | Runbooks e documentação de operação da automação |

### 0.3 Economia de tokens (já vem pronto)
| O quê | Como ajuda |
|---|---|
| `MODO.md` e `AGENTS.md` enxutos | O que o agente lê toda sessão caiu para ~2.000 tokens; checklists de congelamento e de volta ao planejamento foram para o `PROCESSO.md` §5 (humanos) |
| Hook de início de sessão (`contexto.py resumo`) | Modo, nível, ciclo, cobertura, pendências, propostas e a nota da última sessão em ~10 linhas: o agente não abre `MODO.md`, matriz nem logs |
| `python tools/contexto.py refs RF-04` | Devolve só a linha (ou o bloco) que define o ID; a skill `trabalhar-issue` usa isso em vez de abrir o arquivo inteiro |
| `python tools/contexto.py mapa` / `orcamento` | Só o mapa "leia quando..." / tokens por arquivo e leitura fixa por sessão |
| Hook `guarda` | Bloqueia edição de `SOURCE/` fora de PLANEJAMENTO e de `MODO.md`, `AGENTS.md`, `CLAUDE.md`, `niveis.json`, `tools/` sempre (substitui trocar o `settings.json` a cada modo) |
| Arquivos "para humanos" | O agente não lê sem pedido: `README.md`, `PROCESSO.md`, `NIVEIS.md`, `PROMPTS-PLANEJAMENTO.md`, `NOMENCLATURA.md`, `EQUIPAMENTO.md`, o guia da arquitetura e a Ficha |

### 0.4 Skills e comandos padrão
| Comando | Skill | Quando |
|---|---|---|
| `/issue` + issue | `trabalhar-issue` | Toda tarefa (a issue é o prompt) |
| `/status` | `retomar-sessao` | Começo de sessão: onde paramos e próximo passo |
| `/fechar` | `fechar-sessao` | Fim de sessão: nota de passagem em `ARTEFATO/_logs/sessoes.md` |
| `/manter-contexto` | `manter-contexto` | Fim do PLANEJAMENTO ou quando o `orcamento` acusar arquivo grande |
| `/equipar` | `equipar-projeto` | Startup e abertura de ciclo |

Outros agentes (Codex, Cursor, Cowork) leem os mesmos `SKILL.md` em `.claude/skills/`, apontados pelo `AGENTS.md`.

### 0.5 Processo e Linear
O `PROCESSO.md` do projeto agora cobre **Discovery → startup → ciclos** e a **operação no Linear** (time a definir; estrutura, status, labels, Pronta e Concluída, rotina). A fonte completa continua nos docs 13 a 16 (modelo SaaS) enquanto a estrutura do genérico não sai.

## 1. Quando usar

- Automação de rotina (planilhas, e-mails, relatórios, integrações)
- Agente de IA que executa uma tarefa de negócio
- Trabalho com documentos no Cowork (análises, pareceres, relatórios)
- Ferramenta interna pequena

| Não use para | Use |
|---|---|
| Produto que clientes assinam e usam | `ai-saas-template` (doc 03) |
| Jogo | `ai-game-framework`, da `ai-game-factory` (doc 04) |

**No Linear:** Ainda não há time próprio no Linear para este setup; use a estrutura do time SaaS (docs 13 a 16) como base ou trabalhe sem ferramenta (seção 9).

## 2. Como iniciar um projeto

1. No GitHub, **Use this template** e crie o repositório com o nome da seção 3.
2. Abra o agente (Claude Code, Cowork ou Codex) na pasta e digite `startup`.
3. Responda às perguntas (seção 4). Se houve Discovery, responda a partir da Ficha.
4. Aprove o **diagnóstico** (nível, arquivos, pré-preenchimento).
5. O agente aplica o pacote do nível, pré-preenche e muda `MODO.md` para **PLANEJAMENTO** com `ciclo: v0`.
6. Preencha o SOURCE (seção 7) — uma tarefa ou issue por arquivo.
7. Feche o planejamento com o prompt **PL** (issues de execução com IDs) e rode `python tools/cobertura.py checar`.
8. Mude `MODO.md` para **EXECUCAO** e trabalhe issue por issue (seção 8).

## 3. Nome do projeto

Formato: `<prefixo>-<nome-curto>` (minúsculas, hífens, até 40 caracteres).

| Prefixo | Tipo |
|---|---|
| `auto-` | automação |
| `agent-` | agente de IA |
| `cowork-` | trabalho com documentos |
| `tool-` | ferramenta interna |

## 4. Perguntas do startup

### 4.1 Pontuação (0, 1 ou 2 por pergunta)

| # | Tema | 0 | 1 | 2 |
|---|---|---|---|---|
| C1 | Tamanho e prazo | Entrega em até 1 semana, 1 pessoa | 2 a 8 semanas, 2 a 3 pessoas | Mais de 2 meses ou mais de 3 pessoas |
| C2 | Integrações externas (APIs, ERPs, bancos, pagamentos) | 0 a 1, de baixo risco | 2 a 4 | 5 ou mais, ou qualquer integração crítica (pagamento, fiscal) |
| C3 | Agentes e automações encadeadas | 1 agente ou 1 fluxo simples | 2 a 3 etapas ou agentes | 4 ou mais, ou agentes autônomos em produção |
| C4 | Dados e impacto | Nenhum dado sensível, uso interno | Dados internos da empresa ou de clientes sem impacto financeiro | Dados pessoais (LGPD), financeiros ou usuários pagantes |
| C5 | Aprovação e equipe | 1 pessoa aprova | 2 a 3 pessoas | Times ou papéis separados (produto, técnico, jurídico) |

Faixas: 🟢 SIMPLES 0 a 3 · 🟡 MÉDIO 4 a 7 · 🔴 COMPLEXO 8 a 10. Três ou mais respostas 2 → COMPLEXO.
- C2 ≥ 2 → no mínimo MEDIO (integração crítica (pagamento, fiscal)).
- C4 ≥ 2 → no mínimo MEDIO (dados pessoais, financeiros ou usuários pagantes).
- Na dúvida, fique no nível menor e promova depois (seção 10).

### 4.2 Contexto técnico

| # | Pergunta | Opções |
|---|---|---|
| D1 | Onde vai rodar / ferramenta principal | Claude Code · Cowork · n8n/Make · Power Automate · script Python · outro |
| D2 | Linguagem ou plataforma | Python · TypeScript · low-code · não sei |
| D3 | Sistemas que vai acessar | lista curta ou 'nenhum' |

## 5. Os três níveis

**🟢 Simples** — 7 arquivos obrigatórios. Adiciona: `contexto-master.md`, `00-produto/visao-e-escopo.md`, `02-tecnico/stack.md`, `03-agentes/guardrails.md`, `03-agentes/skills/revisar-entrega.md`, `04-qualidade/definicao-de-pronto.md`, `03-agentes/skills/trabalhar-issue.md`

**🟡 Médio** — 14 arquivos obrigatórios. Adiciona: `00-produto/requisitos.md`, `01-dominio/glossario.md`, `01-dominio/regras-de-negocio.md`, `02-tecnico/arquitetura.md`, `02-tecnico/convencoes.md`, `04-qualidade/checklist-revisao.md`, `06-decisoes/ADR-000-modelo.md`. Opcionais: `03-agentes/skills/escrever-codigo.md`, `03-agentes/skills/escrever-documento.md`

**🔴 Complexo** — 16 arquivos obrigatórios. Adiciona: `01-dominio/fontes-de-verdade.md`, `05-referencias/templates/template-documento.md`. Opcionais: `03-agentes/skills/escrever-codigo.md`, `03-agentes/skills/escrever-documento.md`, `03-agentes/papeis-e-fluxo.md`, `05-referencias/exemplos-de-saida/exemplo-documento.md`, `05-referencias/schemas/exemplo-payload.md`, `05-referencias/templates/template-prompt.md`, `06-decisoes/ADR-001-exemplo.md`

## 6. Mapa de pastas e arquivos

### 6.1 Pastas do SOURCE

| Pasta | Função | Quando o agente lê | Níveis |
|---|---|---|---|
| `contexto-master.md` | Resumo de até 2 páginas do projeto e mapa “leia quando”. Primeiro arquivo que o agente lê. | Toda sessão | 🟢🟡🔴 |
| `00-produto/` | Problema, objetivo, escopo, entregas (ENT) e requisitos (RF, RNF). | Ao decidir o que construir ou validar | 🟢🟡🔴 |
| `01-dominio/` | Linguagem e regras do negócio (glossário, regras RN, fontes de verdade dos dados). | Ao tratar regra de negócio ou dado oficial | 🟡🔴 |
| `02-tecnico/` | Ferramentas, arquitetura e convenções: o “como construímos”. | Ao escrever código, fluxo ou automação | 🟢🟡🔴 |
| `03-agentes/` | Guardrails, papéis e skills (receitas de tarefas recorrentes, incluindo `trabalhar-issue`). | Toda sessão (guardrails) e por tarefa (skills) | 🟢🟡🔴 |
| `04-qualidade/` | Definição de pronto e checklist de revisão. | Ao entregar e revisar | 🟢🟡🔴 |
| `05-referencias/` | Modelos de documento e prompt, exemplos aprovados de saída, schemas de dados. | Ao gerar saídas no padrão | 🔴 (+ opcionais) |
| `06-decisoes/` | ADRs: decisões importantes com alternativas e consequências. | Antes de mudar uma decisão antiga | 🟡🔴 |

### 6.2 Arquivos da raiz do repositório

| Arquivo | Função | Como preencher |
|---|---|---|
| `README.md` | Para humanos: o que é o projeto e como começar. | Atualize objetivo e links depois do startup. |
| `MODO.md` | Modo atual (STARTUP, PLANEJAMENTO, EXECUCAO), nível, `ciclo: vN` e histórico. | Só humanos mudam o modo; registre cada troca no histórico. |
| `AGENTS.md` / `CLAUDE.md` | Regras curtas do agente (o que ler, o que nunca fazer, trabalho por issue). | Não edite no dia a dia; mudanças passam por revisão. |
| `STARTUP.md` | Roteiro do startup: perguntas, pontuação, manifesto dos níveis e diagnóstico. | Não preencher; o agente segue. |
| `PROCESSO.md` | Ciclo PLANEJAMENTO → EXECUÇÃO → REVIEW, issue como prompt, relatório para colar. | Leitura; ajuste só a seção de exceções do time. |
| `NOMENCLATURA.md` | Padrão de nomes de arquivos, branches, commits (com a chave da issue) e labels. | Ajuste o prefixo e a chave do time. |
| `NIVEIS.md` / `niveis/` | Explica os níveis; `niveis/*.zip` são os pacotes aplicados pelo startup. | Não editar. |
| `PROMPTS-PLANEJAMENTO.md` | Prompts prontos de cada arquivo do SOURCE e prompts PG, PI, PL, PNEXT. | Leitura; copie quando for planejar. |
| `tools/` | `startup.py` (aplica nível), `nivel.py` (verifica conformidade), `cobertura.py` (IDs × issues). | Use pelo terminal; ver seção 8. |
| `.claude/` | Comando `/issue`, skill `trabalhar-issue` e exemplos de permissões por modo. | Não editar. |
| `.github/workflows/` | CI: verifica nível e cobertura (bloqueia só em EXECUCAO). | Não editar. |
| `ARTEFATO/` | Saídas do agente: código, documentos, automações, `_rascunhos/`, `_logs/` (matriz de cobertura, changelogs), `_propostas-source/`. | O agente escreve; humanos aprovam. |

### 6.3 Regras que valem para todo arquivo do SOURCE

- **Cabeçalho (frontmatter):** `quando_ler` diz quando o agente abre o arquivo; preencha `responsavel` e `ultima_revisao`.
- **Substitua os `< >`** e apague as linhas **Exemplo** quando tiver o conteúdo real. Em EXECUCAO, sobrar `< >` reprova a verificação.
- **Não sabe? Escreva `a confirmar`** e registre em `ARTEFATO/_logs/pendencias-startup.md`.
- **Edição:** o agente só edita o SOURCE em PLANEJAMENTO. Em EXECUCAO, propõe em `ARTEFATO/_propostas-source/`.
- **Um assunto, um lugar:** valores e regras ficam em um arquivo só; os outros apontam para ele.
- **IDs** (seção 8.2): primeira coluna da tabela ou título da ficha; nunca reutilize nem renumere.

## 7. Cada arquivo do SOURCE

Formato de cada ficha: **função**, **quando o agente lê**, **seções**, **dados que você precisa trazer**, **como preencher**, **exemplo** e **prompt simplificado** (cole no agente em modo PLANEJAMENTO, ou na issue `Planejar SOURCE` do Linear).

### 7.1 Raiz do SOURCE

#### `contexto-master.md` · Contexto Master — <Nome do Projeto>

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | SEMPRE — é o primeiro arquivo que todo agente lê |
| **Seções** | 0. 🚦 Modo do projeto · 1. Objetivo do produto (3–5 linhas) · 2. Quem usa · 3. Regras inegociáveis (máx. 7) · 4. Mapa do SOURCE — "leia quando..." · 5. Onde gravar o que você gerar · 6. Como trabalhar (resumo do ciclo) |
| **Dados que você traz** | nome do projeto, objetivo em 3-5 linhas, perfis de usuário e o que fazem com o resultado, 3 a 7 regras inegociáveis, módulos mantidos |
| **Pré-preenchido no startup** | nome, objetivo, usuários, regras inegociáveis; mapa só com arquivos existentes |

**Como preencher:** Preencha todas as seções, monte o mapa 'leia quando' só com arquivos que existem e mantenha até 2 páginas. Reexecute ao final do planejamento para atualizar o mapa.

**Exemplo (do próprio arquivo):** _Assistente que confere notas fiscais de serviço recebidas, extrai os dados para planilha e aponta divergências de impostos, para o time Fiscal reduzir o retrabalho de conferência manual em 60%._ / _4.  Nunca inventar valores, alíquotas ou números de nota; se faltar dado, perguntar._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/contexto-master.md` mantendo a estrutura do arquivo. Dados: <nome do projeto; objetivo em 3-5 linhas; perfis de usuário e o que fazem com o resultado; 3 a 7 regras inegociáveis; módulos mantidos>. Preencha todas as seções, monte o mapa 'leia quando' só com arquivos que existem e mantenha até 2 páginas. Reexecute ao final do planejamento para atualizar o mapa. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.2 00-produto/

#### `00-produto/requisitos.md` · Requisitos (PRD enxuto)

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | for construir, alterar ou validar uma funcionalidade |
| **Seções** | Requisitos funcionais · Requisitos não funcionais · Histórias de usuário (opcional) · Fora desta versão (backlog) |
| **Dados que você traz** | funcionalidades desejadas, prioridade de cada uma, critério de aceite de cada uma, requisitos não funcionais (segurança, LGPD, desempenho) |
| **IDs** | `RF-nn` (Requisito funcional), `RNF-nn` (Requisito não funcional) |

**Como preencher:** Numere RF-xx e RNF-xx; cada requisito precisa de critério de aceite testável. Cada item ganha ID próprio na primeira coluna; um item removido vai para a seção “IDs que saíram” da matriz de cobertura, sem reaproveitar o número.

**Exemplo (do próprio arquivo):** _RF-02 · Extrair número, data, valor e CNPJ do prestador de cada nota · Alta · 95% de acerto em 50 notas de teste_ / _RNF-02 · Dados pessoais não saem do ambiente da empresa · Nenhuma chamada externa com dados reais_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/00-produto/requisitos.md` mantendo a estrutura do arquivo. Dados: <funcionalidades desejadas; prioridade de cada uma; critério de aceite de cada uma; requisitos não funcionais (segurança, LGPD, desempenho)>. Numere RF-xx e RNF-xx; cada requisito precisa de critério de aceite testável. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `00-produto/visao-e-escopo.md` · Visão e Escopo

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | precisar entender o porquê do projeto e seus limites |
| **Seções** | Problema · Objetivo · Resultado esperado (o que o usuário recebe) · Dentro do escopo (entregas) · Fora do escopo (importante: evita que o agente "ajude demais") · Premissas e restrições · Métricas de sucesso |
| **Dados que você traz** | problema, objetivo mensurável, resultado esperado, itens dentro do escopo, itens fora do escopo, premissas e restrições, métricas (hoje e meta) |
| **Pré-preenchido no startup** | problema, objetivo, dentro/fora do escopo, métrica de sucesso, prazo |
| **IDs** | `ENT-nn` (Entrega do escopo) |

**Como preencher:** Escreva de forma objetiva; o 'fora do escopo' deve ser explícito. Cada item ganha ID próprio na primeira coluna; um item removido vai para a seção “IDs que saíram” da matriz de cobertura, sem reaproveitar o número.

**Exemplo (do próprio arquivo):** _Conferir 400 notas fiscais por mês manualmente consome ~3 dias do time e gera erros de digitação._ / _Reduzir o tempo de conferência de 3 dias para 4 horas até o fim do trimestre._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/00-produto/visao-e-escopo.md` mantendo a estrutura do arquivo. Dados: <problema; objetivo mensurável; resultado esperado; itens dentro do escopo; itens fora do escopo; premissas e restrições; métricas (hoje e meta)>. Escreva de forma objetiva; o 'fora do escopo' deve ser explícito. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.3 01-dominio/

#### `01-dominio/fontes-de-verdade.md` · Fontes de Verdade

| | |
|---|---|
| **Níveis** | 🔴 |
| **O agente lê quando** | duas fontes divergirem ou precisar saber onde está o dado oficial |
| **Seções** | Hierarquia (a de cima vence em caso de conflito) · Onde está cada dado oficial · Se a fonte não estiver acessível |
| **Dados que você traz** | fontes oficiais por assunto, link ou local de cada uma, responsável e frequência de revisão, ordem de prevalência em conflito, o que fazer se a fonte estiver indisponível |

**Como preencher:** Monte a hierarquia e a tabela de fontes.

**Exemplo (do próprio arquivo):** _Alíquotas · Portal da prefeitura · https://... · Fiscal · Trimestral_ / _Informar que não conseguiu confirmar e marcar o campo como `a confirmar`._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/01-dominio/fontes-de-verdade.md` mantendo a estrutura do arquivo. Dados: <fontes oficiais por assunto; link ou local de cada uma; responsável e frequência de revisão; ordem de prevalência em conflito; o que fazer se a fonte estiver indisponível>. Monte a hierarquia e a tabela de fontes. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `01-dominio/glossario.md` · Glossário

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | encontrar um termo do negócio que não conhece |
| **Dados que você traz** | 10 a 30 termos do negócio, significado de cada termo, siglas e sinônimos, termos que se confundem |

**Como preencher:** Ordene alfabeticamente e inclua a coluna 'não confundir com'.

**Exemplo (do próprio arquivo):** _NFS-e · Nota Fiscal de Serviço Eletrônica, emitida pela prefeitura do município · — · NF-e (mercadorias)_ / _Retenção · Imposto retido na fonte pelo tomador do serviço · — · Alíquota_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/01-dominio/glossario.md` mantendo a estrutura do arquivo. Dados: <10 a 30 termos do negócio; significado de cada termo; siglas e sinônimos; termos que se confundem>. Ordene alfabeticamente e inclua a coluna 'não confundir com'. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `01-dominio/regras-de-negocio.md` · Regras de Negócio

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | aplicar cálculo, regra ou restrição do negócio |
| **Seções** | Modelo de cada regra · Regras · Cálculos |
| **Dados que você traz** | regras em linguagem natural, exceções de cada regra, cálculos com exemplo numérico, fonte/validador de cada regra |
| **IDs** | `RN-nn` (Regra de negócio) |

**Como preencher:** Converta em RN-xx no formato quando/então/exceção/fonte e inclua um exemplo numérico por cálculo. Cada item ganha ID próprio na primeira coluna; um item removido vai para a seção “IDs que saíram” da matriz de cobertura, sem reaproveitar o número.

**Exemplo (do próprio arquivo):** _Valor líquido · bruto − retenções · 1.000 − 100 = 900_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/01-dominio/regras-de-negocio.md` mantendo a estrutura do arquivo. Dados: <regras em linguagem natural; exceções de cada regra; cálculos com exemplo numérico; fonte/validador de cada regra>. Converta em RN-xx no formato quando/então/exceção/fonte e inclua um exemplo numérico por cálculo. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.4 02-tecnico/

#### `02-tecnico/arquitetura.md` · Arquitetura

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | criar ou alterar estrutura técnica, dados ou integração |
| **Seções** | Visão geral · Diagrama · Componentes · Integrações e conectores (APIs, ERPs, MCPs) · Modelo de dados (resumo) · Decisões relevantes |
| **Dados que você traz** | componentes e responsabilidades, integrações (sistema, tipo, autenticação), o que o agente pode e não pode fazer em cada integração, fluxo de dados, entidades principais |
| **Pré-preenchido no startup** | lista dos sistemas/integrações citados (sem desenhar a solução) |

**Como preencher:** Inclua um diagrama Mermaid e a tabela de integrações com 'pode' e 'não pode'.

**Exemplo (do próprio arquivo):** _ERP · API · token (vault) · consultar fornecedores · lançar títulos_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/arquitetura.md` mantendo a estrutura do arquivo. Dados: <componentes e responsabilidades; integrações (sistema, tipo, autenticação); o que o agente pode e não pode fazer em cada integração; fluxo de dados; entidades principais>. Inclua um diagrama Mermaid e a tabela de integrações com 'pode' e 'não pode'. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/convencoes.md` · Convenções

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | for nomear, formatar, testar ou tratar erros |
| **Seções** | Nomenclatura · Estilo e formatação · Tratamento de erros · Testes · Git (se aplicável) · Idioma |
| **Dados que você traz** | padrão de nomes, linter/formatter, regra de tratamento de erros, política de testes, padrão de git, idioma de código e documentos |

**Como preencher:** Dê um exemplo concreto por convenção.

**Exemplo (do próprio arquivo):** _Toda regra de negócio (RN-xx) tem ao menos 1 teste nomeado com o ID._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/convencoes.md` mantendo a estrutura do arquivo. Dados: <padrão de nomes; linter/formatter; regra de tratamento de erros; política de testes; padrão de git; idioma de código e documentos>. Dê um exemplo concreto por convenção. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/stack.md` · Stack Tecnológica

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | escolher biblioteca, linguagem, ferramenta ou versão |
| **Seções** | Bibliotecas permitidas · Proibido / não usar · Variáveis de ambiente (apenas nomes, nunca valores) |
| **Dados que você traz** | linguagem e versão, framework, banco/armazenamento, modelo de IA a usar, bibliotecas permitidas e proibidas, nomes (sem valores) das variáveis de ambiente |
| **Pré-preenchido no startup** | respostas do bloco D |

**Como preencher:** Justifique cada escolha em uma linha.

**Exemplo (do próprio arquivo):** _`requests` sem timeout — usar `httpx` com timeout obrigatório._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/stack.md` mantendo a estrutura do arquivo. Dados: <linguagem e versão; framework; banco/armazenamento; modelo de IA a usar; bibliotecas permitidas e proibidas; nomes (sem valores) das variáveis de ambiente>. Justifique cada escolha em uma linha. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.5 03-agentes/

#### `03-agentes/guardrails.md` · Guardrails

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | ANTES de qualquer ação com efeito fora do rascunho |
| **Seções** | Nunca fazer · Exige aprovação humana antes · Pode fazer sozinho · Dados sensíveis · Quando em dúvida |
| **Dados que você traz** | ações proibidas, ações que exigem aprovação e quem aprova, ações livres, dados sensíveis e como tratá-los |
| **Pré-preenchido no startup** | ações proibidas e que exigem aprovação informadas |

**Como preencher:** Mantenha a regra de modos: SOURCE só é editável em PLANEJAMENTO.

**Exemplo (do próprio arquivo):** _3.  Enviar e-mail/mensagem em nome de alguém sem aprovação._ / _4.  Inserir senhas, chaves ou dados pessoais reais em arquivos ou logs._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/guardrails.md` mantendo a estrutura do arquivo. Dados: <ações proibidas; ações que exigem aprovação e quem aprova; ações livres; dados sensíveis e como tratá-los>. Mantenha a regra de modos: SOURCE só é editável em PLANEJAMENTO. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `03-agentes/papeis-e-fluxo.md` · Papéis e Fluxo entre Agentes

| | |
|---|---|
| **Níveis** | ⚪ opcional (Complexo) |
| **O agente lê quando** | o projeto usar mais de um agente ou etapas encadeadas |
| **Seções** | Papéis · Fluxo · Regras de passagem (handoff) · Limites de autonomia |
| **Dados que você traz** | agentes (nome, missão), entrada e saída de cada um, ordem de execução, regras de handoff, limites de autonomia |

**Como preencher:** Inclua um fluxograma Mermaid; nenhum agente aprova o próprio trabalho.

**Exemplo (do próprio arquivo):** _Extrator · Ler PDFs e gerar JSON · PDF · `ARTEFATO/_rascunhos/*.json` · leitura de arquivos_ / _Revisor · Aplicar `checklist-revisao.md` · rascunho · parecer + status · skill `revisar-entrega`_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/papeis-e-fluxo.md` mantendo a estrutura do arquivo. Dados: <agentes (nome, missão); entrada e saída de cada um; ordem de execução; regras de handoff; limites de autonomia>. Inclua um fluxograma Mermaid; nenhum agente aprova o próprio trabalho. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.6 03-agentes/skills/

#### `03-agentes/skills/escrever-codigo.md` · Skill — Escrever Código

| | |
|---|---|
| **Níveis** | ⚪ opcional (Médio, Complexo) |
| **O agente lê quando** | a tarefa for escrever, testar ou refatorar código |
| **Seções** | Quando usar · Antes de começar · Passo a passo · Entrega esperada · Não fazer · Ao terminar |
| **Dados que você traz** | gatilhos da tarefa, arquivos a ler antes, passo a passo preferido, entrega esperada, anti-padrões |

**Como preencher:** Escreva como receita numerada e curta. Skill é uma receita curta: quando usar, passos, verificação final. Acrescente só os passos específicos do projeto; não repita regras dos guardrails.

**Exemplo (do próprio arquivo):** _2.  Escrever o teste que falha → implementar → rodar testes → refatorar._ / _Adicionar dependência fora da lista permitida em `stack.md`._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/skills/escrever-codigo.md` mantendo a estrutura do arquivo. Dados: <gatilhos da tarefa; arquivos a ler antes; passo a passo preferido; entrega esperada; anti-padrões>. Escreva como receita numerada e curta. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `03-agentes/skills/escrever-documento.md` · Skill — Escrever Documento

| | |
|---|---|
| **Níveis** | ⚪ opcional (Médio, Complexo) |
| **O agente lê quando** | a tarefa for redigir relatório, spec, plano ou texto |
| **Seções** | Quando usar · Antes de começar · Tom e estilo · Estrutura padrão · Regras · Ao terminar |
| **Dados que você traz** | tipos de documento, tom e estilo, estrutura padrão, regras de citação de fontes |

**Como preencher:** Escreva como receita numerada e curta. Skill é uma receita curta: quando usar, passos, verificação final. Acrescente só os passos específicos do projeto; não repita regras dos guardrails.

**Exemplo (do próprio arquivo):** _Linguagem direta, frases curtas, números sempre com fonte._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/skills/escrever-documento.md` mantendo a estrutura do arquivo. Dados: <tipos de documento; tom e estilo; estrutura padrão; regras de citação de fontes>. Escreva como receita numerada e curta. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `03-agentes/skills/revisar-entrega.md` · Skill — Revisar Entrega

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | ANTES de mover qualquer coisa de _rascunhos para a pasta final |
| **Seções** | Objetivo · Passo a passo · Formato do parecer · Regras |
| **Dados que você traz** | o que será auditado, fontes de verdade a conferir, formato do parecer |

**Como preencher:** Mantenha a regra: quem revisa não é quem produziu e nunca marca 'aprovado'. Skill é uma receita curta: quando usar, passos, verificação final. Acrescente só os passos específicos do projeto; não repita regras dos guardrails.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/skills/revisar-entrega.md` mantendo a estrutura do arquivo. Dados: <o que será auditado; fontes de verdade a conferir; formato do parecer>. Mantenha a regra: quem revisa não é quem produziu e nunca marca 'aprovado'. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `03-agentes/skills/trabalhar-issue.md` · Skill: trabalhar-issue

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | o usuário colar uma issue (Linear, Jira, GitHub, planilha ou texto livre), digitar /issue ou pedir "trabalhe esta tarefa" |
| **Seções** | 1. O que uma issue precisa ter (contrato) · 2. Passo a passo · 3. Regras por modo · 4. Relatório final (formato fixo, para colar como comentário) · 5. O que não fazer |

**Como preencher:** Gerado pela factory; não precisa preencher. Define o contrato da issue (o que a issue colada deve conter), a checagem do modo e o formato do relatório que você cola de volta como comentário.

### 7.7 04-qualidade/

#### `04-qualidade/checklist-revisao.md` · Checklist de Revisão

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | revisar uma entrega (usado pela skill revisar-entrega) |
| **Seções** | Conteúdo · Forma · Técnico (se código/automação) · Itens do projeto |
| **Dados que você traz** | itens de conteúdo, itens de forma, itens técnicos, itens próprios do projeto |

**Como preencher:** Cada item deve ser verificável com sim/não.

**Exemplo (do próprio arquivo):** _[ ]  Totais da planilha batem com a soma das notas_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/04-qualidade/checklist-revisao.md` mantendo a estrutura do arquivo. Dados: <itens de conteúdo; itens de forma; itens técnicos; itens próprios do projeto>. Cada item deve ser verificável com sim/não. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `04-qualidade/definicao-de-pronto.md` · Definição de Pronto

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | for declarar uma entrega como concluída |
| **Seções** | Estados de um artefato |
| **Dados que você traz** | critérios obrigatórios de entrega, critérios específicos do projeto, quem aprova cada tipo de entrega |
| **Pré-preenchido no startup** | métrica de sucesso e quem aprova |

**Como preencher:** Liste como checklist e mantenha a tabela de status.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/04-qualidade/definicao-de-pronto.md` mantendo a estrutura do arquivo. Dados: <critérios obrigatórios de entrega; critérios específicos do projeto; quem aprova cada tipo de entrega>. Liste como checklist e mantenha a tabela de status. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.8 05-referencias/exemplos-de-saida/

#### `05-referencias/exemplos-de-saida/exemplo-documento.md` · Exemplo de Saída — Relatório

| | |
|---|---|
| **Níveis** | ⚪ opcional (Complexo) |
| **O agente lê quando** | precisar ver o padrão-ouro de uma entrega |
| **Seções** | Divergências · Próximos passos · Fontes |
| **Dados que você traz** | entrega real aprovada para usar de padrão-ouro, dados sensíveis a mascarar |

**Como preencher:** Apenas formate e anonimize; não altere o conteúdo.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/05-referencias/exemplos-de-saida/exemplo-documento.md` mantendo a estrutura do arquivo. Dados: <entrega real aprovada para usar de padrão-ouro; dados sensíveis a mascarar>. Apenas formate e anonimize; não altere o conteúdo. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.9 05-referencias/schemas/

#### `05-referencias/schemas/exemplo-payload.md` · Schemas e Payloads de Exemplo

| | |
|---|---|
| **Níveis** | ⚪ opcional (Complexo) |
| **O agente lê quando** | precisar do formato de dados de entrada/saída |
| **Seções** | Estrutura de cada item · Exemplo JSON · Exemplo CSV |
| **Dados que você traz** | campos de entrada/saída, tipos e obrigatoriedade, 1 a 2 exemplos fictícios |

**Como preencher:** Gere JSON/CSV válidos com dados fictícios.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/05-referencias/schemas/exemplo-payload.md` mantendo a estrutura do arquivo. Dados: <campos de entrada/saída; tipos e obrigatoriedade; 1 a 2 exemplos fictícios>. Gere JSON/CSV válidos com dados fictícios. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.10 05-referencias/templates/

#### `05-referencias/templates/template-documento.md` · Template de Documento

| | |
|---|---|
| **Níveis** | 🔴 |
| **O agente lê quando** | criar um documento novo no padrão da casa |
| **Dados que você traz** | seções padrão, tom, tipos de documento atendidos |

**Como preencher:** Mantenha o bloco de cabeçalho de rastreabilidade.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/05-referencias/templates/template-documento.md` mantendo a estrutura do arquivo. Dados: <seções padrão; tom; tipos de documento atendidos>. Mantenha o bloco de cabeçalho de rastreabilidade. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `05-referencias/templates/template-prompt.md` · Template de Prompt

| | |
|---|---|
| **Níveis** | ⚪ opcional (Complexo) |
| **O agente lê quando** | criar um prompt reutilizável para uma tarefa |
| **Dados que você traz** | tarefas recorrentes, regras fixas de todo prompt, formato de saída padrão |

**Como preencher:** Inclua um exemplo preenchido real do projeto.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/05-referencias/templates/template-prompt.md` mantendo a estrutura do arquivo. Dados: <tarefas recorrentes; regras fixas de todo prompt; formato de saída padrão>. Inclua um exemplo preenchido real do projeto. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.11 06-decisoes/

#### `06-decisoes/ADR-000-modelo.md` · ADR-000 — Modelo de Registro de Decisão

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | registrar uma nova decisão importante |
| **Seções** | Contexto · Decisão · Alternativas consideradas · Consequências |
| **Dados que você traz** | situação que exigiu decidir, decisão tomada, alternativas com prós e contras, consequências e riscos, decisores e data |

**Como preencher:** Crie o arquivo a partir do ADR-000-modelo.md com o próximo número.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/06-decisoes/ADR-000-modelo.md` mantendo a estrutura do arquivo. Dados: <situação que exigiu decidir; decisão tomada; alternativas com prós e contras; consequências e riscos; decisores e data>. Crie o arquivo a partir do ADR-000-modelo.md com o próximo número. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `06-decisoes/ADR-001-exemplo.md` · ADR-001 — Exemplo: Extração via PDF com texto (sem OCR)

| | |
|---|---|
| **Níveis** | ⚪ opcional (Complexo) |
| **O agente lê quando** | entender por que a extração usa leitura de PDF com texto |
| **Seções** | Contexto · Decisão · Alternativas consideradas · Consequências |
| **Dados que você traz** | situação que exigiu decidir, decisão tomada, alternativas com prós e contras, consequências e riscos, decisores e data |

**Como preencher:** Crie o arquivo a partir do ADR-000-modelo.md com o próximo número.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/06-decisoes/ADR-001-exemplo.md` mantendo a estrutura do arquivo. Dados: <situação que exigiu decidir; decisão tomada; alternativas com prós e contras; consequências e riscos; decisores e data>. Crie o arquivo a partir do ADR-000-modelo.md com o próximo número. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

## 8. O ciclo de trabalho (com ou sem ferramenta de gestão)

```
STARTUP -> PLANEJAMENTO (v0) -> EXECUÇÃO -> REVIEW -> PLANEJAMENTO (v1) -> ...
```

| Etapa | `MODO.md` | O que acontece | Quem |
|---|---|---|---|
| Startup | STARTUP | Perguntas, nível, pacote aplicado | Agente + humano aprova |
| Planejamento | PLANEJAMENTO | Uma tarefa por arquivo do SOURCE; no fim, prompt PL gera as tarefas de execução com IDs | Humano decide, agente redige |
| Execução | EXECUCAO | Uma tarefa por vez, colada no agente (`/issue` ou skill `trabalhar-issue`); o agente devolve um relatório | Agente executa, humano aprova |
| Review | EXECUCAO (não é modo) | Revisão de cada entrega: aprovada, ressalvas ou reprovada; achados viram tarefas do próximo ciclo | Humano |
| Próximo ciclo | PLANEJAMENTO | `ciclo: v(N+1)`; prompt PNEXT gera tarefas só para os arquivos afetados | Humano |

### 8.1 A tarefa como prompt

Cada tarefa (issue do Linear, card de outra ferramenta ou um item de lista) é um **prompt descartável**: o que vale fica no SOURCE. Contrato mínimo da tarefa: objetivo, IDs que ela cobre, arquivos do SOURCE de referência, critério de pronto e o que está fora. O agente nunca acessa a ferramenta de gestão: você cola a tarefa e cola de volta o relatório.

### 8.2 IDs e cobertura

| Tipo | Significado | Arquivo |
|---|---|---|
| `ENT-nn` | Entrega do escopo | `00-produto/visao-e-escopo.md` |
| `RF-nn` | Requisito funcional | `00-produto/requisitos.md` |
| `RNF-nn` | Requisito não funcional | `00-produto/requisitos.md` |
| `RN-nn` | Regra de negócio | `01-dominio/regras-de-negocio.md` |

| Comando | Para quê |
|---|---|
| `python tools/cobertura.py ids` | Lista os IDs definidos no SOURCE |
| `python tools/cobertura.py proximo RF` | Próximo número livre de um tipo |
| `python tools/cobertura.py matriz` | Gera ou atualiza `ARTEFATO/_logs/matriz-cobertura.md` |
| `python tools/cobertura.py checar` | Confere IDs × tarefas pela matriz |
| `python tools/cobertura.py checar --csv export.csv` | Confere com a exportação da ferramenta (Linear, Jira...) |
| `python tools/nivel.py verificar` | Confere se o SOURCE está conforme o nível |

Todo ID precisa de pelo menos uma tarefa (ou `n/a (motivo)` na matriz). O CI só bloqueia em EXECUCAO.

## 9. Sem Linear

| Situação | Como fazer |
|---|---|
| Outra ferramenta (Jira, Trello, Notion, GitHub Issues) | Mesmo contrato de tarefa; use a chave da ferramenta em branches e commits; exporte CSV para o `cobertura.py checar --csv` (coluna de chave configurável com `--coluna-chave`) |
| Nenhuma ferramenta | Use a própria `matriz-cobertura.md` como lista de tarefas: coluna Issue(s) com códigos simples (`T-01`), Status e Review preenchidos à mão |
| Agente sem terminal | Siga os passos manuais do `STARTUP.md` (seção 7) e preencha a matriz à mão |

## 10. Promover de nível

1. Mude `MODO.md` para PLANEJAMENTO (comece um novo ciclo).
2. Um humano roda `python tools/nivel.py promover --nivel MEDIO --origem niveis/medio.zip` para ver o que muda e repete com `--aplicar` (copia só os arquivos novos; agentes não rodam este comando).
3. Atualize o nível em `MODO.md` e peça ao agente para atualizar o mapa do `contexto-master.md`.
4. Crie uma tarefa por arquivo novo e preencha pela seção 7.
5. Rode `nivel.py verificar` e `cobertura.py checar`.

Sinais de que está na hora:
- Surgiu uma integração crítica (pagamento, fiscal) ou dados pessoais de clientes
- Mais de um agente ou automação encadeada passou a rodar em produção
- Mais de 2 pessoas passaram a aprovar entregas
- O mesmo erro de contexto se repete (a IA 'esquece' regras): falta um arquivo do próximo nível

## 11. Problemas comuns

| Sintoma | Causa | O que fazer |
|---|---|---|
| Agente edita o SOURCE em EXECUCAO | Regra ignorada | Reverta e peça proposta em `_propostas-source/` |
| `verificar` reprova por `< >` | Arquivo com marcador | Preencha ou escreva `a confirmar` |
| `cobertura checar` acusa ID sem tarefa | Requisito novo sem issue | Crie a tarefa ou marque `n/a (motivo)` |
| ID duplicado | Numeração manual | Use `cobertura.py proximo <TIPO>` |
| Agente lê o SOURCE inteiro | Mapa “leia quando” incompleto | Atualize o `contexto-master.md` |
| Valores diferentes em dois arquivos | Assunto em dois lugares | Mantenha em um só e aponte para ele |

## 12. Links

- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
- Visão geral: `CONTEXTO-FRAMEWORKS.md`
- Estrutura de referência no Linear: docs 13 a 16 (time SaaS)
