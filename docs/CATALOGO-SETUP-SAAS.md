# Catálogo do setup SaaS (aprovado)

> 08/12/2026. Implementado na v5.0 (`01-frameworks/ai-saas-template-v5.2.zip`). Na implementação, `trabalhar-issue`, `retomar-sessao` e `fechar-sessao` mantiveram os nomes atuais (sem virar `trabalhar-tarefa` e `sessao`). Ainda não testado numa sessão real do Claude Code.

## Regras

- Este catálogo é o **ponto de partida**: o setup já nasce equipado. A **etapa de equipamento continua** e recomenda mais itens a partir do contexto do startup.
- O limite é o **orçamento de tokens** (seção 6), não a quantidade de itens.
- Itens são **reescritos curtos** dentro do setup, sem instalar plugins completos.
- Superpowers, ECC e Ponytail são MIT: o que for adaptado leva aviso de copyright, origem e versão.
- Um agente principal. Subagente só para revisão independente.
- Depois do startup e do equipamento, o projeto **vira obrigatoriamente um repositório no GitHub**.

## 1. Base (todo projeto)

| Skill | Para quê | Origem |
|---|---|---|
| `ponytail` | Código enxuto: a solução mais simples que funciona, sem abstração não pedida | Ponytail (DietrichGebert) |
| `versionar` | Cria o repositório (privado por padrão); commit e push depois da revisão aprovada; checa segredos antes | nova |
| `priorizar-backlog` | P.O.: classifica, ordena por dependência e sugere a próxima tarefa | nova |
| `trabalhar-tarefa` | Executa uma tarefa do backlog | atual `trabalhar-issue` |
| `sessao` | Retomar e fechar sessão | junta `retomar-sessao` e `fechar-sessao` |
| `manter-contexto` | Manter o SOURCE enxuto | atual |
| `equipar-projeto` | Aplicar o catálogo e recomendar extras | atual |
| `brainstorming` | **Só quando não há Ficha do Discovery:** chega à hipótese, ao público e ao mínimo de valor antes do startup | Superpowers `brainstorming` |

O enxuto do `ponytail` não dispensa segurança, validação de dados, tratamento de erro nem testes das regras de negócio.

## 2. Skills do projeto (pelo contexto do startup)

| Skill | Entra quando | Referência |
|---|---|---|
| `planejar-fatia` | sempre | Superpowers `writing-plans` |
| `testar-antes` | sempre, em regra de negócio | Superpowers `test-driven-development` |
| `depurar` | sempre | Superpowers `systematic-debugging` |
| `verificar-pronto` | sempre (absorve `revisar-entrega`) | Superpowers `verification-before-completion` |
| `dados` | há banco de dados | ECC `postgres-patterns`, `database-migrations` |
| `seguranca-lgpd` | Dados ≥ 1 ou Contas ≥ 1 | ECC `security-review`; LGPD é nossa |
| `cobranca` | Clientes e receita ≥ 1 | nossa |
| `api` | Integrações ≥ 1 ou API própria | ECC `api-design` |
| `interface` | produto com tela | ECC `frontend-patterns`, `accessibility` |
| `design-system` | produto com tela | tokens e componentes base (v5.1) |
| `componentes` | produto com tela | estrutura, estado, formulários e dados (v5.1) |
| `acessibilidade` | produto com tela | teclado, leitor de tela, contraste (v5.1) |
| `desempenho-web` | produto com tela | carregamento e interação (v5.1) |
| `testes-interface` | produto com tela | fluxos principais e Playwright (v5.1) |
| `publicar` | na primeira fatia que vai ao ar | ECC `deployment-patterns` |
| `medir-uso` | antes de passar ao lançamento | nossa |

Os números são a resposta da pontuação do startup (0, 1 ou 2). Sem Ficha, valem as respostas do formulário.

## 3. Subagentes

| Subagente | Entra quando | Roda | Modelo | Referência |
|---|---|---|---|---|
| `revisor` | sempre | ao fechar cada fatia | intermediário | ECC `code-reviewer` |
| `revisor-seguranca` | Dados = 2, Contas = 2 ou há cobrança | em fatias com login, dados ou pagamento | forte | ECC `security-reviewer` |

## 4. MCPs (nenhum por padrão)

| MCP | Entra quando | Cuidado |
|---|---|---|
| Playwright | fluxo de tela para testar | desligar depois |
| Banco (Postgres/Supabase) | schema complexo | somente leitura, ambiente de desenvolvimento |
| Provedor de cobrança | fatia de pagamento | somente chaves de teste |
| Observabilidade (ex.: Sentry) | produto no ar | somente leitura |

Linear e Trello são espelhos opcionais do backlog e podem usar script em vez de MCP.

## 5. Etapa de equipamento (além do catálogo)

1. Lê o contexto do startup: Ficha ou formulário, nível, stack e integrações.
2. Recomenda skills, agentes e MCPs extras, confirmando cada um na fonte oficial.
3. Mostra por item: para quê, quando roda, custo fixo estimado e o total acumulado em %.
4. Você escolhe. Só entra o aprovado.
5. A cada fatia, sugere remover o que não foi usado.

## 6. Orçamento de tokens

Percentuais iniciais, a calibrar no primeiro projeto real. Referência: janela de contexto de 200 mil tokens.

| Medida | O que conta | Meta | Acima disso |
|---|---|---|---|
| Fixo do setup padrão | instruções, descrições de skills e agentes | até **3%** (6 mil) | enxugar |
| Fixo dos extras | itens do equipamento, incluindo MCPs | até **2%** (4 mil) | trocar um item por outro |
| Fixo total | padrão + extras | até **5%** (10 mil) | só com sua aprovação |
| Subagentes | parte dos tokens gastos em cada fatia | até **20%** | revisar frequência ou modelo |

O custo fixo é medido com `/context`; antes de instalar, é estimado pelo tamanho do texto.

## 7. Ficou de fora do padrão

| Item | Motivo |
|---|---|
| Superpowers `subagent-driven-development`, `dispatching-parallel-agents` | gasto alto de tokens |
| Superpowers `using-git-worktrees` | uma tarefa por vez |
| ECC `planner`, `architect` | o agente principal e o SOURCE cobrem |
| ECC `e2e-runner`, `tdd-guide` | viram skill ou MCP |

## 8. Economia de design (v5.2)

Produto com tela: **uma** skill de direção e **uma** de polimento, escolhidas na etapa de equipamento (candidatos em `EQUIPAMENTO.md` §2); polimento **uma vez** ao fechar a fatia; capturas de tela só do fluxo principal; Playwright MCP só nas fatias com tela; medição com `python tools/equipar.py medir <etiqueta> [tokens do /context]`, gravada em `ARTEFATO/_logs/custo.md`.
