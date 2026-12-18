# 19 · Discovery de SaaS — Templates de issue

> **Linear opcional.** O Discovery pode ser feito só com arquivos: os cards em `.md` (pasta `discovery-gemini/<tipo>/cards/`) e a Ficha, guardados numa pasta `discovery-<nome>/` por projeto. O que este documento diz sobre status, labels, milestones e issues vale **só se** você usar o Linear; as regras de evidência, as fases, o timebox e o Gate valem nos dois casos.


> Os 9 templates de issue do time **SaaS Discovery**. Cada issue é uma pergunta com prazo, uma saída escrita e um destino na Ficha.
> **Processo:** [17 · Discovery SaaS — Processo no Linear](<LINK-LINEAR-SAAS-DISC-PROCESSO>) · **Setup:** [18 · Discovery SaaS — Setup do Linear](<LINK-LINEAR-SAAS-DISC-SETUP>) · **Projeto:** [20 · Discovery SaaS — Template de projeto e Ficha da Hipótese](<LINK-LINEAR-SAAS-DISC-PROJETO>)

## 1. Como usar

1. Crie os 9 templates em **Settings → Templates → Issue templates**, no time `SDS` (doc 18, seção 6).
2. Ao criar o projeto da hipótese, o template de projeto (doc 20) já gera as issues da trilha escolhida.
3. Para cada issue: ajuste a pergunta e a hipótese, abra o chat `<ID> · <título curto>` no notebook do Gemini, cole a issue inteira e siga o fluxo do doc 21 (Plano da sessão → item por item → `/sintese` → `/fechar`).
4. Cole o bruto no bloco recolhido `Pesquisa do Gemini`, confira as 3 fontes principais e escreva a síntese **com suas palavras**.
5. Conclua só quando a seção da Ficha estiver atualizada no Google Docs, com a linha de Aprendizados e o cabeçalho preenchidos.

Substitua `{hipótese}` no título pelo nome provisório (ex.: `[Mercado] Cobrança Simples: quem já resolve...`).

## 2. Quais templates entram em cada trilha

| # | Template | Rápida | Padrão | Fase | Estimativa |
|---|---|:---:|:---:|---|:---:|
| 1 | Problema e público | ✅ | ✅ | F1 | 2 |
| 2 | Benchmark de concorrentes e ferramentas similares | | ✅ | F2 | 4 |
| 3 | Features e escopo do MVP | ✅ | ✅ | F3 | 2 |
| 4 | Requisitos candidatos | | ✅ | F3 | 2 |
| 5 | Negócio e planos | | ✅ | F3 | 2 |
| 6 | Técnico, dados e integrações | ✅ | ✅ | F3 | 2 |
| 7 | Riscos e premissas | | ✅ | F4 | 1 |
| 8 | Validação com pessoas | opcional | opcional | F1 a F4 | 4 |
| 9 | Gate e handoff | ✅ | ✅ | F4 | 1 |

**Total:** Rápida = 4 issues; Padrão = 8 issues; a Validação com pessoas é uma issue a mais. O timebox é um **teto por issue**, não uma meta: a maioria dos estudos termina antes e várias podem andar no mesmo dia. O prazo da trilha (doc 17, seção 6) é o objetivo do projeto.

## 3. Os 9 templates

### Template 1 · Problema e público

| Propriedade | Valor |
|---|---|
| Título padrão | `[Problema] {hipótese}: quem sofre, com quê e como resolve hoje` |
| Labels | Área: Problema e público · Tipo: Estudo |
| Estimativa (timebox em dias) | 2 |
| Trilhas | Rápida e Padrão |
| Destino na Ficha | Seções A e B |

Conteúdo do template:

````markdown
## Pergunta
Qual problema a hipótese resolve, para quem, e como essa pessoa resolve hoje?

## Hipótese
Acreditamos que <perfil> sofre com <problema> e hoje resolve com <alternativa>, o que custa <tempo/dinheiro/erro>.

## Como estudar
1. Liste até 3 perfis (quem usa e quem paga, se forem pessoas diferentes).
2. Para cada perfil: dor principal, o que tenta hoje, o que o frustra, o que seria sucesso.
3. Escreva a jornada em 4 a 6 etapas até o primeiro valor (momento 'aha').

**Prompt para o Gemini (copie e ajuste):**
> Atue como pesquisador de produto. Hipótese: <descreva em 2 frases>. Proponha até 3 personas (quem usa e quem paga), com dor principal, alternativas que usam hoje, objeções para trocar e o que seria sucesso para elas. Depois descreva a jornada até o primeiro valor em 4 a 6 etapas. Marque o que é suposição e o que tem fonte, com links.

## Timebox
Até 2 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Quadro de personas (até 3) e jornada curta, com 1 frase de problema.

## Critério de decisão
**Validada** se pelo menos 1 persona tem dor frequente e alternativa ruim. **Invalidada** se a dor for rara ou bem resolvida hoje.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seções A e B · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

### Template 2 · Benchmark de concorrentes e ferramentas similares

| Propriedade | Valor |
|---|---|
| Título padrão | `[Mercado] {hipótese}: quem já resolve e onde somos diferentes` |
| Labels | Área: Mercado · Tipo: Estudo |
| Estimativa (timebox em dias) | 4 |
| Trilhas | Padrão |
| Destino na Ficha | Seção C |

Conteúdo do template:

````markdown
## Pergunta
Quais produtos parecidos existem, o que cada um faz bem ou mal, e qual é o nosso diferencial?

## Hipótese
Existem de 3 a 5 alternativas relevantes, e nenhuma atende bem <nicho/recorte> por <motivo>.

## Como estudar
1. Levante de 5 a 8 candidatos (diretos, indiretos e 'planilha + WhatsApp').
2. Escolha de 3 a 5 e compare: público, features principais, preço, pontos fortes e fracos, avaliações.
3. Defina o diferencial em 1 frase e o que **não** vamos tentar copiar.

**Prompt para o Gemini (copie e ajuste):**
> Faça uma pesquisa aprofundada de produtos que resolvem <problema> para <público>, no Brasil e no exterior. Liste de 5 a 8 (diretos, indiretos e alternativas manuais). Para os 5 mais relevantes, monte uma tabela com: público-alvo, features principais, planos e preços (com link da página oficial), pontos fortes, pontos fracos citados em avaliações. No fim, aponte lacunas de mercado. Cite fonte de cada dado e marque como 'estimativa' o que não tiver link.

## Timebox
Até 4 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Tabela comparativa (3 a 5 produtos), lacunas e frase de diferencial.

## Critério de decisão
**Validada** se há lacuna clara e defensável. **Invalidada** se um concorrente já cobre o caso com preço e qualidade bons. **Inconclusiva** se faltar dado de preço ou de público.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seção C · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Confira preços e features **na página oficial** (label `fonte:site-oficial`).

### Template 3 · Features e escopo do MVP

> **v5.7:** além do MVP, entregue as **primeiras fatias** (2 a 4) da seção D da Ficha: o que o usuário consegue fazer, o que testa da hipótese e o sinal esperado.

| Propriedade | Valor |
|---|---|
| Título padrão | `[Produto] {hipótese}: features e MVP` |
| Labels | Área: Produto e features · Tipo: Estudo |
| Estimativa (timebox em dias) | 2 |
| Trilhas | Rápida e Padrão |
| Destino na Ficha | Seção D |

Conteúdo do template:

````markdown
## Pergunta
Quais features compõem a hipótese e quais entram no MVP?

## Hipótese
O MVP precisa de <3 a 7> features para entregar o primeiro valor ao perfil principal.

## Como estudar
1. Faça uma lista ampla de features (inclua as ideias do Gemini).
2. Classifique em **Essencial**, **Desejável** e **Depois** (corte tudo que não serve ao primeiro valor).
3. Escreva o **fora do escopo** do MVP (até 5 itens) e as regras inegociáveis (até 3).
4. Dê um código provisório a cada feature (`F-01`, `F-02`...).

**Prompt para o Gemini (copie e ajuste):**
> Considere esta hipótese: <2 frases> e estas personas: <resumo>. Sugira features para um produto SaaS que a resolva, agrupadas por jornada. Para cada uma, diga o problema que resolve. Em seguida proponha um MVP mínimo de 3 a 7 features que entregue o primeiro valor, e o que deve ficar de fora. Aponte o que normalmente é subestimado nesse tipo de produto (login, permissões, cobrança, notificações).

## Timebox
Até 2 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Tabela de features (código, nome, prioridade, persona) + MVP + fora do escopo + regras inegociáveis.

## Critério de decisão
**Validada** se o MVP cabe em 1 ciclo da equipe e entrega o primeiro valor. **Invalidada** se o mínimo viável ainda for grande demais (reduza o recorte).

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seção D · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Códigos `F-nn` são **provisórios**. Os IDs `RF`, `RNF` e `RN` oficiais nascem no SOURCE.

### Template 4 · Requisitos candidatos

| Propriedade | Valor |
|---|---|
| Título padrão | `[Produto] {hipótese}: requisitos candidatos do MVP` |
| Labels | Área: Produto e features · Tipo: Síntese |
| Estimativa (timebox em dias) | 2 |
| Trilhas | Padrão |
| Destino na Ficha | Seção E |

Conteúdo do template:

````markdown
## Pergunta
Quais requisitos funcionais e não funcionais o MVP precisa cumprir, com critério de aceite?

## Hipótese
As features do MVP se traduzem em <n> requisitos funcionais e <n> não funcionais testáveis.

## Como estudar
1. Para cada feature Essencial, escreva 1 a 3 requisitos em formato 'o sistema deve...'.
2. Escreva um **critério de aceite** testável (dado/quando/então) para cada um.
3. Liste requisitos não funcionais que valem desde o dia 1: segurança, LGPD, desempenho, disponibilidade.
4. Marque o que ainda é dúvida como `a confirmar`.

**Prompt para o Gemini (copie e ajuste):**
> Transforme estas features do MVP em requisitos funcionais e não funcionais: <cole a tabela de features>. Para cada requisito, escreva no formato 'O sistema deve...' e um critério de aceite testável (dado/quando/então). Inclua requisitos não funcionais de segurança, LGPD, multiusuário e desempenho. Não invente regras de negócio: quando faltar informação, escreva 'a confirmar' e a pergunta.

## Timebox
Até 2 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Tabela de requisitos candidatos (código provisório, descrição, critério de aceite, feature de origem).

## Critério de decisão
**Validada** se todo requisito Essencial tem critério de aceite testável. Dúvidas viram `a confirmar` na Ficha.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seção E · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Isto é **rascunho** para acelerar o PLANEJAMENTO. A versão oficial é escrita em `SOURCE/00-produto/requisitos.md`, com IDs.

### Template 5 · Negócio e planos

| Propriedade | Valor |
|---|---|
| Título padrão | `[Negócio] {hipótese}: como cobra, planos e preço` |
| Labels | Área: Negócio · Tipo: Estudo |
| Estimativa (timebox em dias) | 2 |
| Trilhas | Padrão |
| Destino na Ficha | Seção F |

Conteúdo do template:

````markdown
## Pergunta
Como o produto ganha dinheiro (ou por que não precisa) e quais planos fazem sentido?

## Hipótese
O público paga <valor> por <período> por <unidade: usuário, empresa, uso>, e o custo de operar fica abaixo de <valor>.

## Como estudar
1. Defina a unidade de cobrança e 2 a 3 planos (o que muda entre eles).
2. Compare com os preços do benchmark (issue 2).
3. Estime custos mensais: hospedagem, ferramentas, IA/APIs, cobrança, suporte.
4. Escolha o provedor de cobrança (Stripe, Asaas, Pagar.me ou 'ainda não cobra').

**Prompt para o Gemini (copie e ajuste):**
> Para um SaaS que faz <descrição> para <público> no Brasil, sugira modelos de cobrança (assinatura por usuário, por empresa, por uso, freemium) e 2 a 3 planos com limites. Compare com estes concorrentes e preços: <cole a tabela do benchmark>. Estime custos mensais para operar com 100 clientes (hospedagem, banco, e-mail, APIs de IA, taxas do provedor de cobrança). Cite fontes de preço e marque o que for estimativa.

## Timebox
Até 2 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Planos (nome, preço, limites), unidade de cobrança, provedor e custo mensal estimado.

## Critério de decisão
**Validada** se o preço do plano principal cobre o custo por cliente com margem e está na faixa do mercado. **Invalidada** se o custo por cliente for maior que o preço possível.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seção F · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Valores definitivos de preço só entram no SOURCE em `planos-e-precos.md`. Aqui são estimativas.

### Template 6 · Técnico, dados e integrações

| Propriedade | Valor |
|---|---|
| Título padrão | `[Técnico] {hipótese}: stack, login, dados e integrações` |
| Labels | Área: Técnico e dados · Tipo: Estudo |
| Estimativa (timebox em dias) | 2 |
| Trilhas | Rápida e Padrão |
| Destino na Ficha | Seção G |

Conteúdo do template:

````markdown
## Pergunta
O MVP é tecnicamente viável com a equipe e que dados, papéis e integrações ele exige?

## Hipótese
Cabe em <stack> com <login>, <n> papéis de usuário e <n> integrações, sem dado sensível (ou com tratamento definido).

## Como estudar
1. Escolha a stack (ou 'não sei') e o login (e-mail e senha, Google, SSO).
2. Liste papéis de usuário (ex.: admin e membro) e se há várias empresas (multi-tenant).
3. Liste os **dados pessoais** que o produto guarda e se há dado sensível, financeiro ou fiscal.
4. Liste integrações (cobrança, e-mail, ERP, fiscal, banco) e marque as críticas.
5. Anote o que exige cuidado de LGPD.

**Prompt para o Gemini (copie e ajuste):**
> Para este MVP de SaaS: <features>. Sugira uma stack simples para uma equipe pequena, o tipo de login, os papéis de usuário e se precisa de multi-tenant. Liste os dados pessoais que o produto provavelmente guardará e os cuidados de LGPD (base legal, retenção, consentimento). Liste integrações prováveis e quais são de maior risco. Seja objetivo e aponte o que depende de decisão nossa.

## Timebox
Até 2 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Respostas técnicas (stack, login, papéis, multi-tenant, dados pessoais, integrações) prontas para as perguntas do startup.

## Critério de decisão
**Validada** se nenhuma integração crítica ou dado sensível bloqueia o MVP. **Inconclusiva** se depender de API ou autorização ainda desconhecida (vira risco).

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seção G · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Dado sensível, financeiro ou fiscal e integração crítica **sobem o nível** do template (veja pontuação na seção H da Ficha).

### Template 7 · Riscos e premissas

| Propriedade | Valor |
|---|---|
| Título padrão | `[Riscos] {hipótese}: premissas e riscos a testar` |
| Labels | Área: Riscos · Tipo: Síntese |
| Estimativa (timebox em dias) | 1 |
| Trilhas | Padrão |
| Destino na Ficha | Seção H |

Conteúdo do template:

````markdown
## Pergunta
Em que estamos apostando sem prova e o que pode inviabilizar a hipótese?

## Hipótese
Existem no máximo 5 riscos críticos, e todos têm teste ou plano.

## Como estudar
1. Liste as premissas (ex.: 'o público paga', 'conseguimos a integração', 'a equipe entrega em 8 semanas').
2. Para cada risco: probabilidade e impacto (alto, médio, baixo), e o que fazer.
3. Marque os que precisam de resposta **antes** do Go e os que podem esperar o PLANEJAMENTO.

**Prompt para o Gemini (copie e ajuste):**
> Revise esta hipótese e as conclusões do Discovery: <cole a Ficha parcial>. Liste as premissas mais frágeis e os riscos de produto, mercado, técnico, legal (LGPD) e de equipe. Para cada um, dê probabilidade, impacto e um teste barato para reduzir o risco. Ordene do mais crítico ao menos crítico.

## Timebox
Até 1 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Tabela de riscos (descrição, probabilidade, impacto, ação, bloqueia o Go?).

## Critério de decisão
**Validada** se nenhum risco crítico fica sem plano. Risco crítico sem plano é motivo de Pivot ou No-Go.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seção H · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

### Template 8 · Validação com pessoas (opcional)

| Propriedade | Valor |
|---|---|
| Título padrão | `[Validação] {hipótese}: conversa com usuários ou teste de mock` |
| Labels | Área: Problema e público · Tipo: Validação |
| Estimativa (timebox em dias) | 4 |
| Trilhas | Opcional (Rápida e Padrão) |
| Destino na Ficha | Seções B e H |

Conteúdo do template:

````markdown
## Pergunta
Pessoas reais confirmam o problema e demonstram interesse na solução?

## Hipótese
Pelo menos <3 de 5> pessoas do perfil confirmam a dor e dizem que usariam ou pagariam.

## Como estudar
1. Escolha de 3 a 5 pessoas do perfil principal.
2. Converse 15 a 20 minutos: peça para contarem a última vez que enfrentaram o problema (não pergunte 'você usaria?').
3. Se tiver mock ou protótipo descartável, mostre e observe onde travam.
4. Registre frases literais e o resultado.

**Prompt para o Gemini (copie e ajuste):**
> Crie um roteiro de entrevista de 15 minutos para validar esta dor: <problema>, com o perfil <persona>. Evite perguntas que sugiram a resposta. Inclua 5 perguntas sobre comportamento passado, 2 sobre alternativas atuais e 1 sobre disposição de pagar. Depois me dê um modelo de tabela para registrar respostas.

## Timebox
Até 4 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Resumo das conversas (quem, o que disse, padrões) e nota de interesse.

## Critério de decisão
**Validada** se a maioria confirma a dor com exemplos reais. **Invalidada** se ninguém lembra de um caso recente.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seções B e H · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Não registre dado pessoal dos entrevistados além do necessário. Label `fonte:entrevista`.

### Template 9 · Gate e handoff

| Propriedade | Valor |
|---|---|
| Título padrão | `[Decisão] {hipótese}: Gate Go/No-Go e handoff para o startup` |
| Labels | Área: Decisão · Tipo: Decisão |
| Estimativa (timebox em dias) | 1 |
| Trilhas | Rápida e Padrão |
| Destino na Ficha | Seções H e I |

Conteúdo do template:

````markdown
## Pergunta
Vamos transformar esta hipótese em projeto? Com qual nível?

## Hipótese
A Ficha está completa o bastante para o startup, e os critérios do Gate (doc 17, seção 10) estão atendidos.

## Como estudar
1. Complete a **pontuação C1 a C5** na seção H da Ficha e confira o nível sugerido.
2. Passe pelos 7 critérios do Gate e marque sim, não ou parcial.
3. Registre decisores, decisão e motivo no relatório de decisão.
4. Se Go: congele a Ficha e siga o handoff do doc 17 (seção 11).

**Prompt para o Gemini (copie e ajuste):**
> Com base nesta Ficha da Hipótese: <cole a Ficha>, preencha as respostas do startup do ai-saas-template (nome, objetivo, usuários e problema, prazo, C1 a C5, D1 a D3 e as extras da rodada 2) no formato curto de respostas. Aponte divergências, campos vazios e o nível provável. Não decida o Go.

## Timebox
Até 1 dia(s). Estourou? Marque `timebox-estourado` e decida: encerrar, estender ou dividir.

## Saída esperada
Relatório de decisão (Google Docs) + Ficha congelada v1.0 (somente leitura no Drive, `.md` baixado) + respostas do startup.

## Critério de decisão
**Go** exige: critérios 1, 3, 5 e 6 do Gate atendidos e decisor humano registrado.

## Resultado
(preencher ao concluir)
- [ ] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**

## Destino na Ficha
Seções H e I · [ ] atualizada

## Fontes
- [ ] (as 3 fontes que sustentam o resultado, abertas e conferidas por uma pessoa)

**Sessões de chat usadas:** 

+++ Pesquisa do Gemini

(cole aqui o resultado bruto, com os links que ele citou)

+++
````

> **Atenção:** Só humanos decidem. A IA organiza as respostas do startup; o decisor confirma.
## 4. Boas práticas

- **Uma pergunta por issue.** Se a pergunta tem "e", divida em duas.
- **Escreva a hipótese antes de pesquisar.** É o que impede de aceitar qualquer resposta convincente.
- **Prompt do Gemini é ponto de partida.** Ajuste com os dados reais da sua hipótese; quanto mais específico o contexto, melhor a resposta.
- **Resposta bruta fica recolhida** (`+++ Pesquisa do Gemini`). O que vale é a síntese que você escreveu e a Ficha atualizada.
- **Link que você não abriu não é fonte.**
- **Sem decisor, sem Go.** Issue de Gate sempre termina com um humano nomeado.
