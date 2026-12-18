# Discovery · <nome provisório>

1. Copie esta pasta e renomeie para `discovery-<nome>`.
2. Em `cards/` estão os cards iniciais; copie outros de `../cards/` quando precisar.
3. Para cada card: preencha os `< >`, anexe ao Gemini (um chat por card), e no fim envie `/fechar`. Salve o card devolvido **por cima** do original e copie a seção para a `ficha.md`.
4. `ficha.md` é o resumo das decisões; os cards são a evidência.
5. Depois do **Go**: copie a pasta para dentro do projeto com o nome `discovery/`, congele a Ficha (v1.0) e rode `/startup discovery`. O setup lê a `ficha.md`, usa os cards como referência no pré-preenchimento e arquiva tudo em `ARTEFATO/_logs/discovery/`.

Os cards iniciais são os da trilha rápida (problema, features e MVP, técnico, Gate).
