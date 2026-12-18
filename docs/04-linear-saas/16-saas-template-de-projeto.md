# 16 · SaaS — Template de projeto

> Templates de projeto do time **SaaS** (ciclo v0 e ciclo de evolução), milestones, issues de kickoff por nível (uma por arquivo do SOURCE), documentos do projeto e update semanal.
> **Setup:** https://github.com/Wario-ajs/ai-saas-template · **Guia do setup:** [03 · ai-saas-template — Guia de uso](<LINK-LINEAR-SAAS>) · **Índice:** [00 · Templates de IA — Índice](<LINK-LINEAR-INDICE>)
> **Série:** [13 · SaaS — Processo no Linear](<LINK-LINEAR-SAAS-PROCESSO>) · [14 · SaaS — Setup do Linear](<LINK-LINEAR-SAAS-SETUP>) · [15 · SaaS — Templates de issue](<LINK-LINEAR-SAAS-ISSUES>)
> Versão do processo: **setup v5.7** (ciclo de versões, trabalho por tarefa; Linear opcional).

> **v5.7 — o Linear é opcional.** A fonte das tarefas passou a ser o `BACKLOG.md` do repositório, entregue em **fatias** com os épicos stack, features e interface, e priorizado pela skill `priorizar-backlog` (doc 03, §0.4). Use este time como **espelho**: uma issue por tarefa `TSK-nnn`, com a chave no título. A sincronização ainda é manual. O processo de ciclos e IDs abaixo continua valendo.

## 1. Como usar

1. Crie dois templates em **Settings → Templates → Project templates**: `SaaS · Ciclo v0` e `SaaS · Ciclo de evolução`.
2. Logo depois do startup, crie o projeto `{slug} · v0`. A cada review fechado, crie `{slug} · v(N+1)`.
3. Crie as issues de kickoff (seção 6 ou 7) com os templates do doc 15.
4. Documentos do projeto: **Matriz de cobertura**, **Roteiro de review** e, no fim, **Relatório de fechamento**.

## 2. Propriedades

| Propriedade | Ciclo v0 | Ciclo de evolução |
|---|---|---|
| Nome | `{slug} · v0` | `{slug} · vN` |
| Time | SaaS (`SAS`) | SaaS |
| Initiative | `{slug}` | `{slug}` |
| Status inicial | Planned | Planned |
| Labels | `fase:planejamento`, `nivel:{nivel}`, `ciclo:v0` | `fase:planejamento`, `nivel:{nivel}`, `ciclo:evolucao` |
| Líder | Líder do ciclo | Líder do ciclo |
| Datas | início do planejamento → fim do review | idem |
| Resumo | `{pitch} · build zero · review em {data}` | `{objetivo do ciclo} · review em {data}` |

**Projeto fixo** `{slug} · operação`: In Progress sempre, label `ciclo:operacao`, recebe Hotfix e suporte entre ciclos.

## 3. Descrição do projeto

### 3.1 Ciclo v0
```markdown
## Objetivo do ciclo
Entregar a versão zero de {nome}: {pitch}, validada no review contra o SOURCE.

## Estado
Fase: {planejamento / execução / review / fechado} · MODO.md: modo={…} ciclo=v0 nível={…}
SOURCE: tag `source-v0.{M}` (ao congelar) · Matriz: {link do documento}

## Repositório e sistema
https://github.com/<ORG>/{slug} · sistema: {link}

## Escopo do ciclo
Dentro: {épicos} · Fora: {próximos ciclos}

## Time
Dono: {…} · Líder: {…} · Operador do agente: {…} · Revisor: {…}

## Entregas
- [ ] SOURCE planejado e congelado (gate de cobertura)
- [ ] Sistema v0 entregue (todas as issues em Aguardando review)
- [ ] Review concluído, relatório e release `v0`
```

### 3.2 Ciclo de evolução
```markdown
## Objetivo do ciclo vN
{resultado deste ciclo}

## Entradas
Achados do review v(N-1): {n} · Propostas de SOURCE aceitas: {n} · Reprovadas: {n} · Backlog: {n}

## Mudanças no SOURCE
`source-v(N-1).M` → `source-vN.0` · arquivos e IDs: {lista} · impacto: {dados, saves, contratos}

## Regressão
IDs existentes que o review precisa reconferir: {lista}

## Entregas
- [ ] Planejar SOURCE dos arquivos afetados · gate de cobertura (IDs novos e alterados)
- [ ] Execução entregue · review concluído · release `vN`
```

## 4. Milestones

| Milestone | Termina quando | Descrição para colar |
|---|---|---|
| **1 · Planejamento** | Gate de cobertura concluído | SOURCE planejado, IDs com issue, tag `source-vN.M`, `modo: EXECUCAO`. |
| **2 · Execução** | Todas as issues em Aguardando review | Sistema construído em `ARTEFATO/`, relatórios colados, PRs mesclados. |
| **3 · Review** | Review do ciclo concluído | Todas as issues com `review:*`, achados no Triage, release `vN`, relatório. |

No 🔴 Complexo, divida **2 · Execução** em sub-milestones por grupo de épicos (ex.: 2a núcleo, 2b secundários).

## 5. Documentos do projeto

**Matriz de cobertura** — gerada por `python tools/cobertura.py matriz`. Cole o conteúdo (ou o link do arquivo no GitHub) e atualize ao fim de cada fase. Colunas: ID · Tipo · Resumo · Arquivo · Issue(s) · Status · Review.

**Roteiro de review**
```markdown
# Roteiro de review — {slug} · vN
Ambiente/build: {…} · Revisores: {…}
## Preparação
{como subir, dados/usuários de teste}
## Por épico
| Issue | ID | Passos | Esperado | Resultado (review:*) | Achado |
|---|---|---|---|---|---|
## Checklist do review
{seção 8 do doc 13}
```

**Relatório de fechamento**
```markdown
# Fechamento — {slug} · vN
SOURCE `source-vN.M` · release `vN` · data
Issues: {n} concluídas · review: {aprovadas}/{ressalvas}/{reprovadas}
Perguntas do agente: {n} · propostas de SOURCE: {n} (aceitas {n})
O que o SOURCE deixou aberto: {…}
Entradas do próximo ciclo: {…}
```

## 6. Issues de kickoff do ciclo v0

### 6.1 Fixas

| # | Template | Título | Descrição curta |
|---|---|---|---|
| K1 | Startup do projeto | `Startup: {slug} — estrutura do nível aplicada` | Registrar diagnóstico, nível, pendências do startup, Ficha do Discovery (`ARTEFATO/_logs/discovery/`) e equipamento escolhido (`EQUIPAMENTO.md`) |
| K2 | Épico de pasta (×N) | `Épico: {área} — SOURCE da pasta planejado no v0` | Um por pasta do SOURCE do nível (tabela 6.2) |
| K3 | Planejar SOURCE (×N) | `Planejar: {arquivo} — versão v0` | Uma por arquivo (tabela 6.2) |
| K4 | Gate de cobertura | `Gate: {slug} · v0 — SOURCE pronto para execução` | Fim do planejamento |
| K5 | Review do ciclo | `Review do ciclo: {slug} · v0 — validar e fechar` | Fim da execução |

As issues de **execução** nascem no fim do planejamento (prompt **PL**), já com os IDs.

### 6.2 Sub-issues "Planejar SOURCE" por nível

Legenda: 🟢🟡🔴 = existe nos três níveis · 🟡🔴 = Médio e Complexo · 🔴 = só Complexo · ⚪ = opcional (só se o diagnóstico manteve). Crie apenas as do seu nível. A coluna **Dados a trazer** vai na seção "Decisões e dados que já tenho" da issue.

| Épico (Área) | Sub-issue | Níveis | Dados a trazer | Instrução para o agente |
|---|---|---|---|---|
| Raiz do SOURCE | `Planejar: contexto-master.md — versão v0` (contexto-master.md) | 🟢🟡🔴 | nome do projeto; objetivo em 3-5 linhas; perfis de usuário e o que fazem com o resultado; 3 a 7 regras inegociáveis; módulos mantidos | Preencha todas as seções, monte o mapa 'leia quando' só com arquivos que existem e mantenha até 2 páginas. Reexecute ao final do planejamento para atualizar o mapa. |
| 00 Produto | `Planejar: visao-e-escopo.md — versão v0` (00-produto/visao-e-escopo.md) | 🟢🟡🔴 | problema; objetivo mensurável; resultado esperado; itens dentro do escopo; itens fora do escopo; premissas e restrições; métricas (hoje e meta) | Escreva de forma objetiva; o 'fora do escopo' deve ser explícito. |
| 00 Produto | `Planejar: requisitos.md — versão v0` (00-produto/requisitos.md) | 🟢🟡🔴 | funcionalidades desejadas; prioridade de cada uma; critério de aceite de cada uma; requisitos não funcionais (segurança, LGPD, desempenho) | Numere RF-xx e RNF-xx; cada requisito precisa de critério de aceite testável. |
| 02 Técnico | `Planejar: stack.md — versão v0` (02-tecnico/stack.md) | 🟢🟡🔴 | linguagem e versão; framework; banco/armazenamento; modelo de IA a usar; bibliotecas permitidas e proibidas; nomes (sem valores) das variáveis de ambiente | Justifique cada escolha em uma linha. |
| 02 Técnico | `Planejar: arquitetura.md — versão v0` (02-tecnico/arquitetura.md) | 🟢🟡🔴 | componentes e responsabilidades; integrações (sistema, tipo, autenticação); o que o agente pode e não pode fazer em cada integração; fluxo de dados; entidades principais | Inclua um diagrama Mermaid e a tabela de integrações com 'pode' e 'não pode'. |
| 02 Técnico | `Planejar: modelo-de-dados.md — versão v0` (02-tecnico/modelo-de-dados.md) | 🟢🟡🔴 | entidades principais; quais pertencem ao tenant; dados pessoais por entidade; relacionamentos; ferramenta de migração | Inclua o diagrama mermaid e os campos padrão. |
| 02 Técnico | `Planejar: autenticacao-e-permissoes.md — versão v0` (02-tecnico/autenticacao-e-permissoes.md) | 🟢🟡🔴 | provedor de autenticação; métodos de login; papéis; matriz de permissões | Monte a matriz ação x papel com ✅/⛔. |
| 03 Agentes | `Planejar: guardrails.md — versão v0` (03-agentes/guardrails.md) | 🟢🟡🔴 | ações proibidas; ações que exigem aprovação e quem aprova; ações livres; dados sensíveis e como tratá-los | Mantenha a regra de modos: SOURCE só é editável em PLANEJAMENTO. |
| 03 Agentes | `Planejar: escrever-codigo.md — versão v0` (03-agentes/skills/escrever-codigo.md) | 🟢🟡🔴 | gatilhos da tarefa; arquivos a ler antes; passo a passo preferido; entrega esperada; anti-padrões | Escreva como receita numerada e curta. |
| 03 Agentes | `Planejar: revisar-entrega.md — versão v0` (03-agentes/skills/revisar-entrega.md) | 🟢🟡🔴 | o que será auditado; fontes de verdade a conferir; formato do parecer | Mantenha a regra: quem revisa não é quem produziu e nunca marca 'aprovado'. |
| 04 Qualidade | `Planejar: definicao-de-pronto.md — versão v0` (04-qualidade/definicao-de-pronto.md) | 🟢🟡🔴 | critérios obrigatórios de entrega; critérios específicos do projeto; quem aprova cada tipo de entrega | Liste como checklist e mantenha a tabela de status. |
| 00 Produto | `Planejar: personas-e-jornadas.md — versão v0` (00-produto/personas-e-jornadas.md) | 🟡🔴 | até 3 personas com dor e sucesso; etapas da jornada até o primeiro valor; momento 'aha'; passos do onboarding | Monte a tabela de personas e a jornada com riscos de abandono. |
| 00 Produto | `Planejar: planos-e-precos.md — versão v0` (00-produto/planos-e-precos.md) | 🟡🔴 | planos com preço e limites; regras de trial; o que acontece no limite; upgrade/downgrade; inadimplência e cancelamento | Valores só neste arquivo; o que não foi decidido fica 'a confirmar'. |
| 01 Domínio | `Planejar: glossario.md — versão v0` (01-dominio/glossario.md) | 🟡🔴 | 10 a 30 termos do negócio; significado de cada termo; siglas e sinônimos; termos que se confundem | Ordene alfabeticamente e inclua a coluna 'não confundir com'. |
| 01 Domínio | `Planejar: regras-de-negocio.md — versão v0` (01-dominio/regras-de-negocio.md) | 🟡🔴 | regras em linguagem natural; exceções de cada regra; cálculos com exemplo numérico; fonte/validador de cada regra | Converta em RN-xx no formato quando/então/exceção/fonte e inclua um exemplo numérico por cálculo. |
| 02 Técnico | `Planejar: convencoes.md — versão v0` (02-tecnico/convencoes.md) | 🟡🔴 | padrão de nomes; linter/formatter; regra de tratamento de erros; política de testes; padrão de git; idioma de código e documentos | Dê um exemplo concreto por convenção. |
| 02 Técnico | `Planejar: contratos-de-api.md — versão v0` (02-tecnico/contratos-de-api.md) | 🟡🔴 | estilo de API; autenticação; endpoints principais com papel; webhooks | Use o padrão de erro do template e marque endpoints assíncronos. |
| 02 Técnico | `Planejar: multi-tenancy.md — versão v0` (02-tecnico/multi-tenancy.md) | 🟡🔴 | estratégia de isolamento; como o tenant_id chega à consulta; usuário em vários tenants | Mantenha as regras obrigatórias e o teste de isolamento. |
| 02 Técnico | `Planejar: cobranca-e-assinaturas.md — versão v0` (02-tecnico/cobranca-e-assinaturas.md) | 🟡🔴 | provedor de pagamento; métodos; estados da assinatura e acesso; webhooks tratados; nota fiscal da assinatura | Mantenha as regras de idempotência e de fonte da verdade. |
| 03 Agentes | `Planejar: implementar-endpoint.md — versão v0` (03-agentes/skills/implementar-endpoint.md) | 🟡🔴 | passos extras do projeto; testes obrigatórios adicionais | Mantenha a receita curta (até 10 passos). |
| 03 Agentes | `Planejar: criar-migracao.md — versão v0` (03-agentes/skills/criar-migracao.md) | 🟡🔴 | ferramenta de migração; regras extras do banco | Mantenha a proibição de executar em produção. |
| 04 Qualidade | `Planejar: seguranca-e-lgpd.md — versão v0` (04-qualidade/seguranca-e-lgpd.md) | 🟡🔴 | dados pessoais tratados com finalidade e base legal; retenção; canal do DPO; suboperadores | Não invente base legal; use 'a confirmar com jurídico' quando não souber. |
| 04 Qualidade | `Planejar: estrategia-de-testes.md — versão v0` (04-qualidade/estrategia-de-testes.md) | 🟡🔴 | ferramentas de teste; jornadas E2E obrigatórias; cobertura mínima | Mantenha o teste de isolamento de tenant. |
| 04 Qualidade | `Planejar: checklist-revisao.md — versão v0` (04-qualidade/checklist-revisao.md) | 🟡🔴 | itens de conteúdo; itens de forma; itens técnicos; itens próprios do projeto | Cada item deve ser verificável com sim/não. |
| 07 Operação | `Planejar: roadmap-e-releases.md — versão v0` (07-operacao/roadmap-e-releases.md) | 🟡🔴 | itens do MVP; agora/próximo/depois; releases com critério de lançamento; uso de feature flags | O MVP deve ser o mínimo para cobrar o primeiro cliente. |
| 00 Produto | `Planejar: metricas-de-produto.md — versão v0` (00-produto/metricas-de-produto.md) | 🔴 | North Star; etapas do funil e metas; eventos a medir; métricas de negócio | Use nomes de evento no padrão objeto_acao e nunca coloque dados pessoais em propriedades. |
| 02 Técnico | `Planejar: infra-e-observabilidade.md — versão v0` (02-tecnico/infra-e-observabilidade.md) | 🔴 | ambientes; fluxo de deploy e rollback; ferramentas de log, erro e uptime; backups; limite de custo | Deixe explícito que produção só recebe deploy pelo pipeline. |
| 03 Agentes | `Planejar: escrever-documento.md — versão v0` (03-agentes/skills/escrever-documento.md) | ⚪ opcional | tipos de documento; tom e estilo; estrutura padrão; regras de citação de fontes | Escreva como receita numerada e curta. |
| 07 Operação | `Planejar: suporte-e-incidentes.md — versão v0` (07-operacao/suporte-e-incidentes.md) | 🔴 | canais e horários de suporte; responsáveis por severidade; canal de comunicação com clientes | Mantenha a regra de que a IA não faz deploy em produção. |
| 01 Domínio | `Planejar: fontes-de-verdade.md — versão v0` (01-dominio/fontes-de-verdade.md) | 🔴 | fontes oficiais por assunto; link ou local de cada uma; responsável e frequência de revisão; ordem de prevalência em conflito; o que fazer se a fonte estiver indisponível | Monte a hierarquia e a tabela de fontes. |
| 05 Referências | `Planejar: template-documento.md — versão v0` (05-referencias/templates/template-documento.md) | 🔴 | seções padrão; tom; tipos de documento atendidos | Mantenha o bloco de cabeçalho de rastreabilidade. |
| 03 Agentes | `Planejar: papeis-e-fluxo.md — versão v0` (03-agentes/papeis-e-fluxo.md) | ⚪ opcional | agentes (nome, missão); entrada e saída de cada um; ordem de execução; regras de handoff; limites de autonomia | Inclua um fluxograma Mermaid; nenhum agente aprova o próprio trabalho. |
| 05 Referências | `Planejar: exemplo-documento.md — versão v0` (05-referencias/exemplos-de-saida/exemplo-documento.md) | ⚪ opcional | entrega real aprovada para usar de padrão-ouro; dados sensíveis a mascarar | Apenas formate e anonimize; não altere o conteúdo. |
| 05 Referências | `Planejar: exemplo-payload.md — versão v0` (05-referencias/schemas/exemplo-payload.md) | ⚪ opcional | campos de entrada/saída; tipos e obrigatoriedade; 1 a 2 exemplos fictícios | Gere JSON/CSV válidos com dados fictícios. |
| 05 Referências | `Planejar: template-prompt.md — versão v0` (05-referencias/templates/template-prompt.md) | ⚪ opcional | tarefas recorrentes; regras fixas de todo prompt; formato de saída padrão | Inclua um exemplo preenchido real do projeto. |
| 06 Decisões | `Planejar: ADR-001-exemplo.md — versão v0` (06-decisoes/ADR-001-exemplo.md) | ⚪ opcional | situação que exigiu decidir; decisão tomada; alternativas com prós e contras; consequências e riscos; decisores e data | Crie o arquivo a partir do ADR-000-modelo.md com o próximo número. |

> Skills (`03-agentes/skills/`) vêm prontas: só crie a issue se o time quiser ajustar a receita. A skill `trabalhar-issue` é gerada pelo setup e não se edita.

**Contagem por nível:** 🟢 11 · 🟡 25 · 🔴 30 sub-issues (+ opcionais mantidos).
No 🟢 Simples, pode juntar tudo numa issue por pasta usando o prompt único de `PROMPTS-PLANEJAMENTO.md`.

## 7. Issues de kickoff do ciclo de evolução (vN)

| # | Template | Título | Descrição curta |
|---|---|---|---|
| E1 | Épico de pasta (só as afetadas) | `Épico: {área} — mudanças do vN` | Agrupa o que muda na pasta |
| E2 | Planejar SOURCE (×N) | `Planejar: {arquivo} — {mudança}` | Uma por arquivo afetado (saída do prompt PNEXT) |
| E3 | Alteração / Bug / Feature | (vindas do Triage) | Ficam em **Planejando** até o SOURCE mudar |
| E4 | Gate de cobertura | `Gate: {slug} · vN — SOURCE pronto para execução` | IDs novos e alterados com issue |
| E5 | Review do ciclo | `Review do ciclo: {slug} · vN — validar e fechar` | Inclui regressão dos IDs existentes |

## 8. Update semanal

```markdown
## {slug} · vN — semana {n}
Saúde: 🟢 / 🟡 / 🔴 · Fase: {planejamento / execução / review} · Milestone: {…}

Planejamento: arquivos concluídos {x}/{y} · IDs sem issue {n}
Execução: concluídas {n} · aguardando review {n} · aguardando resposta {n}
Review: aprovadas {n} · ressalvas {n} · reprovadas {n}
Propostas de SOURCE acumuladas: {n}

Riscos e bloqueios: {…}
Decisões necessárias: {decisão — quem — até quando}
Próxima semana: {foco}
```

## 9. Checklist do projeto

- [ ] Projeto criado pelo template certo, com Initiative e labels
- [ ] 3 milestones
- [ ] Issues de kickoff (seção 6 ou 7) com Área e Origem
- [ ] Documento "Matriz de cobertura" criado
- [ ] Gate de cobertura e Review do ciclo criados desde o início
- [ ] Update semanal agendado
