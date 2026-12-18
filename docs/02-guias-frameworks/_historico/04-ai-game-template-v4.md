# 04 · ai-game-template — Guia de uso

> Template para jogos feitos com vibe coding (jam, protótipo ou lançamento).
> **Repositório:** https://github.com/<ORG>/ai-game-template · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>) · **Factory:** [01 · AI Template Factory — Guia de uso](<LINK-LINEAR-FACTORY>)

## 0. Novidades da v4.2 (leia primeiro)

> Este guia descreve o SOURCE arquivo por arquivo (contagens de arquivos ainda da v4.0; a estrutura do SOURCE não mudou). A v4.2 mudou **como o projeto começa** e **quanto o agente lê**; o conteúdo do SOURCE é o mesmo.

### 0.1 Startup a partir da Ficha de Início
Jogo que passou pelo **Discovery de Games** (docs 09 a 12) chega com a Ficha de Início congelada no Go.
1. Coloque o `.md` da Ficha congelada na pasta do template e digite `/startup ficha.md` (Claude Code) ou `startup com a ficha ficha.md`.
2. O agente roda `python tools/startup.py ficha ficha.md` e mostra: respostas do formulário já tiradas da Ficha, pontuação e nível, **bloqueios** e **pendências**.
3. **Bloqueios** são perguntados **antes** de começar, numa rodada só: Ficha não congelada, decisão diferente de Go, tipo, nome provisório, nome do repositório fora do padrão `game-`/`jam-`, pitch, engine ❔ e pontuação L incompleta. Ficha não congelada ou sem Go só segue com liberação explícita sua.
4. **Pendências** (campos ❔, condições do Go, campos não obrigatórios vazios) viram `a confirmar` em `ARTEFATO/_logs/pendencias-startup.md`.
5. Depois do "aprovado": a Ficha vai para `ARTEFATO/_logs/discovery/` (histórico, o agente não relê), o SOURCE é pré-preenchido pelo mapa Ficha → SOURCE (`STARTUP-FICHA.md`) e cada trecho registra a origem `ficha §X` no `changelog-source.md`.

Sem Ficha, o startup continua com as perguntas da seção 4.

### 0.2 Rodada de equipamento (no startup e a cada ciclo)
Antes de concluir o startup, o agente propõe até 8 itens (skills, plugins, conexões MCP, hooks, CLIs) para **este** projeto, partindo do catálogo do template (`EQUIPAMENTO.md` §2) e de pesquisa na fonte oficial. Você escolhe; ele instala só o escolhido (MCP em `.mcp.json` sem segredos, hooks em `.claude/settings.json`) e registra em `EQUIPAMENTO.md` §3. Repita com `/equipar` ao abrir um ciclo novo.

Equipamento do template (definido com `/equipar-template` em 27/11/2026):

- **Padrão em todo jogo:** skill `rodar-build` (`05-agentes/skills/rodar-build.md` + `.claude/skills/rodar-build`): roda a engine em modo headless (Godot `--headless`, Unity `-batchmode`, `npm run build` no web) ao fim de cada issue e registra em `estado-da-build.md`. Garante "a build abre e roda" sem MCP.
- **Catálogo generalista:** `product-management:competitive-brief` (jogos de referência e mercado no PLANEJAMENTO) e **Ponytail** (comunidade; menor mudança por issue, modo lite/full, só Claude Code no terminal; o SOURCE vence sobre a simplificação) e **Superpowers `systematic-debugging`** (causa raiz antes de corrigir bug; só esta skill do pacote).
- **Pesquisa obrigatória na rodada do startup** (depende da Ficha): MCP ou skills da **engine escolhida** (pontos de partida: Godot MCP da comunidade, MCP oficial do Unity AI em beta, skills oficiais do Phaser), Playwright MCP se houver build web, `xlsx`/`dataviz` se a economia pesar, MCP de arte 3D só em jogo 3D.

### 0.3 Economia de tokens (já vem pronto)
| O quê | Como ajuda |
|---|---|
| `MODO.md` e `AGENTS.md` enxutos | O que o agente lê toda sessão caiu para ~2.000 tokens; checklists de congelamento e de volta ao planejamento foram para o `PROCESSO.md` §5 (humanos) |
| Hook de início de sessão (`contexto.py resumo`) | Modo, nível, ciclo, cobertura, pendências, propostas e a nota da última sessão em ~10 linhas: o agente não abre `MODO.md`, matriz nem logs |
| `python tools/contexto.py refs MEC-03` | Devolve só a linha (ou o bloco) que define o ID; a skill `trabalhar-issue` usa isso em vez de abrir o arquivo inteiro |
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
O `PROCESSO.md` do projeto agora cobre **Discovery → startup → ciclos** e a **operação no Linear** (time Games (`GAM`), Discovery `GDS`; estrutura, status, labels, Pronta e Concluída, rotina). A fonte completa continua nos docs 05 a 08 e 09 a 12.

## 1. Quando usar este template
Use para **jogos feitos com vibe coding (jam, protótipo ou lançamento)**. Se o projeto for de outro tipo, o agente para no início do startup e indica o template certo:

| Tipo de projeto | Template |
|---|---|
| Automação, agente de IA, cowork/documentos ou ferramenta interna | `ai-project-template` |
| Produto SaaS (clientes assinam e usam pela web/app) | `ai-saas-template` |
| Jogo (jam, protótipo ou lançamento) | `ai-game-template` |

## 2. Como iniciar um projeto (passo a passo)

1. No GitHub abra https://github.com/<ORG>/ai-game-template e clique em **Use this template → Create a new repository**, ou baixe o ZIP. Trabalhe **localmente**: o repositório do projeto só vai para o GitHub depois do planejamento.
2. Abra a pasta no agente (Claude Code, Cowork, Codex ou outro). O template já vem em `modo: STARTUP`.
3. Inicie o startup:
   - **Claude Code:** digite `/startup`
   - **Cowork e outros agentes:** digite `startup`
4. **Rodada 1 de perguntas** (formulário): tipo do projeto, identidade (nome provisório, objetivo, quem usa, prazo), as 5 perguntas de pontuação e o contexto técnico.
5. **Rodada 2** (só se algo bloqueante ficou em aberto): fora do escopo, regras inegociáveis, métrica de sucesso, aprovadores e itens específicos do tipo. Não há terceira rodada; o que sobrar vira `a confirmar`.
6. O agente calcula o nível (`tools/startup.py pontuar`) e mostra o **diagnóstico**. **Leia com atenção e responda "aprovado"** ou diga o que ajustar. Até esse momento nada é criado, alterado ou apagado.
7. Depois do "aprovado" o agente: cria a tag `template-original` (se for git) → roda `startup.py aplicar` (extrai o zip do nível) → pré-preenche o SOURCE → roda `startup.py concluir` (renomeia a pasta e apaga o script de startup).
8. **Reabra a sessão na pasta nova** e continue com o prompt **P0** de `PROMPTS-PLANEJAMENTO.md`.
9. Complete o SOURCE (modo PLANEJAMENTO) e resolva `ARTEFATO/_logs/pendencias-startup.md`.
10. Crie o repositório no GitHub com **o mesmo nome da pasta**, suba o projeto, congele o SOURCE (commit + tag `source-v1.0`) e mude `MODO.md` para `EXECUCAO`.

> **Sem agente (uso manual):** baixe `niveis/<nivel>.zip`, descompacte numa pasta `<prefixo>-<nome>`, preencha `projeto:` no `MODO.md` (`modo: PLANEJAMENTO`) e siga o `README.md` de dentro.

## 3. Nome do projeto
Padrão `<prefixo>-<nome-curto>`: minúsculas, números e hífens, sem acento, até 40 caracteres. Prefixos deste template: `game-` (jogo), `jam-` (game jam ou protótipo). Exemplo: `game-farol-perdido`. O script recusa nomes fora do padrão.

## 4. Perguntas do startup

### 4.1 Pontuação (cada resposta vale 0, 1 ou 2)

| # | Pergunta | 0 ponto | 1 ponto | 2 pontos |
|---|---|---|---|---|
| C1 | **Duração e escopo** | Jam ou protótipo, até 2 semanas | Jogo curto, 1 a 3 meses | Mais de 3 meses ou conteúdo extenso |
| C2 | **Sistemas e conteúdo** | 1 mecânica central e poucas fases | Vários sistemas (economia, loot, progressão) | Muitos sistemas, meta-progressão ou conteúdo procedural grande |
| C3 | **Online** | Nenhum | Ranking ou leaderboard simples | Co-op, multiplayer ou servidor próprio |
| C4 | **Publicação e monetização** | Grátis (ex.: itch.io) | Premium em loja (Steam, mobile) | Free-to-play, compras no app ou várias plataformas |
| C5 | **Equipe** | 1 pessoa + IA | 2 a 3 pessoas | 4 ou mais, ou papéis separados (arte, áudio, design) |

| Pontos | Nível |
|---|---|
| 0 a 3 | 🟢 Simples |
| 4 a 7 | 🟡 Médio |
| 8 a 10 | 🔴 Complexo |

**Ajustes obrigatórios**

- **C3** com resposta 2: no mínimo **MEDIO** (multiplayer ou servidor próprio).
- **C4** com resposta 2: no mínimo **MEDIO** (free-to-play, compras no app ou várias plataformas).
- Três ou mais respostas **2**: **COMPLEXO**.
- Na dúvida entre dois níveis, fique no **menor** e promova depois.

Você pode **sobrescrever** o nível no diagnóstico (o motivo fica registrado).

### 4.2 Contexto técnico (opções + "não sei")

| # | Pergunta | Opções sugeridas |
|---|---|---|
| D1 | Engine | Godot · Unity · Phaser/web · outra · não sei |
| D2 | Plataforma | PC · web · mobile · console |
| D3 | Gênero e perspectiva | texto curto (ex.: roguelite top-down) |

## 5. Os três níveis

| Nível | Exemplos | Obrigatórios | Opcionais | Limite do contexto-master |
|---|---|---|---|---|
| 🟢 Simples | Game jam, protótipo, mini-jogo de 1 mecânica | 15 | 0 | 40 linhas |
| 🟡 Médio | Jogo curto com economia, fases e lançamento em loja | 32 | 8 | 80 linhas |
| 🔴 Complexo | Jogo online, free-to-play, conteúdo extenso, time com papéis | 36 | 10 | 120 linhas |

### Arquivos por nível

#### 🟢 Simples — 15 arquivos obrigatórios
- `contexto-master.md`
- `00-conceito/`: `game-concept.md`
- `01-design/`: `core-loop.md`, `mecanicas.md`
- `03-tecnico/`: `engine-e-stack.md`, `arquitetura-de-codigo.md`, `mapa-cenas-nodos.md`, `contrato-de-eventos.md`
- `04-dados-de-design/`: `entidades.json`
- `05-agentes/`: `guardrails.md`
- `05-agentes/skills/`: `prototipar-greybox.md`, `juice-e-feel.md`, `corrigir-bug.md`, `revisar-entrega.md`
- `06-qualidade/`: `definicao-de-pronto.md`

#### 🟡 Médio — 32 arquivos obrigatórios
Tudo do nível anterior mais:

- `00-conceito/`: `pilares-e-experiencia.md`
- `01-design/`: `progressao-e-economia.md`, `niveis-e-mundo.md`, `controles-e-ux.md`
- `02-direcao-arte-audio/`: `art-bible.md`, `convencoes-de-assets.md`
- `03-tecnico/`: `performance-e-plataformas.md`, `pipeline-de-build.md`
- `04-dados-de-design/`: `README.md`, `habilidades.csv`, `inimigos.csv`
- `05-agentes/skills/`: `projetar-mecanica.md`, `implementar-feature.md`
- `06-qualidade/`: `playtest-e-balanceamento.md`, `checklist-revisao.md`
- `07-producao/`: `escopo-mvp.md`
- `09-decisoes/`: `ADR-000-modelo.md`

Opcionais (vêm no pacote; o diagnóstico decide se ficam): `00-conceito/publico-e-mercado.md`, `01-design/narrativa-e-personagens.md`, `02-direcao-arte-audio/direcao-de-audio.md`, `02-direcao-arte-audio/ui-style-guide.md`, `03-tecnico/multiplayer-e-rede.md`, `05-agentes/papeis-e-fluxo.md`, `05-agentes/skills/criar-conteudo-narrativo.md`, `05-agentes/skills/gerar-asset-brief.md`

#### 🔴 Complexo — 36 arquivos obrigatórios
Tudo do nível anterior mais:

- `07-producao/`: `roadmap-e-marcos.md`
- `08-referencias/`: `jogos-referencia.md`
- `08-referencias/templates/`: `template-gdd-feature.md`, `template-asset-brief.md`

Opcionais (vêm no pacote; o diagnóstico decide se ficam): `00-conceito/publico-e-mercado.md`, `01-design/narrativa-e-personagens.md`, `02-direcao-arte-audio/direcao-de-audio.md`, `02-direcao-arte-audio/ui-style-guide.md`, `03-tecnico/multiplayer-e-rede.md`, `05-agentes/papeis-e-fluxo.md`, `05-agentes/skills/criar-conteudo-narrativo.md`, `05-agentes/skills/gerar-asset-brief.md`, `08-referencias/exemplos-de-saida/exemplo-gdd-feature.md`, `09-decisoes/ADR-001-exemplo.md`

## 6. Mapa de pastas e arquivos

Legenda de nível: 🟢 Simples · 🟡 Médio · 🔴 Complexo · ⚪ opcional (vem no pacote; o diagnóstico decide se fica). A coluna **Nível** mostra em quais níveis o item existe como obrigatório.

### 6.1 Visão geral das pastas

| Pasta / arquivo | Função | Quando o agente lê | Nível |
|---|---|---|---|
| `contexto-master.md` (raiz do SOURCE) | Resumo de até 2 páginas do jogo e **mapa “leia quando”**. É o primeiro arquivo que o agente lê; evita abrir o SOURCE inteiro. | Toda sessão, sempre primeiro | 🟢🟡🔴 |
| `00-conceito/` | A ideia do jogo: pitch, pilares, público. Responde “que jogo é este e por que existe?”. | Ao propor ou avaliar qualquer feature | 🟢🟡🔴 |
| `01-design/` | O design do jogo: loop, mecânicas, economia, fases, narrativa, controles. Regras e intenção — **sem números fechados**. | Ao projetar ou implementar gameplay | 🟢🟡🔴 |
| `02-direcao-arte-audio/` | Identidade visual e sonora e convenções de assets (nomes, formatos, origem e licença). | Ao pedir, criar ou importar assets | 🟡🔴 |
| `03-tecnico/` | Engine, arquitetura, cenas, eventos, performance, build e rede. É o “como construímos”. | Ao escrever código ou montar cenas | 🟢🟡🔴 |
| `04-dados-de-design/` | **Única fonte dos números de balanceamento** (CSV/JSON). O código lê daqui; nunca tem valores fixos. | Ao implementar ou balancear | 🟢🟡🔴 |
| `05-agentes/` | Regras do agente: guardrails, papéis e **skills** (receitas curtas de tarefas recorrentes). | Toda sessão (guardrails) e por tarefa (skills) | 🟢🟡🔴 |
| `06-qualidade/` | Definição de pronto, playtest e checklist de revisão. O que significa “terminado e bom”. | Ao entregar, revisar ou testar | 🟢🟡🔴 |
| `07-producao/` | Escopo do MVP, o que fica fora, marcos e datas. | Ao planejar issues e prioridades | 🟡🔴 |
| `08-referencias/` | Jogos de referência, modelos de documento e exemplo aprovado de saída. | Ao gerar specs ou briefs no padrão | 🔴 (+ opcional) |
| `09-decisoes/` | ADRs: registro de decisões importantes (engine, rede, monetização) com alternativas e consequências. | Antes de mudar uma decisão antiga | 🟡🔴 |
| `ARTEFATO/` | Saídas do agente: `jogo/` (projeto da engine), `_rascunhos/`, `_logs/`, `_propostas-source/`, manifesto de assets. O agente escreve aqui; humanos aprovam. | Em EXECUÇÃO, constantemente | 🟢🟡🔴 |
| Raiz do repositório | `README.md` (para humanos), `MODO.md` (modo e nível), `AGENTS.md`/`CLAUDE.md` (regras curtas do agente), `NOMENCLATURA.md`, `PROMPTS-PLANEJAMENTO.md`, `tools/`, `.github/`, `.gitattributes` (Git LFS), `.gitignore` (builds fora do Git). | Humanos e agente, desde o início | 🟢🟡🔴 |

> **Regra de ouro:** o agente lê `contexto-master.md` e só abre o arquivo do mapa “leia quando” que a tarefa pede. Isso economiza tokens.

### 6.2 Arquivos de apoio (ARTEFATO e logs)

| Caminho | Função |
|---|---|
| `ARTEFATO/_logs/diagnostico-startup.md` | Resultado do startup (pontuação, nível, respostas). Gerado pelo agente; não editar. |
| `ARTEFATO/_logs/pendencias-startup.md` | Lista do que ficou “a confirmar”. Resolva no PLANEJAMENTO e risque o que foi feito. |
| `ARTEFATO/_logs/changelog-source.md` | Registro de toda mudança no SOURCE (data, arquivo, motivo). Os prompts mandam o agente registrar aqui. |
| `ARTEFATO/_logs/estado-da-build.md` | Estado atual da build: versão, o que roda, o que quebra. Atualizado em EXECUÇÃO. |
| `ARTEFATO/_logs/bugs-conhecidos.md` | Bugs abertos e corrigidos, com passo de reprodução. Usado pela skill `corrigir-bug`. |
| `ARTEFATO/manifesto-de-assets.csv` | Todo asset: arquivo, origem, autor, licença, data. Obrigatório para publicar. |
| `ARTEFATO/_propostas-source/` | Em EXECUÇÃO, a IA propõe mudanças no SOURCE aqui; um humano aplica. |
| `ARTEFATO/_rascunhos/` | Protótipos descartáveis (greybox, testes). |
| `ARTEFATO/jogo/` | Projeto da engine. É a raiz que a engine abre. |

## 7. Cada arquivo do SOURCE: função, como preencher, exemplo e prompt

Os exemplos usam um jogo fictício, ***Farol Perdido*** (roguelite 2D top-down). Troque pelos dados do seu jogo.

### 7.1 Como usar os prompts no Cowork

1. Abra a pasta do projeto no Cowork (modo `PLANEJAMENTO`).
2. **Cole uma vez por sessão** o prompt base abaixo.
3. Depois use os prompts curtos de cada arquivo: troque o que está em `[[colchetes]]` pelos seus dados. Se não souber um dado, deixe em branco: o agente escreve `a confirmar`.
4. Revise o diff. O SOURCE só vale depois que um humano aprova.

**Prompt base (cole uma vez):**

```
Modo PLANEJAMENTO. Leia MODO.md e SOURCE/contexto-master.md. Só edite SOURCE/ quando eu pedir um arquivo.
Siga o template do arquivo, troque os exemplos pelos meus dados, não invente
(use "a confirmar") e registre cada mudança em ARTEFATO/_logs/changelog-source.md.
Nunca marque algo como aprovado.
```

**Atalhos úteis:**

| Quando | Prompt |
|---|---|
| Preencher tudo de uma pasta (Médio) | `Preencha os arquivos de SOURCE/<pasta>/ com os dados abaixo: [[dados]]. Pergunte o que faltar em uma única lista.` |
| Só o que falta | `Liste os arquivos com placeholders <...> ou "a confirmar" e pergunte os dados em uma única lista.` |
| Conferir | `Rode python tools/nivel.py verificar e resuma o que falta, por prioridade.` |
| Fechar o planejamento | `Reescreva SOURCE/contexto-master.md com o estado atual e atualize o mapa "leia quando".` |

> Os prompts abaixo cobrem todos os arquivos do template. Se o seu nível não tem o arquivo, ignore a linha.

### 7.2 Raiz do SOURCE

#### `contexto-master.md` · 🟢🟡🔴

- **Função:** Resumo do jogo + mapa “leia quando” apontando só para arquivos que existem. Limite: 40/80/120 linhas conforme o nível.
- **Como preencher:** Preenchido no startup. Reescreva ao fim do planejamento: o que é, pilares, regras inegociáveis, fase atual, módulos mantidos. Links só para arquivos existentes.
- **Exemplo:** *Farol Perdido* é um roguelite 2D top-down para PC. Você é o último guardião de um farol e explora ilhas procedurais. Pilares: Luz é poder · Corridas curtas · Risco vale a pena.
- **Prompt Cowork:**

```
Preencha SOURCE/contexto-master.md.
Dados: [[nome, jogo em 3–5 linhas, até 3 pilares, fase, engine e plataformas, regras inegociáveis]].
Preencha todas as seções, monte o mapa “leia quando” só com arquivos existentes e mantenha no limite de linhas do nível.
```

### 7.3 00-conceito/

#### `game-concept.md` · 🟢🟡🔴

- **Função:** One-pager do jogo: gênero, plataforma, perspectiva, pitch, fantasia do jogador, diferencial.
- **Como preencher:** Preencha a tabela de identidade e troque as linhas **Exemplo**. Pitch em 1 frase. Em referências, diga o que pegar e o que evitar.
- **Exemplo:** Pitch: “Roguelite onde a luz é arma e vida”. Fantasia: “Sou o último guardião; cada passo no escuro é um risco que vale a pena.”
- **Prompt Cowork:**

```
Preencha SOURCE/00-conceito/game-concept.md.
Dados: [[gênero, plataformas, perspectiva, modo (solo/co-op/online), duração de sessão, pitch, fantasia do jogador, diferencial, 3 referências]].
Escreva o one-pager; em referências diga o que pegar e o que evitar.
```

#### `pilares-e-experiencia.md` · 🟡🔴

- **Função:** Até 3 pilares de design, emoções-alvo e **anti-pilares**. É o filtro para aceitar ou cortar ideias.
- **Como preencher:** Cada pilar vira uma linha com uma pergunta de validação (“isso serve ao pilar?”). Anti-pilares dizem o que o jogo NÃO é.
- **Exemplo:** Pilar: Luz é poder → “A mecânica cria tensão entre luz e escuridão?” · Anti-pilar: nada de menus profundos durante a ação.
- **Prompt Cowork:**

```
Preencha SOURCE/00-conceito/pilares-e-experiencia.md.
Dados: [[até 3 pilares, emoções-alvo, anti-pilares, tom]].
Para cada pilar inclua a pergunta de validação “isso serve ao pilar?”.
```

#### `publico-e-mercado.md` · ⚪ opcional

- **Função:** Público-alvo, concorrentes, modelo de negócio e classificação indicativa.
- **Como preencher:** Seja objetivo e marque “a confirmar” o que for estimativa. Útil se o jogo for à venda.
- **Exemplo:** Persona: fã de roguelite, 20–35 anos, joga Hades/Dead Cells. Modelo: Premium R$ 39,90, sem microtransações.
- **Prompt Cowork:**

```
Preencha SOURCE/00-conceito/publico-e-mercado.md.
Dados: [[público-alvo, concorrentes diretos, modelo e preço, classificação indicativa]].
Seja objetivo; marque “a confirmar” o que for estimativa.
```

### 7.4 01-design/

#### `core-loop.md` · 🟢🟡🔴

- **Função:** O ciclo central do jogo em três escalas: 30 segundos, sessão e meta-progressão. Se o loop não é divertido, nada mais salva.
- **Como preencher:** Descreva o loop de 30s, o da sessão e a meta. Liste fontes de diversão e riscos. Inclua fluxograma (bloco de texto; sem Mermaid no Linear).
- **Exemplo:** 30s: explorar sala → enfrentar inimigos com luz → coletar fragmentos → decidir entre escuro e luz. Sessão: ilha → 5–7 salas → chefe → upgrade.
- **Prompt Cowork:**

```
Preencha SOURCE/01-design/core-loop.md.
Dados: [[ação principal, loop de 30s, loop de sessão, meta-progressão, fontes de diversão, riscos]].
Descreva os três loops e inclua um fluxograma do ciclo.
```

#### `mecanicas.md` · 🟢🟡🔴

- **Função:** Fichas **MEC-xx** das mecânicas: entrada, regra passo a passo, feedback e casos de borda.
- **Como preencher:** Uma ficha por mecânica. Escreva fórmulas com **nomes de parâmetros** (ex.: `dano_pulso`), nunca números. Os valores vão em `04-dados-de-design/`.
- **Exemplo:** MEC-01 Pulso de Luz: Espaço emite pulso; dano = `dano_pulso`; consome `custo_luz`; recarga `cooldown_pulso`. Borda: sem luz, não dispara.
- **Prompt Cowork:**

```
Preencha SOURCE/01-design/mecanicas.md.
Dados: [[mecânicas, entrada de cada uma, regras, feedback visual/sonoro, casos de borda, pilar atendido]].
Use fichas MEC-xx; fórmulas com nomes de parâmetros e NUNCA números.
```

#### `progressao-e-economia.md` · 🟡🔴

- **Função:** Curva de dificuldade, recursos (fontes e ralos), loot e progressão in-run e meta. Descreve a **intenção**.
- **Como preencher:** Defina a taxa de vitória alvo por fase e o fluxo de cada recurso. Sem valores fechados; eles ficam nos dados.
- **Exemplo:** Ilha 1: tutorial implícito, 80% de vitória · Ilha 5: domínio exigido, 15%. Fragmento: vem de inimigos/baús, gasto em melhorias do farol.
- **Prompt Cowork:**

```
Preencha SOURCE/01-design/progressao-e-economia.md.
Dados: [[curva desejada, taxa de vitória por fase, recursos, fontes e ralos, progressão in-run e meta, regras de loot]].
Descreva intenção e regras; não coloque valores numéricos fechados.
```

#### `niveis-e-mundo.md` · 🟡🔴

- **Função:** Estrutura do mundo, fases/biomas, objetivo e mecânica ensinada em cada fase, regras de geração procedural.
- **Como preencher:** Uma ficha por fase com objetivo e o que ensina. Use o checklist de nível do arquivo.
- **Exemplo:** Hub (farol) + 5 ilhas. 5–7 salas por ilha; sala de descanso obrigatória na 4ª.
- **Prompt Cowork:**

```
Preencha SOURCE/01-design/niveis-e-mundo.md.
Dados: [[estrutura do mundo, fases, objetivo e mecânica ensinada por fase, regras procedurais, ritmo de tensão]].
Use a tabela-modelo de nível e o checklist de nível.
```

#### `narrativa-e-personagens.md` · ⚪ opcional

- **Função:** Premissa, personagens (voz e arco), regras do mundo e tom. Só para jogos com história relevante.
- **Como preencher:** Falas curtas e coerentes com os pilares. Defina limites de escrita e conteúdo sensível.
- **Exemplo:** Mara, protagonista: teimosa, irônica, frases curtas. Arco: aceitar pedir ajuda. Falas até 140 caracteres.
- **Prompt Cowork:**

```
Preencha SOURCE/01-design/narrativa-e-personagens.md.
Dados: [[premissa, personagens com voz e arco, regras do mundo, tom, formato de diálogo, conteúdo sensível]].
Mantenha coerência com os pilares.
```

#### `controles-e-ux.md` · 🟡🔴

- **Função:** Ações do jogador por dispositivo, HUD, fluxo de menus e acessibilidade.
- **Como preencher:** Tabela ação × teclado × controle × toque. Liste os elementos do HUD e o fluxo de menus.
- **Exemplo:** Mover: WASD / analógico esq. / joystick virtual · Pulso de luz: Espaço / B / botão. HUD: barra de luz, moedas, mini-mapa.
- **Prompt Cowork:**

```
Preencha SOURCE/01-design/controles-e-ux.md.
Dados: [[ações, mapeamento por dispositivo, HUD, fluxo de menus, acessibilidade]].
Inclua o fluxo de menus como lista de passos.
```

### 7.5 02-direcao-arte-audio/

#### `art-bible.md` · 🟡🔴

- **Função:** Guia visual: direção, paleta HEX, resolução, regras de personagens e o que evitar.
- **Como preencher:** 3 palavras de direção, paleta com HEX e resolução de tile. Não cite personagens ou obras protegidas como modelo.
- **Exemplo:** Sombrio, cálido, pixel art de alto contraste. Fundo azul-noite #0B1426. Evitar: neon e gradientes suaves.
- **Prompt Cowork:**

```
Preencha SOURCE/02-direcao-arte-audio/art-bible.md.
Dados: [[3 palavras de direção, paleta HEX, resolução e tile, regras de personagem, referências permitidas, o que evitar]].
Não cite personagens ou obras protegidas como modelo.
```

#### `convencoes-de-assets.md` · 🟡🔴

- **Função:** Padrão de nomes, prefixos, formatos e limites. Mantém a regra do manifesto (origem e licença).
- **Como preencher:** Tabela tipo × prefixo × exemplo e estrutura de pastas na engine.
- **Exemplo:** Sprite `spr_` → `spr_enemy_sombra_idle_v01.png`. Todo asset entra em `manifesto-de-assets.csv` com origem e licença.
- **Prompt Cowork:**

```
Preencha SOURCE/02-direcao-arte-audio/convencoes-de-assets.md.
Dados: [[padrão de nome, prefixos por tipo, formatos e limites, estrutura de pastas na engine]].
Mantenha a regra do manifesto de assets (origem e licença).
```

#### `direcao-de-audio.md` · ⚪ opcional

- **Função:** Identidade sonora: música por contexto, regras de SFX, mixagem e formatos.
- **Como preencher:** Tabela por contexto (combate, exploração) com referência e BPM/clima.
- **Exemplo:** Combate: ritmo alto, 140 BPM, tenso, em loop. 3 variações por SFX frequente.
- **Prompt Cowork:**

```
Preencha SOURCE/02-direcao-arte-audio/direcao-de-audio.md.
Dados: [[identidade sonora, música por contexto, regras de SFX, mixagem, formatos]].
Use tabelas por contexto.
```

#### `ui-style-guide.md` · ⚪ opcional

- **Função:** Padrão de interface: fontes, estados de botão, ícones, grid e contraste.
- **Como preencher:** Dê um valor concreto por regra (tamanho, cor, margem).
- **Exemplo:** Fonte do HUD 16px, botão com estados normal/hover/pressionado, contraste mínimo 4,5:1.
- **Prompt Cowork:**

```
Preencha SOURCE/02-direcao-arte-audio/ui-style-guide.md.
Dados: [[fontes e tamanhos, estados de botão, ícones, grid de margens, animações, contraste]].
Dê um valor concreto por regra.
```

### 7.6 03-tecnico/

#### `engine-e-stack.md` · 🟢🟡🔴

- **Função:** Engine, versão, linguagem, ferramentas, plugins permitidos e proibidos.
- **Como preencher:** Justifique a engine em uma linha. Liste o que é proibido (ex.: plugins sem manutenção).
- **Exemplo:** Godot 4.3 + GDScript; arte no Aseprite; proibido plugin sem manutenção há mais de 12 meses.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/engine-e-stack.md.
Dados: [[engine e versão, linguagem, ferramentas, plugins permitidos/proibidos, CI e variáveis de ambiente]].
Justifique a engine em uma linha.
```

#### `arquitetura-de-codigo.md` · 🟢🟡🔴

- **Função:** Estrutura de pastas da engine, padrões, sistemas centrais (estado, save, input, áudio).
- **Como preencher:** Regra obrigatória: nenhum valor de balanceamento no código. Descreva também formato e versão do save.
- **Exemplo:** Sistemas se comunicam por eventos; gameplay e UI sem referência direta. Save em JSON versionado.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/arquitetura-de-codigo.md.
Dados: [[estrutura de pastas, padrões, sistemas centrais, formato e versão do save]].
Reforce: nenhum valor de balanceamento no código; descreva a arquitetura em blocos de texto.
```

#### `mapa-cenas-nodos.md` · 🟢🟡🔴

- **Função:** Mapa das cenas e nós da engine: hierarquia, cenas reutilizáveis, camadas de colisão e grupos. Evita o agente inventar estrutura.
- **Como preencher:** Árvore de cenas em bloco de código + tabela de camadas/máscaras de colisão + grupos/tags.
- **Exemplo:** Main → Mundo → Sala → [Jogador, Inimigos, Props]; UI separada. Camada 1 jogador, 2 inimigo, 3 projétil.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/mapa-cenas-nodos.md.
Dados: [[cena principal e hierarquia, cenas reutilizáveis (jogador, inimigo, UI), camadas e máscaras de colisão, grupos/tags, regras de composição]].
Desenhe a árvore de cenas em bloco de código e a tabela de camadas de colisão.
```

#### `contrato-de-eventos.md` · 🟢🟡🔴

- **Função:** Tabela de eventos/sinais: quem emite, quem ouve e o payload. É o “contrato” entre sistemas.
- **Como preencher:** Uma linha por evento. Regra: sistemas só se comunicam por eventos.
- **Exemplo:** `luz_mudou(valor, max)` · emissor: Jogador · ouvintes: HUD, Audio · payload: dois números.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/contrato-de-eventos.md.
Dados: [[eventos/sinais, emissor e ouvintes de cada um, payload, regras de acoplamento]].
Monte a tabela de eventos; sistemas só se comunicam por eventos.
```

#### `performance-e-plataformas.md` · 🟡🔴

- **Função:** Metas de FPS, memória, tamanho de build e orçamentos por plataforma.
- **Como preencher:** Tabela com meta por plataforma e como medir.
- **Exemplo:** PC: 60 FPS, build até 500 MB, máx. 200 entidades ativas.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/performance-e-plataformas.md.
Dados: [[FPS alvo, resolução, memória, tamanho máx. de build, orçamentos, como medir]].
Use tabelas com metas por plataforma.
```

#### `pipeline-de-build.md` · 🟡🔴

- **Função:** Versão, etapas de build, branches, Git LFS e checklist de release. Builds ficam fora do Git.
- **Como preencher:** Alinhe com `.gitignore` e `.gitattributes`.
- **Exemplo:** Versão `0.3.0` · LFS para `.png`, `.wav` · build Windows via export da engine · canal de testes: itch.io privado.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/pipeline-de-build.md.
Dados: [[esquema de versão, etapas de build, branches, arquivos LFS, checklist de release, canal de testes]].
Alinhe com o .gitignore e o .gitattributes.
```

#### `multiplayer-e-rede.md` · ⚪ opcional

- **Função:** Modelo de rede, autoridade do servidor, latência e anti-cheat. Só se houver online.
- **Como preencher:** Seja explícito sobre quem decide o quê.
- **Exemplo:** Servidor autoritativo; cliente só envia input; latência alvo 100 ms.
- **Prompt Cowork:**

```
Preencha SOURCE/03-tecnico/multiplayer-e-rede.md.
Dados: [[modelo de rede, autoridade, latência alvo, o que é sincronizado, anti-cheat, cenários de teste]].
Seja explícito sobre quem decide o quê.
```

### 7.7 04-dados-de-design/

#### `README.md` · 🟡🔴

- **Função:** Explica as tabelas de dados e a regra: **números só aqui**.
- **Como preencher:** Liste cada arquivo, suas colunas e quem pode alterá-lo (só humanos, via issue `balance`).
- **Exemplo:** `habilidades.csv`: id, nome, custo_luz, dano, cooldown. Alterado só por humano.
- **Prompt Cowork:**

```
Preencha SOURCE/04-dados-de-design/README.md.
Dados: [[arquivos de dados, colunas, regra de quem altera]].
Documente cada arquivo de dados e a regra de alteração.
```

#### `entidades.json` · 🟢🟡🔴

- **Função:** Lista de entidades (inimigos, itens, armas) com ids e atributos. No Simples é o único arquivo de dados.
- **Como preencher:** JSON válido, sem comentários, com a chave `_leia_me`. Só ids e números, sem texto de design.
- **Exemplo:** {"sombra_basica":{"vida":3,"dano":1,"velocidade":60}}
- **Prompt Cowork:**

```
Preencha SOURCE/04-dados-de-design/entidades.json.
Dados: [[entidades, atributos de cada uma, ids únicos em minúsculas]].
Gere JSON válido, sem comentários, com a chave _leia_me; só ids e números.
```

#### `habilidades.csv` · 🟡🔴

- **Função:** Parâmetros das habilidades usados nas fórmulas de `mecanicas.md`.
- **Como preencher:** Nomes das colunas = nomes dos parâmetros citados nas mecânicas. Ids únicos.
- **Exemplo:**

```
id,nome,custo_luz,dano,cooldown
pulso_luz,Pulso de Luz,10,3,1.5
```
- **Prompt Cowork:**

```
Preencha SOURCE/04-dados-de-design/habilidades.csv.
Dados: [[habilidades, custo, dano, cooldown, alcance, demais parâmetros, ids únicos]].
As colunas devem bater com os parâmetros de mecanicas.md.
```

#### `inimigos.csv` · 🟡🔴

- **Função:** Atributos dos inimigos para balanceamento.
- **Como preencher:** Uma linha por inimigo; ids únicos em minúsculas.
- **Exemplo:**

```
id,nome,vida,dano,velocidade
sombra_basica,Sombra,3,1,60
```
- **Prompt Cowork:**

```
Preencha SOURCE/04-dados-de-design/inimigos.csv.
Dados: [[inimigos e atributos (vida, dano, velocidade, recompensa)]].
Ids únicos; colunas coerentes com mecanicas.md.
```

### 7.8 05-agentes/

#### `guardrails.md` · 🟢🟡🔴

- **Função:** Limites do agente: o que nunca fazer, o que exige aprovação e quem aprova.
- **Como preencher:** Preenchido no startup. Mantenha a regra de modos: SOURCE só é editável em PLANEJAMENTO.
- **Exemplo:** Nunca: apagar assets sem aprovação · Aprovação: trocar engine, mudar monetização (aprovador: líder do jogo).
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/guardrails.md.
Dados: [[o que nunca fazer, ações com aprovação e aprovador, ações livres, dados sensíveis]].
Mantenha a regra de modos: SOURCE só é editável em PLANEJAMENTO.
```

#### `papeis-e-fluxo.md` · ⚪ opcional

- **Função:** Papéis dos agentes (design, código, arte, QA), entradas/saídas e handoffs. Só para fluxo multiagente.
- **Como preencher:** Regra: ninguém aprova o próprio trabalho.
- **Exemplo:** Agente de código recebe issue aprovada → entrega em `ARTEFATO/` → agente QA revisa → humano aprova.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/papeis-e-fluxo.md.
Dados: [[agentes, entrada e saída de cada um, ordem e handoffs, limites de autonomia]].
Ninguém aprova o próprio trabalho; descreva o fluxo em passos.
```

### 7.9 05-agentes/skills/

#### `prototipar-greybox.md` · 🟢🟡🔴

- **Função:** Receita para protótipos rápidos com formas geométricas, para validar a ideia antes da arte.
- **Como preencher:** Protótipo vai para `ARTEFATO/_rascunhos/` e é descartável. Defina critério de descarte.
- **Exemplo:** Retângulos coloridos; validar se o pulso de luz é divertido em 10 min; descartar se não for.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/prototipar-greybox.md.
Dados: [[tipo de protótipo, formas padrão, o que validar, critério de descarte]].
Protótipo vai para _rascunhos e é descartável.
```

#### `juice-e-feel.md` · 🟢🟡🔴

- **Função:** Receita para dar “suco” ao jogo: shake, partículas, hitstop, tween, som.
- **Como preencher:** Dê limites como parâmetros nomeados (`intensidade_shake_max`), não números soltos.
- **Exemplo:** Hitstop curto ao acertar; shake só em dano recebido.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/juice-e-feel.md.
Dados: [[efeitos permitidos, limites de intensidade, quando aplicar, como medir o ganho]].
Dê valores-limite como parâmetros nomeados.
```

#### `corrigir-bug.md` · 🟢🟡🔴

- **Função:** Receita para corrigir bugs: reproduzir, isolar, corrigir o mínimo, registrar.
- **Como preencher:** Regra: corrigir o mínimo, sem reescrever sistemas. Registre em `bugs-conhecidos.md`.
- **Exemplo:** Reproduzir → isolar → teste de regressão → registrar.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/corrigir-bug.md.
Dados: [[como reproduzir, regras de isolamento, teste de regressão, onde registrar]].
Corrigir o mínimo, sem reescrever sistemas.
```

#### `revisar-entrega.md` · 🟢🟡🔴

- **Função:** Receita de auditoria. Quem revisa não é quem produziu e nunca marca “aprovado”.
- **Como preencher:** Liste o que auditar, as fontes a conferir e o formato do parecer.
- **Exemplo:** Conferir critérios de aceite, valores vindos dos dados, manifesto de assets.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/revisar-entrega.md.
Dados: [[o que auditar, fontes a conferir, formato do parecer]].
Quem revisa não é quem produziu; nunca marca “aprovado”.
```

#### `projetar-mecanica.md` · 🟡🔴

- **Função:** Receita para propor mecânicas novas respeitando pilares e escopo.
- **Como preencher:** Inclua checagem de pilar e de escopo.
- **Exemplo:** Ler pilares e escopo → ficha MEC-xx → perguntas abertas.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/projetar-mecanica.md.
Dados: [[arquivos a ler, passo a passo, formato da entrega, o que não fazer]].
Receita curta, com checagem de pilar e escopo.
```

#### `implementar-feature.md` · 🟡🔴

- **Função:** Receita para implementar uma feature a partir de uma issue `ai-ready`.
- **Como preencher:** Inclua: ler valores dos dados, criar cena de teste, build sempre rodando.
- **Exemplo:** Ler issue → ler SOURCE citado → implementar → cena de teste → validar.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/implementar-feature.md.
Dados: [[arquivos a ler, passo a passo, como validar, entrega esperada]].
Inclua: ler valores dos dados, cena de teste, build sempre rodando.
```

#### `criar-conteudo-narrativo.md` · ⚪ opcional

- **Função:** Receita para escrever diálogos e lore na voz de cada personagem.
- **Como preencher:** Defina formato de diálogo e limites de texto.
- **Exemplo:** Falas até 140 caracteres; voz de Mara: frases curtas, humor seco.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/criar-conteudo-narrativo.md.
Dados: [[arquivos a ler, formato de diálogo, limites de texto, regras de lore]].
Receita curta, respeitando a voz de cada personagem.
```

#### `gerar-asset-brief.md` · ⚪ opcional

- **Função:** Receita para criar briefs de arte/áudio para terceiros ou geradores.
- **Como preencher:** Campos do brief + regra de origem e licença + registro no manifesto.
- **Exemplo:** Brief: tipo, tamanho, paleta, referência, licença.
- **Prompt Cowork:**

```
Preencha SOURCE/05-agentes/skills/gerar-asset-brief.md.
Dados: [[arquivos a ler, campos do brief, regra de origem e licença, onde entregar]].
Inclua o registro no manifesto de assets.
```

### 7.10 06-qualidade/

#### `definicao-de-pronto.md` · 🟢🟡🔴

- **Função:** Critérios para considerar feature e asset “pronto” e quem aprova.
- **Como preencher:** Checklist objetivo; alinhado aos estados do artefato.
- **Exemplo:** Feature pronta: critérios de aceite ok, roda na build, valores nos dados, sem erro no console.
- **Prompt Cowork:**

```
Preencha SOURCE/06-qualidade/definicao-de-pronto.md.
Dados: [[critérios de feature, critérios de asset, quem aprova]].
Liste como checklist e mantenha os estados do artefato.
```

#### `playtest-e-balanceamento.md` · 🟡🔴

- **Função:** Como testar com pessoas e ajustar o balanceamento.
- **Como preencher:** Objetivo do playtest, perfil, perguntas, métricas e metas, roteiro de observação.
- **Exemplo:** Objetivo: a Ilha 2 está injusta? Métrica: vitória entre 40% e 60%.
- **Prompt Cowork:**

```
Preencha SOURCE/06-qualidade/playtest-e-balanceamento.md.
Dados: [[objetivo do primeiro playtest, testadores, perguntas, métricas e metas, ciclo de balanceamento]].
Inclua o roteiro de observação.
```

#### `checklist-revisao.md` · 🟡🔴

- **Função:** Checklist de revisão por área (design, código, arte/áudio, geral).
- **Como preencher:** Cada item deve ser verificável com sim/não.
- **Exemplo:** Código: valores vêm de `04-dados-de-design`? (sim/não)
- **Prompt Cowork:**

```
Preencha SOURCE/06-qualidade/checklist-revisao.md.
Dados: [[itens de design, código, arte/áudio e gerais]].
Cada item verificável com sim/não.
```

### 7.11 07-producao/

#### `escopo-mvp.md` · 🟡🔴

- **Função:** O que entra e o que fica fora do MVP e a ordem de corte.
- **Como preencher:** Preenchido no startup (prazo e fora de escopo). Seja rígido no “fora”.
- **Exemplo:** Dentro: corrida completa na Ilha 1, 3 habilidades, 1 chefe. Fora: meta-progressão, multiplayer, 4 ilhas.
- **Prompt Cowork:**

```
Preencha SOURCE/07-producao/escopo-mvp.md.
Dados: [[objetivo do marco, itens dentro, itens fora, critérios de sucesso, ordem de corte]].
Seja rígido no “fora”.
```

#### `roadmap-e-marcos.md` · 🔴

- **Função:** Marcos, datas, entregáveis, dependências e riscos.
- **Como preencher:** Marque “a confirmar” as datas indefinidas. Os marcos viram milestones no Linear.
- **Exemplo:** M1 Greybox jogável · M2 Vertical slice · M3 Alpha · M4 Lançamento.
- **Prompt Cowork:**

```
Preencha SOURCE/07-producao/roadmap-e-marcos.md.
Dados: [[marcos e datas, entregáveis, dependências críticas, riscos]].
Marque “a confirmar” datas sem definição.
```

### 7.12 08-referencias/

#### `jogos-referencia.md` · 🔴

- **Função:** Jogos de referência: por que cada um, o que estudar e o que não copiar.
- **Como preencher:** Foque em princípios; nunca em personagens, arte ou música.
- **Exemplo:** Hades: loop de corrida e narrativa integrada; estudar ritmo de recompensas; não copiar personagens nem estilo visual.
- **Prompt Cowork:**

```
Preencha SOURCE/08-referencias/jogos-referencia.md.
Dados: [[jogos, por que cada um, o que estudar, o que não copiar]].
Foque em princípios; nunca em personagens, arte ou música.
```

### 7.13 08-referencias/templates/

#### `template-gdd-feature.md · template-asset-brief.md` · 🔴

- **Função:** Modelos de spec de feature e de brief de asset. O agente copia o modelo ao produzir.
- **Como preencher:** Mantenha os blocos de cabeçalho; ajuste só seções que o time realmente usa.
- **Exemplo:** Spec de feature: objetivo, regras, dados usados, critérios de aceite, fora de escopo.
- **Prompt Cowork:**

```
Preencha SOURCE/08-referencias/templates/template-gdd-feature.md · template-asset-brief.md.
Dados: [[seções padrão da spec de feature, campos do brief de asset]].
Mantenha os blocos de cabeçalho.
```

### 7.14 08-referencias/exemplos-de-saida/

#### `exemplo-gdd-feature.md` · ⚪ opcional

- **Função:** Um exemplo **aprovado** de spec, usado como padrão de qualidade.
- **Como preencher:** Substitua pelo primeiro spec real aprovado do seu jogo.
- **Exemplo:** Spec do Pulso de Luz aprovado pelo líder do jogo.
- **Prompt Cowork:**

```
Preencha SOURCE/08-referencias/exemplos-de-saida/exemplo-gdd-feature.md.
Dados: [[spec de feature real e aprovada]].
Apenas formate no padrão de cabeçalho.
```

### 7.15 09-decisoes/

#### `ADR-000-modelo.md · ADR-001-exemplo.md` · 🟡🔴

- **Função:** Modelo e exemplo de ADR (registro de decisão). Cada decisão grande vira um ADR numerado.
- **Como preencher:** Copie o modelo para `ADR-00X-titulo.md`: situação, decisão, alternativas, consequências, decisores, data.
- **Exemplo:** ADR-001: Engine Godot 4 — alternativas Unity e Phaser; consequência: GDScript.
- **Prompt Cowork:**

```
Preencha SOURCE/09-decisoes/ADR-000-modelo.md · ADR-001-exemplo.md.
Dados: [[situação, decisão, alternativas com prós e contras, consequências, decisores, data]].
Crie a partir do ADR-000-modelo.md com o próximo número.
```

### 7.16 Arquivos fora do SOURCE que você também preenche

| Arquivo | Função | Prompt Cowork |
|---|---|---|
| `MODO.md` | Diz ao agente o modo e o nível. **Só humanos mudam o `modo:`.** | Não use prompt; edite você mesmo. |
| `README.md` | Apresentação para humanos: o que é o jogo, como rodar, como contribuir. | `Atualize o README.md com nome, pitch, como rodar a build e como contribuir, usando o contexto-master.` |
| `PROMPTS-PLANEJAMENTO.md` | Prompts prontos do seu nível (por arquivo/pasta). Já vem pronto. | — |
| `ARTEFATO/manifesto-de-assets.csv` | Origem e licença de cada asset. | `Registre no manifesto de assets: [[arquivo, origem, autor, licença]].` |

## 8. O que o agente pré-preenche no startup
Só com o que você respondeu; o resto fica como no template, com `a confirmar`, e entra em `pendencias-startup.md`.

| Arquivo (se existir no nível) | O que é preenchido |
|---|---|
| `contexto-master.md` | nome, pitch, plataforma, regras inegociáveis; mapa só com arquivos existentes |
| `00-conceito/game-concept.md` | nome, gênero, plataforma, pitch, público, fantasia do jogador |
| `01-design/core-loop.md` | loop descrito na rodada 2 |
| `03-tecnico/engine-e-stack.md` | engine e plataforma (bloco D) |
| `05-agentes/guardrails.md` | ações proibidas e que exigem aprovação informadas |
| `06-qualidade/definicao-de-pronto.md` | critério de sucesso e quem aprova |
| `07-producao/escopo-mvp.md` | prazo e o que fica fora |
| `08-referencias/jogos-referencia.md` | jogos de referência citados |

## 9. Depois do startup
- **Modo:** `PLANEJAMENTO` (só humanos mudam o `modo:` daqui em diante).
- **Registros:** `ARTEFATO/_logs/diagnostico-startup.md`, `pendencias-startup.md` e `changelog-source.md`.
- **Prompts:** `PROMPTS-PLANEJAMENTO.md` traz só os arquivos do seu nível (prompt único no Simples, por pasta no Médio, por arquivo no Complexo).
- **Verificar:** `python tools/nivel.py verificar` (arquivos obrigatórios, placeholders `<...>`, tamanho do contexto-master).
- **GitHub:** `.github/workflows/verificar-nivel.yml` roda a verificação em cada push e PR. Ative **branch protection** na `main` exigindo esse check.
- **Em EXECUÇÃO:** o SOURCE fica somente leitura; a IA propõe mudanças em `ARTEFATO/_propostas-source/`. O check `proteger` bloqueia PR que altere `SOURCE/`, `niveis.json` ou `tools/`.

## 10. Promover de nível (ex.: Simples → Médio)
Sinais para promover:

- O jogo ganhou meta-progressão, economia ou várias fases
- Entrou multiplayer, ranking ou monetização
- Entrou mais gente (arte, áudio, design separados)
- Os playtests mostram desbalanceamento recorrente: falta `playtest-e-balanceamento` e os dados completos

Como promover (**humano** executa):
```
python tools/nivel.py promover --nivel MEDIO --origem complexo.zip
python tools/nivel.py promover --nivel MEDIO --origem complexo.zip --aplicar
```
(`complexo.zip` é baixado de `niveis/` no repositório do template.) Depois: volte `modo:` para `PLANEJAMENTO`, gere só os arquivos novos com os prompts do novo nível, atualize o mapa do `contexto-master.md`, rode `verificar` e congele de novo.

## 11. Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| O agente não inicia o startup | `MODO.md` não está em `modo: STARTUP` ou o comando não foi digitado | Digite `startup` ou `/startup` e confirme o `MODO.md` |
| "O startup só roda em modo STARTUP" | O `aplicar` já foi executado | Não repita; o projeto já foi criado |
| Erro no nome | Fora do padrão ou prefixo inválido | Use `<prefixo>-<nome>`, minúsculas, sem acento |
| `--remover` recusado | Só opcionais do nível podem ser removidos | Veja a lista que o script mostra |
| A pasta não foi renomeada | Editor ou sessão aberta na pasta (comum no Windows) | Feche e rode o comando `mv`/`ren` que o script mostra |
| Sem terminal no ambiente | Chat sem shell | O agente entrega o diagnóstico e os passos manuais da seção 2 |
| Quer desfazer o startup | — | `git checkout template-original` ou use `.startup-backup/` (sem git) |
| `verificar` acusa placeholders | SOURCE ainda com `<...>` | Aviso em PLANEJAMENTO; erro em EXECUÇÃO. Preencha ou apague o arquivo opcional |

## 12. Links
- Repositório: https://github.com/<ORG>/ai-game-template
- `STARTUP.md` (instruções do agente): https://github.com/<ORG>/ai-game-template/blob/main/STARTUP.md
- Pacotes de nível: https://github.com/<ORG>/ai-game-template/tree/main/niveis
- Convenção de nomes, branches e commits: `NOMENCLATURA.md` dentro do projeto
- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>) · Factory: [01 · AI Template Factory — Guia de uso](<LINK-LINEAR-FACTORY>)
