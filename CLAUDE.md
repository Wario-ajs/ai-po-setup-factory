# ai-po-setup-factory — instruções do agente

- Criar ou reequipar template: siga `CRIAR-TEMPLATE.md` (`/criar-template`, `/equipar-template`, `/desafiar`, `/opcoes`). O estado de cada template em criação fica em `planos/<repo>.md`.
- Mudar template existente: edite `bases/`, `config/` ou `comum/` e rode `python build.py`; nunca edite `dist/`.
- Antes do plano aprovado (etapa 4), escreva só em `planos/`.
