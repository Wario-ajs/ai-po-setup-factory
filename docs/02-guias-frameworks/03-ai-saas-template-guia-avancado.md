# 03 · Guia avançado do setup SaaS (`ai-saas-template` v5.7)

> Referência do setup para produtos SaaS (clientes assinam e usam pela web ou app): como o projeto começa, como o trabalho anda em fatias, que skills e agentes vêm instalados, quanto custa em tokens e, arquivo por arquivo, como preencher o SOURCE. Vale **com ou sem** Linear: a fonte da verdade é o SOURCE e o `BACKLOG.md`.
> **Repositório:** https://github.com/Wario-ajs/ai-saas-template · **Factory:** https://github.com/Wario-ajs/ai-po-setup-factory · **Contexto geral:** `CONTEXTO-FRAMEWORKS.md`

## 0. O que mudou na v5 (leia primeiro)

> **Setup**, não mais *framework*: o template traz skills, subagentes, hooks e o cockpit prontos para **uma pessoa** levar uma hipótese de negócio a um produto testável, gastando pouco. A factory se chama `ai-po-setup-factory` (antes `ai-template-factory`).

| Versão | O que entrou |
|---|---|
| 5.0 | Catálogo de skills e subagentes (Superpowers, ECC, Ponytail), orçamento de tokens, `BACKLOG.md` por fatias, skill de P.O., `versionar` e GitHub obrigatório, `brainstorming` sem Ficha |
| 5.1 | Skills de front-end (`design-system`, `componentes`, `acessibilidade`, `desempenho-web`, `testes-interface`) |
| 5.2 | Economia de design (uma skill de direção e uma de polimento) e `equipar.py medir` |
| 5.3 a 5.5 | Cockpit: painel local, overlay do Windows, barra de status, extensão do VS Code |
| 5.6 | Aba Produto, histórico de datas do backlog, hipótese por fatia (`FATIAS.md`) e seção **Hipótese de negócio** no SOURCE |
| 5.7 | Cores do cockpit pelo agente; `THIRD_PARTY_NOTICES.md` e licença MIT |

### 0.1 Startup: com a Ficha da Hipótese ou com brainstorming
**Requisitos:** Python 3.10+ no PATH (não o atalho da Microsoft Store), Git, GitHub CLI (`gh auth login`) e Claude Code.

- **Com Ficha** (Discovery SaaS, docs 17 a 20): coloque o `.md` congelado na pasta e digite `/startup ficha.md`. O agente roda `python tools/startup.py ficha ficha.md` e separa **bloqueios** (perguntados antes de começar, numa rodada só) de **pendências** (viram `a confirmar` em `ARTEFATO/_logs/pendencias-startup.md`). Depois do "aprovado", a Ficha vai para `ARTEFATO/_logs/discovery/` e o SOURCE é pré-preenchido, incluindo a **Hipótese de negócio**.
- **Sem Ficha:** antes das perguntas da seção 4, a skill `brainstorming` faz uma pergunta por vez até fechar quem tem o problema, a dor, a hipótese, o mínimo que entrega valor, a métrica e o que fica de fora; propõe 2 ou 3 caminhos e você escolhe.

### 0.2 Equipamento: o padrão já vem instalado
Logo após aplicar o nível, `python tools/equipar.py selecionar C1,C2,C3,C4,C5` instala as skills e os subagentes que o contexto pede (acrescente `--sem-banco`, `--sem-tela` ou `--api`).

| Camada | Itens | Quando entra |
|---|---|---|
| Base (todo projeto) | `ponytail` (código enxuto, sem cortar segurança, validação e testes), `versionar`, `priorizar-backlog`, `trabalhar-issue`, `retomar-sessao`, `fechar-sessao`, `manter-contexto`, `equipar-projeto` | sempre |
| Método | `planejar-fatia`, `testar-antes`, `depurar`, `verificar-pronto` | sempre |
| Técnicas | `dados` · `seguranca-lgpd` · `cobranca` · `api` · `publicar` · `medir-uso` | banco · dados ou contas ≥ 1 · receita ≥ 1 · integrações ≥ 1 · ao ir ao ar · antes do lançamento |
| Front-end | `interface`, `design-system`, `componentes`, `acessibilidade`, `desempenho-web`, `testes-interface` | produto com tela |
| Subagentes | `revisor` (ao fechar a fatia) · `revisor-seguranca` (modelo forte) | sempre · dados = 2, contas = 2 ou cobrança |
| MCPs | nenhum por padrão; Playwright só nas fatias com tela | pela etapa de equipamento |

Itens fora do padrão ficam em `catalogo/` (instale com `python tools/equipar.py adicionar <nome>`, remova com `remover`).

**A etapa de equipamento continua** (`/equipar`, no startup e a cada fatia nova): ela usa o contexto do startup e o Superpowers e o ECC como referência para recomendar extras, mostrando custo e licença de cada item. Você escolhe; só entra o aprovado, registrado em `EQUIPAMENTO.md` §3.
- **Design:** no máximo **uma** skill de direção (`frontend-design` ou `ui-ux-pro-max`) e **uma** de polimento (`Impeccable` ou `Taste Skill`), mais `web-design-guidelines` antes de publicar. Polimento uma vez ao fechar a fatia; capturas de tela só do fluxo principal.
- Frameworks específicos (Next.js, Tailwind etc.) entram só aqui, pela stack escolhida.

### 0.3 Orçamento de tokens
| Medida | Limite inicial | Como medir |
|---|---|---|
| Custo fixo do setup padrão | até **3%** da janela de 200 mil | `python tools/equipar.py orcamento` (estimativa; ensaio: 0,8%) |
| Extras do equipamento (inclui MCPs) | até **2%** | `/context` |
| Subagentes | até **20%** do gasto de cada fatia | cockpit, aba Produto |

Registre antes e depois de mudar o equipamento: `python tools/equipar.py medir <etiqueta> [tokens do /context]` grava em `ARTEFATO/_logs/custo.md`. Os limites serão calibrados com o primeiro projeto real.

Economia que já vinha da v4 e continua: `MODO.md` e `AGENTS.md` enxutos; hook de início com `contexto.py resumo`; `contexto.py refs`, `mapa` e `orcamento`; hook `guarda` (bloqueia edição proibida pelo modo); arquivos "para humanos" que o agente não lê sem pedido.

### 0.4 Backlog por fatias e skill de P.O.
- As tarefas vivem no **`BACKLOG.md`**, editado só por `python tools/backlog.py`. **Linear e Trello são opcionais** (docs 13 a 16); o setup funciona sem nenhum.
- Três épicos: **stack** (arquitetura, dados, APIs), **features** (funções sobre a stack) e **interface** (experiência e acabamento; a tela básica faz parte da feature).
- Entrega em **fatias**: o menor passo de valor que atravessa os três épicos (cadastro → uso principal → pagamento...). Segurança, LGPD e testes entram na definição de pronto de cada tarefa.
- Skill **`priorizar-backlog`**: todo item novo responde "sem isso dá para testar a hipótese?" (se der, vai para `depois`). Ordem: crítico → fatia atual → o que destrava mais → menor esforço, respeitando dependências. Ela sugere; você aprova. Uma tarefa em andamento por vez.
- Cada mudança de status grava data em `ARTEFATO/_logs/backlog-historico.jsonl` (tempo de ciclo, burnup e previsão no cockpit).

| Comando | Para quê |
|---|---|
| `backlog.py nova "título" --epico features --fatia 1 --depende TSK-001 --refs RF-01` | Nova tarefa (`--prio critico\|agora\|depois`, `--esforco P\|M\|G`) |
| `backlog.py proxima` | Próxima tarefa liberada |
| `backlog.py mover TSK-001 fazendo\|revisao\|feito` | Muda o status (uma em andamento por vez) |
| `backlog.py fatia 1 --testa "..." --sinal "..."` | O que a fatia testa da hipótese, em `FATIAS.md` |
| `backlog.py cobertura` | Liga os IDs do SOURCE às tarefas na matriz |

### 0.5 GitHub obrigatório
Logo após o startup e o equipamento, a skill `versionar` cria o repositório **privado** com o nome do projeto (`gh repo create`), com sua confirmação. Depois, **um commit por tarefa**, só com `verificar-pronto` cumprido e a revisão aprovada: `tipo(épico): título (TSK-001)`, com busca de segredos no diff antes. Nunca `--force`.

### 0.6 Cockpit (não gasta tokens)
Painel local que lê os arquivos do projeto; o agente nunca lê o cockpit.

| Onde | Como abrir |
|---|---|
| Navegador integrado (app Claude, VS Code) ou qualquer navegador | `/cockpit` ou `python tools/cockpit.py --abrir` → `http://127.0.0.1:8765` |
| Extensão do VS Code (aba + barra de status) | `python tools/extensao.py instalar` |
| Overlay do Windows (sempre visível) | `/overlay` ou `python tools/overlay.py` |
| Barra de status do Claude Code | automática |

Abas: **[1] Painel** (tokens, fatias, épicos, sessões, atividade), **[2] Backlog** (kanban), **[3] Biblioteca** (`.md` do projeto renderizados), **[4] Produto** (hipótese, prontidão para lançamento, tempo até o primeiro valor, burnup, tempo de ciclo e vazão, bloqueios, previsão da fatia com ≥ 10 tarefas concluídas, disciplina de escopo, custo por entrega). Cores pelo agente (Claude, Gemini, ChatGPT, Copilot, Cursor); para trocar: `python tools/cockpit.py --tema gemini`.

## 1. Quando usar

- Produto com contas de usuário, planos e (agora ou depois) cobrança
- Sistema multiempresa (vários clientes isolados)
- Produto com API, painel web ou app

| Não use para | Use |
|---|---|
| Automação, agente ou ferramenta interna | `ai-project-template` (doc 02) |
| Jogo | `ai-game-framework`, da `ai-game-factory` (doc 04) |

**No Linear (opcional):** Time **SaaS**: docs 13 a 16. Antes do setup, o **Discovery de SaaS** (docs 17 a 23) entrega a Ficha da Hipótese que responde ao startup.

## 2. Como iniciar um projeto

1. No GitHub, abra [ai-saas-template](https://github.com/Wario-ajs/ai-saas-template) → **Use this template** → *Download ZIP* (ou clone) e abra a pasta **localmente**.
2. No Claude Code, digite `/startup` (com Ficha: `/startup ficha.md`). Em Cowork ou Codex, `startup`.
3. Sem Ficha, passe pelo `brainstorming`; depois responda às perguntas da seção 4.
4. Aprove o **diagnóstico** (nível, arquivos, pré-preenchimento).
5. O agente aplica o pacote do nível, pré-preenche o SOURCE (incluindo a hipótese), instala o equipamento padrão e faz a rodada de equipamento.
6. `concluir` renomeia a pasta; a skill `versionar` cria o repositório privado no GitHub.
7. Preencha o SOURCE (seção 7) e crie as tarefas da **fatia 1** com `priorizar-backlog`, registrando o que ela testa (`backlog.py fatia 1 --testa ...`).
8. Mude `MODO.md` para **EXECUCAO** e siga a fila: `backlog.py proxima` → tarefa → `verificar-pronto` → revisão → commit. Acompanhe pelo cockpit.

## 3. Nome do projeto

Formato: `<prefixo>-<nome-curto>` (minúsculas, hífens, até 40 caracteres).

| Prefixo | Tipo |
|---|---|
| `saas-` | produto SaaS |

## 4. Perguntas do startup

### 4.1 Pontuação (0, 1 ou 2 por pergunta)

| # | Tema | 0 | 1 | 2 |
|---|---|---|---|---|
| C1 | Clientes e receita | Sem cobrança ainda (validação/beta grátis) | Assinatura paga, B2C ou poucos clientes B2B | Muitos pagantes ou B2B com contrato/SLA |
| C2 | Contas e permissões | Um tipo de usuário, sem times | Contas com times e 2 a 3 papéis | Multi-empresa com papéis granulares, SSO ou auditoria |
| C3 | Dados | Só e-mail e dados do próprio produto | Dados pessoais comuns (nome, telefone, endereço) | Dados sensíveis, financeiros ou fiscais |
| C4 | Integrações | 0 ou 1, de baixo risco | Gateway de pagamento ou 2 a 4 APIs | 5 ou mais, ou críticas (fiscal/NF, ERP, banco) |
| C5 | Escopo e equipe | 1 a 2 módulos, 1 pessoa | 3 a 5 módulos, 2 a 3 pessoas | 6 ou mais módulos ou 4 ou mais pessoas |

Faixas: 🟢 SIMPLES 0 a 3 · 🟡 MÉDIO 4 a 7 · 🔴 COMPLEXO 8 a 10. Três ou mais respostas 2 → COMPLEXO.
- C1 ≥ 1 → no mínimo MEDIO (cobrança exige planos, assinaturas e isolamento entre clientes).
- C3 ≥ 2 → no mínimo MEDIO (dados sensíveis, financeiros ou fiscais (LGPD)).
- C4 ≥ 2 → no mínimo MEDIO (integração crítica).
- Na dúvida, fique no nível menor e promova depois (seção 10).

### 4.2 Contexto técnico

| # | Pergunta | Opções |
|---|---|---|
| D1 | Stack | Next.js + Postgres · Supabase · Python/FastAPI · low-code · não sei |
| D2 | Cobrança | Stripe · Asaas · Pagar.me · ainda não cobra |
| D3 | Login | e-mail e senha · Google · SSO · não sei |

## 5. Os três níveis

**🟢 Simples** — 12 arquivos obrigatórios. Adiciona: `contexto-master.md`, `00-produto/visao-e-escopo.md`, `00-produto/requisitos.md`, `02-tecnico/stack.md`, `02-tecnico/arquitetura.md`, `02-tecnico/modelo-de-dados.md`, `02-tecnico/autenticacao-e-permissoes.md`, `03-agentes/guardrails.md`, `03-agentes/skills/escrever-codigo.md`, `03-agentes/skills/revisar-entrega.md`, `04-qualidade/definicao-de-pronto.md`, `03-agentes/skills/trabalhar-issue.md`

**🟡 Médio** — 27 arquivos obrigatórios. Adiciona: `00-produto/personas-e-jornadas.md`, `00-produto/planos-e-precos.md`, `01-dominio/glossario.md`, `01-dominio/regras-de-negocio.md`, `02-tecnico/convencoes.md`, `02-tecnico/contratos-de-api.md`, `02-tecnico/multi-tenancy.md`, `02-tecnico/cobranca-e-assinaturas.md`, `03-agentes/skills/implementar-endpoint.md`, `03-agentes/skills/criar-migracao.md`, `04-qualidade/seguranca-e-lgpd.md`, `04-qualidade/estrategia-de-testes.md`, `04-qualidade/checklist-revisao.md`, `07-operacao/roadmap-e-releases.md`, `06-decisoes/ADR-000-modelo.md`. Opcionais: `00-produto/metricas-de-produto.md`, `02-tecnico/infra-e-observabilidade.md`, `03-agentes/skills/escrever-documento.md`

**🔴 Complexo** — 32 arquivos obrigatórios. Adiciona: `00-produto/metricas-de-produto.md`, `02-tecnico/infra-e-observabilidade.md`, `07-operacao/suporte-e-incidentes.md`, `01-dominio/fontes-de-verdade.md`, `05-referencias/templates/template-documento.md`. Opcionais: `03-agentes/skills/escrever-documento.md`, `03-agentes/papeis-e-fluxo.md`, `05-referencias/exemplos-de-saida/exemplo-documento.md`, `05-referencias/schemas/exemplo-payload.md`, `05-referencias/templates/template-prompt.md`, `06-decisoes/ADR-001-exemplo.md`

## 6. Mapa de pastas e arquivos

### 6.1 Pastas do SOURCE

| Pasta | Função | Quando o agente lê | Níveis |
|---|---|---|---|
| `contexto-master.md` | Resumo de até 2 páginas do produto e mapa “leia quando”. Primeiro arquivo que o agente lê. | Toda sessão | 🟢🟡🔴 |
| `00-produto/` | Visão, escopo do MVP, requisitos (RF, RNF), personas, planos e preços, métricas. | Ao decidir o que construir | 🟢🟡🔴 |
| `01-dominio/` | Glossário, regras de negócio (RN) e fontes de verdade. | Ao tratar regra de negócio | 🟡🔴 |
| `02-tecnico/` | Stack, arquitetura, modelo de dados (DAD), contratos de API (API), multi-tenancy, autenticação, cobrança, infra (INF). | Ao escrever código | 🟢🟡🔴 |
| `03-agentes/` | Guardrails, papéis e skills (implementar endpoint, criar migração, trabalhar issue...). | Toda sessão e por tarefa | 🟢🟡🔴 |
| `04-qualidade/` | Definição de pronto, checklist de revisão, segurança e LGPD, estratégia de testes. | Ao entregar, revisar e testar | 🟢🟡🔴 |
| `05-referencias/` | Modelos, exemplos aprovados e schemas de payload. | Ao gerar saídas no padrão | 🔴 (+ opcionais) |
| `06-decisoes/` | ADRs. | Antes de mudar uma decisão antiga | 🟡🔴 |
| `07-operacao/` | Roadmap e releases, suporte e incidentes. | Ao planejar versões e operar | 🟡🔴 |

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
| `BACKLOG.md` | Tarefas por épico e fatia, com prioridade, esforço, status e dependências. | Só pelo `tools/backlog.py` (seção 0.4). |
| `FATIAS.md` | O que cada fatia testa da hipótese e o sinal esperado. | `backlog.py fatia N --testa ... --sinal ...`. |
| `EQUIPAMENTO.md` | Equipamento padrão, catálogo do template e o escolhido para o projeto. | A skill `equipar-projeto` registra. |
| `THIRD_PARTY_NOTICES.md` | Créditos e licenças MIT das skills adaptadas. | Não editar. |
| `tools/` | `startup.py`, `nivel.py`, `cobertura.py`, `contexto.py`, `backlog.py`, `equipar.py`, `cockpit.py`, `produto.py`, `eventos.py`, `overlay.py`, `statusline.py`, `extensao.py`. | Use pelo terminal; agentes não editam. |
| `cockpit/` · `tools/vscode-cockpit/` | Página do cockpit e extensão do VS Code. | Não editar. |
| `catalogo/` | Skills e subagentes disponíveis e não instalados. | `equipar.py adicionar <nome>`. |
| `.claude/` | Skills, subagentes, comandos (`/issue`, `/status`, `/fechar`, `/equipar`, `/cockpit`, `/overlay`) e `settings.json` com os hooks e a barra de status. | Só a skill `equipar-projeto` adiciona itens. |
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

#### `contexto-master.md` · Contexto Master — <Nome do SaaS>

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | SEMPRE — é o primeiro arquivo que todo agente lê |
| **Seções** | 0. 🚦 Modo do projeto · 1. Produto em 3–5 linhas · 2. Clientes e usuários · 3. Regras inegociáveis (máx. 7) · 4. Mapa do SOURCE — "leia quando..." · 5. Onde gravar o que você gerar · 6. Como trabalhar |
| **Dados que você traz** | nome do projeto, objetivo em 3-5 linhas, perfis de usuário e o que fazem com o resultado, 3 a 7 regras inegociáveis, módulos mantidos |
| **Pré-preenchido no startup** | produto, clientes e usuários, regras inegociáveis; mapa só com arquivos existentes |

**Como preencher:** Preencha todas as seções, monte o mapa 'leia quando' só com arquivos que existem e mantenha até 2 páginas. Reexecute ao final do planejamento para atualizar o mapa.

**Exemplo (do próprio arquivo):** _SaaS que recebe as notas fiscais de serviço de pequenos escritórios, confere retenções e avisa divergências antes do fechamento, para reduzir multas e retrabalho do contador._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/contexto-master.md` mantendo a estrutura do arquivo. Dados: <nome do projeto; objetivo em 3-5 linhas; perfis de usuário e o que fazem com o resultado; 3 a 7 regras inegociáveis; módulos mantidos>. Preencha todas as seções, monte o mapa 'leia quando' só com arquivos que existem e mantenha até 2 páginas. Reexecute ao final do planejamento para atualizar o mapa. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

### 7.2 00-produto/

#### `00-produto/metricas-de-produto.md` · Métricas de produto

| | |
|---|---|
| **Níveis** | 🔴 |
| **O agente lê quando** | instrumentar eventos, montar painel ou medir sucesso de uma feature |
| **Seções** | North Star · Funil · Eventos (padrão de nomes: `objeto_acao` no passado) · Métricas de negócio |
| **Dados que você traz** | North Star, etapas do funil e metas, eventos a medir, métricas de negócio |

**Como preencher:** Use nomes de evento no padrão objeto_acao e nunca coloque dados pessoais em propriedades.

**Exemplo (do próprio arquivo):** _<Métrica única que representa valor entregue.>  notas conferidas por semana por conta ativa._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/00-produto/metricas-de-produto.md` mantendo a estrutura do arquivo. Dados: <North Star; etapas do funil e metas; eventos a medir; métricas de negócio>. Use nomes de evento no padrão objeto_acao e nunca coloque dados pessoais em propriedades. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `00-produto/visao-e-escopo.md` · Hipótese de negócio (seção nova na v5.6)

A primeira seção do arquivo passa a ser **Hipótese de negócio**: *acreditamos que [quem] tem [problema] e vai [comportamento observável] se oferecermos [solução]; saberemos que é verdade quando [métrica e limite]*. O startup a pré-preenche pela Ficha; o cockpit a mostra no topo da aba Produto, junto da seção **Métricas de sucesso**. Sem as duas, o item "Hipótese e métrica escritas" da prontidão para lançamento fica pendente.

#### `00-produto/personas-e-jornadas.md` · Personas e jornadas

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | desenhar fluxo, tela, onboarding ou mensagem para o usuário |
| **Seções** | Personas (máx. 3) · Jornada principal (do cadastro ao valor) · Onboarding |
| **Dados que você traz** | até 3 personas com dor e sucesso, etapas da jornada até o primeiro valor, momento 'aha', passos do onboarding |

**Como preencher:** Monte a tabela de personas e a jornada com riscos de abandono.

**Exemplo (do próprio arquivo):** _Carla, dona de escritório contábil · 6 funcionários, 120 clientes · Multas por retenção errada · Zero divergência no fechamento_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/00-produto/personas-e-jornadas.md` mantendo a estrutura do arquivo. Dados: <até 3 personas com dor e sucesso; etapas da jornada até o primeiro valor; momento 'aha'; passos do onboarding>. Monte a tabela de personas e a jornada com riscos de abandono. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `00-produto/planos-e-precos.md` · Planos e preços

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | algo depender de plano, limite, trial ou preço |
| **Seções** | Regras comerciais |
| **Dados que você traz** | planos com preço e limites, regras de trial, o que acontece no limite, upgrade/downgrade, inadimplência e cancelamento |
| **Pré-preenchido no startup** | planos e preços citados (o resto 'a confirmar') |

**Como preencher:** Valores só neste arquivo; o que não foi decidido fica 'a confirmar'.

**Exemplo (do próprio arquivo):** _Grátis · R$ 0 · — · 1 usuário, 20 notas/mês · Conferência básica_ / _Pro · R$ 149 · R$ 1.490 · 5 usuários, 1.000 notas/mês · + alertas e exportação_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/00-produto/planos-e-precos.md` mantendo a estrutura do arquivo. Dados: <planos com preço e limites; regras de trial; o que acontece no limite; upgrade/downgrade; inadimplência e cancelamento>. Valores só neste arquivo; o que não foi decidido fica 'a confirmar'. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `00-produto/requisitos.md` · Requisitos (PRD enxuto)

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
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
| **Seções** | Problema · Objetivo · Resultado esperado (o que o usuário recebe) · Dentro do escopo · Fora do escopo (importante: evita que o agente "ajude demais") · Premissas e restrições · Métricas de sucesso |
| **Dados que você traz** | problema, objetivo mensurável, resultado esperado, itens dentro do escopo, itens fora do escopo, premissas e restrições, métricas (hoje e meta) |
| **Pré-preenchido no startup** | problema, objetivo, escopo do MVP, fora do escopo, métrica, prazo |

**Como preencher:** Escreva de forma objetiva; o 'fora do escopo' deve ser explícito.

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
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | criar ou alterar estrutura técnica, dados ou integração |
| **Seções** | Visão geral · Diagrama · Componentes · Integrações e conectores (APIs, ERPs, MCPs) · Modelo de dados (resumo) · Decisões relevantes |
| **Dados que você traz** | componentes e responsabilidades, integrações (sistema, tipo, autenticação), o que o agente pode e não pode fazer em cada integração, fluxo de dados, entidades principais |

**Como preencher:** Inclua um diagrama Mermaid e a tabela de integrações com 'pode' e 'não pode'.

**Exemplo (do próprio arquivo):** _ERP · API · token (vault) · consultar fornecedores · lançar títulos_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/arquitetura.md` mantendo a estrutura do arquivo. Dados: <componentes e responsabilidades; integrações (sistema, tipo, autenticação); o que o agente pode e não pode fazer em cada integração; fluxo de dados; entidades principais>. Inclua um diagrama Mermaid e a tabela de integrações com 'pode' e 'não pode'. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/autenticacao-e-permissoes.md` · Autenticação e permissões

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | login, cadastro, convite, papel ou permissão |
| **Seções** | Autenticação · Papéis · Matriz de permissões |
| **Dados que você traz** | provedor de autenticação, métodos de login, papéis, matriz de permissões |
| **Pré-preenchido no startup** | login (D3) e papéis citados |

**Como preencher:** Monte a matriz ação x papel com ✅/⛔.

**Exemplo (do próprio arquivo):** _`owner` · Dono da conta; cobrança e exclusão da conta_ / _`admin` · Gerencia usuários e configurações_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/autenticacao-e-permissoes.md` mantendo a estrutura do arquivo. Dados: <provedor de autenticação; métodos de login; papéis; matriz de permissões>. Monte a matriz ação x papel com ✅/⛔. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/cobranca-e-assinaturas.md` · Cobrança e assinaturas

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | assinatura, pagamento, trial, limite de plano ou nota fiscal da assinatura |
| **Seções** | Provedor · Fonte da verdade da assinatura · Estados da assinatura · Webhooks tratados · Regras |
| **Dados que você traz** | provedor de pagamento, métodos, estados da assinatura e acesso, webhooks tratados, nota fiscal da assinatura |
| **Pré-preenchido no startup** | provedor de cobrança (D2) |

**Como preencher:** Mantenha as regras de idempotência e de fonte da verdade.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/cobranca-e-assinaturas.md` mantendo a estrutura do arquivo. Dados: <provedor de pagamento; métodos; estados da assinatura e acesso; webhooks tratados; nota fiscal da assinatura>. Mantenha as regras de idempotência e de fonte da verdade. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/contratos-de-api.md` · Contratos de API

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | criar ou alterar endpoint, webhook ou integração pública |
| **Seções** | Padrões · Endpoints · Webhooks (enviados e recebidos) |
| **Dados que você traz** | estilo de API, autenticação, endpoints principais com papel, webhooks |
| **IDs** | `API-nn` (Endpoint ou webhook) |

**Como preencher:** Use o padrão de erro do template e marque endpoints assíncronos. Cada item ganha ID próprio na primeira coluna; um item removido vai para a seção “IDs que saíram” da matriz de cobertura, sem reaproveitar o número.

**Exemplo (do próprio arquivo):** _API-02 · POST · `/api/v1/notas` · membro · arquivo XML · `{id, status}` · Assíncrono; status via webhook_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/contratos-de-api.md` mantendo a estrutura do arquivo. Dados: <estilo de API; autenticação; endpoints principais com papel; webhooks>. Use o padrão de erro do template e marque endpoints assíncronos. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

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

#### `02-tecnico/infra-e-observabilidade.md` · Infraestrutura e observabilidade

| | |
|---|---|
| **Níveis** | 🔴 |
| **O agente lê quando** | deploy, ambientes, variáveis, logs, alertas ou custo de infraestrutura |
| **Seções** | Ambientes · Itens de infraestrutura (o que precisa ser construído e verificado) · Deploy · Observabilidade · Backups |
| **Dados que você traz** | ambientes, fluxo de deploy e rollback, ferramentas de log, erro e uptime, backups, limite de custo |
| **IDs** | `INF-nn` (Item de infraestrutura e operação) |

**Como preencher:** Deixe explícito que produção só recebe deploy pelo pipeline. Cada item ganha ID próprio na primeira coluna; um item removido vai para a seção “IDs que saíram” da matriz de cobertura, sem reaproveitar o número.

**Exemplo (do próprio arquivo):** _INF-02 · Deploy automático em staging a cada merge na `main` · PR mesclado aparece em staging em até 10 min_ / _INF-03 · Alerta de erro novo em produção · Erro de teste dispara alerta no canal do time_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/infra-e-observabilidade.md` mantendo a estrutura do arquivo. Dados: <ambientes; fluxo de deploy e rollback; ferramentas de log, erro e uptime; backups; limite de custo>. Deixe explícito que produção só recebe deploy pelo pipeline. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/modelo-de-dados.md` · Modelo de dados

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | criar ou alterar tabela, campo, índice ou migração |
| **Seções** | Entidades · Campos padrão de toda tabela de negócio · Relacionamentos · Regras de migração |
| **Dados que você traz** | entidades principais, quais pertencem ao tenant, dados pessoais por entidade, relacionamentos, ferramenta de migração |
| **IDs** | `DAD-nn` (Entidade de dados) |

**Como preencher:** Inclua o diagrama mermaid e os campos padrão. Cada item ganha ID próprio na primeira coluna; um item removido vai para a seção “IDs que saíram” da matriz de cobertura, sem reaproveitar o número.

**Exemplo (do próprio arquivo):** _DAD-02 · `tenant` · Empresa cliente que assina · — · Razão social, CNPJ_ / _DAD-03 · `usuario` · Pessoa com login · ✅ · Nome, e-mail_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/modelo-de-dados.md` mantendo a estrutura do arquivo. Dados: <entidades principais; quais pertencem ao tenant; dados pessoais por entidade; relacionamentos; ferramenta de migração>. Inclua o diagrama mermaid e os campos padrão. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/multi-tenancy.md` · Multi-tenancy (isolamento entre clientes)

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | qualquer consulta, job ou arquivo com dado de cliente |
| **Seções** | Estratégia · Regras obrigatórias · Teste obrigatório de isolamento · Usuário em vários tenants |
| **Dados que você traz** | estratégia de isolamento, como o tenant_id chega à consulta, usuário em vários tenants |

**Como preencher:** Mantenha as regras obrigatórias e o teste de isolamento.

**Exemplo (do próprio arquivo):** _banco compartilhado com `tenant_id` + Row Level Security no PostgreSQL._

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/02-tecnico/multi-tenancy.md` mantendo a estrutura do arquivo. Dados: <estratégia de isolamento; como o tenant_id chega à consulta; usuário em vários tenants>. Mantenha as regras obrigatórias e o teste de isolamento. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `02-tecnico/stack.md` · Stack Tecnológica

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
| **O agente lê quando** | escolher biblioteca, linguagem, ferramenta ou versão |
| **Seções** | Bibliotecas permitidas · Proibido / não usar · Variáveis de ambiente (apenas nomes, nunca valores) |
| **Dados que você traz** | linguagem e versão, framework, banco/armazenamento, modelo de IA a usar, bibliotecas permitidas e proibidas, nomes (sem valores) das variáveis de ambiente |
| **Pré-preenchido no startup** | stack (D1) |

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
| **Seções** | Nunca fazer · Exige aprovação humana antes · Pode fazer sozinho · Dados sensíveis · Quando em dúvida · Regras específicas de SaaS |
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

#### `03-agentes/skills/criar-migracao.md` · Skill: criar migração

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | criar ou alterar estrutura do banco de dados |
| **Dados que você traz** | ferramenta de migração, regras extras do banco |

**Como preencher:** Mantenha a proibição de executar em produção. Skill é uma receita curta: quando usar, passos, verificação final. Acrescente só os passos específicos do projeto; não repita regras dos guardrails.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/skills/criar-migracao.md` mantendo a estrutura do arquivo. Dados: <ferramenta de migração; regras extras do banco>. Mantenha a proibição de executar em produção. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `03-agentes/skills/escrever-codigo.md` · Skill — Escrever Código

| | |
|---|---|
| **Níveis** | 🟢🟡🔴 |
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

#### `03-agentes/skills/implementar-endpoint.md` · Skill: implementar endpoint

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | criar ou alterar endpoint, rota de API ou webhook |
| **Dados que você traz** | passos extras do projeto, testes obrigatórios adicionais |

**Como preencher:** Mantenha a receita curta (até 10 passos). Skill é uma receita curta: quando usar, passos, verificação final. Acrescente só os passos específicos do projeto; não repita regras dos guardrails.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/03-agentes/skills/implementar-endpoint.md` mantendo a estrutura do arquivo. Dados: <passos extras do projeto; testes obrigatórios adicionais>. Mantenha a receita curta (até 10 passos). O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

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

#### `04-qualidade/estrategia-de-testes.md` · Estratégia de testes

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | escrever, revisar ou decidir quais testes uma entrega precisa |
| **Seções** | Regras |
| **Dados que você traz** | ferramentas de teste, jornadas E2E obrigatórias, cobertura mínima |

**Como preencher:** Mantenha o teste de isolamento de tenant.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/04-qualidade/estrategia-de-testes.md` mantendo a estrutura do arquivo. Dados: <ferramentas de teste; jornadas E2E obrigatórias; cobertura mínima>. Mantenha o teste de isolamento de tenant. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `04-qualidade/seguranca-e-lgpd.md` · Segurança e LGPD

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | tocar em dado pessoal, segredo, permissão ou exportação de dados |
| **Seções** | Dados pessoais tratados · Direitos do titular · Regras de segurança · Suboperadores |
| **Dados que você traz** | dados pessoais tratados com finalidade e base legal, retenção, canal do DPO, suboperadores |
| **Pré-preenchido no startup** | dados pessoais citados (base legal 'a confirmar') |

**Como preencher:** Não invente base legal; use 'a confirmar com jurídico' quando não souber.

**Exemplo (do próprio arquivo):** _e-mail do usuário · login e avisos · execução de contrato · até 90 dias após cancelamento · sistema, suporte_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/04-qualidade/seguranca-e-lgpd.md` mantendo a estrutura do arquivo. Dados: <dados pessoais tratados com finalidade e base legal; retenção; canal do DPO; suboperadores>. Não invente base legal; use 'a confirmar com jurídico' quando não souber. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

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

### 7.12 07-operacao/

#### `07-operacao/roadmap-e-releases.md` · Roadmap e releases

| | |
|---|---|
| **Níveis** | 🟡🔴 |
| **O agente lê quando** | priorizar, planejar uma release ou decidir o que entra no MVP |
| **Seções** | MVP (o que precisa existir para cobrar o primeiro cliente) · Agora / Próximo / Depois · Releases · Feature flags |
| **Dados que você traz** | itens do MVP, agora/próximo/depois, releases com critério de lançamento, uso de feature flags |

**Como preencher:** O MVP deve ser o mínimo para cobrar o primeiro cliente.

**Exemplo (do próprio arquivo):** _cadastro + envio de nota + painel de divergências + assinatura Pro_

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/07-operacao/roadmap-e-releases.md` mantendo a estrutura do arquivo. Dados: <itens do MVP; agora/próximo/depois; releases com critério de lançamento; uso de feature flags>. O MVP deve ser o mínimo para cobrar o primeiro cliente. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

#### `07-operacao/suporte-e-incidentes.md` · Suporte e incidentes

| | |
|---|---|
| **Níveis** | 🔴 |
| **O agente lê quando** | houver erro em produção, indisponibilidade ou chamado de cliente |
| **Seções** | Canais de suporte · Severidade · Durante um incidente |
| **Dados que você traz** | canais e horários de suporte, responsáveis por severidade, canal de comunicação com clientes |

**Como preencher:** Mantenha a regra de que a IA não faz deploy em produção.

**Prompt simplificado:**
> Modo PLANEJAMENTO. Preencha `SOURCE/07-operacao/suporte-e-incidentes.md` mantendo a estrutura do arquivo. Dados: <canais e horários de suporte; responsáveis por severidade; canal de comunicação com clientes>. Mantenha a regra de que a IA não faz deploy em produção. O que faltar fica `a confirmar`. No fim, liste o que ficou pendente.

## 8. O ciclo de trabalho (com ou sem ferramenta de gestão)

```
STARTUP -> PLANEJAMENTO (v0) -> EXECUÇÃO -> REVIEW -> PLANEJAMENTO (v1) -> ...
```

| Etapa | `MODO.md` | O que acontece | Quem |
|---|---|---|---|
| Startup | STARTUP | Perguntas, nível, pacote aplicado | Agente + humano aprova |
| Planejamento | PLANEJAMENTO | Uma tarefa por arquivo do SOURCE; no fim, as tarefas de execução entram no `BACKLOG.md` por fatia, com IDs nos Refs | Humano decide, agente redige |
| Execução | EXECUCAO | Uma tarefa por vez, pela fila do `backlog.py proxima` (ou colada com `/issue`); `verificar-pronto`, revisão e commit com `versionar` | Agente executa, humano aprova |
| Review | EXECUCAO (não é modo) | Revisão de cada entrega: aprovada, ressalvas ou reprovada; achados viram tarefas do próximo ciclo | Humano |
| Próximo ciclo | PLANEJAMENTO | `ciclo: v(N+1)`; prompt PNEXT gera tarefas só para os arquivos afetados | Humano |

### 8.1 A tarefa como prompt

Cada tarefa (linha do `BACKLOG.md`, issue do Linear ou card do Trello) é um **prompt descartável**: o que vale fica no SOURCE. Contrato mínimo da tarefa: objetivo, IDs que ela cobre, arquivos do SOURCE de referência, critério de pronto e o que está fora. Com o backlog no repositório, o agente lê a tarefa direto do `BACKLOG.md`. Com Linear ou Trello, ele não acessa a ferramenta: você cola a tarefa e cola de volta o relatório.

### 8.2 IDs e cobertura

| Tipo | Significado | Arquivo |
|---|---|---|
| `RF-nn` | Requisito funcional | `00-produto/requisitos.md` |
| `RNF-nn` | Requisito não funcional | `00-produto/requisitos.md` |
| `RN-nn` | Regra de negócio | `01-dominio/regras-de-negocio.md` |
| `API-nn` | Endpoint ou webhook | `02-tecnico/contratos-de-api.md` |
| `DAD-nn` | Entidade de dados | `02-tecnico/modelo-de-dados.md` |
| `INF-nn` | Item de infraestrutura e operação | `02-tecnico/infra-e-observabilidade.md` |

| Comando | Para quê |
|---|---|
| `python tools/cobertura.py ids` | Lista os IDs definidos no SOURCE |
| `python tools/cobertura.py proximo RF` | Próximo número livre de um tipo |
| `python tools/cobertura.py matriz` | Gera ou atualiza `ARTEFATO/_logs/matriz-cobertura.md` |
| `python tools/cobertura.py checar` | Confere IDs × tarefas pela matriz |
| `python tools/cobertura.py checar --csv export.csv` | Confere com a exportação da ferramenta (Linear, Jira...) |
| `python tools/nivel.py verificar` | Confere se o SOURCE está conforme o nível |

Todo ID precisa de pelo menos uma tarefa (ou `n/a (motivo)` na matriz). O CI só bloqueia em EXECUCAO.

## 9. Ferramentas de gestão (opcionais)

| Situação | Como fazer |
|---|---|
| **Nenhuma ferramenta (padrão)** | `BACKLOG.md` é a lista de tarefas; o cockpit mostra kanban, progresso e métricas; `backlog.py cobertura` liga IDs às tarefas |
| Linear | Espelho do backlog, conforme docs 13 a 16; a fonte continua sendo o `BACKLOG.md` (sincronização automática ainda não existe) |
| Trello, Jira, Notion, GitHub Issues | Mesmo contrato de tarefa; exporte CSV para `cobertura.py checar --csv` (coluna de chave com `--coluna-chave`) |
| Agente sem terminal | Siga os passos manuais do `STARTUP.md` (seção 7) e edite o `BACKLOG.md` à mão, sabendo que o histórico de datas não será gravado |

## 10. Promover de nível

1. Mude `MODO.md` para PLANEJAMENTO (comece um novo ciclo).
2. Um humano roda `python tools/nivel.py promover --nivel MEDIO --origem niveis/medio.zip` para ver o que muda e repete com `--aplicar` (copia só os arquivos novos; agentes não rodam este comando).
3. Atualize o nível em `MODO.md` e peça ao agente para atualizar o mapa do `contexto-master.md`.
4. Crie uma tarefa por arquivo novo e preencha pela seção 7.
5. Rode `nivel.py verificar` e `cobertura.py checar`.

Sinais de que está na hora:
- Primeiro cliente pagante ou plano pago lançado (do SIMPLES para o MÉDIO)
- Entrou SSO, auditoria ou cliente B2B com contrato
- Mais de 3 pessoas no time ou módulos novos todo mês
- Incidentes em produção se repetem: faltam `suporte-e-incidentes` e `infra-e-observabilidade`

## 11. Problemas comuns

| Sintoma | Causa | O que fazer |
|---|---|---|
| Agente edita o SOURCE em EXECUCAO | Regra ignorada | Reverta e peça proposta em `_propostas-source/` |
| `verificar` reprova por `< >` | Arquivo com marcador | Preencha ou escreva `a confirmar` |
| `cobertura checar` acusa ID sem tarefa | Requisito novo sem issue | Crie a tarefa ou marque `n/a (motivo)` |
| ID duplicado | Numeração manual | Use `cobertura.py proximo <TIPO>` |
| Agente lê o SOURCE inteiro | Mapa “leia quando” incompleto | Atualize o `contexto-master.md` |
| Valores diferentes em dois arquivos | Assunto em dois lugares | Mantenha em um só e aponte para ele |
| Cockpit sem tokens nem sessões | Hooks ainda não rodaram ou Python fora do PATH | Abra uma sessão nova do Claude Code na pasta do projeto; confira `python --version` |
| Burnup e tempo de ciclo vazios | `BACKLOG.md` editado à mão | Use sempre `tools/backlog.py` |
| Custo fixo acima de 3% | Skills ou MCPs demais | `equipar.py remover <item>` e `/context` de novo |
| `versionar` não cria o repositório | GitHub CLI sem login | `gh auth login` e repita |

## 12. Links

- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
- Visão geral: `CONTEXTO-FRAMEWORKS.md` · Catálogo aprovado: `CATALOGO-SETUP-SAAS.md`
- Factory: https://github.com/Wario-ajs/ai-po-setup-factory
- Time SaaS no Linear: docs 13 a 16 · Discovery de SaaS: docs 17 a 23
