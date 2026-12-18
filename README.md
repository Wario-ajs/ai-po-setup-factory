# Agent Setup Factory (`ai-po-setup-factory`)

> Um sistema para levar uma **hipótese de negócio** a um produto testável com agentes de IA, operado por **uma pessoa** e com atenção ao gasto de tokens.

**Estado:** setup de SaaS na versão 5.8, em fase de teste. Ainda não há resultado de produto real para reportar.

## O problema

Construir com IA ficou rápido. Decidir **o que** construir, em que ordem e quando parar continua sendo o difícil. Sem método, o agente produz muito código, o escopo cresce, o contexto se perde entre sessões e o custo aparece só no fim.

Setups prontos são fortes na execução técnica. Este projeto parte da **metodologia de produto** e usa a engenharia a serviço dela.

## Para quem

Quem trabalha sozinho e precisa fazer os papéis de P.O., P.M. e desenvolvimento: validar ideias de SaaS, automações e produtos digitais.

## O método

| Etapa | Pergunta de produto | Como o setup responde | Situação |
|---|---|---|---|
| Discovery | Que problema, de quem, e qual é a hipótese? | Cards em `.md` com um parceiro de pesquisa (Gemini) e Ficha da Hipótese, em `docs/discovery-gemini/`; sem Discovery, `brainstorming` | disponível |
| Definição | Qual o mínimo que entrega valor? Como medir? | `SOURCE/` como fonte de verdade, requisitos com ID | disponível |
| Entrega | O que vem agora? | Backlog, fatias e priorização | disponível (SaaS) |
| Medição | O que o uso mostra? | Eventos e pacote de passagem (`medir-uso`) | disponível (SaaS) |
| Lançamento | O produto merece escalar? | Métricas e gates | planejado |
| Escala | Como crescer com processo? | Setup mais robusto, com metodologias | planejado |

Quando o lançamento não atinge os critérios, há três saídas: **ajustar**, **pivotar** ou **encerrar**.

### Como o backlog funciona

- Três épicos: **Stack**, **Features** e **Interface**.
- Entrega em **fatias** que atravessam os três, para haver algo usável cedo.
- Todo item novo responde: *sem isso dá para testar a hipótese?* Se der, fica para depois.
- Ordem: crítico, fatia atual, o que destrava mais, menor esforço, sempre respeitando dependências.
- A IA sugere; a pessoa decide. Uma tarefa em andamento por vez.

## Decisões de produto

| Decisão | Alternativa descartada | Por quê | Custo assumido |
|---|---|---|---|
| Entregar em fatias | Camadas: stack, depois features, depois interface | Valida a hipótese antes do fim | Parte da base é revisitada |
| Kanban com marcos | Scrum completo | Cerimônia de time não se paga para uma pessoa | Sem cadência fixa de revisão |
| Backlog no repositório | Linear como fonte | Funciona sem conta nem integração e o agente lê barato | Sem quadro visual por padrão |
| Um agente principal | Vários subagentes em paralelo | Subagentes multiplicam o consumo | Execução menos paralela |
| Curar skills curtas | Instalar setups completos | Menos contexto fixo e regras sem conflito | Menor cobertura e manutenção própria |
| Orçamento de tokens (padrão 3%, extras 2%, subagentes 20% por fatia) | Teto por quantidade de itens | Mede o que de fato custa | Limites ainda sem calibração |
| Código enxuto (`ponytail`) | Arquitetura preparada para o futuro | O artefato precisa ser lançado e entendido | Pode exigir refatoração na escala |
| Humano aprova | Autonomia total | Prioridade e publicação são decisões de produto | Mais lento |
| Cockpit lê arquivos, o agente nunca lê o cockpit | Agente gerando relatórios de status | Visibilidade sem gastar tokens | Dados de tempo só existem a partir do uso do `backlog.py` |
| Métricas de fluxo com dados reais | Estimativa em pontos | Tempo de ciclo e vazão não dependem de chute | Previsão só depois de 10 tarefas concluídas |

## O que o setup de SaaS entrega

- Startup guiado, com três níveis de complexidade.
- Skills e subagentes instalados conforme o contexto do projeto, mais uma etapa de equipamento para recomendar extras.
- `BACKLOG.md` com priorização por dependências.
- Repositório privado no GitHub, com commit e push depois da revisão.
- Contexto econômico: o agente lê só o que a tarefa pede.
- **Cockpit** local para acompanhar produto, fluxo e custo (abaixo).

## Cockpit

Painel local que mostra o projeto do ponto de vista de P.O. e P.M.: a hipótese, o andamento das fatias, o fluxo de entrega e quanto cada entrega custa em tokens. Roda só na máquina, com Python, e **não gasta tokens**: lê os arquivos que o setup já escreve, e o agente nunca lê o painel.

> As imagens abaixo usam um projeto de exemplo com dados simulados (`saas-agenda`, uma agenda para clínicas).

### Produto: a hipótese está avançando?

![Aba Produto](docs/img/cockpit-produto.png)

- **Hipótese** e o que a fatia atual testa, com o sinal esperado.
- **Prontidão para lançamento:** checklist da passagem para o setup de lançamento.
- **Tempo até o primeiro valor** e entregas por épico, com alerta quando a base técnica avança sem feature visível.
- **Burnup** (escopo × feito): a subida do total revela escopo novo.
- **Tempo de ciclo, vazão, idade das tarefas e bloqueios**, com previsão da fatia pelo ritmo real.
- **Disciplina de escopo:** itens que entraram depois do plano, taxa de "depois" e retrabalho.
- **Custo × valor:** tokens por entrega e por fatia, reaproveitamento de cache e limites do orçamento.

### Painel: o que está acontecendo agora

![Aba Painel](docs/img/cockpit-painel.png)

Tokens gastos por tipo e por modelo, progresso por fatia e por épico, sessões, atividade recente e a nota da última sessão. O cabeçalho mostra, ao vivo, sessões ativas, subagentes rodando, skills usadas e a tarefa atual.

### Backlog e biblioteca

![Aba Backlog](docs/img/cockpit-backlog.png)

![Aba Biblioteca](docs/img/cockpit-biblioteca.png)

Kanban das tarefas por status, com filtro por épico, e a biblioteca com os documentos do projeto renderizados: `SOURCE/`, entregas e skills.

### Onde o cockpit aparece

| Onde | Como | Mostra |
|---|---|---|
| Navegador integrado do app Claude ou do VS Code | `/cockpit` no Claude Code | o painel completo |
| Extensão do VS Code | `python tools/extensao.py instalar` | o painel numa aba e um resumo na barra de status |
| Overlay do Windows | `/overlay` | janela pequena, sempre visível |
| Barra de status do Claude Code | automática | tarefa, fatia e custo da sessão no rodapé |

![Overlay do Windows](docs/img/cockpit-overlay.png)

<!-- Print do cockpit no navegador integrado do app Claude: salve como docs/img/cockpit-claude-app.png e troque este comentário por ![Cockpit no app Claude](docs/img/cockpit-claude-app.png) -->
<!-- Print da extensão no VS Code: salve como docs/img/cockpit-vscode.png e troque este comentário por ![Cockpit no VS Code](docs/img/cockpit-vscode.png) -->

As cores seguem o agente que executa o projeto: grafite com laranja no Claude, azul no Gemini, branco no ChatGPT, e outras. A detecção é automática no Claude Code; nos demais, escolha com `python tools/cockpit.py --tema gemini`.

## Como vou saber se funciona

Hipótese do próprio projeto: *com método de produto embutido, uma pessoa leva uma ideia a um produto testável com menos retrabalho e gasto previsível.*

| Sinal | Como medir | Resultado |
|---|---|---|
| Tempo do startup até a primeira fatia concluída | cockpit, aba Produto | a medir |
| Custo fixo de contexto | `/context` | a medir (estimativa em ensaio: 0,8%, sem MCPs) |
| Tokens por entrega e parte dos subagentes | cockpit, custo × valor | a medir |
| Retrabalho | cockpit, disciplina de escopo | a medir |
| Itens deixados para depois | cockpit, taxa de "depois" | a medir |

## Próximos passos

1. Testar o setup de SaaS em um produto pequeno e registrar o caso.
2. Ajustar o setup com o que o teste mostrar.
3. Criar os setups especializados de **automação de processos** e de **lançamento**.

## Experimentar

Requisitos: Python 3.10+, Git, GitHub CLI e Claude Code.

```
python build.py
```

Copie `dist/ai-saas-template/` para uma pasta nova, abra o Claude Code nela e digite `/startup`.

Detalhes de manutenção em [MANUTENCAO.md](MANUTENCAO.md).

Documentação completa (guias dos setups, Linear, Discovery e contexto): [docs/](docs/README.md).

## Créditos

Algumas skills e subagentes foram reescritos em português, de forma resumida, a partir de projetos de código aberto sob licença MIT:

- [Superpowers](https://github.com/obra/superpowers), Copyright (c) 2025 Jesse Vincent
- [ECC](https://github.com/affaan-m/ECC), Copyright (c) 2026 Affaan Mustafa
- [Ponytail](https://github.com/DietrichGebert/ponytail), Copyright (c) 2026 DietrichGebert

O método de produto, o fluxo, as ferramentas de backlog e orçamento e a estrutura da factory são deste projeto, construído com apoio de IA.
