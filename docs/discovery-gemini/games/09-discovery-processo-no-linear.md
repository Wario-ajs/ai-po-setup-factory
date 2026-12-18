# 09 · Discovery de Games — Processo no Linear

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> Como transformar uma ideia de jogo em uma decisão (Go ou No-Go) e em uma **Ficha de Início** pronta para o template, antes de gastar tempo de desenvolvimento.
> **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>) · **Setup:** [10 · Discovery — Setup do Linear](<LINK-LINEAR-DISC-SETUP>) · **Issues:** [11 · Discovery — Templates de issue](<LINK-LINEAR-DISC-ISSUES>) · **Projeto:** [12 · Discovery — Template de projeto e Ficha de Início](<LINK-LINEAR-DISC-PROJETO>) · **Depois do Go:** [05 · Games — Processo no Linear](<LINK-LINEAR-PROCESSO>)

## 1. Para que serve

O Discovery responde, **com evidência e com prazo curto**, às perguntas que precisam ter resposta antes de abrir o `ai-game-framework`:

- Que jogo é este, para quem e por que vale a pena?
- Em quais plataformas, com qual engine e com qual estilo de arte?
- Como o jogo ganha dinheiro (ou por que não precisa)?
- Cabe no prazo, na equipe e no orçamento?
- Qual nível de complexidade ele tem (Simples, Médio ou Complexo)?

Sem Discovery, o startup do template roda com respostas "chutadas" e o SOURCE nasce cheio de `a confirmar`. Com Discovery, o startup vira um copiar e colar da Ficha de Início.

## 2. Onde ele fica no fluxo

```
Ideia  ->  DISCOVERY (time Games Discovery)  ->  Gate Go/No-Go  ->  Handoff
                                                                      |
                              template ai-game-framework: startup  <---+
                                                                      |
                              time Games (docs 05 a 08): builds semanais, começando no build 0
```

| Etapa | Onde | Saída |
|---|---|---|
| Discovery | Time **Games Discovery** (`GDS`) | Ficha de Início + relatório de decisão |
| Gate | Reunião de decisão | Go, Pivot, Pausar ou No-Go |
| Handoff | Repositórios + time **Games** | Repos criados, startup rodado, build 0 aberto e sincronizado no Linear |
| Desenvolvimento | Time **Games** | Jogo (docs 05 a 08) |

## 3. Regras de ouro

1. **1 ideia = 1 projeto de Discovery = 1 notebook no Gemini.** Nome: `Discovery · <nome provisório>`.
2. **Toda issue é uma pergunta com prazo.** Não existe pesquisa sem timebox.
3. **Hipótese antes de pesquisar.** Registre o que você acredita e o que mudaria sua opinião.
4. **Cada issue termina em uma saída escrita** (documento, tabela ou protótipo) e em um **resultado**: Validada, Invalidada, Inconclusiva ou Pivô.
5. **O destino da resposta é a Ficha de Início.** O que não vai para a Ficha não é decisão.
6. **Só humanos decidem o Go.** A IA pesquisa, resume e redige; nunca aprova.
7. **Discovery não escreve código de produção.** Protótipo é descartável (greybox).
8. **Fonte ou `a confirmar`.** Dado de mercado sem link entra marcado como estimativa.

## 4. Estrutura no Linear

| Elemento | Uso |
|---|---|
| Time `Games Discovery` (`GDS`), subtime de Games | Statuses, labels e templates próprios (doc 10) |
| Projeto | Uma ideia de jogo em Discovery (doc 12) |
| Milestones do projeto | As 5 fases do Discovery |
| Issues | Perguntas de pesquisa, benchmarks, protótipos, decisões |
| Documentos do projeto | **Ficha de Início**, relatório de decisão, anexos de pesquisa |
| Updates do projeto | Resumo semanal |

> **Por que um time separado?** Os statuses e labels do desenvolvimento (Em desenvolvimento, Em review, PR) não fazem sentido para pesquisa, e a pesquisa precisa de status próprios (Em síntese, Aguardando decisão). Separar evita poluir o time Games.

## 5. As 5 fases (milestones)

| Fase | Pergunta principal | Saída | Seções da Ficha |
|---|---|---|---|
| **F1 · Ideia e conceito** | Que jogo é e por que é bom? | Conceito, gênero, pilares, referências | A, B, C |
| **F2 · Mundo, arte e áudio** | Como é, soa e conta a história? | Narrativa, moodboard, direção sonora | D, E |
| **F3 · Mercado e negócio** | Existe público e o negócio fecha? | Benchmark, público, modelo de receita, custos | G, H |
| **F4 · Técnico, escopo e validação** | É viável e cabe no prazo? | Engine, plataformas, MVP, protótipo, riscos | F, I, J, K |
| **F5 · Decisão e handoff** | Vamos fazer? | Pontuação, Gate, Ficha fechada, repositório criado | L, M, N, O |

As fases podem se sobrepor, mas o **Gate (F5)** só acontece com as fases anteriores concluídas ou com as lacunas aceitas por escrito.

## 6. Trilhas por tamanho de ideia

Escolha a trilha ao criar o projeto. Ela define quantas issues obrigatórias existem e o prazo.

| Trilha | Quando usar | Prazo total | Issues obrigatórias |
|---|---|---|---|
| ⚡ **Rápida** | Game jam, protótipo, mini-jogo | 1 a 3 dias | Conceito, Core loop, Plataforma, Escopo, Gate, Handoff |
| 🧭 **Padrão** | Jogo curto, 1 a 3 meses, lançamento em loja | 1 a 2 semanas | Rápida + Benchmark, Arte e áudio, Mercado e público, Negócio, Protótipo |
| 🔭 **Completa** | Jogo online, F2P, conteúdo extenso, time com papéis | 3 a 4 semanas | Padrão + Narrativa, Legal e licenças, Teste com pessoas |

Os 14 templates e a trilha de cada um estão no doc 11. A trilha **sugere** o nível do template (Rápida → Simples, Padrão → Médio, Completa → Complexo), mas quem decide é a pontuação da Ficha (seção L).

## 7. Status

### 7.1 Status de projeto (fixos do Linear)

| Status do projeto | Significado no Discovery |
|---|---|
| Backlog | Ideia registrada, ainda sem prioridade |
| Planned | Aprovada para entrar em Discovery; equipe e prazo definidos |
| In Progress | Discovery em andamento |
| Completed | Gate concluído com **Go** e handoff feito |
| Canceled | **No-Go** ou ideia arquivada (a Ficha fica como histórico) |

### 7.2 Status de issue (doc 10 tem a criação)

| Status | Quando |
|---|---|
| Backlog | Pergunta anotada, sem timebox |
| Pronta | Passa na Definição de Pronta (seção 8) |
| Em estudo | Pesquisando (inclui chats no Gemini) ou construindo o protótipo |
| Em síntese | Dados coletados; escrevendo a saída e o resultado |
| Em revisão | Outra pessoa conferindo fontes e conclusão |
| Aguardando decisão | Precisa de decisor humano (ex.: escolher a engine) |
| Concluída | Saída entregue, resultado marcado e Ficha atualizada |
| Descartada | A pergunta deixou de importar (motivo no comentário) |
| Duplicate | Já respondida em outra issue (status do sistema do Linear) |

## 8. Anatomia de uma issue de Discovery

Todo template tem estas partes (detalhes no doc 11):

| Parte | Pergunta que responde |
|---|---|
| **Pergunta** | O que precisamos descobrir? |
| **Por que importa** | Que decisão depende disso? |
| **Hipótese** | O que acreditamos hoje? |
| **Método** | Como vamos descobrir (fontes, testes)? |
| **Prompt para o Gemini** | Com que pedido o chat da issue começa? |
| **Timebox** | Quanto tempo no máximo? |
| **Saída esperada** | Qual documento ou artefato fica pronto? |
| **Critério de decisão** | O que fará a hipótese ser validada ou invalidada? |
| **Destino na Ficha** | Em qual seção da Ficha o resultado entra? |

### Definição de Pronta (DoR)
- [ ] Pergunta clara, em uma frase
- [ ] Hipótese e critério de decisão escritos
- [ ] Timebox em dias (estimativa) definido
- [ ] Seção de destino na Ficha indicada
- [ ] Labels de Área e Tipo aplicadas

### Definição de Concluída (DoD)
- [ ] Saída anexada (documento do projeto ou link)
- [ ] Resultado marcado: `resultado:validada`, `resultado:invalidada`, `resultado:inconclusiva` ou `resultado:pivo`
- [ ] As **3 fontes que sustentam o resultado** foram abertas por uma pessoa; o resto está marcado como `estimativa`
- [ ] Síntese final escrita pela pessoa (o bruto do Gemini fica em `+++ Pesquisa do Gemini`)
- [ ] **Seção da Ficha atualizada** e linha de **Aprendizados** preenchida
- [ ] Cabeçalho da Ficha (`Atualizada em · Última issue`) atualizado no Google Docs — o notebook sincroniza sozinho
- [ ] Riscos novos viraram issues ou entraram na seção J
- [ ] Passou por **Em revisão** com outra pessoa (ou o motivo de não ter revisão está no comentário)

### Timebox estourou?
Quando passar do prazo: marque a label `timebox-estourado`, escreva o que já se sabe e escolha **uma** das opções: encerrar como Inconclusiva (e registrar o risco), estender com novo prazo aprovado pelo líder do Discovery, ou dividir em issues menores.

## 9. Resultados e o que fazer com eles

| Resultado | O que significa | Próximo passo |
|---|---|---|
| ✅ Validada | Evidência sustenta a hipótese | Preencher a Ficha e seguir |
| ❌ Invalidada | Evidência contradiz | Ajustar a ideia (pivô) ou registrar risco; atualizar a Ficha |
| ❔ Inconclusiva | Dados insuficientes | Decidir se vale mais pesquisa ou aceitar como risco (`a confirmar` na Ficha) |

## 10. Gate Go / No-Go

Acontece na fase F5, com os decisores definidos na Ficha (seção N).

### Critérios (marcar sim, não ou parcial)

| # | Critério | Evidência |
|---|---|---|
| 1 | O jogo tem uma **fantasia clara** e pilares testados | Conceito + feedback |
| 2 | O **core loop** foi validado em protótipo ou playtest | Issue de protótipo |
| 3 | A **tecnologia** é viável na plataforma alvo | Issue de plataforma |
| 4 | O **escopo do MVP** cabe no prazo e na equipe | Issue de escopo |
| 5 | O **modelo de negócio** faz sentido (ou o objetivo não é lucro) | Issue de negócio |
| 6 | Os **riscos críticos** têm plano ou foram aceitos | Seção J |
| 7 | **Legal e licenças** sem impedimento | Issue legal (Completa) |
| 8 | **Pessoas disponíveis** para o primeiro marco | Seção I |

### Decisões possíveis

| Decisão | Efeito |
|---|---|
| **Go** | Cria os repositórios e o build 0 do jogo (seção 11) |
| **Go com condições** | Go, mas com issues obrigatórias nas primeiras semanas do PLANEJAMENTO |
| **Pivot** | Volta ao F1 ou F2 com novo recorte; mesmo projeto de Discovery |
| **Pausar** | Projeto em Backlog com data de revisão |
| **No-Go** | Projeto Canceled; Ficha e relatório ficam arquivados |

A decisão e o motivo ficam no **relatório de decisão** (Google Docs na pasta do projeto, link no projeto do Linear) e na seção N da Ficha.

## 11. Handoff para o template

Depois do **Go** (requisitos e conferências no **doc 26**):

1. **Congele a Ficha (Google Docs):** no topo, `Status da ficha: Congelada v1.0` (sem as outras opções) e, na seção N, só a decisão escolhida. Deixe somente leitura, mova para `_arquivo` e baixe em `.md` (Arquivo → Fazer download → Markdown).
2. **Confira a máquina:** Python no PATH, Git LFS, Claude Code e a engine (doc 26, seção 1).
3. **Monte o time Games no Linear** (doc 06), se ainda não existir.
4. **Crie os repositórios** com *Use this template*: `game-<nome>` pelo `ai-game-framework` e, se houver arte, `art-<nome>` pelo `ai-art-pipeline`.
5. **Rode o startup** no jogo: copie `ficha.md` para a pasta e digite `/startup ficha.md`. O agente pergunta **só o que bloqueia**; o resto vira `a confirmar`.
6. **Aprove o diagnóstico** (nível da Ficha, seção L, × calculado) e escolha o equipamento. O startup guarda a Ficha em `ARTEFATO/_logs/discovery/` e abre o `build-0` com metas da seção C.
7. **Direção de arte** (repo `art-`): `/startup ficha.md`, coloque as referências visuais em `ARTEFATO/direcao/referencias/` e siga `/direcao`. **Durante o Discovery, junte as imagens de moodboard** numa pasta do projeto no Drive.
8. **Preencha os 9 arquivos do build 0** (doc 26, seção 6).
9. **Linear:** crie a Initiative; `/ciclo-abrir 0` sincroniza o projeto `game-<nome> · build 0` (ou `ciclo.py linear-csv` sem API). Link do Discovery na descrição.
10. **No projeto de Discovery:** Completed, com update final e os links dos repositórios e da Initiative.

## 12. Pesquisa com o Gemini

O **Gemini** é a ferramenta principal de pesquisa e de ideação do Discovery. O fluxo completo (notebook por projeto, chat por issue, comandos e blocos para colar) está no doc **21 · Discovery com Gemini — Fluxo completo**, e o comportamento do Gemini está no doc **22 · Contexto do Gemini · Discovery de Games**.

| Pode | Não pode |
|---|---|
| Pesquisar jogos, tendências e preços (com links) | Afirmar dado de mercado sem fonte |
| Montar tabelas de benchmark e rascunhos de conceito | Marcar o resultado sozinho |
| Planejar o greybox e o roteiro de playtest | Decidir Go/No-Go |
| Rascunhar a seção da Ficha a partir do chat | Alterar a Ficha congelada |

**Resumo do fluxo de uma issue:**
1. Issue em **Em estudo**; crie o chat `<ID> · <título curto>` no notebook do projeto e cole a issue inteira.
2. Aprove o **Plano da sessão** que o Gemini devolve; pesquisem item por item (o prompt inicial está na seção "Prompt para o Gemini" da issue).
3. Peça `/sintese`, abra e confira as 3 fontes que sustentam o resultado e mova para **Em síntese**.
4. Peça `/fechar`, cole os blocos na issue (o bruto fica em `+++ Pesquisa do Gemini`) e escreva a síntese final com suas palavras.
5. Atualize a seção da Ficha **no Google Docs** (cole o Bloco 2 do `/fechar` ou peça ao Gemini do Docs para aplicar), preencha a linha de **Aprendizados** e o cabeçalho. O notebook sincroniza a Ficha do Drive sozinho em poucos minutos.
6. **Em revisão** → **Concluída** com a label `resultado:*`.

**Conta e privacidade:** use a conta definida pelo time (de preferência a de trabalho) e revise as configurações de atividade e privacidade dela antes de colar dados. Nunca cole dado pessoal de entrevistados ou jogadores; use rótulos (Pessoa 1, Pessoa 2).

O agente de código (Claude Code, Cowork ou outro) entra só no **handoff**, para rodar o startup do setup.

## 13. Rituais

| Ritual | Frequência | Quem | O que acontece |
|---|---|---|---|
| Update do projeto | Semanal (trilha Padrão e Completa) | Líder do Discovery | Template do doc 12 |
| Revisão de saídas | Ao concluir cada issue | Revisor | Confere as 3 fontes principais e a conclusão (status Em revisão) |
| Revisão de fase | Fim de cada fase | Líder | Chat `Fase <n> · revisão` no Gemini: ler a Ficha inteira e apontar conflitos e lacunas |
| Desafio da hipótese | Antes do Gate | Líder + revisor | Chat `Desafio · <nome>` no Gemini, com `/desafiar` sobre a Ficha completa |
| Gate | Fim da F5 | Decisores | Preenche os 8 critérios e decide |
| Retro rápida | Após o Gate | Time | O que a pesquisa errou? Ajustar os templates |

## 14. Problemas comuns

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Discovery infinito | Issues sem timebox | Aplique timebox e a trilha correta |
| Pesquisa bonita, sem decisão | Saída sem destino na Ficha | Toda issue indica a seção de destino |
| Mercado "achado" sem fonte | IA ou pessoa estimando | Marque `estimativa` e crie issue de validação |
| Ficha com muitos `a confirmar` no Gate | Fases puladas | Volte à fase ou aceite o risco por escrito |
| Startup do template diverge da Ficha | Ficha desatualizada | Congele a Ficha só no Go e use o `.md` baixado da versão final |

## 15. Links

- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
- Setup: [10 · Discovery — Setup do Linear](<LINK-LINEAR-DISC-SETUP>)
- Templates de issue: [11 · Discovery — Templates de issue](<LINK-LINEAR-DISC-ISSUES>)
- Template de projeto e Ficha: [12 · Discovery — Template de projeto e Ficha de Início](<LINK-LINEAR-DISC-PROJETO>)
- Template de jogos: [04 · ai-game-framework — Guia de uso](<LINK-LINEAR-GAME>)
- Processo de desenvolvimento: [05 · Games — Processo no Linear](<LINK-LINEAR-PROCESSO>)
- Fluxo com o Gemini: [21 · Discovery com Gemini — Fluxo completo](<LINK-LINEAR-DISC-GEMINI>) · Contexto do Gemini: `22-contexto-gemini-discovery-games.md`
