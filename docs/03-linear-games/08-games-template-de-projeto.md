# 08 · Games — Template de projeto

> Initiative do jogo, projeto de build (com os marcos), projeto de direção de arte e operação.
> **Série Games:** [26 · Antes do build 0](<LINK-LINEAR-GAME-ANTES>) · [04 · Guia do framework](<LINK-LINEAR-GAME>) · [24 · Guia do template](<LINK-LINEAR-GAME-TEMPLATE>) · [05 · Processo](<LINK-LINEAR-GAMES-PROCESSO>) · [06 · Setup](<LINK-LINEAR-GAMES-SETUP>) · [07 · Templates de issue](<LINK-LINEAR-GAMES-ISSUES>) · [08 · Template de projeto](<LINK-LINEAR-GAMES-PROJETO>)
> Versão: **ai-game-factory v1.0** · atualizado em 27/11/2026.

## 1. Quando usar este documento
| Se você... | Faça |
|---|---|
| Usa a API (`linear.py`) | **Não crie o projeto de build à mão** (duplicaria). Crie só a Initiative; depois ligue o projeto criado a ela e aplique labels e status |
| Não usa a API | Cadastre o template `Games · Build` (seções 3 e 4) e importe as metas pelo CSV (`ciclo.py linear-csv`) |

## 2. Initiative (uma por jogo, sempre à mão)
```markdown
<Nome do jogo>
Pitch: <1 frase da Ficha>
Engine: <...> · Plataforma: <...> · Nível: <simples, médio ou complexo>
Repositórios: game-<nome> (<link>) · art-<nome> (<link>)
Discovery: <link do projeto GDS> · Ficha: <link>
Diretor: <nome> · Diretor de arte: <nome>
```

## 3. Projeto de build (template `Games · Build`)
| Campo | Valor |
|---|---|
| Nome | `<repositório> · build <N>` (ex.: `game-lumen · build 0`) |
| Time | Games |
| Datas | 7 dias (as do `CICLO.md`) |
| Líder | diretor do jogo |
| Labels de projeto | `tipo:build`, `nivel:*`, `fase:abertura` |
| Status | Planned → In Progress (produção) → Completed |

Descrição:
```markdown
## Objetivo da build <N>
<o que esta build prova, em 1 frase>

## Metas
- M<N>-01 · <meta> (codigo)

## Como seguir
Os marcos são o passo a passo do ciclo; cada issue de meta tem o próprio checklist.
Fonte da verdade: ARTEFATO/ciclos/build-<N>/CICLO.md no repositório do jogo.

## Entradas
Reprovadas da build anterior: <...> · Propostas aceitas: <...> · Feedback de playtest: <...>
```

Mudanças de fase (à mão):

| Momento | Status do projeto | Label de fase |
|---|---|---|
| Abertura | Planned | `fase:abertura` |
| `MODO.md` em EXECUCAO | In Progress | `fase:producao` |
| Playtest | In Progress | `fase:playtest` |
| `ciclo.py fechar` ok | Completed | `fase:fechado` |

## 4. Marcos (o roteiro do humano)
O script cria estes 5 marcos com o checklist e a data. À mão, copie:

### Marco `1 · Abertura` (dia 1 da build)
```markdown
- [ ] Objetivo da build definido pelo diretor
- [ ] Metas criadas (3 a 7) com Refs e trilha
- [ ] Incremento de história aprovado (/historia): LOR, PER, MIS ligados às metas e aos pedidos de arte
- [ ] Mudanças de núcleo aprovadas e registradas
- [ ] Pedidos de arte abertos para metas com arte
- [ ] Revisor: REVISÃO abertura ok
- [ ] MODO.md em EXECUCAO
```

### Marco `2 · Produção` (dia 5 da build)
```markdown
- [ ] Cada meta: /meta → rodar-build → revisor ok
- [ ] Camada viva alterada só com registro no CICLO.md
- [ ] Arte: core aprovado por humano antes das variações
- [ ] Fim de cada dia: /fechar
```

### Marco `3 · Build candidata` (dia 5 da build)
```markdown
- [ ] /build: build roda pelo terminal
- [ ] Assets importados passam na conformidade
- [ ] Metas ainda não jogáveis listadas
```

### Marco `4 · Playtest` (dia 6 da build)
```markdown
- [ ] /playtest: roteiro gerado
- [ ] Uma pessoa jogou sem explicação prévia
- [ ] Cada meta decidida pelo humano (feita, reprovada, cortada)
- [ ] playtest.md preenchido
- [ ] Revisor: REVISÃO playtest ok
```

### Marco `5 · Fechamento` (dia 7 da build)
```markdown
- [ ] /ciclo-fechar sem pendências
- [ ] Revisor: REVISÃO fechamento ok
- [ ] Tag build-N criada
- [ ] Issues sincronizadas (linear.py sincronizar)
- [ ] Próximo ciclo: MODO.md em PLANEJAMENTO e ciclo build-(N+1)
```

## 5. Build 0 (primeiro projeto)
Metas criadas pelo startup a partir da seção C da Ficha:

| Meta | Conteúdo |
|---|---|
| `M0-01` | Greybox: o jogador executa o loop de 30 segundos |
| `M0-02` | A ação principal responde bem com placeholders |
| `M0-03` | A build roda pelo terminal e alguém joga 5 minutos |

Sem arte final no build 0: só placeholders. No repositório, antes de sincronizar: `/ciclo-abrir 0`.

## 6. Projeto de direção de arte (repositório `art-`)
| Campo | Valor |
|---|---|
| Nome | `art-<nome> · direção de arte` (criado por `python tools/direcao.py linear`) |
| Labels de projeto | `tipo:direcao-de-arte` (à mão) |
| Encerra quando | `python tools/direcao.py exigir` passa e o `MODO.md` da arte vai para EXECUCAO |

| Etapa (issue) | Checklist |
|---|---|
| 1 · Referências | Imagens colocadas em ARTEFATO/direcao/referencias/<categoria>/; referencias.csv com fonte, o que pegar e o que evitar |
| 2 · Moodbook | moodbook.md com 3 palavras, paletas candidatas, formas, luz e o que evitar; Diretor de arte revisou o moodbook; Revisor: REVISÃO moodbook ok |
| 3 · Teste das ferramentas | Cada ferramenta do fluxo gerou uma amostra real (direcao.py ferramenta); Licença e uso comercial conferidos |
| 4 · Opções de estilo | 2 ou 3 opções, cada uma com ficha de estilo e amostras de personagem, cenário e item; Revisor: REVISÃO opcoes ok |
| 5 · Escolha e bases | Humano escolheu a opção (direcao.py escolher); Art bible, paleta e fluxo de produção atualizados; Bases aprovadas no manifesto como core; MODO.md em EXECUCAO: começa a receber pedidos do jogo |

## 7. Projeto de operação (depois do lançamento)
`<repositório> · operação`, label `tipo:operacao`: hotfix e suporte entre builds.

## 8. Documentos do projeto de build
- **Playtest — build N:** cópia de `ARTEFATO/ciclos/build-N/playtest.md`.
- **Fechamento — build N:** a seção "Fechamento" do `CICLO.md`.

## 9. Checklist por build
- [ ] Projeto criado (script ou à mão, nunca os dois) e ligado à Initiative
- [ ] Labels e status do projeto aplicados
- [ ] Update de abertura publicado
- [ ] Marcos marcados, incluindo os itens do revisor
- [ ] Playtest registrado como documento
- [ ] `linear.py sincronizar` no fechamento; tag `build-N`; update de fechamento; projeto Completed
