# 24 · Template de jogo — guia do SOURCE, do planejamento e da história

> Para quem vai **trabalhar num projeto criado pelo `ai-game-framework`**: o que cada documento faz, quem é responsável, como preencher, quando preencher no planejamento e como a história pauta arte e features. O funcionamento do framework (startup, ciclo, ferramentas) está no **04 · Guia avançado**.
> Níveis: **Simples+** existe em todos; **Médio+** a partir do Médio; **Complexo+** só no Complexo; *opcional* vem no pacote e fica se for usado.

## 1. Como o projeto se organiza

| Área | O que é | Quem muda | Quando |
|---|---|---|---|
| `SOURCE/` núcleo | A verdade do jogo | Agente, a pedido do diretor | Só em **PLANEJAMENTO** |
| `SOURCE/04-dados-de-design/` (camada viva) | Números, textos e conteúdo | Qualquer um, com registro | A qualquer momento |
| `ARTEFATO/` | O que é produzido: jogo, ciclos, arte importada, logs | Agentes | Em **EXECUÇÃO** |
| Raiz (`MODO.md`, `AGENTS.md`) | Regras | **Só humanos** | — |

**Responsáveis (sugestão):** diretor do jogo (conceito, produção, aprovações), designer (design e dados), roteirista (história), diretor de arte (arte e áudio), responsável técnico (técnico, qualidade). Numa equipe pequena, uma pessoa acumula; o agente nunca é o responsável.

## 2. Planejamento: o que se preenche e quando

O modo `PLANEJAMENTO` acontece em quatro momentos (A a D). **Regra do gate:** para o `build-0` passar a EXECUÇÃO bastam os **9 arquivos do greybox** (contexto-master, game-concept, core-loop, mecanicas, engine-e-stack, arquitetura-de-codigo, mapa-cenas-nodos, contrato-de-eventos, guardrails) sem `<...>`. A partir do `build-1`, **todos os obrigatórios do nível** precisam estar preenchidos (use `a confirmar` no que ainda não souber). Lista de requisitos: doc 26.

| Momento | Preencha (nesta ordem) | Saída |
|---|---|---|
| **A · Startup** (automático pela Ficha) | contexto-master, game-concept, **historia-e-lore** (§D), core-loop (§C), engine-e-stack (§F), guardrails (§M), definicao-de-pronto, escopo-mvp (§I), jogos-referencia; metas do build 0 | SOURCE inicial + build 0 aberto |
| **B · Abertura do build 0** | mecanicas (só as do greybox), arquitetura-de-codigo, mapa-cenas-nodos, contrato-de-eventos, entidades.json | Greybox pode ser feito |
| **C · Antes do build 1** (depois do playtest 0) | revisar core-loop; pilares-e-experiencia; **/historia** (personagens e lore das próximas fases); controles-e-ux; escopo-mvp e roadmap; publico-e-mercado; art-bible e convencoes (após a direção de arte) | Base para produção em série |
| **D · Abertura de cada ciclo** | objetivo → metas → **/historia** (só o que as metas pedem) → documentos que as metas tocam (tabela abaixo) → pedidos de arte → revisor | Build planejada |

**Que documento uma meta toca**

| A meta envolve... | Atualize na abertura |
|---|---|
| mecânica nova | mecanicas, contrato-de-eventos, dados (habilidades) |
| fase nova | niveis-e-mundo, historia-e-lore (LOR), textos |
| personagem ou inimigo | narrativa-e-personagens (PER), inimigos.csv, pedido de arte |
| missão ou cena | roteiro-e-missoes, textos |
| progressão ou economia | progressao-e-economia, dados |
| tela ou controle | controles-e-ux, ui-style-guide |
| som | direcao-de-audio |
| decisão difícil de desfazer | ADR em 09-decisoes |

**Como conduzir:** um documento por vez → prompt do documento (seção 4) → `/desafiar` ou `/opcoes` quando houver dúvida → diretor revisa o diff → revisor da abertura → `MODO.md` em `EXECUCAO`.

## 3. História: como ela pauta arte e features

```
historia-e-lore (LOR) ──> personagens (PER) ──> missões (MIS)
        │                       │                    │
        v                       v                    v
  níveis (NIV) e mecânicas   pedidos de arte      metas da build
  "o que o jogo precisa"     "o que a arte vê"    "o que se joga"
```

**Incremento a cada ciclo (`/historia`):**
1. Para cada meta: o que a história precisa ter para ela fazer sentido?
2. O designer propõe até 10 linhas de novidades (`LOR`, `PER`, `MIS`), cada uma com o que **exige da arte** e **do jogo**, marcadas `ideia`.
3. Confere contra as **regras do mundo** e os pilares; o diretor aprova o que vira `canon`.
4. Aplica no SOURCE, com IDs novos (`python tools/cobertura.py proximo LOR`).
5. Cita os IDs nas metas (`--refs`) e nos pedidos de arte (`ciclo.py pedido-arte ... --refs LOR-02,PER-01`).

**Exemplo de ponta a ponta:** meta "o jogador reacende o primeiro farol" → `LOR-02` (Ilha das Névoas: azul frio, ruínas) → `PER-02` (Maré: capa amarela) → `MIS-02` (a luz devolve uma memória) → `NIV-01` e `MEC-01` → pedidos `A2-01` farol apagado e aceso (`LOR-02`) e `A2-02` Maré segurando a lanterna (`PER-02`) → textos em `textos.csv`.

**Regras:** só humano torna canon; escreva só o que a build pede; contradição com regra do mundo volta para o diretor; pergunta sem resposta ganha um ciclo-limite.

## 4. Documento por documento


### Raiz do SOURCE

#### `contexto-master.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Porta de entrada: o jogo em poucas linhas, pilares, estado atual, regras inegociáveis e o mapa "leia quando". É o único arquivo lido em toda sessão.
- **Como preencher:** Curto (40, 80 ou 120 linhas conforme o nível). Atualize o "Estado atual" a cada abertura de ciclo. Nunca copie detalhes: aponte para o arquivo.
- **Exemplo:** Estado atual: build 2 · foco: chefe da fase 1 · engine Godot 4.4.
- **Quando:** Startup; revisão a cada abertura · **Quem usa:** todos os agentes
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/contexto-master.md. Dados: [[nome do jogo]]; [[o jogo em 3-5 linhas]]; [[até 3 pilares]]; [[fase atual, engine e plataformas]]; [[regras inegociáveis]]; [[módulos mantidos]]. Preencha todas as seções, monte o mapa 'leia quando' só com arquivos que existem e mantenha até 2 páginas. Reexecute ao final do planejamento. Não invente (use 'a confirmar') e registre no changelog-source.`


### 00 · Conceito e história

#### `00-conceito/game-concept.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** One-pager: fantasia do jogador, diferencial, referências de gênero e escopo-alvo.
- **Como preencher:** Uma frase por campo. Para cada referência, diga o que tirar dela. Escopo-alvo com duração e quantidade de conteúdo.
- **Exemplo:** Fantasia: ser a última luz de um arquipélago. Diferencial: a luz é arma e recurso.
- **Quando:** Startup (Ficha §A, §B); ajuste antes do build 1 · **Quem usa:** designer, direção de arte
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/00-conceito/game-concept.md. Dados: [[gênero]]; [[plataformas]]; [[perspectiva]]; [[modo (solo/co-op/online)]]; [[duração de sessão]]; [[pitch em 1 frase]]; [[fantasia do jogador]]; [[diferencial]]; [[3 jogos de referência]]. Escreva o one-pager; em referências, diga o que pegar e o que evitar. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `00-conceito/historia-e-lore.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** A fonte da história: premissa, tema e tom, regras do mundo e os elementos de lore (`LOR`) com o que cada um exige da arte e do jogo.
- **Como preencher:** Comece pequeno. Cada `LOR` precisa das colunas "exige da arte" e "exige do jogo". Status `ideia` até o diretor tornar `canon`. Dúvidas vão para "Perguntas em aberto".
- **Exemplo:** LOR-02 · Ilha das Névoas · arte: azul frio, ruínas · jogo: pulso dissipa névoa (MEC-01).
- **Quando:** Startup (Ficha §D) e incremento a cada abertura (/historia) · **Quem usa:** arte (briefs), níveis, missões, textos
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/00-conceito/historia-e-lore.md. Dados: [[premissa em 3 linhas]]; [[tema e tom]]; [[regras do mundo]]; [[lugares, facções e eventos já decididos]]. Cada elemento vira LOR-nn com o que exige da arte e do jogo; só canon o que o diretor aprovou. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `00-conceito/pilares-e-experiencia.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Os filtros de decisão: até 3 pilares, emoções-alvo, anti-pilares e tom.
- **Como preencher:** Pilar = frase que permite recusar uma ideia. Escreva também o que o jogo **não** é.
- **Exemplo:** Pilar: "toda luz custa algo". Anti-pilar: não é um jogo de grind.
- **Quando:** Planejamento do build 1 · **Quem usa:** designer, revisor, /desafiar
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/00-conceito/pilares-e-experiencia.md. Dados: [[até 3 pilares]]; [[emoções-alvo]]; [[anti-pilares (o que o jogo não é)]]; [[tom]]. Para cada pilar, inclua a pergunta de validação 'isso serve ao pilar?'. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `00-conceito/publico-e-mercado.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** Para quem é o jogo, concorrentes, modelo de negócio e classificação indicativa.
- **Como preencher:** Persona com onde ela está; concorrentes com preço e o que fazem bem; marque estimativas.
- **Exemplo:** Público: quem joga roguelite curto no PC; preço-alvo estimado.
- **Quando:** Planejamento do build 1 (Ficha §G, §H) · **Quem usa:** diretor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/00-conceito/publico-e-mercado.md. Dados: [[público-alvo]]; [[concorrentes diretos]]; [[modelo de negócio e preço]]; [[classificação indicativa alvo]]. Seja objetivo; marque 'a confirmar' o que for estimativa. Não invente (use 'a confirmar') e registre no changelog-source.`


### 01 · Design

#### `01-design/controles-e-ux.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Mapa de controles (`UX`), HUD, menus, acessibilidade e princípios de feedback.
- **Como preencher:** Uma linha por ação com cada dispositivo. Defina o mínimo de acessibilidade.
- **Exemplo:** UX-03 Pulso: Espaço / botão B.
- **Quando:** Build 0 (controles básicos), completo antes do build 2 · **Quem usa:** dev, UI
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/controles-e-ux.md. Dados: [[ações do jogador]]; [[mapeamento por dispositivo]]; [[elementos do HUD]]; [[fluxo de menus]]; [[requisitos de acessibilidade]]. Inclua o fluxo de menus em Mermaid. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `01-design/core-loop.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** O coração do jogo: loop de 30 segundos, de sessão e de longo prazo, fontes de diversão e pontos de falha.
- **Como preencher:** Verbos do jogador em sequência. Diga o que torna cada volta diferente da anterior.
- **Exemplo:** Explorar sala → atrair sombras → empurrar para a luz → coletar fragmento.
- **Quando:** Startup (Ficha §C); revisado após o playtest do build 0 · **Quem usa:** designer, dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/core-loop.md. Dados: [[ação principal do jogador]]; [[loop de 30 segundos]]; [[loop de sessão]]; [[meta-progressão]]; [[fontes de diversão]]; [[riscos conhecidos]]. Inclua um fluxograma Mermaid do loop. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `01-design/mecanicas.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Regras de cada mecânica (`MEC`), **sem números** (os números ficam na camada viva).
- **Como preencher:** Para cada `MEC`: o que o jogador faz, regras, feedback, casos de borda e que dados usa. ID estável.
- **Exemplo:** MEC-01 Pulso de Luz: segure para carregar; solta em cone; gasta luz; empurra sombras.
- **Quando:** Build 0 (as do greybox) e a cada abertura que traga mecânica nova · **Quem usa:** dev, revisor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/mecanicas.md. Dados: [[lista de mecânicas]]; [[entrada do jogador de cada uma]]; [[regras passo a passo]]; [[feedback visual e sonoro]]; [[casos de borda]]; [[pilar atendido]]. Use fichas MEC-xx; escreva fórmulas com NOMES de parâmetros e NUNCA números (os valores vão em 04-dados-de-design). Não invente (use 'a confirmar') e registre no changelog-source.`

#### `01-design/narrativa-e-personagens.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Personagens (`PER`) e como a história é contada em cada fase.
- **Como preencher:** Cada personagem com desejo × medo, voz e **aparência** (é o que a arte recebe). Arco por fase ligado a `NIV` e `LOR`.
- **Exemplo:** PER-02 Maré: capa amarela, lanterna acesa; voz calma e teimosa.
- **Quando:** Startup (Ficha §D) e a cada /historia · **Quem usa:** arte de personagem, textos
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/narrativa-e-personagens.md. Dados: [[premissa em 3 linhas]]; [[personagens com voz e arco]]; [[regras do mundo]]; [[tom e limites de escrita]]; [[ferramenta/formato de diálogo]]; [[conteúdo sensível]]. Mantenha coerência com os pilares. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `01-design/niveis-e-mundo.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Estrutura do mundo, lista de fases (`NIV`), modelo de cada nível, geração procedural e ritmo.
- **Como preencher:** Cada `NIV` com objetivo, mecânicas usadas, LOR mostrado e estado. Use o checklist de nível.
- **Exemplo:** NIV-02 Ilha das Névoas: achar a chave do farol; MEC-01; LOR-02.
- **Quando:** A cada abertura que traga fase nova · **Quem usa:** dev, arte de cenário
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/niveis-e-mundo.md. Dados: [[estrutura do mundo]]; [[biomas/fases]]; [[objetivo de cada fase]]; [[mecânica ensinada em cada fase]]; [[regras de geração procedural]]; [[ritmo de tensão]]. Use a tabela-modelo de nível e o checklist de nível. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `01-design/progressao-e-economia.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Curva de dificuldade (intenção), recursos (`ECO`), fontes e gastos, loot e riscos de economia.
- **Como preencher:** Descreva o fluxo de cada recurso (de onde vem, para onde vai). Valores vão para os CSVs.
- **Exemplo:** ECO-02 Fragmento: cai de inimigos e baús; compra melhorias do farol.
- **Quando:** Quando a primeira meta de progressão aparecer · **Quem usa:** designer, balanceamento
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/progressao-e-economia.md. Dados: [[curva de dificuldade desejada]]; [[taxa de vitória alvo por fase]]; [[recursos, fontes e ralos]]; [[progressão in-run e meta]]; [[regras de loot]]. Descreva intenção e regras; não coloque valores numéricos fechados. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `01-design/roteiro-e-missoes.md`
- **Nível:** Complexo+ · **Camada:** núcleo
- **Responsável por:** Missões e cenas (`MIS`): objetivo, mudança na história e metas que as implementam.
- **Como preencher:** Todo beat precisa de uma forma jogável. Preencha a coluna de metas na abertura.
- **Exemplo:** MIS-02 O primeiro farol: NIV-01; Maré descobre que luz devolve memórias; M2-01.
- **Quando:** Quando houver sequência de missões (nível Complexo) · **Quem usa:** dev, arte, textos
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/01-design/roteiro-e-missoes.md seguindo o template, só com os dados que vou passar: [[dados]]. Não invente (use 'a confirmar') e registre no changelog-source.`


### 02 · Direção de arte e áudio

#### `02-direcao-arte-audio/art-bible.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** A direção visual **vista pelo jogo**: palavras, paleta, proporções, diretrizes e o que evitar.
- **Como preencher:** Depois da direção aprovada no repositório de arte, copie paleta e regras principais. O detalhe de produção fica no repo de arte (não duplique).
- **Exemplo:** Paleta: #142850, #F2C14E; silhuetas arredondadas; sombras nunca pretas puras.
- **Quando:** Depois da milestone de direção de arte · **Quem usa:** dev (importação, UI)
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/02-direcao-arte-audio/art-bible.md. Dados: [[3 palavras de direção visual]]; [[paleta em HEX]]; [[resolução e tamanho de tile]]; [[regras de personagem/inimigo]]; [[referências visuais permitidas]]; [[o que evitar]]. Não cite personagens ou obras protegidas como modelo. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `02-direcao-arte-audio/convencoes-de-assets.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Nomes, formatos, pastas na engine e regra de origem e licença.
- **Como preencher:** Alinhe com `convencoes-de-assets.md` do repo de arte (mesmos prefixos: spr_, bg_, ico_...).
- **Exemplo:** spr_mare_idle_v01.png em assets/sprites/.
- **Quando:** Antes da primeira importação (build 1) · **Quem usa:** dev, conformidade
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/02-direcao-arte-audio/convencoes-de-assets.md. Dados: [[padrão de nome]]; [[prefixos por tipo]]; [[formatos e limites]]; [[estrutura de pastas na engine]]. Mantenha a regra do manifesto de assets (origem e licença). Não invente (use 'a confirmar') e registre no changelog-source.`

#### `02-direcao-arte-audio/direcao-de-audio.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** Identidade sonora, música, efeitos, mixagem e formatos.
- **Como preencher:** Três palavras, referências e lista de SFX por mecânica.
- **Exemplo:** SFX do pulso: carga grave, soltura brilhante.
- **Quando:** Quando a primeira meta tiver som · **Quem usa:** áudio
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/02-direcao-arte-audio/direcao-de-audio.md. Dados: [[identidade sonora]]; [[música por contexto]]; [[regras de SFX]]; [[níveis de mixagem]]; [[formatos]]. Use tabelas por contexto. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `02-direcao-arte-audio/ui-style-guide.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** Tom dos textos de interface, contraste e legibilidade.
- **Como preencher:** Regras verificáveis (tamanho mínimo, contraste).
- **Exemplo:** Texto mínimo 18 px a 1080p.
- **Quando:** Antes da primeira tela final · **Quem usa:** UI
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/02-direcao-arte-audio/ui-style-guide.md. Dados: [[fontes e tamanhos]]; [[estados de botão]]; [[estilo de ícones]]; [[grid de margens]]; [[animações de UI]]; [[contraste mínimo]]. Dê um valor concreto por regra. Não invente (use 'a confirmar') e registre no changelog-source.`


### 03 · Técnico

#### `03-tecnico/arquitetura-de-codigo.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Estrutura de pastas da engine, padrões, sistemas centrais e regra de ouro.
- **Como preencher:** Descreva só o que o código vai ter nas próximas builds.
- **Exemplo:** Sistemas: Player, Luz, Inimigos; comunicação só por eventos.
- **Quando:** Build 0 · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/arquitetura-de-codigo.md. Dados: [[estrutura de pastas da engine]]; [[padrões de código]]; [[sistemas centrais (estado, save, input, áudio)]]; [[formato e versão do save]]. Reforce: nenhum valor de balanceamento no código; inclua diagrama Mermaid. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `03-tecnico/contrato-de-eventos.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Todos os eventos entre sistemas (`EVT`): quem emite, dados, quem ouve.
- **Como preencher:** Nome no passado. Nenhuma comunicação fora desta tabela.
- **Exemplo:** EVT-04 enemy_killed: id, posição, drop.
- **Quando:** Build 0 e a cada sistema novo · **Quem usa:** dev, revisor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/contrato-de-eventos.md. Dados: [[eventos/sinais do jogo]]; [[emissor e ouvintes de cada um]]; [[payload de cada evento]]; [[regras de acoplamento]]. Monte a tabela de eventos; regra: sistemas só se comunicam por eventos. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `03-tecnico/engine-e-stack.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Engine, versão, plugins permitidos e proibidos, nomes de variáveis.
- **Como preencher:** Versão exata. Plugin novo só com aprovação.
- **Exemplo:** Godot 4.4; GDScript; sem plugins pagos.
- **Quando:** Startup (Ficha §F) · **Quem usa:** dev, rodar-build, equipamento
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/engine-e-stack.md. Dados: [[engine e versão]]; [[linguagem]]; [[ferramentas de arte e áudio]]; [[plugins permitidos e proibidos]]; [[CI e nomes de variáveis de ambiente]]. Justifique a engine em uma linha. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `03-tecnico/mapa-cenas-nodos.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Árvore de cenas, cenas reutilizáveis, colisões, grupos.
- **Como preencher:** Atualize quando uma meta criar cena ou camada.
- **Exemplo:** Main → Sala → Player / Inimigo.
- **Quando:** Build 0 e quando mudar · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/mapa-cenas-nodos.md. Dados: [[cena principal e hierarquia de cenas]]; [[cenas reutilizáveis (jogador, inimigo, UI)]]; [[camadas e máscaras de colisão]]; [[grupos/tags]]; [[regras de composição]]. Desenhe a árvore de cenas em bloco de código e a tabela de camadas de colisão. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `03-tecnico/multiplayer-e-rede.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** O que é sincronizado, autoridade e cenários de teste.
- **Como preencher:** Só se o jogo for online.
- **Exemplo:** Servidor autoritativo para posição e dano.
- **Quando:** Antes da primeira meta online · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/multiplayer-e-rede.md. Dados: [[modelo de rede]]; [[autoridade do servidor]]; [[latência alvo]]; [[o que é sincronizado]]; [[anti-cheat]]; [[cenários de teste]]. Seja explícito sobre quem decide o quê. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `03-tecnico/performance-e-plataformas.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Metas de FPS e memória, orçamentos e como medir.
- **Como preencher:** Números da plataforma alvo.
- **Exemplo:** 60 FPS em PC médio; build abaixo de 300 MB.
- **Quando:** Build 1 ou 2 · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/performance-e-plataformas.md. Dados: [[FPS alvo]]; [[resolução]]; [[limite de memória]]; [[tamanho máx. de build]]; [[orçamentos (draw calls, entidades, carregamento)]]; [[como medir]]. Use tabelas com metas por plataforma. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `03-tecnico/pipeline-de-build.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Versionamento, etapas de build, Git, release e o **comando headless** do projeto.
- **Como preencher:** Anote aqui o comando exato usado pela skill rodar-build.
- **Exemplo:** godot --headless --path ARTEFATO/jogo --quit-after 300
- **Quando:** Build 0 · **Quem usa:** rodar-build, CI
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/03-tecnico/pipeline-de-build.md. Dados: [[esquema de versão]]; [[etapas de build]]; [[branches]]; [[arquivos para Git LFS]]; [[checklist de release]]; [[canal de testes]]. Alinhe com o .gitignore e o .gitattributes. Não invente (use 'a confirmar') e registre no changelog-source.`


### 04 · Dados de design (camada viva)

#### `04-dados-de-design/README.md`
- **Nível:** Médio+ · **Camada:** camada viva
- **Responsável por:** Regras da **camada viva**: a planilha é a verdade para números.
- **Como preencher:** Explique cada arquivo e suas colunas.
- **Exemplo:** Nenhum número no código.
- **Quando:** Build 0 · **Quem usa:** dev, designer
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/04-dados-de-design/README.md seguindo o template, só com os dados que vou passar: [[dados]]. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `04-dados-de-design/entidades.json`
- **Nível:** Simples+ · **Camada:** camada viva
- **Responsável por:** Entidades e atributos em dados.
- **Como preencher:** Um objeto por entidade com id estável.
- **Exemplo:** {"id": "player", "vida": 100}
- **Quando:** Build 0; muda a qualquer momento · **Quem usa:** código
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/04-dados-de-design/entidades.json. Dados: [[entidades (inimigos, itens, armas)]]; [[atributos de cada uma]]; [[ids únicos em minúsculas]]. Gere JSON válido, sem comentários, com a chave _leia_me; só ids e números, sem texto de design. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `04-dados-de-design/habilidades.csv`
- **Nível:** Médio+ · **Camada:** camada viva
- **Responsável por:** Parâmetros das habilidades.
- **Como preencher:** Uma linha por habilidade; colunas usadas pelas fórmulas.
- **Exemplo:** pulso,custo 20,alcance 4
- **Quando:** Build 0 ou 1; camada viva · **Quem usa:** código, balanceamento
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/04-dados-de-design/habilidades.csv. Dados: [[habilidades]]; [[custo, dano, cooldown, alcance e demais parâmetros usados nas fórmulas]]; [[ids únicos]]. Os nomes das colunas devem bater com os parâmetros citados em mecanicas.md. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `04-dados-de-design/inimigos.csv`
- **Nível:** Médio+ · **Camada:** camada viva
- **Responsável por:** Parâmetros dos inimigos.
- **Como preencher:** Uma linha por inimigo.
- **Exemplo:** sombra,vida 30,velocidade 2
- **Quando:** Build 0 ou 1; camada viva · **Quem usa:** código, balanceamento
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/04-dados-de-design/inimigos.csv seguindo o template, só com os dados que vou passar: [[dados]]. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `04-dados-de-design/textos.csv`
- **Nível:** opcional (Médio) · **Camada:** camada viva
- **Responsável por:** Todos os textos do jogo (falas, itens, UI), ligados a `PER`, `LOR` e `NIV`.
- **Como preencher:** Texto novo entra aqui, nunca no código.
- **Exemplo:** TXT-001,placa,,"A luz lembra",LOR-02,NIV-01
- **Quando:** Quando houver texto; camada viva · **Quem usa:** código, tradução
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/04-dados-de-design/textos.csv seguindo o template, só com os dados que vou passar: [[dados]]. Não invente (use 'a confirmar') e registre no changelog-source.`


### 05 · Agentes e skills

#### `05-agentes/guardrails.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** O que o agente nunca faz, o que exige aprovação e o que pode sozinho.
- **Como preencher:** Ações concretas e quem aprova.
- **Exemplo:** Exige aprovação: apagar asset, trocar engine, publicar.
- **Quando:** Startup (Ficha §M) · **Quem usa:** todos os agentes
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/guardrails.md. Dados: [[o que nunca fazer]]; [[ações com aprovação e quem aprova]]; [[ações livres]]; [[dados sensíveis]]. Mantenha a regra de modos: SOURCE só é editável em PLANEJAMENTO. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/papeis-e-fluxo.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** Quem faz o quê quando há mais de um agente ou pessoa.
- **Como preencher:** Papéis e regras de passagem.
- **Exemplo:** Designer entrega meta; dev implementa; revisor confere.
- **Quando:** Quando o time crescer · **Quem usa:** agentes
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/papeis-e-fluxo.md. Dados: [[agentes (design, código, arte, narrativa, QA)]]; [[entrada e saída de cada um]]; [[ordem e handoffs]]; [[limites de autonomia]]. Inclua fluxograma Mermaid; ninguém aprova o próprio trabalho. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/conduzir-playtest.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Roteiro e registro do playtest humano.
- **Como preencher:** Não edite no projeto.
- **Exemplo:** /playtest
- **Quando:** — · **Quem usa:** produtor

#### `05-agentes/skills/corrigir-bug.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Investigar e corrigir sem reescrever sistemas.
- **Como preencher:** Combine com a systematic-debugging, se equipada.
- **Exemplo:** Bug de colisão.
- **Quando:** — · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/corrigir-bug.md. Dados: [[como reproduzir]]; [[regras de isolamento]]; [[teste de regressão]]; [[onde registrar]]. Regra: corrigir o mínimo, sem reescrever sistemas. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/criar-conteudo-narrativo.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** Escrever diálogo, descrições e missões.
- **Como preencher:** Segue a voz de cada PER e o tom.
- **Exemplo:** Falas da Maré.
- **Quando:** — · **Quem usa:** designer
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/criar-conteudo-narrativo.md. Dados: [[arquivos a ler]]; [[formato de diálogo]]; [[limites de texto]]; [[regras de lore]]. Receita curta, respeitando voz de cada personagem. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/gerar-asset-brief.md`
- **Nível:** opcional (Médio) · **Camada:** núcleo
- **Responsável por:** Descrever um asset para pedir à arte.
- **Como preencher:** Cite CAT, LOR e PER.
- **Exemplo:** Brief do chefe sombra.
- **Quando:** — · **Quem usa:** designer
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/gerar-asset-brief.md. Dados: [[arquivos a ler]]; [[campos do brief]]; [[regra de origem e licença]]; [[onde entregar]]. Inclua o registro no manifesto de assets. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/implementar-feature.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Passo a passo de implementação.
- **Como preencher:** Dados externos e cena de teste.
- **Exemplo:** Feature com cena de teste.
- **Quando:** — · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/implementar-feature.md. Dados: [[arquivos a ler antes]]; [[passo a passo]]; [[como validar]]; [[entrega esperada]]. Inclua: ler valores dos dados, criar cena de teste, build sempre rodando. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/juice-e-feel.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Melhorar impacto e resposta.
- **Como preencher:** Liste os efeitos permitidos no seu jogo.
- **Exemplo:** Tremor de câmera curto no acerto.
- **Quando:** — · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/juice-e-feel.md. Dados: [[efeitos permitidos (shake, partículas, hitstop, tween, som)]]; [[limites de intensidade]]; [[quando aplicar]]; [[como medir o ganho]]. Dê valores-limite como parâmetros nomeados, não números soltos. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/planejar-historia.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Incremento de história a cada abertura. Gerada pela factory.
- **Como preencher:** Não edite no projeto.
- **Exemplo:** /historia
- **Quando:** — · **Quem usa:** designer

#### `05-agentes/skills/projetar-mecanica.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Passo a passo para detalhar uma mecânica.
- **Como preencher:** Saída vai para mecanicas.md.
- **Exemplo:** /desafiar antes de aprovar.
- **Quando:** — · **Quem usa:** designer
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/projetar-mecanica.md. Dados: [[arquivos a ler antes]]; [[passo a passo]]; [[formato da entrega]]; [[o que não fazer]]. Receita curta, com checagem de pilar e escopo. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/prototipar-greybox.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Validar mecânica rápido, com formas simples.
- **Como preencher:** Ajuste critérios de descarte ao jogo.
- **Exemplo:** Greybox do pulso em 1 sala.
- **Quando:** — · **Quem usa:** dev
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/prototipar-greybox.md. Dados: [[tipo de protótipo]]; [[formas geométricas padrão]]; [[o que validar]]; [[critério de descarte]]. Protótipo vai para _rascunhos e é descartável. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/revisar-entrega.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Parecer antes de mover um documento de rascunho.
- **Como preencher:** Use o checklist-revisao.
- **Exemplo:** Parecer ok/ajustar.
- **Quando:** — · **Quem usa:** revisor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/05-agentes/skills/revisar-entrega.md. Dados: [[o que auditar]]; [[fontes a conferir]]; [[formato do parecer]]. Quem revisa não é quem produziu; nunca marca 'aprovado'. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `05-agentes/skills/rodar-build.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Checar pelo terminal se a build abre e roda.
- **Como preencher:** Comando do projeto fica no pipeline-de-build.
- **Exemplo:** /build
- **Quando:** — · **Quem usa:** dev

#### `05-agentes/skills/trabalhar-issue.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Como executar uma **meta** (ou issue colada). Gerada pela factory.
- **Como preencher:** Não edite no projeto.
- **Exemplo:** /meta M1-02
- **Quando:** — · **Quem usa:** dev


### 06 · Qualidade

#### `06-qualidade/checklist-revisao.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Itens que o revisor confere.
- **Como preencher:** Só o que dá para verificar.
- **Exemplo:** Eventos conforme contrato.
- **Quando:** Build 1 · **Quem usa:** revisor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/06-qualidade/checklist-revisao.md. Dados: [[itens de design]]; [[itens de código]]; [[itens de arte/áudio]]; [[itens gerais]]. Cada item verificável com sim/não. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `06-qualidade/definicao-de-pronto.md`
- **Nível:** Simples+ · **Camada:** núcleo
- **Responsável por:** Quando uma feature ou asset está pronto.
- **Como preencher:** Critérios verificáveis.
- **Exemplo:** Roda na build; sem número fixo; playtest ok.
- **Quando:** Startup; revisão no build 1 · **Quem usa:** revisor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/06-qualidade/definicao-de-pronto.md. Dados: [[critérios de feature]]; [[critérios de asset]]; [[quem aprova]]. Liste como checklist e mantenha os estados do artefato. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `06-qualidade/playtest-e-balanceamento.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Plano de teste, roteiro de observação, ciclo de balanceamento e metas.
- **Como preencher:** Diga o que medir e com quem.
- **Exemplo:** Meta: 1ª sala vencida em menos de 3 min.
- **Quando:** Antes do playtest do build 1 · **Quem usa:** produtor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/06-qualidade/playtest-e-balanceamento.md. Dados: [[objetivo do primeiro playtest]]; [[perfil dos testadores]]; [[perguntas]]; [[métricas e metas]]; [[ciclo de balanceamento]]. Inclua o roteiro de observação. Não invente (use 'a confirmar') e registre no changelog-source.`


### 07 · Produção

#### `07-producao/escopo-mvp.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** O que entra e o que fica fora do marco, e a ordem de corte.
- **Como preencher:** Lista de fora é obrigatória.
- **Exemplo:** Fora: multiplayer, loja.
- **Quando:** Startup (Ficha §I) · **Quem usa:** abertura de ciclo
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/07-producao/escopo-mvp.md. Dados: [[objetivo do marco atual]]; [[itens dentro]]; [[itens fora]]; [[critérios de sucesso]]; [[ordem de corte]]. Seja rígido no 'fora'. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `07-producao/roadmap-e-marcos.md`
- **Nível:** Complexo+ · **Camada:** núcleo
- **Responsável por:** Sequência de builds até o lançamento, dependências e riscos.
- **Como preencher:** Marcos em números de build.
- **Exemplo:** Build 4: fatia vertical.
- **Quando:** Planejamento do build 1; revisto a cada 3 builds · **Quem usa:** diretor
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/07-producao/roadmap-e-marcos.md. Dados: [[marcos e datas]]; [[entregáveis por marco]]; [[dependências críticas]]; [[riscos]]. Marque como 'a confirmar' datas sem definição. Não invente (use 'a confirmar') e registre no changelog-source.`


### 08 · Referências

#### `08-referencias/exemplos-de-saida/exemplo-gdd-feature.md`
- **Nível:** opcional (Complexo) · **Camada:** núcleo
- **Responsável por:** Padrão de qualidade de uma spec.
- **Como preencher:** Substitua pelo melhor exemplo do projeto.
- **Exemplo:** Spec do Pulso de Luz.
- **Quando:** Opcional · **Quem usa:** designer
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/08-referencias/exemplos-de-saida/exemplo-gdd-feature.md. Dados: [[spec de feature real e aprovada]]. Apenas formate no padrão de cabeçalho. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `08-referencias/jogos-referencia.md`
- **Nível:** Complexo+ · **Camada:** núcleo
- **Responsável por:** Jogos estudados e o que pegar de cada.
- **Como preencher:** Nunca copiar arte, nome ou conteúdo.
- **Exemplo:** Ritmo de salas curtas.
- **Quando:** Startup (Ficha §B) · **Quem usa:** designer, arte
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/08-referencias/jogos-referencia.md. Dados: [[jogos de referência]]; [[por que cada um]]; [[o que estudar]]; [[o que não copiar]]. Foque em princípios; nunca em personagens, arte ou música. Não invente (use 'a confirmar') e registre no changelog-source.`

#### `08-referencias/templates/template-asset-brief.md`
- **Nível:** Complexo+ · **Camada:** núcleo
- **Responsável por:** Modelo de brief de asset.
- **Como preencher:** Copie; não preencha o original.
- **Exemplo:** —
- **Quando:** — · **Quem usa:** designer

#### `08-referencias/templates/template-gdd-feature.md`
- **Nível:** Complexo+ · **Camada:** núcleo
- **Responsável por:** Modelo de spec de feature.
- **Como preencher:** Copie; não preencha o original.
- **Exemplo:** —
- **Quando:** — · **Quem usa:** designer


### 09 · Decisões

#### `09-decisoes/ADR-000-modelo.md`
- **Nível:** Médio+ · **Camada:** núcleo
- **Responsável por:** Modelo de registro de decisão.
- **Como preencher:** Copie para ADR-nnn.
- **Exemplo:** —
- **Quando:** Quando houver decisão · **Quem usa:** todos

#### `09-decisoes/ADR-001-exemplo.md`
- **Nível:** opcional (Complexo) · **Camada:** núcleo
- **Responsável por:** Exemplo de decisão (engine).
- **Como preencher:** Reescreva com a decisão real ou apague.
- **Exemplo:** Godot 4: licença livre e leve.
- **Quando:** Startup/build 0 · **Quem usa:** todos
- **Prompt:** `Modo PLANEJAMENTO: edite SOURCE/09-decisoes/ADR-001-exemplo.md seguindo o template, só com os dados que vou passar: [[dados]]. Não invente (use 'a confirmar') e registre no changelog-source.`

## 5. ARTEFATO e arquivos da raiz

| Item | Função | Quem escreve |
|---|---|---|
| `ARTEFATO/jogo/` | Projeto da engine | dev |
| `ARTEFATO/ciclos/build-N/CICLO.md` | Objetivo, metas, decisões, revisões, fechamento | ferramenta `ciclo.py` + produtor |
| `ARTEFATO/ciclos/build-N/pedidos-arte.csv` | Pedidos para o repo de arte (com refs de história) | designer |
| `ARTEFATO/ciclos/build-N/playtest.md` | O que a pessoa sentiu | produtor, com as palavras de quem jogou |
| `ARTEFATO/ciclos/build-N/linear.json` | Mapa meta → issue do Linear | `linear.py` |
| `ARTEFATO/arte/importados/build-N/` | Entregas da arte | dev (cópia + conformidade) |
| `ARTEFATO/_logs/estado-da-build.md` | A build roda? | rodar-build |
| `ARTEFATO/_logs/bugs-conhecidos.md` | Bugs fora do escopo | agentes |
| `ARTEFATO/_logs/changelog-source.md` / `changelog-ia.md` | O que mudou no SOURCE / o que a IA produziu | agentes |
| `ARTEFATO/_logs/sessoes.md` | Nota de passagem | /fechar |
| `ARTEFATO/_logs/discovery/` | Ficha congelada (histórico) | startup |
| `ARTEFATO/_propostas-source/` | Mudança de núcleo pedida na produção | agentes |
| `ARTEFATO/_rascunhos/` | Testes descartáveis | agentes |
| `MODO.md` | Modo, ciclo, histórico | **só humanos** |
| `PROCESSO.md`, `NIVEIS.md`, `EQUIPAMENTO.md`, `PROMPTS-PLANEJAMENTO.md` | Para pessoas | factory (equipamento: skill) |

## 6. Antes de mudar para EXECUÇÃO
- [ ] Documentos que as metas tocam estão atualizados e sem `< >` nos trechos usados
- [ ] Metas com critério jogável, Refs e trilha
- [ ] Incremento de história aprovado e IDs ligados
- [ ] Pedidos de arte abertos (direção de arte aprovada, ou placeholders)
- [ ] `python tools/nivel.py verificar` sem `ERRO` (build 0: só os 9; build 1 em diante: todos) e `REVISÃO abertura: ok`
