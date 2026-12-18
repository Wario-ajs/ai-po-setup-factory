# 20 · Discovery de SaaS — Template de projeto e Ficha da Hipótese

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> O template de projeto `SaaS Discovery · Hipótese` e a **Ficha da Hipótese**: o documento que reúne tudo o que o startup do `ai-saas-template` precisa.
> **Processo:** [17 · Discovery SaaS — Processo no Linear](<LINK-LINEAR-SAAS-DISC-PROCESSO>) · **Setup:** [18 · Discovery SaaS — Setup do Linear](<LINK-LINEAR-SAAS-DISC-SETUP>) · **Issues:** [19 · Discovery SaaS — Templates de issue](<LINK-LINEAR-SAAS-DISC-ISSUES>) · **Depois do Go:** [16 · SaaS — Template de projeto](<LINK-LINEAR-SAAS-PROJETO>)

## 1. Template de projeto

Crie em **Settings → Templates → Project templates**, com o nome `SaaS Discovery · Hipótese`.

| Propriedade | Valor |
|---|---|
| Nome do projeto | `Discovery · <nome provisório>` |
| Time | `SaaS Discovery` (`SDS`) |
| Status inicial | Planned |
| Lead | Dono da hipótese |
| Label de projeto | `trilha:rapida` ou `trilha:padrao` (escolher ao criar) |
| Data alvo | Rápida: início + 3 dias · Padrão: início + 14 dias |
| Milestones | F1 · Problema e público · F2 · Mercado e alternativas · F3 · Solução · F4 · Viabilidade e decisão |
| Documento 1 | **Ficha da Hipótese** — Google Docs na pasta do projeto no Drive (seção 4) |
| Documento 2 | **Relatório de decisão** — Google Docs na pasta do projeto (seção 6), em branco |
| Notebook do Gemini | 1 por projeto, com fontes e Ficha importadas do Drive (doc 21, seção 2) |
| Issues iniciais | As da trilha escolhida (seção 2) |

### Descrição do projeto (cole no template)

````markdown
**Hipótese:** (1 frase: "e se existisse um produto que faz X para Y?")
**Trilha:** Rápida / Padrão
**Dono da hipótese:** @
**Decisor:** @
**Prazo do Gate:** DD/MM

## Documentos
- Ficha da Hipótese (Google Docs): (link do Drive)
- Relatório de decisão (Google Docs): (link do Drive)
- Notebook do Gemini: (nome ou link)

## Regras
- Toda issue é uma pergunta com prazo e termina em resultado + Ficha atualizada no Google Docs.
- 1 issue = 1 chat no notebook do Gemini (`<ID> · <título curto>`).
- Fonte ou `a confirmar`. Só humanos decidem o Go.
- Códigos `F-nn` da Ficha são provisórios; IDs oficiais nascem no SOURCE.
````

## 2. Issues criadas pelo template

| Milestone | Issue (template do doc 19) | Rápida | Padrão |
|---|---|:---:|:---:|
| F1 | 1 · Problema e público | ✅ | ✅ |
| F1 | 8 · Validação com pessoas | opcional | opcional |
| F2 | 2 · Benchmark de concorrentes e ferramentas similares | | ✅ |
| F3 | 3 · Features e escopo do MVP | ✅ | ✅ |
| F3 | 4 · Requisitos candidatos | | ✅ |
| F3 | 5 · Negócio e planos | | ✅ |
| F3 | 6 · Técnico, dados e integrações | ✅ | ✅ |
| F4 | 7 · Riscos e premissas | | ✅ |
| F4 | 9 · Gate e handoff | ✅ | ✅ |

Se o Linear não permitir criar as issues junto com o projeto pelo template, crie manualmente pelos templates do doc 19.

## 3. Ciclo de vida do projeto

| Momento | Status do projeto | Ação |
|---|---|---|
| Hipótese registrada | Backlog | Preencha a frase da hipótese |
| Discovery aprovado | Planned | Escolha trilha, dono, decisor e prazo |
| Primeira issue em estudo | In Progress | Ficha criada (seção A preenchida) e notebook montado |
| Fim de cada fase | In Progress | Chat `Fase <n> · revisão` no Gemini + update curto: o que aprendemos, o que falta |
| Antes do Gate | In Progress | Chat `Desafio · <nome>` no Gemini com `/desafiar` |
| Gate: Go | Completed | `decisao:go`; handoff feito |
| Gate: No-Go | Canceled | `decisao:no-go`; Ficha e relatório arquivados |
| Gate: Pausar | Backlog | `decisao:pausar` + data de revisão |

## 4. Ficha da Hipótese (modelo para copiar)

Crie como **Google Docs** na pasta do projeto no Drive (cópia do `MODELO · Ficha da Hipótese`) e preencha ao longo das issues. Ela fica no Drive até o fim do Discovery; o link vai na descrição do projeto do Linear. Cada seção diz de qual issue vem e em qual pergunta do startup entra.

````markdown
# Ficha da Hipótese · <nome provisório>
Versão: rascunho · Data: · Dono: · Decisor:
**Atualizada em:** <data> · **Última issue:** <SDS-n>   ← atualize a cada issue (o notebook sincroniza do Drive)

## Aprendizados (1 linha por issue concluída)
| Issue | Resultado | Aprendizado em 1 frase |
|---|---|---|
| SDS-n | | |

## A. Identidade   (vem do projeto)
> Hipótese no formato: Acreditamos que [quem] tem [problema] e vai [comportamento] se oferecermos [solução]. Saberemos que é verdade quando [métrica, limite e prazo].
- Nome provisório:
- Nome do repositório (`saas-<slug>`):
- Hipótese em 1 frase:
- Objetivo em 1 a 3 frases (o que o produto faz e para que):
- Prazo desejado da primeira entrega:

## B. Problema e público   (issue 1 e 8)
- Problema:
- Persona principal (quem usa) e dor:
- Quem paga (se for outra pessoa):
- Como resolvem hoje:
- Jornada até o primeiro valor (4 a 6 etapas):

## C. Mercado e diferencial   (issue 2)
| Concorrente / alternativa | Público | Preço | Pontos fortes | Pontos fracos | Fonte |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
- Diferencial em 1 frase:
- O que não vamos copiar:

## D. Features e MVP   (issue 3)
| Código | Feature | Prioridade (Essencial, Desejável, Depois) | Persona |
|---|---|---|---|
| F-01 |  |  |  |
- Dentro do MVP:
- **Fora do escopo** (até 5):
- **Regras inegociáveis** (até 3):

### Primeiras fatias (o menor caminho até o valor, 2 a 4)
| Fatia | O que o usuário consegue fazer | O que testa da hipótese | Sinal esperado |
|---|---|---|---|
| 1 |  |  |  |

## E. Requisitos candidatos   (issue 4)
| Código | Requisito (o sistema deve...) | Critério de aceite | Feature |
|---|---|---|---|
| F-R01 |  |  |  |
- Requisitos não funcionais (segurança, LGPD, desempenho):
> Rascunho. A versão oficial, com IDs, é escrita no SOURCE.

## F. Negócio e planos   (issue 5)
- Unidade de cobrança:
- Planos (nome, preço estimado, limites):
- Provedor de cobrança:
- Custo mensal estimado e margem:
- Métrica de sucesso (como saberemos que deu certo):
> A métrica de sucesso leva número, limite e prazo (ex.: faltas caem de 20% para 10% em 30 dias).

## G. Técnico, dados e integrações   (issue 6)
- Stack:
- Login:
- Papéis de usuário:
- Multi-empresa (multi-tenant)? sim / não
- Dados pessoais guardados:
- Dado sensível, financeiro ou fiscal? sim / não: quais
- Integrações (marcar as críticas):

## H. Pontuação e riscos   (issues 7 e 9)
| # | Pergunta | Resposta (A=0, B=1, C=2) | Pontos |
|---|---|---|---|
| C1 | Clientes e receita |  |  |
| C2 | Contas e permissões |  |  |
| C3 | Dados |  |  |
| C4 | Integrações |  |  |
| C5 | Escopo e equipe |  |  |
- Total e nível sugerido (0 a 3 Simples, 4 a 7 Médio, 8 a 10 Complexo):
- Pisos: C1 ≥ 1, C3 = 2 ou C4 = 2 → no mínimo Médio; três respostas 2 → Complexo
- Riscos críticos e plano:
- Premissas ainda sem prova:

## I. Decisão   (issue 9)
- Gate (7 critérios: sim, não, parcial):
- Decisão: Go / Go com condições / Pivot / Pausar / No-Go
- Condições e pendências (viram `a confirmar` no startup):
- Quem aprova as entregas do projeto:
- Decisores e data:
````

> A tabela de pontuação da seção H é a mesma do startup do setup. Se o setup mudar as perguntas, atualize a Ficha junto.

## 5. Mapa Ficha → startup

No handoff, coloque o `.md` da Ficha na pasta do repositório e digite `/startup ficha.md` (setup v5.7). O comando `python tools/startup.py ficha` usa este mapa: lê cada campo, calcula o nível pela seção H, confere a decisão (seção I) e separa **bloqueios** (perguntados antes de começar: Ficha não congelada, decisão diferente de Go, nome provisório, nome do repositório fora do padrão `saas-`, objetivo, persona, pontuação incompleta) de **pendências** (viram `a confirmar`, como as condições do Go). **Mantenha os nomes dos campos da Ficha**; se mudar, atualize `config/ai-saas-template.json` → `ficha` na factory.

Sem terminal, responda assim:

| Pergunta do startup | Resposta vem da Ficha |
|---|---|
| **Bloco A** (tipo) | Produto SaaS (`ai-saas-template`) |
| **B1** nome provisório | Seção A |
| **B2** objetivo em 1 a 3 frases | Seção A |
| **B3** quem usa e qual problema resolve | Seção B |
| **B4** prazo da primeira entrega | Seção A |
| **C1 a C5** pontuação | Seção H |
| **D1** stack | Seção G |
| **D2** cobrança | Seção F |
| **D3** login | Seção G |
| Rodada 2: **fora do escopo** (até 3) | Seção D |
| Rodada 2: **regras inegociáveis** (até 3) | Seção D |
| Rodada 2: **métrica de sucesso** | Seção F |
| Rodada 2: **quem aprova as entregas** | Seção I |
| Rodada 2: **planos e preços pensados** | Seção F |
| Rodada 2: **papéis de usuário** | Seção G |
| Rodada 2: **dados pessoais que o produto guarda** | Seção G |

### O que a Ficha traz além do startup (guarde para o PLANEJAMENTO)

| Seção da Ficha | Alimenta no SOURCE (nível Médio ou superior) |
|---|---|
| B (personas e jornada) | `00-produto/personas-e-jornadas.md` |
| C (mercado) | `00-produto/visao-e-escopo.md` (contexto) |
| D (features) | `00-produto/visao-e-escopo.md` e `requisitos.md` |
| D (primeiras fatias) | `BACKLOG.md` (tarefas por fatia) e `FATIAS.md` (`backlog.py fatia N --testa --sinal`) |
| A (hipótese) | `00-produto/visao-e-escopo.md`, seção **Hipótese de negócio** (topo do cockpit) |
| E (requisitos candidatos) | `00-produto/requisitos.md` (IDs `RF-nn` e `RNF-nn` novos) |
| F (planos) | `00-produto/planos-e-precos.md` |
| G (dados, papéis) | `04-qualidade/seguranca-e-lgpd.md`, `02-tecnico/autenticacao-e-permissoes.md` |

O pré-preenchimento do startup já usa esta tabela (cada trecho com origem `ficha §X` no `changelog-source.md`). Anexe o `.md` da Ficha congelada à issue `Startup` do projeto `· v0` (doc 16); no repositório ela fica em `ARTEFATO/_logs/discovery/ficha.md`. No PLANEJAMENTO, a issue de cada arquivo do SOURCE cita a seção da Ficha no campo **Fonte do Discovery**.

## 6. Relatório de decisão (modelo)

````markdown
# Relatório de decisão · <nome provisório>
Data: · Decisores: · Trilha:

## Decisão
Go / Go com condições / Pivot / Pausar / No-Go

## Motivo (3 a 5 linhas)

## Gate
| # | Critério | Sim / Não / Parcial | Evidência (issue) |
|---|---|---|---|
| 1 | Problema real e público claro |  |  |
| 2 | Diferencial frente às alternativas |  |  |
| 3 | MVP pequeno, cabe no prazo e na equipe |  |  |
| 4 | Modelo de cobrança faz sentido |  |  |
| 5 | Dados e integrações viáveis (LGPD) |  |  |
| 6 | Riscos críticos com plano ou aceitos |  |  |
| 7 | Pessoas disponíveis para o primeiro ciclo |  |  |

## Nível sugerido pela pontuação
Simples / Médio / Complexo (total: )

## Condições e pendências
-

## Próximos passos
- [ ] Ficha congelada (v1.0)
- [ ] Repositório criado a partir do `ai-saas-template`
- [ ] Startup rodado e diagnóstico aprovado
- [ ] Projeto `<slug> · v0` criado no time SaaS
- [ ] Projeto de Discovery marcado como Completed
````

## 7. Checklist de handoff

- [ ] Ficha congelada com versão, data e decisores; somente leitura no Drive e `.md` baixado
- [ ] Repositório criado; startup rodado com o mapa da seção 5
- [ ] Nível do diagnóstico conferido com a seção H (divergência registrada)
- [ ] Projeto `<slug> · v0` criado no time SaaS pelo template **SaaS · Ciclo v0**
- [ ] Link da Ficha e do relatório na descrição do projeto novo
- [ ] Update final no projeto de Discovery e status Completed
