# 14 · SaaS — Setup do Linear

> Passo a passo para criar o time **SaaS** com statuses, labels, labels de projeto, templates e views. Faça uma vez.
> **Setup:** https://github.com/Wario-ajs/ai-saas-template · **Guia do setup:** [03 · ai-saas-template — Guia de uso](<LINK-LINEAR-SAAS>) · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
> **Série:** [13 · SaaS — Processo no Linear](<LINK-LINEAR-SAAS-PROCESSO>) · [15 · SaaS — Templates de issue](<LINK-LINEAR-SAAS-ISSUES>) · [16 · SaaS — Template de projeto](<LINK-LINEAR-SAAS-PROJETO>)
> Versão do processo: **setup v5.7** (ciclo de versões, trabalho por tarefa; Linear opcional).

> **v5.7 — o Linear é opcional.** A fonte das tarefas passou a ser o `BACKLOG.md` do repositório, entregue em **fatias** com os épicos stack, features e interface, e priorizado pela skill `priorizar-backlog` (doc 03, §0.4). Use este time como **espelho**: uma issue por tarefa `TSK-nnn`, com a chave no título. A sincronização ainda é manual. O processo de ciclos e IDs abaixo continua valendo.

## 1. Time

1. **Settings → Teams → Create team** · Nome `SaaS` · Identificador `SAS`.
2. Configurações:

| Configuração | Valor | Por quê |
|---|---|---|
| Triage | **Ligado** | Achados de review, propostas e pedidos chegam por aqui |
| Cycles | Desligado | O ritmo é o ciclo do setup (um projeto por versão) |
| Estimates | Ligado, Fibonacci (1, 2, 3, 5, 8) | Issue acima de 8 deve ser dividida |
| Sub-issues | Ligado | Épico por pasta, sub-issue por arquivo ou ID |
| GitHub | **Ligado** | Branch `feat/SAS-123-slug` vincula a issue ao PR |
| Status padrão | Triage | Tudo passa por triagem |
| Auto-close | Backlog parado 90 dias | Evita acúmulo |
| Auto-archive | 6 meses após fechar | Views limpas |

> Um único time para todos os produtos SaaS. O produto é separado pela **Initiative** (ou label de projeto `produto:<slug>`).

## 2. Statuses de issue (11)

Apague os padrões e crie, nesta ordem:

| # | Nome | Categoria | Cor | Quando |
|---|---|---|---|---|
| 1 | Triage | Triage | Cinza | Novo, não avaliado |
| 2 | Backlog | Backlog | Cinza | Aprovado, fora do ciclo |
| 3 | Planejando | Unstarted | Azul claro | Detalhando a issue ou aguardando o SOURCE |
| 4 | Pronta | Unstarted | Azul | Cumpre o contrato; pode colar no agente |
| 5 | Em execução | Started | Amarelo | Agente ou pessoa trabalhando |
| 6 | Aguardando resposta | Started | Rosa | Pergunta que depende de alguém |
| 7 | Aguardando review | Started | Laranja | Relatório colado; falta validar |
| 8 | Em review | Started | Roxo | Pessoa validando |
| 9 | Concluída | Completed | Verde | Validada com label `review:*` |
| 10 | Cancelada | Canceled | Cinza escuro | Fora do escopo |
| 11 | Duplicate | Canceled | Cinza escuro | Já existe (status do sistema do Linear: não dá para criar nem renomear) |

Reprovada **não** é status: é a label `review:reprovada` + volta ao **Triage**.

## 3. Labels de issue (41)

Crie como labels **do time** `SAS`, em grupos (label-pai primeiro).

### 3.1 `Tipo` (1 por issue)
| Label | Uso |
|---|---|
| Épico | Uma pasta do SOURCE (issue-pai) |
| Startup | Aplicar o setup e o nível (v0) |
| Planejar SOURCE | Detalhar ou corrigir um arquivo do SOURCE |
| Feature | Construir algo que o SOURCE descreve |
| Alteração | Mudar algo existente (SOURCE ajustado antes) |
| Bug | O artefato não faz o que o SOURCE diz |
| Técnico | Melhoria interna sem mudar comportamento |
| Spike | Investigação com prazo; resultado vira ADR |
| Proposta de SOURCE | Mudança desejada no SOURCE (agente ou review) |
| Feedback de review | Achado rápido no review |
| Review do ciclo | Roteiro e fechamento do ciclo |
| Gate | Gate de cobertura / abertura de ciclo |
| Hotfix | Bug em produção com impacto em clientes |

### 3.2 `Área` (1 por issue; espelha as pastas do SOURCE)
| Label | Pasta do SOURCE | Assunto |
|---|---|---|
| 00 Produto | `00-produto/` | visão, requisitos, personas, planos, métricas |
| 01 Domínio | `01-dominio/` | glossário, regras de negócio, fontes de verdade |
| 02 Técnico | `02-tecnico/` | stack, arquitetura, dados, API, tenant, auth, cobrança, infra |
| 03 Agentes | `03-agentes/` | guardrails, papéis, skills |
| 04 Qualidade | `04-qualidade/` | pronto, checklist, segurança e LGPD, testes |
| 05 Referências | `05-referencias/` | exemplos, schemas, modelos |
| 06 Decisões | `06-decisoes/` | ADRs |
| 07 Operação | `07-operacao/` | roadmap e releases, suporte e incidentes |
| ARTEFATO e build | `ARTEFATO/` | Itens só de entrega (pipeline, empacotamento, publicação) |

### 3.3 `Origem` (1 por issue)
| Label | Uso |
|---|---|
| Startup | Pré-preenchimento ou pendência do startup |
| Planejamento | Surgiu ao planejar o SOURCE |
| Agente | Pergunta ou sugestão do agente |
| Review | Achado do review |
| Cliente | Pedido ou chamado de cliente |

### 3.4 `Review` (aplicada ao validar)
| Label | Cor | Significado |
|---|---|---|
| review:aprovada | Verde | Atende ao SOURCE |
| review:ressalvas | Amarelo | Atende; gerou issues derivadas |
| review:reprovada | Vermelho | Não atende; volta ao Triage |

### 3.5 `Risco` (revisão reforçada)
| Label | Quando |
|---|---|
| risco:dados-de-cliente | Lê, grava ou apaga dados de clientes |
| risco:cobrança | Planos, preços, cobrança, impostos |
| risco:autenticação | Login, sessão, papéis, permissões |
| risco:schema | Altera tabelas ou migrações |
| risco:contrato-de-api | Altera endpoint ou webhook usado por terceiros |
| risco:breaking-change | Quebra compatibilidade |

### 3.6 `Flags`
| Label | Uso |
|---|---|
| pronta-para-agente | Passou no checklist "Pronta"; pode colar no agente |
| precisa-decisor | Aguarda decisão de pessoa |
| bloqueado | Não avança (motivo no comentário) |
| sem-id | Issue sem ID do SOURCE (origem justificada) |
| ai-assistida | Texto da issue escrito pela IA; revisar antes de usar |

**Regras:** toda issue tem 1 Tipo, 1 Área e 1 Origem. `review:*` só ao validar. `risco:*` sempre que o impacto existir.

## 4. Projetos

### 4.1 Status de projeto
| Status | Fase do ciclo |
|---|---|
| Backlog | Ciclo futuro, sem início |
| Planned | **PLANEJAMENTO** |
| In Progress | **EXECUÇÃO** e **REVIEW** (a label de fase diz qual) |
| Completed | Ciclo fechado (release `vN`) |
| Canceled | Ciclo abandonado |

### 4.2 Labels de projeto
| Grupo | Labels |
|---|---|
| Fase | `fase:planejamento` · `fase:execucao` · `fase:review` · `fase:fechado` |
| Nível | `nivel:simples` · `nivel:medio` · `nivel:complexo` |
| Ciclo | `ciclo:v0` (build zero) · `ciclo:evolucao` · `ciclo:operacao` |
| Produto | `produto:<slug>` (só sem Initiatives) |

## 5. Templates

- **Issues:** os 14 templates do doc 15 em **Settings → Teams → SaaS → Templates**.
- **Projetos:** `SaaS · Ciclo v0` e `SaaS · Ciclo de evolução` (doc 16) em **Settings → Templates → Project templates**.
- O conector do Linear não cria templates: copie pela interface. Labels, statuses de projeto e issues podem ser criados pelo conector, se preferir.

## 6. Views

| View | Filtro | Para quem |
|---|---|---|
| Triage | Status = Triage | Triagem |
| Planejamento do ciclo | Tipo = Planejar SOURCE, projeto atual, status ≠ Concluída | Quem planeja |
| Fila do agente | Status = Pronta + `pronta-para-agente` | Quem opera o agente |
| Em andamento | Em execução, Aguardando resposta | Líder |
| Fila de review | Aguardando review, Em review | Revisor |
| Sem resultado de review | Concluída sem label `review:*` | Corrigir esquecimentos |
| Propostas de SOURCE | Tipo = Proposta de SOURCE, status ≠ Concluída | Próximo planejamento |
| Riscos | Grupo Risco, status ≠ Concluída | Revisão reforçada |
| Bloqueadas | `bloqueado` ou `precisa-decisor` | Líder |
| Sem ID | `sem-id` | Evitar escopo escondido |

## 7. Papéis

| Papel | Responsabilidade |
|---|---|
| Dono do produto | Aprova o SOURCE, decide propostas e fecha ciclos |
| Líder do ciclo | Projeto, gate de cobertura, triagem, updates |
| Operador do agente | Cola issues no agente, cola relatórios, abre PRs |
| Revisor | Valida no review (nunca quem implementou) |
| Responsável pelo repositório | `MODO.md`, `ciclo:`, tags, releases, branch protection |

Uma pessoa pode ter vários papéis, menos revisar o próprio trabalho.

## 8. Checklist de setup
- [ ] Time `SAS` com as configurações da seção 1 e GitHub ligado
- [ ] 11 statuses na ordem; Triage como padrão
- [ ] 41 labels em 6 grupos
- [ ] Labels de projeto (Fase, Nível, Ciclo)
- [ ] Templates de issue e os 2 templates de projeto
- [ ] 10 views fixadas
- [ ] Papéis definidos
- [ ] Projeto de teste criado pelo template e apagado
- [ ] Placeholders `<LINK-LINEAR-...>` e `<ORG>` trocados
