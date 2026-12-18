# 🏗️ CRIAR-TEMPLATE — startup da factory (criar ou reequipar um template)

> **Agente:** siga este arquivo quando o usuário digitar `/criar-template`, `/equipar-template <repo>`, `/desafiar`, `/opcoes` ou pedir um template novo. Trabalhe só em `planos/`, `config/`, `bases/` e `comum/`; nunca edite `dist/` à mão.
> **Quem decide:** o humano aprova cada etapa marcada com ✋. Nada em `config/`, `bases/` ou `comum/` é criado antes do **plano aprovado** (etapa 4).
> **Memória do processo:** tudo fica em `planos/<repo>.md` (modelo: `planos/_modelo.md`). Retomando numa sessão nova, leia só esse arquivo, não a conversa.

## Visão geral

```
1. Questionário base ✋  ->  2. Mini planejamento e pesquisa  ->  3. Escolha do fluxo ✋
        ->  [ /desafiar  |  /opcoes ]* (refino, quantas vezes o humano quiser)  ->  4. Plano aprovado ✋
        ->  5. Estrutura ✋  ->  6. Equipar ✋  ->  7. Executar (config + bases + documentação de uso)  ->  8. Validar
```

`/equipar-template <repo>` roda só as etapas 6 a 8 num template que já existe.

## 1. Questionário base ✋

**Objetivo:** entender a finalidade geral antes de desenhar qualquer pasta. Use a ferramenta de perguntas com opções quando existir (até 4 por bloco); no máximo **2 rodadas**. O que ficar sem resposta vira `a confirmar` no plano.

| Bloco | Perguntas |
|---|---|
| **A · Finalidade** | Para que serve o template, em 1 a 3 frases · que tipos de projeto ele cobre (e quais **não**) · resultado típico de um projeto (app, automação, documento, jogo, dados...) |
| **B · Quem usa** | Quem cria os projetos (perfil técnico) · quem aprova · tamanho típico de equipe · frequência (vários por mês ou raros) |
| **C · Especialidades** | O que diferencia um projeto simples de um complexo neste tema (base das 5 perguntas de pontuação) · riscos típicos do tema (dados sensíveis, dinheiro, publicação, legal) · regras inegociáveis do tema |
| **D · Ferramentas e conexões** | Ferramentas externas que o trabalho **depende** (gestão, design, dados, deploy, lojas, APIs, ERPs) · onde vivem os dados e os entregáveis · contas e acessos que existem hoje · o que pode e o que não pode ser automatizado pelo agente |
| **E · Processo** | Haverá Discovery antes (Ficha)? · gestão no Linear, outra ferramenta ou nenhuma · prefixos de nome e chave de issue (ex.: `MOB-123`) |

Grave as respostas em `planos/<repo>.md` §1.

## 2. Mini planejamento e pesquisa

**Objetivo:** o agente pesquisa e recomenda **como trabalhar** com o template: ferramentas e fluxo de ponta a ponta.

1. **Pesquise** (busca na web, documentação oficial, lista de skills e plugins da sessão, templates existentes desta factory) para cada ferramenta ou conexão citada no bloco D e para o tema: como integra (CLI, API, MCP oficial, conector, exportação manual), custo, limites, autenticação e riscos. Sem fonte oficial confiável, descarte ou marque `não verificado`.
2. **Monte 2 ou 3 fluxos alternativos**, do mais simples ao mais automatizado. Cada fluxo é uma sequência de etapas (Discovery → startup → planejamento → execução → review → publicação/entrega), dizendo em cada etapa **quem** faz, **onde** e **com qual ferramenta**:

```
Fluxo <letra> — <nome curto>   (ex.: "A — Manual e barato", "B — Linear + CLI", "C — Integrado com MCP")
| Etapa | Quem | Ferramenta / conexão | Entrada → saída | Automático? |
Prós: ... · Contras: ... · Custo (tokens, contas, R$): ... · Risco: ... · Dependências externas: ...
```

3. **Recomende um** e diga por quê em 3 linhas. Regras da recomendação: a gestão continua humana; o agente trabalha com a issue colada; conector ou MCP só onde economiza trabalho de verdade; nada que exija segredo no repositório.
4. Grave a pesquisa e os fluxos em `planos/<repo>.md` §2.

## 3. Escolha do fluxo ✋

Pergunte qual fluxo o humano quer (opções A, B, C, ou "misturar": qual etapa de qual fluxo). Grave a escolha em §3. A partir daqui, o humano pode refinar com os comandos abaixo **quantas vezes quiser** antes de aprovar.

### `/desafiar [etapa ou tema]` — testar o fluxo escolhido
Faça o papel de revisor cético, sobre o fluxo inteiro ou só a etapa indicada. Responda em até 10 itens:
- **Pontos de falha:** o que quebra se a ferramenta X cair, mudar de preço, perder acesso ou a pessoa Y sair
- **Custo escondido:** tokens por sessão (MCP carregado sempre), contas pagas, tempo humano de copiar e colar
- **Risco:** dado sensível, ação irreversível, escrita em sistema real, dependência de projeto da comunidade
- **Lacuna:** etapa sem dono, sem entrada clara ou sem critério de pronto
- **Excesso:** automação que não paga o próprio custo; etapa que um humano faria mais rápido
- Para cada item: **gravidade** (alta, média, baixa) e **ajuste sugerido**.

O humano escolhe quais ajustes aceitar; aplique no fluxo (§3) e registre o desafio em §3.1 (data, itens, aceitos, recusados).

### `/opcoes [etapa]` — gerar alternativas para uma etapa
Para a etapa indicada (ou a mais fraca apontada no último `/desafiar`), proponha **3 alternativas** com o mesmo formato da linha de fluxo, de "sem ferramenta" a "mais automatizada", com prós, contras e custo. O humano escolhe uma (ou mantém a atual); atualize §3 e registre em §3.2.

## 4. Plano aprovado ✋

Mostre o resumo do plano (até 25 linhas): finalidade, especialidades, fluxo escolhido (tabela), ferramentas e conexões com o tipo de integração, o que será automatizado e o que fica humano, pendências `a confirmar`. Só siga com **"aprovado"**. Grave a data e quem aprovou em §4.

## 5. Estrutura ✋
Proponha, a partir do template mais próximo (`ai-project-template`, `ai-saas-template` ou `ai-game-template`):
- Pastas e arquivos do SOURCE, com o nível de cada um (tabela `arquivo | nível | por quê`): o menor conjunto que protege de erro
- **Arquivo técnico de integrações no SOURCE** se o fluxo depende de ferramentas externas (ex.: `02-tecnico/integracoes.md`, com um ID por integração, ex.: `INT-nn`)
- Tipos de **ID de requisito** (`ids`) e o arquivo onde cada um é definido
- Mapa "leia quando..." do `contexto-master.md`
- Mapa **Ficha → startup** (`ficha.campos`, quais bloqueiam) e **Ficha → SOURCE** (`ficha.source`), se houver Discovery

## 6. Equipar ✋ (melhorias generalistas do tema)

**Objetivo:** escolher skills, plugins, conexões MCP, hooks e CLIs que servem a **qualquer** projeto deste tema, coerentes com o fluxo aprovado. O que é específico de um projeto fica para a rodada de equipamento do startup do projeto (`equipar-projeto`).

1. **Pesquisar:** comece pelas ferramentas do fluxo aprovado (etapa 2 já trouxe a integração de cada uma). Liste o que já existe (equipamento **padrão** de todo template e o `equipamento` dos outros `config/*.json`). Confirme cada candidato na fonte oficial: existe, está mantido, como instala hoje, exige conta, chave ou plano pago.
2. **Listar e justificar** (no máximo 12):

| # | Item | Tipo (skill, plugin, MCP, hook, CLI) | Para que no tema | Em que fase | Custo de tokens / risco | Fonte | Recomendo? |
|---|---|---|---|---|---|---|---|

   Critérios: **generalista** (serve a quase todo projeto do tema), **barato** (CLI ou skill ganha de MCP equivalente), **seguro** (escrita em sistema real só em leitura ou teste; sem segredo no repositório), **não duplica** o padrão.
3. **Usuário seleciona** (múltipla escolha; pode incluir itens fora da lista). O que depende de uma escolha do projeto (engine, stack, provedor) vai para `equipamento_pesquisar` (tema + como pesquisar), não para o catálogo.
4. **Onde cada escolha entra:**

| Escolha | Onde | Efeito no projeto gerado |
|---|---|---|
| Item de catálogo (MCP, plugin, CLI externos) | `config/<repo>.json` → `equipamento` | `EQUIPAMENTO.md` §2; a rodada do startup decide se instala |
| Pesquisa que depende do projeto | `config/<repo>.json` → `equipamento_pesquisar` | `EQUIPAMENTO.md` §2, "Pesquisar na rodada do projeto" |
| Skill própria do tema | `bases/<repo>/<pasta-de-agentes>/skills/<nome>.md` + `bases/<repo>/.claude/skills/<nome>/SKILL.md` (ponteiro) + linha no mapa | Vai em todo projeto, no nível indicado no `config` |
| Skill de boas práticas para **todos** os templates | `comum/skills/<nome>.md` + comando em `COMANDOS` do `build.py` | Vai em `.claude/skills/` de todo projeto |
| Hook para todos os templates | `SETTINGS` do `build.py` (+ subcomando em `comum/contexto.py`) | Vai em `.claude/settings.json` de todo projeto |

## 7. Executar
1. Crie `config/<repo>.json` copiando o do template mais próximo e ajustando: `tipo`, `repo`, `descricao`, `niveis`, `pontuacao`, `prefixos`, `exemplos`, `pastas`, `prompts`, `perguntas_tecnicas`, `rodada2_extras`, `prefill`, `ids`, `processo`, `pasta_agentes`, `linear`, `ficha`, `equipamento`, `equipamento_pesquisar`.
2. Crie `bases/<repo>/` com a estrutura **completa** (todos os arquivos de todos os níveis), `MODO.md` e `AGENTS.md` no formato enxuto dos outros templates e um `contexto-master.md` dentro do limite.
3. **Documentação de uso** (obrigatória se o fluxo usa ferramenta ou conexão externa): crie `bases/<repo>/INTEGRACOES.md` (para humanos; o agente não lê sem pedido) a partir do plano aprovado:
   - o **fluxo escolhido** (tabela da etapa 3) e quem faz cada etapa;
   - para cada ferramenta/conexão: para que serve no fluxo, tipo de integração, **pré-requisitos** (conta, plano, permissão), **como configurar** (passo a passo, variáveis de ambiente, sem valores reais), como testar que funciona, o que fazer se cair (plano B manual), custo;
   - o que é automático e o que é sempre humano;
   - link para a fonte oficial de cada ferramenta e a data da verificação.
   Também acrescente ao `README.md` da base uma seção "Como usar este template" com o resumo do fluxo e o link para o `INTEGRACOES.md`.
4. Inclua o novo template em `roteamento` dos **outros** configs.
5. Rode `python build.py`.

## 8. Validar
- [ ] `python build.py` sem erro (IDs com linha-modelo, arquivos em algum nível)
- [ ] `python dist/<repo>/tools/startup.py checar` → OK
- [ ] Teste de startup numa cópia: `aplicar --simular`, depois `aplicar` + `concluir` numa pasta temporária
- [ ] Teste da Ficha (se houver Discovery): `python dist/<repo>/tools/startup.py ficha <ficha-exemplo.md>`
- [ ] `python tools/contexto.py orcamento` no projeto de teste: leitura fixa por sessão abaixo de ~2.500 tokens
- [ ] `EQUIPAMENTO.md` e `INTEGRACOES.md` do pacote batem com o plano aprovado
- [ ] `planos/<repo>.md` com status **criado** e data
- [ ] Atualize o `README.md` da factory e a documentação (guia do template, docs do Linear)
