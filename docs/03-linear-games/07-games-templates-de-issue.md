# 07 · Games — Templates de issue

> Os 10 templates para cadastrar em **Team settings (GAM) → Templates**. Nome, título, labels, status inicial e descrição prontos para colar.
> **Série Games:** [26 · Antes do build 0](<LINK-LINEAR-GAME-ANTES>) · [04 · Guia do framework](<LINK-LINEAR-GAME>) · [24 · Guia do template](<LINK-LINEAR-GAME-TEMPLATE>) · [05 · Processo](<LINK-LINEAR-GAMES-PROCESSO>) · [06 · Setup](<LINK-LINEAR-GAMES-SETUP>) · [07 · Templates de issue](<LINK-LINEAR-GAMES-ISSUES>) · [08 · Template de projeto](<LINK-LINEAR-GAMES-PROJETO>)
> Versão: **ai-game-factory v1.0** · atualizado em 27/11/2026.

## Antes de cadastrar
- Os status e labels do doc **06** precisam existir.
- Onde aparece "Origem" ou "Área", escolha uma label do grupo na hora de usar.
- Lembre: só uma label de cada grupo por issue.

| # | Template | Quem cria normalmente |
|---|---|---|
| 1 | Meta (manual) | script |
| 2 | Pedido de arte | pessoa |
| 3 | Bug | pessoa |
| 4 | Feedback de playtest | pessoa |
| 5 | Proposta de núcleo | pessoa |
| 6 | História | pessoa |
| 7 | Direção de arte | script |
| 8 | Técnico | pessoa |
| 9 | Spike | pessoa |
| 10 | Hotfix | pessoa |

## 1. Template `Meta (manual)`
- **Título:** `M<N>-<nn>: <o que fica jogável>`
- **Labels:** `Meta` · `trilha:*` · Origem · Área
- **Status inicial:** Pronta

**Descrição** (cole no template):
```markdown
**Meta jogável:** {o que fica jogável}

Build: `build-<N>` — {objetivo da build}
Refs: {MEC-01, EVT-02} · Trilha: `ambos` · Dono: {nome}

### Passo a passo (código)
- [ ] `/meta M<N>-<nn>` no Claude Code (agente **dev**)
- [ ] Build roda pelo terminal (`rodar-build`) e está em `estado-da-build.md`
- [ ] Agente **revisor**: `REVISÃO meta: ok` (registrado no `CICLO.md`)
- [ ] Números novos só na camada viva, com registro no `CICLO.md`
- [ ] Arte necessária pedida (`ciclo.py pedido-arte`) ou placeholder marcado
- [ ] Playtest (dia 6): decisão do humano — feita, reprovada ou cortada

### Processo de design (arte)
- [ ] Pedido aberto no jogo (`ciclo.py pedido-arte`)
- [ ] Direção de arte aprovada no repositório de arte (senão, placeholder)
- [ ] Refs de história (LOR/PER) no pedido: a lore pauta o visual
- [ ] `/pedidos` e `/brief` no repositório de arte; **brief aprovado por humano**; revisor ok
- [ ] **Core** do asset produzido com auxílio humano e **aprovado por humano** (`/aprovar`): estilo, paleta, silhueta, proporção
- [ ] Variações (animações, direções, poses, recolors, LODs) geradas **a partir do core**; conformidade confere estilo, sem aprovação individual
- [ ] `python tools/conformidade.py checar ... --entrega` sem erro
- [ ] `/entregar`: pasta `entregas/build-N/` + manifesto
- [ ] Importado no jogo (`arte/importados/build-N/`) e conferido na build

+++ Agent notes
Fonte da verdade: `ARTEFATO/ciclos/build-<N>/CICLO.md`. Status sincronizado por `python tools/linear.py sincronizar`.
+++
```
> É o mesmo texto que o script gera. Normalmente as metas são criadas por ele (`/ciclo-abrir`); em metas só de código, apague o bloco de arte. No repositório: `python tools/ciclo.py meta "..." --refs ... --trilha ...`.

## 2. Template `Pedido de arte`
- **Título:** `A<N>-<nn>: <asset> para M<N>-<nn>`
- **Labels:** Pedido de arte · `trilha:arte` · Origem · 02 Arte e áudio
- **Status inicial:** Pronta

**Descrição** (cole no template):
```markdown
## Pedido
Meta: M<N>-<nn> · Categoria: CAT-<nn> · Tamanho: <64x64> · Formato: <PNG, spritesheet, glTF>
Onde aparece no jogo: <cena, momento>
História: <LOR e PER que o visual precisa respeitar>
Regras de estilo: <EST-nn>
Core ou variação? <core: precisa de aprovação humana · variação de <id do core>>
Prazo: dia 5 da build · Placeholder aceito? <sim ou não>

## Checklist
- [ ] Direção de arte aprovada
- [ ] Brief aprovado
- [ ] Core aprovado por humano (ou core já existente)
- [ ] Conformidade sem erro
- [ ] Entregue e importado no jogo
```

## 3. Template `Bug`
- **Título:** `Bug: <área> — <o que acontece>`
- **Labels:** Bug · `trilha:*` · Origem · Área
- **Status inicial:** Triage

**Descrição** (cole no template):
```markdown
Build: build-<N>
## Como reproduzir
1. <passo>
## Esperado
<o que deveria acontecer>
## Aconteceu
<o que aconteceu>
Gravidade: <crítico, alto, médio ou baixo> · Meta relacionada: <M... ou nenhuma>
```

## 4. Template `Feedback de playtest`
- **Título:** `Playtest build <N>: <o que foi observado>`
- **Labels:** Feedback de playtest · Origem Playtest · Área
- **Status inicial:** Triage

**Descrição** (cole no template):
```markdown
Meta: <M<N>-<nn> ou geral> · Quem jogou: <nome>
## O que senti
<nas palavras de quem jogou>
## O que mudaria
<...>
Gravidade: <alta, média ou baixa>
Sugestão: <ajuste na camada viva · meta nova · proposta de núcleo · bug>
```

## 5. Template `Proposta de núcleo`
- **Título:** `Proposta: <arquivo do SOURCE> — <mudança>`
- **Labels:** Proposta de núcleo · Origem · Área
- **Status inicial:** Triage

**Descrição** (cole no template):
```markdown
Origem: <meta, playtest ou agente> · Arquivo: SOURCE/<caminho> · IDs: <lista>
No repositório: ARTEFATO/_propostas-source/<arquivo>
## Texto atual
<trecho>
## Texto proposto
<trecho>
## Motivo
<evidência>
## Decisão (abertura da build <N+1>)
<aceita · backlog · recusada> — por <diretor>
```

## 6. Template `História`
- **Título:** `História: <lugar, personagem ou missão>`
- **Labels:** História · Origem · 00 Conceito e história
- **Status inicial:** Planejando

**Descrição** (cole no template):
```markdown
Build: build-<N> · Metas que pedem: <M...>
IDs existentes: <LOR, PER, MIS>
## O que muda (até 5 linhas)
<...>
## Exige da arte
<...>
## Exige do jogo
<...>
Contradiz alguma regra do mundo? <não · qual>
Perguntas em aberto (com ciclo-limite): <...>
Status: <ideia · canon> · Aprovação do diretor: <nome, data>
```

## 7. Template `Direção de arte`
- **Título:** `Direção de arte <n> · <etapa>`
- **Labels:** `Direção de arte` · `trilha:arte`
- **Status inicial:** Pronta

**Descrição** (cole no template):
```markdown
Criadas por `python tools/direcao.py linear`; use este template só se criar à mão.
## Checklist da etapa
- [ ] <itens da etapa (tabela do doc 08, seção 6)>
## Decisão do diretor de arte
<...>
```

## 8. Template `Técnico`
- **Título:** `Técnico: <área> — <melhoria>`
- **Labels:** Técnico · `trilha:codigo` · Origem · 03 Técnico
- **Status inicial:** Backlog

**Descrição** (cole no template):
```markdown
## Objetivo
<1 a 3 frases>
## Fora do escopo
<...>
## Como conferir
<passos>
Muda o comportamento do jogo? <não; se sim, vire meta>
```

## 9. Template `Spike`
- **Título:** `Spike: <pergunta a responder>`
- **Labels:** Spike · Origem · Área
- **Status inicial:** Backlog

**Descrição** (cole no template):
```markdown
## Pergunta
<...>
Prazo: <até 1 dia>
## O que será testado (em ARTEFATO/_rascunhos/)
<...>
## Resultado e decisão
<vira ADR em SOURCE/09-decisoes>
```

## 10. Template `Hotfix`
- **Título:** `Hotfix: <o que quebrou para os jogadores>`
- **Labels:** Hotfix · `risco:*` · Origem Jogador
- **Status inicial:** Triage

**Descrição** (cole no template):
```markdown
Versão publicada: <tag>
## Impacto
<quantos jogadores, o que não funciona>
## Como reproduzir
<passos>
## Correção e teste
<...>
Volta para o jogo principal? <meta ou proposta>
```

## 11. Updates do projeto (texto para colar)
Abertura:
```markdown
Build <N> aberta · <início> → <fim>
Objetivo: <o que a build prova>
Metas: <n> (<n> código, <n> arte)
Incremento de história: <LOR, PER, MIS ou nenhum>
Mudanças de núcleo: <lista ou nenhuma>
```
Fechamento:
```markdown
Build <N> fechada · <data> · tag build-<N>
Feitas: <n>/<total> · Reprovadas: <lista> · Cortadas: <lista>
Destaques do playtest: <3 linhas>
Tokens e tempo gasto: <anotação>
Próxima build: <ideia do objetivo>
```
