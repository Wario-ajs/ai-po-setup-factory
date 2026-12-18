# 🏭 ai-po-setup-factory

Repositório de **manutenção** que gera os templates da organização:

| Template | Para |
|---|---|
| `ai-project-template` | automações, agentes de IA, cowork e ferramentas internas |
| `ai-saas-template` | produtos SaaS |

Cada template sai com `STARTUP.md` + `STARTUP-FICHA.md` (Startup building, com ou sem a Ficha do Discovery), `niveis/simples.zip`, `medio.zip`, `complexo.zip` e `tools/startup.py`.

> **Jogos saíram daqui:** desde a v4.3 o template de jogos vive na `ai-game-factory` (`ai-game-framework` + `ai-art-pipeline`), com fluxo próprio em ciclos de build.

**Versão 5.0 (SaaS):** `catalogo/ai-saas-template/` traz skills, subagentes, `backlog.py` e `equipar.py`; `build.py` sobrepõe essa pasta ao pacote.

**Versão 4.2**
- **Discovery → startup:** `startup.py ficha <arquivo>` valida a Ficha (congelada, Go, campos obrigatórios, pontuação) e separa **bloqueios** (perguntados antes de começar) de **pendências** (`a confirmar`); `aplicar --ficha` guarda a Ficha em `ARTEFATO/_logs/discovery/`.
- **Processo e Linear:** `PROCESSO.md` cobre Discovery → startup → ciclos e a operação no Linear (estrutura, status, labels, Pronta/Concluída, rotina).
- **Economia de tokens:** `MODO.md` e `AGENTS.md` enxutos; `tools/contexto.py` (`resumo`, `mapa`, `refs`, `orcamento`, `sessao`, `guarda`); hooks do Claude Code (resumo no início da sessão, guarda de edição por modo).
- **Skills padrão** em todo projeto: `trabalhar-issue`, `retomar-sessao` (/status), `fechar-sessao` (/fechar), `manter-contexto`, `equipar-projeto` (/equipar).
- **Equipamento:** catálogo generalista por template (`config` → `equipamento`, gera `EQUIPAMENTO.md`), etapa **Equipar** na criação de template (`CRIAR-TEMPLATE.md`) e rodada específica no startup de cada projeto.

## Estrutura
```
ai-po-setup-factory/
├── build.py                 → gera dist/ (rode: python build.py)
├── CRIAR-TEMPLATE.md        → startup da factory: questionário → pesquisa de ferramentas e fluxos → escolha →
│                              /desafiar e /opcoes → plano aprovado → estrutura → equipar → criar → validar
├── planos/<repo>.md         → memória do startup de cada template (modelo: planos/_modelo.md)
├── CLAUDE.md                → instruções do agente na factory
├── .claude/commands/        → /criar-template, /equipar-template, /desafiar, /opcoes
├── config/<repo>.json       → níveis, pontuação, perguntas, prefixos, prompts, pré-preenchimento, IDs,
│                              processo, linear, ficha (mapa Ficha → startup e → SOURCE), equipamento
├── bases/<repo>/            → estrutura COMPLETA de cada template (todos os arquivos, nível COMPLEXO + opcionais)
├── comum/                   → usados por todos: startup.py, nivel.py, cobertura.py, contexto.py, verificar-nivel.yml,
│                              PROCESSO.md, trabalhar-issue.md e skills/ (skills padrão)
├── .github/workflows/       → build + checagem dos pacotes a cada PR
└── dist/                    → saída (não edite; fora do Git): uma pasta por template
```

## Como mudar um template
1. Edite `bases/<repo>/` (conteúdo), `config/<repo>.json` (níveis, perguntas, textos, Ficha, equipamento) ou `comum/` (o que vale para todos).
2. Rode `python build.py`.
3. Rode `python dist/<repo>/tools/startup.py checar` (o CI faz isso).
4. Copie o conteúdo de `dist/<repo>/` para o repositório do template no GitHub e faça commit.

**Template novo:** `/criar-template`. O agente faz o **questionário base** (finalidade, quem usa, especialidades, ferramentas e conexões, processo), um **mini planejamento com pesquisa** que propõe 2 ou 3 fluxos de trabalho com as ferramentas, e você **escolhe o fluxo**. Antes de aprovar, refine quantas vezes quiser com `/desafiar` (pontos de falha, custo, risco, lacunas, excessos) e `/opcoes <etapa>` (3 alternativas para uma etapa). Com o plano aprovado, ele define a estrutura, faz a etapa **Equipar** e cria o template com a documentação de uso (`INTEGRACOES.md`) quando houver conexões externas.
**Novo equipamento num template existente:** `/equipar-template <repo>`.

## Regras
- **Arquivos gerados (não existem em `bases/`):** `PROCESSO.md`, `EQUIPAMENTO.md`, `SOURCE/<agentes>/skills/trabalhar-issue.md`, `.claude/settings.json`, `.claude/skills/*/SKILL.md`, `.claude/commands/*.md`, `NIVEIS.md`, `PROMPTS-PLANEJAMENTO.md`, `niveis.json`, `tools/` e, na raiz do template, `STARTUP.md` e `STARTUP-FICHA.md`. Mude em `comum/`, `config/` ou `build.py`.
- **IDs de requisito:** cada tipo em `config/<repo>.json` → `ids` aponta para o(s) arquivo(s) onde é definido. O build falha se o arquivo não tiver uma linha-modelo `TIPO-nn`.
- **Ficha:** `config` → `ficha.campos` (`chave`, `rotulo`, `secao`, `campo` = trecho do nome do campo na Ficha, `bloqueia`), `secao_pontuacao`, `secao_decisao` e `source` (seção → arquivos do SOURCE). Se o Discovery mudar a Ficha, atualize aqui junto.
- **Contexto barato:** o que o agente lê toda sessão (`AGENTS.md`, `MODO.md`, `contexto-master.md`) fica curto; checklists e explicações vão para arquivos de humanos (`PROCESSO.md`, `NIVEIS.md`, guias).
- Um arquivo novo no SOURCE precisa entrar em `bases/` **e** no nível certo em `config/`.
- Arquivo com linha no mapa do `contexto-master.md` some do mapa automaticamente nos níveis que não o têm.
- Os zips são determinísticos: mesmo conteúdo gera o mesmo zip.
