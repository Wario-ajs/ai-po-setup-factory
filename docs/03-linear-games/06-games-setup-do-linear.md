# 06 · Games — Setup do Linear (montar o time do zero)

> Roteiro completo para montar o time de Games antes do primeiro build: times, status, labels, projetos, views, chave da API e teste. Faça uma vez, **na ordem**.
> **Série Games:** [26 · Antes do build 0](<LINK-LINEAR-GAME-ANTES>) · [04 · Guia do framework](<LINK-LINEAR-GAME>) · [24 · Guia do template](<LINK-LINEAR-GAME-TEMPLATE>) · [05 · Processo](<LINK-LINEAR-GAMES-PROCESSO>) · [06 · Setup](<LINK-LINEAR-GAMES-SETUP>) · [07 · Templates de issue](<LINK-LINEAR-GAMES-ISSUES>) · [08 · Template de projeto](<LINK-LINEAR-GAMES-PROJETO>)
> Versão: **ai-game-factory v1.0** · atualizado em 27/11/2026.

## 0. Antes de começar
- [ ] Ter papel de **administrador** no workspace.
- [ ] Escolher o caminho:

| Situação | Caminho |
|---|---|
| Não existe time Games | Criar do zero (seções 1 a 7) |
| Existe time Games antigo **com pouca coisa** | **Ajustar o existente**: mesmos 11 status; trocar labels, labels de projeto, views (seção 9) |
| Existe time Games com muito histórico | Renomear para `Games (antigo)`, trocar o identificador (libera `GAM`), criar o novo |
| Já existe o `GDS` com o seu Discovery | **Não recrie.** Só confira a seção 8 |

> O conector do Linear não cria status nem templates: isso é feito pela interface.

## 1. Times
| Time | Identificador | Para quê |
|---|---|---|
| `Games` | `GAM` | Builds, metas, arte, bugs (um só para todos os jogos; o jogo é separado pela Initiative) |
| `Games Discovery` | `GDS` | Hipóteses antes do projeto (docs 09 a 12) |

**Subtimes** só existem nos planos Business e Enterprise. O `GDS` pode ser subtime de Games ou um time independente; os dois funcionam com o framework. Se for **subtime**: (a) **não** herde os status do pai, porque o Discovery usa os próprios; (b) labels do pai aparecem no subtime e o Linear acusa nomes de grupo repetidos (`Tipo`, `Área`, `Risco`, `Flags`). Se der conflito ao criar os grupos do `GAM`, o mais simples é tirar o `GDS` da hierarquia (Team settings → Team hierarchy → No parent team); as labels em uso viram cópias próprias.

## 2. Configurações do time `GAM`
| Configuração | Valor | Por quê |
|---|---|---|
| Triage | **Ligado** | Feedback, propostas, bugs e reprovadas chegam por aqui |
| Cycles | Desligado | O ritmo é o projeto `· build N` (7 dias) |
| Estimates | Ligado, Fibonacci (1, 2, 3, 5, 8) | Meta acima de 8 deve ser recortada |
| Sub-issues | Ligado | Pedidos de arte sob a meta |
| GitHub | Ligado | Branch `feat/GAM-123-slug` vincula ao PR |
| Status padrão | `Backlog` | O Triage recebe o que vem de fora ou é enviado para triagem |
| Auto-close | Backlog parado 90 dias | Evita acúmulo |
| Auto-archive | 6 meses após fechar | Views limpas |

## 3. Status de issue (Team settings → Issue statuses)
Os nomes precisam ser **exatos** (com acento): o script procura por nome. Ordene dentro de cada categoria como na tabela.

| # | Nome | Categoria | Cor | O que fazer | Quando usar | Enviado pelo script quando a meta está |
|---|---|---|---|---|---|---|
| 1 | `Triage` | Triage | Cinza | Ligar **Triage** (o status é criado pelo Linear) | Novo ou reprovado, não avaliado | `reprovada` |
| 2 | `Backlog` | Backlog | Cinza | Já existe; deixar como **padrão** | Aprovado, fora da build | — |
| 3 | `Planejando` | Unstarted | Azul claro | Criar | Meta ou história sendo detalhada | — (manual) |
| 4 | `Pronta` | Unstarted | Azul | Renomear `Todo` | Critério, Refs e trilha definidos | `pendente` |
| 5 | `Em execução` | Started | Amarelo | Renomear `In Progress` | Agente ou pessoa trabalhando | `em-andamento` |
| 6 | `Aguardando resposta` | Started | Rosa | Criar | Pergunta que depende de alguém | — (manual) |
| 7 | `Aguardando review` | Started | Laranja | Criar (ou renomear `In Review`) | Build roda e revisor ok; espera playtest | `aguardando-review` |
| 8 | `Em review` | Started | Roxo | Criar | Em playtest ou aprovação de arte | — (manual) |
| 9 | `Concluída` | Completed | Verde | Renomear `Done` | Aprovada por humano | `feita` |
| 10 | `Cancelada` | Canceled | Cinza escuro | Renomear `Canceled` | Saiu do escopo | `cortada` |
| 11 | `Duplicate` | Canceled | Cinza escuro | **Do sistema**: não renomear nem criar | Marcada como duplicada | — |

O script só envia status quando ele **muda** no `CICLO.md`; o que você mover à mão fica. Reprovada **não** é status: é `Triage` + label `review:reprovada`.

## 4. Labels de issue (45 em 7 grupos)
Crie como labels **do time** `GAM` (Team settings → Labels). Crie o grupo e depois as labels dentro dele (atalho: digitar `Tipo/Meta` cria grupo e label). Regras do Linear: **só uma label de cada grupo por issue**.

- Os marcados com **(script)** são usados pelos scripts: copie exatamente.
- Se o workspace já tiver uma label com o mesmo nome (o Linear costuma trazer `Bug`), **use a do workspace** e não crie outra.

### 4.1 Grupo `Tipo` (10)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `Meta` | Azul | Resultado jogável da build **(script)** |
| `Pedido de arte` | Rosa | Asset para uma meta |
| `Direção de arte` | Rosa | Etapas da definição de estilo **(script)** |
| `História` | Roxo | Incremento de lore, personagem ou missão |
| `Bug` | Vermelho | A build não faz o que o SOURCE diz |
| `Feedback de playtest` | Laranja | Achado do playtest |
| `Proposta de núcleo` | Amarelo | Mudança desejada no SOURCE |
| `Técnico` | Cinza | Melhoria interna sem mudar o jogo |
| `Spike` | Cinza | Investigação com prazo; vira ADR |
| `Hotfix` | Vermelho | Bug grave em jogo publicado |

### 4.2 Grupo `Trilha` (3)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `trilha:codigo` | Azul | Só código **(script)** |
| `trilha:arte` | Rosa | Só arte **(script)** |
| `trilha:ambos` | Roxo | Código e arte **(script)** |

### 4.3 Grupo `Área` (11)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `00 Conceito e história` | Cinza | `00-conceito/` |
| `01 Design` | Cinza | `01-design/` |
| `02 Arte e áudio` | Cinza | `02-direcao-arte-audio/` |
| `03 Técnico` | Cinza | `03-tecnico/` |
| `04 Dados` | Cinza | `04-dados-de-design/` |
| `05 Agentes` | Cinza | `05-agentes/` |
| `06 Qualidade` | Cinza | `06-qualidade/` |
| `07 Produção` | Cinza | `07-producao/` |
| `08 Referências` | Cinza | `08-referencias/` |
| `09 Decisões` | Cinza | `09-decisoes/` |
| `ARTEFATO e build` | Cinza | `ARTEFATO/` |

### 4.4 Grupo `Origem` (6)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `Discovery` | Cinza | Veio da Ficha |
| `Planejamento` | Cinza | Surgiu ao planejar |
| `Agente` | Cinza | Pergunta ou sugestão do agente |
| `Playtest` | Cinza | Achado em playtest |
| `Diretor` | Cinza | Pedido do diretor |
| `Jogador` | Cinza | Retorno de jogador |

### 4.5 Grupo `Review` (3)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `review:aprovada` | Verde | Passou **(script)** |
| `review:ressalvas` | Amarelo | Passou; gerou ajustes |
| `review:reprovada` | Vermelho | Não passou; volta ao Triage **(script)** |

### 4.6 Grupo `Risco` (7)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `risco:escopo` | Amarelo | Pode estourar a build |
| `risco:desempenho` | Laranja | FPS, memória, tamanho |
| `risco:save-do-jogador` | Vermelho | Formato de save |
| `risco:online` | Laranja | Rede, servidor, ranking |
| `risco:licença-de-asset` | Vermelho | Asset de terceiros ou IA |
| `risco:monetização` | Laranja | Preço, loja, compras |
| `risco:breaking-change` | Vermelho | Quebra compatibilidade |

### 4.7 Grupo `Flags` (5)
| Label (nome exato) | Cor | Uso |
|---|---|---|
| `pronta-para-agente` | Verde | Cumpre o contrato da meta |
| `precisa-diretor` | Rosa | Espera decisão humana |
| `bloqueado` | Vermelho | Não avança |
| `placeholder` | Cinza | Usando arte provisória |
| `ai-assistida` | Roxo | Texto escrito pela IA; revisar |

## 5. Labels e status de projeto
Os status de projeto são do workspace (os mesmos dos outros times):

| Status de projeto | Momento da build | Quem muda |
|---|---|---|
| Backlog | Build futura | pessoa |
| Planned | Abertura | pessoa |
| In Progress | Produção e playtest | pessoa |
| Completed | Build fechada (tag `build-N`) | pessoa |
| Canceled | Build abandonada | pessoa |

Labels de projeto (Settings → Projects → Project labels). **Aplicadas à mão** (o script não aplica):

| Grupo | Labels |
|---|---|
| Fase | `fase:abertura` · `fase:producao` · `fase:playtest` · `fase:fechado` |
| Nível | `nivel:simples` · `nivel:medio` · `nivel:complexo` |
| Tipo de projeto | `tipo:build` · `tipo:direcao-de-arte` · `tipo:operacao` |
| Produto | `produto:<slug>` (só se o plano não tiver Initiatives) |

## 6. Templates
- **Issues:** crie em Team settings → Templates os 10 do doc **07**.
- **Projeto:** o doc **08** tem o template `Games · Build`. Use só se **não** for usar o script; o script cria o próprio projeto e marcos (usar os dois duplica).

## 7. Views
| View | Filtro | Para quem |
|---|---|---|
| Triage | Status = Triage | Diretor |
| Build atual | Projeto = build atual | Todos |
| Fila do agente | Status = Pronta e label `Meta` | Quem opera o agente |
| Em andamento | Em execução, Aguardando resposta | Diretor |
| Fila de playtest | Aguardando review, Em review | Quem testa |
| Arte em aberto | `trilha:arte` ou `trilha:ambos`, não Concluída nem Cancelada | Diretor de arte |
| Reprovadas | `review:reprovada` | Próxima abertura |
| História | Label `História`, aberta | Roteirista |
| Propostas de núcleo | Label `Proposta de núcleo`, aberta | Próxima abertura |
| Bloqueadas | `bloqueado` ou `precisa-diretor` | Diretor |

## 8. Time `GDS` (Discovery)
Se já está montado e você rodou o Discovery nele, não mexa. Referência: Triage e Cycles desligados; Estimates exponencial (1, 2, 4, 8 = dias); status Backlog, Pronta, Em estudo, Em síntese, Em revisão, Aguardando decisão, Concluída, Descartada e o `Duplicate` do sistema; labels e templates nos docs **10**, **11** e **12**.

## 9. Ajustando um time Games antigo (v4.1)
| Item | O que fazer |
|---|---|
| Status | Manter (são os mesmos 11) |
| Grupo `Tipo` | Arquivar Épico, Startup, Planejar SOURCE, Feature, Alteração, Review do ciclo, Gate, Asset, Playtest; criar `Meta`, Pedido de arte, `Direção de arte`, História, Feedback de playtest, Hotfix; renomear "Proposta de SOURCE" para "Proposta de núcleo" |
| Grupo `Trilha` | Criar |
| Grupo `Área` | Renomear 00 para "00 Conceito e história" e 04 para "04 Dados" |
| Grupo `Origem` | Arquivar Startup e Review; criar Discovery, Diretor, Jogador |
| Grupo `Risco` | Substituir pelas 7 da seção 4 |
| Grupo `Flags` | Arquivar `sem-id` e `precisa-decisor`; criar `precisa-diretor` e `placeholder` |
| Labels de projeto | Trocar `fase:planejamento/execucao/review` e `ciclo:*` pelas da seção 5 |
| Templates e views | Substituir pelos docs 07, 08 e seção 7 |

Arquivar (não apagar) preserva o histórico.

## 10. Chave da API e teste
1. Cada pessoa: Settings → Account → Security & access → **API keys** → criar.
2. No computador (PowerShell), depois feche **todo** o VS Code e reabra:
   ```
   setx LINEAR_API_KEY "cole-a-chave-aqui"
   setx LINEAR_TEAM_KEY "GAM"
   ```
   Nunca cole a chave no chat, em issue ou no repositório.
3. O teste roda **dentro do repositório do jogo, depois do startup** (é lá que ficam os scripts):

| Comando | O que esperar |
|---|---|
| `python tools/linear.py teste` | seu nome e **nenhum** status faltando |
| `python tools/linear.py sincronizar --simular` | lista do que seria criado (sem chamar a API) |
| `python tools/linear.py sincronizar` | projeto `<jogo> · build 0`, 5 marcos, 1 issue por meta |

> **A integração ainda não foi testada contra a API real**, só em simulação. No primeiro `sincronizar`, confira no Linear: projeto, marcos, status e labels das issues. Se algo falhar, copie a mensagem de erro.

## 11. O que o script faz e o que é manual

| O script cria ou atualiza | É manual |
|---|---|
| Projeto `<jogo> · build N` com datas e descrição | Initiative e ligação dos projetos a ela |
| 5 marcos com checklist e data | Status e labels do projeto |
| Uma issue por meta, no marco Produção, com `Meta`, `trilha:*` e `review:*` | Labels `Área`, `Origem`, `Risco`, `Flags`; responsável; estimativa |
| Status da issue quando a meta muda | Sub-issues de pedido de arte; marcar os checklists |
| Labels do script que estiverem faltando (soltas, fora de grupo) | **Status** (precisam existir antes) |
| Projeto de direção de arte com 5 issues (`direcao.py linear`) | Atualizar o status dessas 5 issues |

## 12. Papéis
| Papel | Responsabilidade |
|---|---|
| Diretor do jogo | Objetivo da build, metas, história, playtest, aprovações |
| Diretor de arte | Direção de arte, aprovação dos cores, entregas |
| Operador do agente | Roda os comandos, resolve perguntas, abre PRs |
| Quem testa | Joga a build (de preferência quem não implementou) |
| Responsável pelos repositórios | `MODO.md`, `ciclo:`, tags, proteção da branch |

## 13. Checklist
- [ ] Times `GAM` e `GDS` prontos
- [ ] Configurações da seção 2; Triage ligado
- [ ] Status da seção 3 com nomes exatos (`Duplicate` é do sistema)
- [ ] 45 labels em 7 grupos
- [ ] Labels de projeto
- [ ] 10 templates de issue (doc 07)
- [ ] Views fixadas e papéis definidos
- [ ] Integração GitHub ligada
- [ ] Chave da API definida; `teste` e `sincronizar` conferidos depois do startup
- [ ] Placeholders `<LINK-LINEAR-...>` e `<ORG>` trocados
