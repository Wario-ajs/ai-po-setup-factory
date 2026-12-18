# G06 · Plataforma e tecnologia

> **Título:** Plataforma: <nome provisório> — qual engine e onde lançar primeiro?
> **Status:** a fazer · **Hipótese/projeto:** <nome provisório> · **Data:** <AAAA-MM-DD>
> **Timebox (dias):** 4
> Preencha o que está entre `< >`, anexe este arquivo a um chat novo do Gemini e, no fim, envie `/fechar`: ele devolve o card inteiro para você salvar por cima deste.

## Pergunta
Quais plataformas, qual engine e quais requisitos técnicos (incluindo online) o jogo precisa?

## Por que importa
Engine e plataforma definem custo, prazo, distribuição e o nível do template.

## Hipótese
<Godot 4 em PC primeiro, depois web, porque ...>

## Método
- [ ] Listar plataformas candidatas e escolher a primeira
- [ ] Comparar 2 a 3 engines nos critérios abaixo
- [ ] Requisitos técnicos: online, save, mobile, performance
- [ ] Riscos técnicos e como reduzi-los (spike se necessário)

| Critério | Engine A | Engine B | Engine C |
|---|---|---|---|
| Experiência da equipe | | | |
| Plataformas suportadas | | | |
| Custo e licença | | | |
| Suporte a vibe coding (IA gera código bem?) | | | |
| Multiplayer / rede | | | |
| Tamanho da comunidade | | | |

## Prompt para o Gemini
> Compare as engines <lista, ex.: Godot, Unity, Unreal, GameMaker> para um jogo <gênero> em <plataformas>: licença e custos (link da página oficial), exportação para as plataformas, curva de aprendizado, comunidade e exemplos de jogos parecidos. Liste os requisitos de publicação das lojas alvo. Recomende 2 opções com prós e contras; a decisão é nossa.

## Timebox
<2 a 4 dias>

## Saída esperada
Documento "Plataforma e tecnologia" com a recomendação e um **ADR** (decisão, alternativas, consequências).

## Critério de decisão
Validada se a engine escolhida entrega o loop (protótipo ou spike) na plataforma alvo.

## Destino na Ficha
Seções F e L (respostas D1, D2 e pontuação C3).

## Resultado
<Validada / Invalidada / Inconclusiva / Pivô>

## Fontes
- <documentação, preços e termos de licença com data de consulta>

+++ Pesquisa do Gemini
(cole aqui o resultado bruto do chat da issue, com os links)
+++
