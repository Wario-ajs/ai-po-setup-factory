# 10 · Discovery de Games — Setup do Linear

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> Passo a passo para criar o time **Games Discovery**, com statuses, labels, templates e views. Faça uma vez.
> **Processo:** [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>) · **Issues:** [11 · Discovery — Templates de issue](<LINK-LINEAR-DISC-ISSUES>) · **Projeto:** [12 · Discovery — Template de projeto e Ficha de Início](<LINK-LINEAR-DISC-PROJETO>)

## 1. Criar o time

1. Em **Settings → Teams → Create team**.
2. Nome: `Games Discovery` · Identificador (key): `GDS`.
3. Opcional (subtimes exigem plano Business ou Enterprise): em **Parent team**, escolha `Games` (subtime). Sem esse plano, crie como time independente. Veja os cuidados com labels e status no doc 06, seção 1. Assim o Discovery herda a visibilidade e aparece dentro do time principal, igual ao `SaaS Discovery`.
4. Configure em **Team settings**:

| Configuração | Valor | Motivo |
|---|---|---|
| Triage | Desligado | A equipe é pequena; a priorização é feita no projeto |
| Cycles | Desligado | O prazo vem do timebox e do projeto |
| Estimates | Ligado, escala **Exponencial** (1, 2, 4, 8) ou Fibonacci | A estimativa é o **timebox em dias** |
| Estimate = dias | Documente na descrição do time | 1 = até 1 dia, 2 = até 2 dias, 4 = até 4 dias, 8 = até 8 dias |
| Sub-issues | Ligado | Para dividir pesquisas grandes |
| Auto-close de issues | 60 dias, só para Backlog | Evita pergunta antiga parada |
| Branch/PR automation | Desligado | Discovery não gera código de produção |

## 2. Statuses de issue

Apague os padrões e crie estes 9 (a ordem importa).

| # | Nome | Categoria Linear | Cor sugerida | Descrição curta |
|---|---|---|---|---|
| 1 | Backlog | Backlog | Cinza | Pergunta anotada, sem timebox |
| 2 | Pronta | Unstarted | Azul claro | Passa na Definição de Pronta |
| 3 | Em estudo | Started | Amarelo | Pesquisando (inclui chats no Gemini) ou construindo protótipo |
| 4 | Em síntese | Started | Laranja | Escrevendo saída e resultado |
| 5 | Em revisão | Started | Roxo | Outra pessoa conferindo fontes e conclusão |
| 6 | Aguardando decisão | Started | Rosa | Depende de decisor humano |
| 7 | Concluída | Completed | Verde | Saída entregue, resultado marcado, Ficha atualizada |
| 8 | Descartada | Canceled | Cinza escuro | Pergunta deixou de importar |
| 9 | Duplicate | Canceled | Cinza escuro | Já respondida em outra issue (status do sistema do Linear: não dá para criar nem renomear) |

Status padrão para novas issues: **Backlog**.

## 3. Labels de issue

Crie como **labels do time GDS** (não do workspace) para não misturar com as do time Games. Crie primeiro os **grupos** (label pai), depois os filhos.

### 3.1 Grupo `Área` (de que assunto é)

| Label | Cor | Uso |
|---|---|---|
| Conceito | Azul | Ideia, pitch, pilares, fantasia |
| Gênero e mecânica | Azul | Gênero, core loop, referências de jogabilidade |
| Narrativa e mundo | Roxo | História, personagens, lore, tom |
| Arte | Rosa | Estilo visual, moodboard, paleta |
| Áudio | Rosa | Direção sonora, música, SFX |
| Plataforma e tecnologia | Verde | Engine, plataformas, linguagem, rede |
| Mercado e público | Laranja | Público, concorrentes, tendências |
| Negócio | Laranja | Monetização, preço, custos, receita |
| Escopo e produção | Amarelo | MVP, equipe, prazo, marcos |
| Legal e licenças | Vermelho | Classificação indicativa, IP, licenças de assets |

### 3.2 Grupo `Tipo` (que tipo de trabalho é)

| Label | Cor | Uso |
|---|---|---|
| Pesquisa | Azul | Levantamento de informação |
| Benchmark | Azul | Comparar jogos ou soluções |
| Protótipo | Verde | Greybox ou spike descartável |
| Teste com pessoas | Verde | Entrevista, enquete ou playtest |
| Documento | Cinza | Redigir uma saída formal |
| Decisão | Roxo | Escolher entre alternativas |
| Workshop | Amarelo | Sessão em grupo (brainstorm, pilares) |
| Gate | Vermelho | Go/No-Go e revisão de decisão |

### 3.3 Grupo `Resultado` (aplique ao concluir)

| Label | Cor | Significado |
|---|---|---|
| `resultado:validada` | Verde | Evidência sustenta a hipótese |
| `resultado:invalidada` | Vermelho | Evidência contradiz |
| `resultado:inconclusiva` | Amarelo | Dados insuficientes |
| `resultado:pivo` | Roxo | Resultado mudou a direção da ideia |

### 3.3b Grupo `Fonte` (de onde veio a base do resultado)

| Label | Cor | Significado |
|---|---|---|
| `fonte:gemini` | Azul | Principal base veio de pesquisa com o Gemini |
| `fonte:entrevista` | Verde | Conversa ou playtest com pessoas reais |
| `fonte:dados-proprios` | Cinza | Dados internos (protótipo, métricas, planilhas) |
| `fonte:site-oficial` | Laranja | Conferido em página oficial (loja, engine, gov.br) |

### 3.4 Grupo `Risco` (que tipo de risco a issue trata ou revela)

| Label | Cor |
|---|---|
| Risco: mercado | Laranja |
| Risco: técnico | Verde |
| Risco: escopo | Amarelo |
| Risco: legal | Vermelho |
| Risco: equipe | Cinza |

### 3.5 Grupo `Flags`

| Label | Cor | Uso |
|---|---|---|
| bloqueia-gate | Vermelho | Sem esta issue o Gate não pode ocorrer |
| precisa-decisor | Rosa | Aguarda decisão humana (aparece em view) |
| timebox-estourado | Laranja | Passou do prazo; ver regra do doc 09 |
| ai-assistida | Roxo | A IA levantou ou redigiu; exige revisão humana |
| dependência-externa | Cinza | Depende de terceiro (artista, jurídico, plataforma) |
| estimativa | Amarelo | Contém dado sem fonte; precisa validação |

Total: **10 + 8 + 4 + 4 + 5 + 6 = 37 labels**. Os grupos `Resultado` e `Fonte` e as flags `ai-assistida`, `estimativa`, `timebox-estourado` e `precisa-decisor` são **iguais aos do SaaS Discovery** (doc 18).

### Regras de uso
- Toda issue tem **1 label de Área e 1 de Tipo** (obrigatório na Definição de Pronta).
- **Resultado** só ao concluir. Uma issue Concluída sem label de Resultado não passa na revisão.
- `bloqueia-gate` só em issues que realmente impedem o Go.
- `ai-assistida` fica até um humano revisar; só então o revisor remove a label.

## 4. Labels e status de projeto

### 4.1 Status de projeto
Mantenha os padrões do Linear (Backlog, Planned, In Progress, Completed, Canceled). O significado de cada um está no doc 09, seção 7.1.

### 4.2 Labels de projeto (Settings → Labels → Project labels)

| Label | Uso |
|---|---|
| `trilha:rapida` | Jam, protótipo (1 a 3 dias) |
| `trilha:padrao` | Jogo curto (1 a 2 semanas) |
| `trilha:completa` | Jogo grande ou online (3 a 4 semanas) |
| `decisao:go` | Gate aprovado |
| `decisao:go-condicoes` | Go com condições |
| `decisao:pivot` | Voltou para F1 ou F2 |
| `decisao:pausar` | Em espera com data de revisão |
| `decisao:no-go` | Encerrado |

Mesmo padrão de nomes do SaaS Discovery (doc 18), para views entre times.

## 5. Templates

Crie em **Settings → Teams → Games Discovery → Templates** os templates do doc 11 (14 templates de issue) e o template de projeto do doc 12.

> O conector do Linear não cria templates; eles são criados pela interface. Copie o conteúdo de cada bloco dos docs 11 e 12. Para o projeto, o template de projeto vive em **Settings → Templates → Project templates**.

## 6. Views recomendadas

| View | Filtro | Para quê |
|---|---|---|
| Fila de pesquisa | Status = Pronta, ordenado por prazo | Quem pega o próximo trabalho |
| Em andamento | Status = Em estudo, Em síntese | Visão do que está aberto |
| Esperando revisão | Status = Em revisão | Revisores |
| Decisões pendentes | Label `precisa-decisor` | Decisores |
| Bloqueiam o Gate | Label `bloqueia-gate`, status ≠ Concluída | Preparar o Gate |
| Riscos abertos | Grupo Risco, status ≠ Concluída | Seção J da Ficha |
| Sem fonte | Label `estimativa` | Validar dados |
| Revisar IA | Label `ai-assistida` | Revisão humana |

## 7. Papéis

| Papel | Quem | Responsabilidades |
|---|---|---|
| Líder do Discovery | 1 pessoa por projeto | Define a trilha, mantém o prazo, posta updates, fecha a Ficha |
| Pesquisador | Qualquer membro (ou IA supervisionada) | Executa as issues |
| Revisor | Pessoa diferente do pesquisador | Confere fontes e conclusão |
| Decisor | 1 a 3 pessoas definidas na Ficha | Responde Go/No-Go e decisões marcadas |

## 8. Checklist de setup

- [ ] Time `Games Discovery` (`GDS`) criado como subtime de Games
- [ ] Configurações do time (seção 1) aplicadas
- [ ] 9 statuses criados na ordem certa; Backlog como padrão
- [ ] 37 labels criadas, em 6 grupos, como labels do time
- [ ] 8 labels de projeto criadas
- [ ] 14 templates de issue criados (doc 11)
- [ ] Template de projeto criado (doc 12)
- [ ] 8 views criadas e fixadas
- [ ] Papéis definidos e membros adicionados
- [ ] Projeto de teste criado a partir do template e apagado depois
- [ ] Links do índice e dos docs 09 a 12 colados nos placeholders

## 9. Links

- Processo: [09 · Discovery — Processo no Linear](<LINK-LINEAR-DISC-PROCESSO>)
- Templates de issue: [11 · Discovery — Templates de issue](<LINK-LINEAR-DISC-ISSUES>)
- Template de projeto: [12 · Discovery — Template de projeto e Ficha de Início](<LINK-LINEAR-DISC-PROJETO>)
- Índice: [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
