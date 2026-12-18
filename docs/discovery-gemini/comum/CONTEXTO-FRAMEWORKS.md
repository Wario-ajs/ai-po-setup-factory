# Contexto — Setups de projeto com IA (SOURCE / ARTEFATO)

> Documento para continuar o trabalho em qualquer conversa nova. Cole no início do chat ou como instrução de um Projeto do Claude.
> Atualizado em 18/12/2026 · software **v5.7** · jogos **v1.0**.

## 1. Quem e o quê
- A autora está se especializando em **IA aplicada para P.O. e P.M.** e desenvolvendo produtos com **vibe coding**: SaaS, automações, produtos digitais e jogos.
- Mantém **setups** (antes chamados de *frameworks*): repositórios-modelo com skills, subagentes, hooks e conexões MCP que padronizam projetos feitos com IA, economizam tokens e dão rastreabilidade. No GitHub continuam sendo *template repositories*.
- A factory de software é também **projeto de portfólio**: um sistema de desenvolvimento de produtos e hipóteses **orientado por metodologia de produto**.
- Idioma: **português do Brasil**, tom direto e informal. Documentos para o Linear em Markdown, **sem Mermaid**, com placeholders `<ORG>` e `<LINK-LINEAR-...>`.

## 2. Objetivo e etapas
- Setups para **uma pessoa** operar, com atenção ao **custo de tokens**.
- Três etapas, cada uma com seu setup:
  1. **Construção:** entrega um produto testável que atende a hipótese de negócio (setup de SaaS, pronto; automações, a fazer).
  2. **Lançamento:** métricas e gates que dizem se o produto é escalável (a fazer).
  3. **Escala:** setup mais robusto, inspirado em ECC e Superpowers, com metodologias de processo (a fazer).
- Quem não passa nos gates: **ajustar** (volta ao backlog), **pivotar** (volta ao Discovery) ou **encerrar**. Cada passagem leva um pacote curto (`passagem-lancamento.md`, gerado por `medir-uso`).

## 3. Setups atuais

| Factory | Templates | Para quê | Prefixo | Unidade de trabalho |
|---|---|---|---|---|
| `ai-po-setup-factory` v5.7 | `ai-saas-template` | produtos SaaS | `saas-` | **tarefa do backlog, entregue em fatias** |
| `ai-po-setup-factory` v5.7 | `ai-project-template` | automação, agente, documentos, ferramenta interna | `auto-`, `agent-`, `cowork-`, `tool-` | issue (ainda sem o catálogo do SaaS) |
| `ai-game-factory` v1.0 | `ai-game-framework` | jogos | `game-`, `jam-` | meta jogável por build |
| `ai-game-factory` v1.0 | `ai-art-pipeline` | arte e áudio de um jogo | `art-` | pedido de arte |

- A factory de software se chamava `ai-template-factory`; virou `ai-po-setup-factory` em 17/12. A `ai-game-factory` ainda cita o nome antigo.
- Fluxo: `bases/` + `config/` + `comum/` + **`catalogo/<repo>/`** → `build.py` → `dist/`. O `catalogo/` sobrepõe ao pacote as skills, subagentes, ferramentas e o cockpit; `settings.extra.json` soma hooks sem substituir os padrão.
- As duas factories compartilham `startup.py`, `nivel.py`, `cobertura.py` e `contexto.py`: correção vai para as duas.

### GitHub (publicado em 18/12, conta **Wario-ajs**, públicos, licença MIT)
- [ai-po-setup-factory](https://github.com/Wario-ajs/ai-po-setup-factory): README de portfólio com prints do cockpit.
- [ai-saas-template](https://github.com/Wario-ajs/ai-saas-template): marcado como template.
- Commits com o e-mail privado do GitHub do Wario-ajs. Créditos e licenças MIT de Superpowers, ECC e Ponytail em `THIRD_PARTY_NOTICES.md`.
- Os repositórios antigos (`ai-template-factory`, `ai-saas-template` etc.) seguem na conta outra conta, na versão antiga.

## 4. Comum a todos
- `MODO.md` (STARTUP, PLANEJAMENTO, EXECUCAO; só humanos mudam), `AGENTS.md`, `SOURCE/` (verdade) e `ARTEFATO/` (entregas).
- Startup com a **Ficha do Discovery** (`/startup ficha.md`) ou, sem Ficha, com a skill **`brainstorming`**: bloqueios × pendências, nível pela pontuação, equipamento.
- Economia: resumo no hook de início, `contexto.py` (`resumo`, `mapa`, `refs`, `orcamento`, `sessao`), skills `/status`, `/fechar`, `/manter-contexto`, `/equipar`.
- Requisitos: Python 3.10+ no PATH, Git, GitHub CLI, Claude Code.

## 5. Software: setup de SaaS (v5.x)

### Processo
- **Backlog no repositório** (`BACKLOG.md`, editado só por `tools/backlog.py`). Linear e Trello são **espelhos opcionais**; o setup funciona sem nenhum.
- Três épicos: **stack**, **features** e **interface**. Entrega em **fatias** que atravessam os três (algo usável cedo). A tela básica faz parte da feature; segurança, LGPD e testes entram na definição de pronto.
- Kanban com marcos (as fatias) como padrão; Scrum é adaptação opcional.
- Skill de P.O. **`priorizar-backlog`**: classifica o que é novo ("sem isso dá para testar a hipótese?"; se der, vai para `depois`), ordena por crítico → fatia → o que destrava mais → menor esforço, respeitando dependências. Sugere; a pessoa aprova. Uma tarefa em andamento por vez.
- `backlog.py` grava a data de cada mudança em `ARTEFATO/_logs/backlog-historico.jsonl`; `backlog.py fatia N --testa "..." --sinal "..."` grava em `FATIAS.md` o que cada fatia testa.
- `visao-e-escopo.md` tem a seção **Hipótese de negócio**.
- **GitHub obrigatório:** logo após startup e equipamento, a skill `versionar` cria o repositório privado; commit e push só depois da revisão aprovada.

### Equipamento (catálogo em `catalogo/ai-saas-template/`)
- **Base:** `ponytail` (código enxuto, sem cortar segurança, validação e testes), `versionar`, `priorizar-backlog`, `trabalhar-issue`, `retomar-sessao`, `fechar-sessao`, `manter-contexto`, `equipar-projeto`; `brainstorming` no template, sem Ficha.
- **Skills do projeto**, instaladas por `tools/equipar.py selecionar C1,...,C5` conforme a pontuação: `planejar-fatia`, `testar-antes`, `depurar`, `verificar-pronto`, `dados`, `seguranca-lgpd`, `cobranca`, `api`, `interface`, `publicar`, `medir-uso` e, em produto com tela, `design-system`, `componentes`, `acessibilidade`, `desempenho-web`, `testes-interface`.
- **Subagentes:** `revisor` (ao fechar a fatia) e `revisor-seguranca` (com login, dados sensíveis ou cobrança; modelo forte).
- **MCPs:** nenhum por padrão; Playwright só nas fatias com tela.
- Referências: Superpowers (método), ECC (temas técnicos), Ponytail; tudo reescrito curto, com crédito.
- A **etapa de equipamento continua**: recomenda extras pelo contexto do startup, sem teto de quantidade. Design: **uma** skill de direção (`frontend-design` ou `ui-ux-pro-max`) e **uma** de polimento (`Impeccable` ou `Taste Skill`), mais `web-design-guidelines`; polir uma vez por fatia; capturas só do fluxo principal. Frameworks específicos (Next.js, Tailwind) só nessa etapa.

### Orçamento de tokens
- Custo fixo: padrão até **3%** da janela de 200 mil, extras até **2%**; subagentes até **20%** do gasto de cada fatia. Valores a calibrar no primeiro projeto real.
- Medição: `equipar.py orcamento` (estimativa; ensaio deu ~0,8%) e `equipar.py medir <etiqueta> [tokens do /context]`, gravado em `ARTEFATO/_logs/custo.md`.

### Cockpit (não gasta tokens: lê arquivos; o agente nunca lê o cockpit)
- `tools/cockpit.py` (servidor local só em 127.0.0.1:8765, biblioteca padrão) + `cockpit/index.html`, estilo terminal ASCII. Abre com `/cockpit`.
- Abas: **[1] Painel** (tokens por tipo e modelo, fatias, épicos, sessões, atividade, medições, última nota), **[2] Backlog** (kanban só leitura), **[3] Biblioteca** (`.md` renderizados), **[4] Produto** (`tools/produto.py`: hipótese, prontidão para lançamento, tempo até o primeiro valor, burnup, tempo de ciclo e vazão, idade e bloqueios, previsão da fatia com ≥ 10 tarefas concluídas, disciplina de escopo e retrabalho, custo por entrega e por fatia).
- Dados: histórico das sessões do Claude Code (uso de cada resposta), `tools/eventos.py` (hook silencioso → `eventos.jsonl`, fora do git), backlog e logs.
- Também: **overlay do Windows** (`tools/overlay.py`, tkinter, `/overlay`), **barra de status** do Claude Code (`tools/statusline.py`) e **extensão do VS Code** (`tools/vscode-cockpit/`, instalada por `python tools/extensao.py instalar`, sem Node).
- Cores seguem o agente: Claude (grafite + laranja), Gemini (azul), ChatGPT (branco), Copilot, Cursor, Terminal. Detecção automática no Claude Code; `cockpit.py --tema <nome>` salva em `.cockpit.json`.
- Endereço direto para abas: `/#produto`, `/#biblioteca/SOURCE/...`.

## 6. Jogos (ciclo por build)
- **Build de 7 dias:** abrir (`/ciclo-abrir "objetivo"`: 3 a 7 metas, história, pedidos de arte, Linear) → produção (`/meta`) → `/build` → `/playtest` → `/ciclo-fechar`. Build 0 sai do startup (loop e ação principal da Ficha).
- **SOURCE em duas camadas:** núcleo congelado na produção; `04-dados-de-design/` (camada viva) editável sempre, com log.
- **Gate por build:** no build 0 só 9 arquivos do greybox bloqueiam; do build 1 em diante, todos os obrigatórios do nível.
- **Revisor** (subagente leve) ao fim de toda etapa; o ciclo não fecha sem as revisões de abertura e playtest.
- **História** (`LOR`, `PER`, `MIS`, `/historia`) pauta arte e features; só humano torna canon.
- **Arte** em repositório separado: direção de arte primeiro, depois pedidos → brief → core aprovado por humano → variações → conformidade → entrega.
- **Agentes:** jogo = designer, dev, revisor, produtor; arte = diretor-assistente, gerador, produtor, revisor. Freio de 2 tentativas.
- **Linear:** time `GAM`, 11 status, 45 labels em 7 grupos; `tools/linear.py` cria projeto da build, 5 marcos e uma issue por meta.
- Ainda não recebeu nada da v5 (catálogo, backlog por fatias, cockpit).

## 7. Histórico de decisões

| Quando | Versão | Decisões |
|---|---|---|
| 22/11 | v4.1 | gestão humana e issue colada no chat; IDs de requisito e matriz de cobertura; `PROCESSO.md` |
| 27/11 | v4.2 | startup lê a Ficha; contexto enxuto e hooks; skills padrão; equipamento em duas rodadas; startup da factory |
| 27/11 | v4.3 | jogos saem da factory de software; correções em `nivel.py` |
| 27/11 | jogos v1.0 | factory própria; ciclo de build; arte separada; revisor, história, direção de arte, Linear pela API |
| 08/12 | — | termo **setup**; objetivo solo e econômico; etapas construção → lançamento → escala; backlog no repositório com fatias e épicos stack/features/interface; ferramenta de gestão opcional |
| 08/12 | v5.0 | catálogo do SaaS (Superpowers, ECC, Ponytail); orçamento por % de tokens; `versionar` e GitHub obrigatório; `brainstorming` sem Ficha; README de portfólio |
| 17/12 | v5.1–5.2 | nome `ai-po-setup-factory`; 5 skills de front-end; regras de economia de design e `equipar.py medir` |
| 18/12 | v5.3–5.5 | cockpit: painel local, overlay + barra de status, extensão do VS Code |
| 18/12 | v5.6–5.7 | aba Produto com histórico de datas e hipótese por fatia; cores por agente; publicação no GitHub com MIT |

## 8. Arquivos nesta pasta
| Item | O que é |
|---|---|
| `01-frameworks/` | zips atuais (software v5.7, jogos v1.0); antigos em `historico/` |
| `02` a `07-…/` | guias, Linear e Discovery (ainda descrevem a v4.3) |
| `CATALOGO-SETUP-SAAS.md` | catálogo aprovado do setup de SaaS |
| `README-PORTFOLIO.md` + `docs/img/` | cópia do README publicado e os prints |
| `exemplo-cockpit/` | projeto `saas-agenda` com dados simulados para ver o cockpit |

## 9. Pontos em aberto
- **Teste real do SaaS v5.7** em um produto pequeno: medir startup, skills acionadas, priorização, `/context`, gasto por fatia e subagentes; registrar o caso no portfólio.
- **Sem verificação em sessão real:** formato dos históricos do Claude Code, campos dos hooks (tipo de subagente), barra de status com `$CLAUDE_PROJECT_DIR` e custo, variáveis de ambiente de Gemini e Codex.
- Prints do cockpit no **app Claude** e no **VS Code** para o README (comentários no lugar).
- Setups de **automação de processos** e de **lançamento**; depois o de escala.
- Espelho do backlog no **Linear/Trello**.
- Levar o núcleo do catálogo para o `ai-project-template` e, depois do teste, para jogos.
- Atualizar guias 02 a 26 para a v5; renomear o nome antigo na `ai-game-factory`.
- Calibrar o orçamento de tokens com dados reais.
- Primeiro **build 0 real** dos jogos (doc 25), API do Linear e geração de imagem ainda sem teste.
