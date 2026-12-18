# S06 · Técnico, dados e integrações

> **Título:** [Técnico] {hipótese}: stack, login, dados e integrações
> **Status:** a fazer · **Hipótese/projeto:** <nome provisório> · **Data:** <AAAA-MM-DD>
> **Destino na Ficha:** Seção G
> **Timebox (dias):** 2
> **Atenção:** Dado sensível, financeiro ou fiscal e integração crítica **sobem o nível** do template (veja pontuação na seção H da Ficha).
> Preencha o que está entre `< >`, anexe este arquivo a um chat novo do Gemini e, no fim, envie `/fechar`: ele devolve o card inteiro para você salvar por cima deste.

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
