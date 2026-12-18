# 17 · Discovery de SaaS — Processo no Linear

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> Como transformar uma **hipótese** (um pré-produto) em uma decisão (Go ou No-Go) e em uma **Ficha da Hipótese** pronta para o startup do `ai-saas-template`.
> **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>) · **Setup:** [18 · Discovery SaaS — Setup do Linear](<LINK-LINEAR-SAAS-DISC-SETUP>) · **Issues:** [19 · Discovery SaaS — Templates de issue](<LINK-LINEAR-SAAS-DISC-ISSUES>) · **Projeto:** [20 · Discovery SaaS — Template de projeto e Ficha da Hipótese](<LINK-LINEAR-SAAS-DISC-PROJETO>) · **Depois do Go:** [13 · SaaS — Processo no Linear](<LINK-LINEAR-SAAS-PROCESSO>) · **Fluxo com o Gemini:** [21 · Discovery com Gemini — Fluxo completo](<LINK-LINEAR-DISC-GEMINI>)

## 1. Para que serve

Uma hipótese começa como uma frase: "e se existisse um produto que faz X para Y?". O Discovery transforma essa frase em um conceito com **o mínimo necessário para rodar o startup** do setup, sem gastar tempo de desenvolvimento:

- Qual problema resolve e para quem (público-alvo)?
- Quais produtos parecidos já existem e qual é o nosso diferencial?
- Quais features entram no MVP e quais ficam de fora?
- Quais são os requisitos principais (rascunho)?
- Como cobra, quais dados guarda e quais integrações precisa?
- Qual nível de complexidade tem (Simples, Médio ou Complexo)?

Sem Discovery, o startup nasce com respostas "chutadas" e o SOURCE fica cheio de `a confirmar`. Com Discovery, o startup vira um copiar e colar da Ficha.

> **Este processo é leve de propósito.** São poucas issues, cada uma com prazo curto. O objetivo é uma decisão boa o bastante para começar, não um estudo de mercado completo.

## 2. Onde ele fica no fluxo

```
Hipótese  ->  DISCOVERY (time SaaS Discovery)  ->  Gate Go/No-Go  ->  Handoff
                                                                        |
              ai-saas-template: STARTUP  <------------------------------+
                                                                        |
              time SaaS (docs 13 a 16): PLANEJAMENTO -> EXECUÇÃO -> REVIEW
```

| Etapa | Onde | Saída |
|---|---|---|
| Discovery | Time **SaaS Discovery** (`SDS`), subtime do SaaS | Ficha da Hipótese + relatório de decisão |
| Gate | Reunião curta de decisão | Go, Go com condições, Pivot, Pausar ou No-Go |
| Handoff | Repositório + time **SaaS** | Repo criado, startup rodado, projeto `<slug> · v0` criado |
| Desenvolvimento | Time **SaaS** | Produto (docs 13 a 16) |

## 3. Regras de ouro

1. **1 hipótese = 1 projeto de Discovery = 1 notebook no Gemini.** Nome: `Discovery · <nome provisório>` (a frase da hipótese fica na descrição).
2. **Toda issue é uma pergunta com prazo.** Não existe estudo sem timebox.
3. **Escreva a hipótese antes de pesquisar** e o que faria você mudar de ideia.
4. **Cada issue termina em uma saída escrita e em um resultado:** Validada, Invalidada, Inconclusiva ou Pivô.
5. **O destino de toda resposta é a Ficha da Hipótese.** O que não vai para a Ficha não é decisão.
6. **Só humanos decidem o Go.** A IA pesquisa, compara e redige; nunca aprova.
7. **Fonte ou `a confirmar`.** Dado de mercado sem link entra marcado como estimativa.
8. **Discovery não escreve código de produção.** Mock ou protótipo é descartável.
9. **Códigos da Ficha são provisórios (`F-01`, `F-02`...).** Os IDs oficiais (`RF`, `RNF`, `RN`...) nascem no SOURCE, durante o PLANEJAMENTO. Nunca copie `RF-01` da Ficha para o SOURCE.

## 4. Estrutura no Linear

| Elemento | Uso |
|---|---|
| Time `SaaS Discovery` (`SDS`), subtime de SaaS | Statuses, labels e templates próprios (doc 18) |
| Notebook do Gemini | 1 por projeto; 1 chat por issue (doc 21) |
| Projeto | Uma hipótese (doc 20) |
| Milestones | As 4 fases do Discovery |
| Issues | Perguntas de estudo, benchmark, decisões |
| Pasta do projeto no Drive | **Ficha da Hipótese** e relatório de decisão em Google Docs (links no projeto do Linear) |
| Update do projeto | Resumo ao final de cada fase |

## 5. As 4 fases (milestones)

| Fase | Pergunta principal | Saída | Seções da Ficha |
|---|---|---|---|
| **F1 · Problema e público** | Qual dor, de quem? | Problema, personas, alternativas de hoje | A, B |
| **F2 · Mercado e alternativas** | O que já existe e onde podemos ser diferentes? | Benchmark, diferencial | C |
| **F3 · Solução** | O que o MVP faz, quanto cobra e o que precisa de dados e integrações? | Features, requisitos candidatos, planos, dados, integrações | D, E, F, G |
| **F4 · Viabilidade e decisão** | Cabe, vale e vamos fazer? | Pontuação, riscos, Gate, Ficha congelada, handoff | H, I |

As fases podem se sobrepor. O **Gate (F4)** só acontece com as fases anteriores concluídas ou com as lacunas aceitas por escrito.

## 6. Trilhas

Escolha a trilha ao criar o projeto.

| Trilha | Quando usar | Prazo | Issues obrigatórias |
|---|---|---|---|
| ⚡ **Rápida** | Ferramenta interna, MVP pequeno, hipótese já bem conhecida | 1 a 3 dias | Problema e público, Features e MVP, Técnico e dados, Gate e handoff |
| 🧭 **Padrão** | Produto novo, com cobrança e mercado a entender | 1 a 2 semanas | Rápida + Benchmark, Requisitos candidatos, Negócio e planos, Riscos e premissas |

Validação com pessoas (template 8) é **opcional** nas duas trilhas, mas recomendada quando houver acesso fácil a usuários reais.

## 7. Status

### 7.1 Status de projeto (fixos do Linear)

| Status do projeto | Significado |
|---|---|
| Backlog | Hipótese registrada, sem prioridade |
| Planned | Aprovada para entrar em Discovery; trilha e prazo definidos |
| In Progress | Discovery em andamento |
| Completed | Gate concluído com **Go** e handoff feito |
| Canceled | **No-Go** ou hipótese arquivada (a Ficha fica como histórico) |

### 7.2 Status de issue (criação no doc 18)

| Status | Quando |
|---|---|
| Backlog | Pergunta anotada, sem timebox |
| Pronta | Passa na Definição de Pronta (seção 8) |
| Em estudo | Alguém está pesquisando (inclui chats no Gemini) |
| Em síntese | Dados coletados; escrevendo a saída e o resultado |
| Em revisão | Outra pessoa conferindo as fontes principais e a conclusão |
| Aguardando decisão | Precisa de decisor humano |
| Concluída | Saída entregue, resultado marcado, Ficha atualizada |
| Descartada | A pergunta deixou de importar (motivo no comentário) |
| Duplicada | Já respondida em outra issue |

## 8. Anatomia de uma issue

Todo template tem as mesmas partes (detalhes no doc 19):

| Parte | Pergunta que responde |
|---|---|
| **Pergunta** | O que precisamos descobrir? |
| **Hipótese** | O que acreditamos hoje? |
| **Como estudar** | Quais fontes e qual prompt inicial para o Gemini? |
| **Timebox** | Quanto tempo no máximo? |
| **Saída esperada** | O que fica escrito? |
| **Critério de decisão** | O que valida ou invalida? |
| **Destino na Ficha** | Em qual seção entra o resultado? |

### Definição de Pronta
- [ ] Pergunta em uma frase e hipótese escrita
- [ ] Timebox em dias definido (estimativa)
- [ ] Seção de destino na Ficha indicada
- [ ] Labels de Área e Tipo aplicadas

### Definição de Concluída
- [ ] Saída escrita na issue (ou documento do projeto linkado)
- [ ] Resultado marcado: `resultado:validada`, `resultado:invalidada`, `resultado:inconclusiva` ou `resultado:pivo`
- [ ] Fontes listadas; o que veio de IA sem link está marcado como estimativa
- [ ] As **3 fontes que sustentam o resultado** foram abertas por uma pessoa
- [ ] Síntese final escrita pela pessoa (o bruto fica em `+++ Pesquisa do Gemini`)
- [ ] **Seção da Ficha atualizada** e linha de **Aprendizados** preenchida
- [ ] Cabeçalho da Ficha (`Atualizada em · Última issue`) atualizado no Google Docs — o notebook sincroniza sozinho
- [ ] Riscos novos entraram na seção H da Ficha
- [ ] Passou por **Em revisão** com outra pessoa (ou o motivo de não ter revisão está no comentário)

### Timebox estourou?
Marque `timebox-estourado`, escreva o que já se sabe e escolha **uma** opção: encerrar como Inconclusiva e registrar o risco; estender com novo prazo aprovado; ou dividir em issues menores.

## 9. Estudando com o Gemini

O Gemini é a principal ferramenta de pesquisa e de ideação. O fluxo completo está no doc **21 · Discovery com Gemini — Fluxo completo** e o comportamento do Gemini no doc **23 · Contexto do Gemini · Discovery de SaaS**. Resumo:

1. **1 projeto = 1 notebook** no Gemini, com as fontes e a Ficha **importadas do Drive** (doc 21, seção 2).
2. **1 issue = 1 chat** `<ID> · <título curto>`. Issue em **Em estudo**; cole a issue inteira como primeira mensagem.
3. **Aprove o Plano da sessão** que o Gemini devolve; pesquisem item por item (o prompt inicial está em "Como estudar"). Para mercado e concorrentes, use a pesquisa aprofundada (Deep Research).
4. Peça `/sintese`. **Abra e confira as 3 fontes** que sustentam o resultado. Mova para **Em síntese**.
5. Peça `/fechar` e cole os blocos na issue. O bruto fica no bloco recolhido `+++ Pesquisa do Gemini`. **Escreva a síntese final com suas palavras.**
6. Atualize a seção da Ficha **no Google Docs** (cole o Bloco 2 ou peça ao Gemini do Docs para aplicar), a linha de **Aprendizados** e o cabeçalho. O notebook sincroniza sozinho.
7. **Em revisão** → **Concluída**, com a label `resultado:*`.

| Bom uso | Mau uso |
|---|---|
| Listar e comparar produtos parecidos, com links | Aceitar tamanho de mercado ou preço sem abrir a fonte |
| Gerar ideias de features e variações do conceito | Copiar a lista de features como se fosse decisão |
| Rascunhar personas, jornada e requisitos candidatos | Marcar "Validada" porque a resposta pareceu convincente |
| Apontar riscos e premissas que você não pensou | Pular a síntese humana |

Label `ai-assistida` em toda issue que usou IA. Ela não é problema; só ajuda a saber o que revisar.

**Chats de projeto (além dos de issue):** `Fase <n> · revisão` ao fim de cada fase (ler a Ficha inteira e apontar conflitos e lacunas) e `Desafio · <nome>` antes do Gate (`/desafiar` sobre a Ficha completa).

**Conta e privacidade:** use a conta definida pelo time (de preferência a de trabalho) e revise as configurações de atividade e privacidade dela antes de colar dados. Nunca cole dado pessoal de entrevistados ou clientes; use rótulos (Pessoa 1, Pessoa 2).

**Esforço:** anote no comentário de conclusão quantas sessões de chat a issue levou. Isso ajuda a calibrar os timeboxes das próximas trilhas.

## 10. Gate Go / No-Go

Reunião curta, com os decisores definidos na Ficha (seção I).

| # | Critério | Evidência |
|---|---|---|
| 1 | O **problema é real** e o público está claro | Issue de problema e público |
| 2 | Existe **diferencial** frente às alternativas | Benchmark |
| 3 | O **MVP é pequeno** e cabe no prazo e na equipe | Features e MVP |
| 4 | O **modelo de cobrança** faz sentido (ou o objetivo não é receita) | Negócio e planos |
| 5 | **Dados e integrações** são viáveis (LGPD considerada) | Técnico e dados |
| 6 | Os **riscos críticos** têm plano ou foram aceitos | Seção H |
| 7 | **Pessoas disponíveis** para o primeiro ciclo | Seção I |

| Decisão | Efeito |
|---|---|
| **Go** | Cria o repositório e o projeto `· v0` (seção 11) |
| **Go com condições** | Go, mas com pendências que viram issues no PLANEJAMENTO |
| **Pivot** | Volta à F1 ou F2 com novo recorte; mesmo projeto e mesmo notebook |
| **Pausar** | Projeto em Backlog com data de revisão |
| **No-Go** | Projeto Canceled; Ficha, relatório e notebook ficam arquivados |

A decisão e o motivo ficam no **relatório de decisão** (Google Docs na pasta do projeto, link no projeto do Linear) e na seção I da Ficha.

## 11. Handoff para o setup

> **v5.7:** a Ficha também preenche a seção **Hipótese de negócio** do `visao-e-escopo.md` (que aparece no topo do cockpit) e orienta a rodada de equipamento. Sem Ficha, o setup começa pela skill `brainstorming`.

Depois do **Go**:

1. **Congele a Ficha (Google Docs):** no topo, `Versão 1.0 · data · decisores`; troque o compartilhamento do arquivo para **somente leitura** e mova-o para a subpasta `_arquivo` do projeto no Drive. Baixe a versão final em `.md` (Arquivo → Fazer download → Markdown) — é ela que vai para o Linear e para o repositório.
2. **Crie o repositório** a partir do [`ai-saas-template`](https://github.com/Wario-ajs/ai-saas-template) (Use this template), com o nome da seção A da Ficha.
3. **Abra o agente na pasta, coloque o `.md` da Ficha nela e digite `/startup ficha.md`** (setup v5.7). O agente valida a Ficha (`python tools/startup.py ficha`) com o mapa do doc 20 e **só pergunta o que bloqueia**; o resto vira `a confirmar`.
4. **Aprove o diagnóstico.** Ele mostra o nível pela Ficha (seção H) × o calculado; divergência fica registrada.
5. **A Ficha fica no repositório como histórico** em `ARTEFATO/_logs/discovery/` (feito pelo `aplicar --ficha`). O agente também faz a **rodada de equipamento** (skills, plugins, MCP do projeto; você escolhe).
6. **No time SaaS:** crie a Initiative do produto e o projeto `<slug> · v0` pelo template **SaaS · Ciclo v0** (doc 16), com a issue `Startup` concluída e o link da Ficha na descrição.
7. **No Discovery:** marque o projeto como Completed e poste o update final com os links do repositório e do projeto `· v0`.

## 12. Papéis

| Papel | Responsabilidade |
|---|---|
| **Dono da hipótese** | Mantém a Ficha, conduz as issues, chama o Gate |
| **Decisor** | Decide o Go (pode ser a mesma pessoa em time pequeno, mas registre) |
| **Revisor** | Confere fontes e a síntese de pelo menos o benchmark e o Gate |
| **IA (Gemini e outras)** | Pesquisa, compara, rascunha; nunca decide |
