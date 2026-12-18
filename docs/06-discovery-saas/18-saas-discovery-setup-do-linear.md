# 18 · Discovery de SaaS — Setup do Linear

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> Passo a passo para criar o time **SaaS Discovery**, com statuses, labels, views e templates. Faça uma vez.
> **Processo:** [17 · Discovery SaaS — Processo no Linear](<LINK-LINEAR-SAAS-DISC-PROCESSO>) · **Issues:** [19 · Discovery SaaS — Templates de issue](<LINK-LINEAR-SAAS-DISC-ISSUES>) · **Projeto:** [20 · Discovery SaaS — Template de projeto e Ficha da Hipótese](<LINK-LINEAR-SAAS-DISC-PROJETO>)

## 1. Criar o time

1. **Settings → Teams → Create team**.
2. Nome: `SaaS Discovery` · Identificador (key): `SDS`.
3. Em **Parent team**, escolha `SaaS` (subtime). Assim o Discovery herda a visibilidade e aparece dentro do time principal.
4. Configure em **Team settings**:

| Configuração | Valor | Motivo |
|---|---|---|
| Triage | Desligado | Time pequeno; a priorização é feita no projeto |
| Cycles | Desligado | O prazo vem do timebox e do projeto |
| Estimates | Ligado, escala **Exponencial** (1, 2, 4, 8) | A estimativa é o **timebox em dias** |
| Descrição do time | "Estimativa = dias de timebox: 1 = até 1 dia, 2 = até 2, 4 = até 4, 8 = até 8" | Evita confusão com pontos |
| Sub-issues | Ligado | Para dividir estudos grandes |
| Auto-close | 60 dias, só Backlog | Evita pergunta antiga parada |
| Branch e PR automation | Desligado | Discovery não gera código de produção |

## 2. Statuses de issue

Apague os padrões e crie estes 9, nesta ordem. São **os mesmos do Games Discovery** (doc 10).

| # | Nome | Categoria Linear | Cor sugerida | Descrição curta |
|---|---|---|---|---|
| 1 | Backlog | Backlog | Cinza | Pergunta anotada, sem timebox |
| 2 | Pronta | Unstarted | Azul claro | Passa na Definição de Pronta |
| 3 | Em estudo | Started | Amarelo | Pesquisando (inclui chats no Gemini) |
| 4 | Em síntese | Started | Laranja | Escrevendo a saída e o resultado |
| 5 | Em revisão | Started | Roxo | Outra pessoa conferindo fontes e conclusão |
| 6 | Aguardando decisão | Started | Rosa | Depende de decisor humano |
| 7 | Concluída | Completed | Verde | Saída entregue, resultado marcado, Ficha atualizada no Google Docs |
| 8 | Descartada | Canceled | Cinza escuro | A pergunta deixou de importar |
| 9 | Duplicate | Canceled | Cinza escuro | Já respondida em outra issue (status do sistema do Linear: não dá para criar nem renomear) |

Status padrão para novas issues: **Backlog**.

## 3. Labels de issue

Crie como **labels do time SDS** (não do workspace), primeiro os grupos (label pai) e depois os filhos.

### 3.1 Grupo `Área`

| Label | Cor | Uso |
|---|---|---|
| Problema e público | Azul | Dor, personas, jornada, alternativas de hoje |
| Mercado | Laranja | Concorrentes, ferramentas similares, tendências |
| Produto e features | Roxo | Features, MVP, escopo, requisitos candidatos |
| Negócio | Amarelo | Planos, preço, cobrança, custo |
| Técnico e dados | Verde | Stack, dados, permissões, integrações, LGPD |
| Riscos | Vermelho | Premissas, riscos, regras inegociáveis |
| Decisão | Cinza | Gate, Ficha, handoff |

### 3.2 Grupo `Tipo`

| Label | Uso |
|---|---|
| Estudo | Pesquisa e levantamento |
| Síntese | Consolidar resultados na Ficha |
| Validação | Teste com pessoas ou mock |
| Decisão | Gate e decisões do decisor |
| Handoff | Passagem para o setup |

### 3.3 Grupo `Resultado` (aplicar ao concluir)

| Label | Significado |
|---|---|
| `resultado:validada` | Evidência sustenta a hipótese |
| `resultado:invalidada` | Evidência contradiz |
| `resultado:inconclusiva` | Dados insuficientes; vira risco ou nova issue |
| `resultado:pivo` | O resultado mudou a direção da hipótese |

### 3.4 Grupo `Fonte`

Os grupos `Resultado` e `Fonte` e as flags `ai-assistida`, `estimativa`, `timebox-estourado` e `precisa-decisor` são **iguais aos do Games Discovery** (doc 10).


| Label | Significado |
|---|---|
| `fonte:gemini` | Principal base veio de pesquisa com o Gemini |
| `fonte:entrevista` | Conversa com usuário ou cliente real |
| `fonte:dados-proprios` | Dados internos (planilhas, suporte, vendas) |
| `fonte:site-oficial` | Conferido em página oficial do concorrente ou da regra |

### 3.5 Flags (sem grupo)

| Label | Uso |
|---|---|
| `ai-assistida` | A IA participou da pesquisa ou da redação; sai quando um humano revisa |
| `estimativa` | Contém dado sem fonte; precisa de validação |
| `timebox-estourado` | Passou do prazo; decisão registrada no comentário |
| `precisa-decisor` | Aguarda decisão humana |

## 4. Labels de projeto

Em **Settings → Project labels**:

| Grupo | Labels |
|---|---|
| `trilha` | `trilha:rapida`, `trilha:padrao` |
| `decisao` | `decisao:go`, `decisao:go-condicoes`, `decisao:pivot`, `decisao:pausar`, `decisao:no-go` |

## 5. Views (visões salvas)

Crie como **views do time SDS**.

| View | Filtro | Para quê |
|---|---|---|
| Minhas perguntas | Responsável = eu; status ≠ Concluída, Descartada, Duplicate | Dia a dia |
| Prontas para estudar | Status = Pronta | Escolher a próxima |
| Aguardando decisão | Status = Aguardando decisão | Pauta do Gate |
| Inconclusivas | `resultado:inconclusiva` | Riscos a registrar |
| Sem fonte | Label `estimativa`, ou `ai-assistida` sem label do grupo `Fonte` | Revisar o que falta conferir |
| Esperando revisão | Status = Em revisão | Revisores |
| Timebox estourado | `timebox-estourado` | Acompanhar atrasos |
| Hipóteses em andamento | Projetos com status In Progress | Visão geral do time |

## 6. Templates

Crie em **Settings → Templates** (templates só podem ser criados pela interface do Linear; o conteúdo está nos docs):

| Template | Tipo | Onde está o conteúdo |
|---|---|---|
| 9 templates de issue | Issue (time SDS) | Doc 19 |
| `SaaS Discovery · Hipótese` | Projeto | Doc 20 |

Cada template de issue já deve definir: **título padrão**, **labels de Área e Tipo**, **status Backlog** e **estimativa** sugerida.

## 7. Documentos fixos do time

Em **Team → Documents**, deixe fixados:

| Documento | Conteúdo |
|---|---|
| Processo do Discovery | Doc 17 |
| Modelo da Ficha da Hipótese | Link do Google Docs `MODELO · Ficha da Hipótese` no Drive (seção 4 do doc 20) |
| Fluxo com o Gemini | Doc 21 |
| Contexto do Gemini | Doc 23 (Google Docs na pasta `Discovery · Fontes` do Drive) |

## 8. Checklist de setup

- [ ] Time `SDS` criado como subtime de SaaS, com as configurações da seção 1
- [ ] 9 statuses criados e na ordem certa
- [ ] Grupos de labels `Área`, `Tipo`, `Resultado`, `Fonte` e as flags
- [ ] Labels de projeto `trilha` e `decisao`
- [ ] 8 views criadas
- [ ] Pastas do Drive criadas (`Discovery · Fontes` e modelo da Ficha) e notebook de teste importando do Drive (doc 21, seção 2)
- [ ] 9 templates de issue e 1 template de projeto criados
- [ ] Documentos fixados
- [ ] Teste: crie um projeto de exemplo, rode uma issue até Concluída e apague depois
