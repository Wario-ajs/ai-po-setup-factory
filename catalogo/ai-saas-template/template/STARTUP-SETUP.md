## 9. Regras deste setup (valem sobre as seções anteriores)
1. **Sem Ficha:** antes da rodada 1, siga `.claude/skills/brainstorming/SKILL.md`.
2. **Antes do equipamento**, instale o padrão do catálogo: `python tools/equipar.py selecionar C1,C2,C3,C4,C5` (acrescente `--sem-banco`, `--sem-tela` ou `--api` conforme o caso).
3. **Equipamento:** não há teto de itens; o limite é o orçamento (`python tools/equipar.py orcamento`). Padrão até 3%, extras até 2%.
4. **Backlog:** crie as primeiras tarefas da fatia 1 com a skill `priorizar-backlog`. Linear ou Trello são opcionais.
5. **GitHub (obrigatório):** depois do passo `concluir`, siga a skill `versionar` para criar o repositório privado. Isto substitui a regra de subir só após o planejamento.
