# S05 · Negócio e planos

> **Título:** [Negócio] {hipótese}: como cobra, planos e preço
> **Status:** a fazer · **Hipótese/projeto:** <nome provisório> · **Data:** <AAAA-MM-DD>
> **Destino na Ficha:** Seção F
> **Timebox (dias):** 2
> **Atenção:** Valores definitivos de preço só entram no SOURCE em `planos-e-precos.md`. Aqui são estimativas.
> Preencha o que está entre `< >`, anexe este arquivo a um chat novo do Gemini e, no fim, envie `/fechar`: ele devolve o card inteiro para você salvar por cima deste.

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
