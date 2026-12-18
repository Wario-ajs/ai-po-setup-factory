# 25 · Games — análise do framework frente ao mercado e roadmap enxuto

> Análise da `ai-game-factory` v1.0, do `ai-game-framework` e do `ai-art-pipeline` em 27/11/2026, para a premissa **qualidade com economia de tokens, em produção independente**.
> Limite desta análise: o framework foi ensaiado com scripts, mas **nenhuma build real foi produzida** com ele. Os dados de mercado vêm de páginas de terceiros, não de testes nossos.

## 1. O fluxo hoje

| Camada | Como funciona |
|---|---|
| Factory | Gera os dois templates; startup da factory com pesquisa, escolha de fluxo, `/desafiar` e `/opcoes` |
| Jogo | Ficha → build 0 → ciclos de 7 dias: abrir (metas, história, Linear) → produção → build → playtest humano → fechar; 4 subagentes |
| Arte | Direção de arte (escolha humana) → pedidos → brief → core aprovado por humano → variações → conformidade → entrega; 4 subagentes |
| Controle | SOURCE em duas camadas, hooks de proteção, revisor por etapa, scripts para o repetitivo |

## 2. Alternativas no mercado

| Fluxo | Como é | Fonte |
|---|---|---|
| **Prompt direto (vibe coding puro)** | Conversa e código, sem fonte de verdade | prática comum |
| **Claude Code Game Studios** | Template com dezenas de agentes em hierarquia de estúdio (descrito como 49 agentes e 74 skills); sem custo de tokens publicado | [explicação](https://explainx.ai/blog/claude-code-game-studios-49-agents-74-skills-template-github-trending-guide-2026) · [estimativa de terceiro](https://help.apiyi.com/en/claude-code-game-studios-49-agents-cost-en.html) |
| **BMAD Game Dev Studio** | Módulo oficial do BMad: pré-produção, design, arquitetura, produção e teste, com agentes por fase, caminho rápido para protótipo e ciclo de story com revisão | [referência](https://www.mintlify.com/bmad-code-org/BMAD-METHOD/reference/modules/game-dev-studio) · [workflows](https://game-dev-studio-docs.bmad-method.org/reference/workflows/) |
| **Agente + MCP da engine** | Um agente opera o editor (cenas, erros) | depende do servidor MCP |

## 3. Comparação

| Critério | Nosso framework | Estúdio de muitos agentes | BMAD GDS | Prompt direto |
|---|---|---|---|---|
| Padronização entre pessoas | **Alta** (comandos, estados e travas iguais) | Média | Alta | Nenhuma |
| Custo fixo de contexto | **Baixo** (medido abaixo) | Provavelmente alto (muitos papéis e skills) | Médio a alto (documentos longos) | Baixo no início, cresce sem controle |
| Retrabalho | Baixo se o SOURCE for mantido | Médio: erro passa de agente em agente | Baixo a médio | Alto |
| Velocidade até o primeiro protótipo | Média (startup, Ficha, direção) | Alta | Média; tem caminho rápido | **Muito alta** |
| Consistência de arte | **Forte**: direção escolhida, core aprovado, conformidade | Depende dos prompts | Planeja o pipeline; controle depende do time | Fraca |
| Gosto humano | **Central** (direção, core, playtest) | Secundário | Presente em portões | Total, sem registro |
| Cobertura de papéis (som, QA, marketing) | Estreita | **Ampla** | Boa | Nenhuma |
| Maturidade e comunidade | **Nova, sem uso real** | Comunidade | Comunidade maior | — |
| Facilidade de aprender | Média a baixa | Baixa | Baixa a média | Alta |

## 4. Pontos fortes
1. **O repetitivo não gasta tokens:** estado, metas, roteiro, fechamento, conformidade, paleta e Linear são scripts.
2. **Leitura pequena e previsível:** resumo no início, mapa e leitura só dos IDs.
3. **Erro barrado cedo:** núcleo congelado, revisor por etapa, build obrigatória por meta, freio de 2 tentativas.
4. **Arte coerente por construção:** nada é produzido sem direção aprovada; variações nascem de core aprovado; paleta conferida automaticamente em pixel art.
5. **História ligada à produção:** `LOR` e `PER` chegam às metas e aos pedidos de arte.
6. **Sem prisão a um orquestrador:** arquivos Markdown e scripts; outro agente lê o `AGENTS.md`.

## 5. Pontos fracos e riscos
| # | Fraqueza | Impacto | Gravidade |
|---|---|---|---|
| 1 | Nunca rodou numa build real; hooks e API do Linear sem teste em uso | Surpresas no build 0 | **Alta** |
| 2 | Não medimos tokens por build | A premissa de economia está **sem prova** | **Alta** |
| 3 | Cada subagente abre contexto próprio; revisor em toda etapa multiplica chamadas | Pode ser o maior gasto do ciclo | Alta |
| 4 | Peso de processo para uma pessoa só (2 repositórios, 13 comandos em cada, Linear, história, revisões) | Tentação de pular etapas | Alta |
| 5 | Registro de revisão é na confiança (dá para marcar `ok` sem revisar) | Trava fraca | Média |
| 6 | Entrega da arte copiada à mão entre repositórios | Erro e tempo humano | Média |
| 7 | Conformidade forte só em pixel art; 2D ilustrado e 3D conferidos pelo manifesto | Inconsistência passa | Média |
| 8 | Ferramenta de geração de imagem não vem definida; consistência depende dela e do método | Qualidade da arte incerta | Média |
| 9 | Sem teste automático de jogo (só "abre e roda") | Regressões aparecem no playtest | Média |
| 10 | Linear em mão única; Python obrigatório; Git LFS no jogo e na arte | Atrito de ambiente | Baixa |

## 6. A premissa se sustenta?

**Provavelmente sim no desenho, ainda não comprovada na prática.**

Medido no template de jogo (nível Médio, estimativa por caracteres ÷ 4):

| Item | Tokens aproximados |
|---|---|
| Leitura fixa (`AGENTS.md`, `MODO.md`, `contexto-master.md`) | 2.200 |
| Descrições de agentes, skills e comandos | 900 |
| Resumo do hook no início da sessão | 250 |
| **Fixo por sessão (só do projeto, fora o agente em si)** | **cerca de 3.300** |

- **Onde economiza:** não há releitura do projeto inteiro, e a rotina vira script.
- **Onde pode gastar:** subagentes (cada um carrega o próprio contexto), revisor repetido, sessões de arte olhando muitas imagens e conversas longas de planejamento.
- **Evidência externa é fraca e conflitante:** um [estudo sobre um sistema multiagente](https://arxiv.org/html/2601.14470v1) aponta o custo concentrado em refinamento e verificação (o que reforça vigiar o revisor); uma [medição em outro domínio](https://arxiv.org/pdf/2605.08518) não encontrou o multiagente mais caro. Nenhuma mede o nosso caso.

**Perfil em que se sai bem:** jogo pequeno ou médio, escopo com várias builds, mais de uma pessoa ou uma pessoa disciplinada, estilo de arte que precisa se manter.
**Perfil em que perde:** jam de um fim de semana ou ideia ainda sem diversão provada. Ali o prompt direto é mais barato.

## 7. Roadmap sem inflar

### Regras para não inchar
- Fixo por sessão **abaixo de 3.500 tokens** (conferir com `contexto.py orcamento`).
- Máximo de **4 subagentes por repositório**.
- Comando novo só se **substituir um passo manual**; ao adicionar um, avaliar remover outro.
- Automação preferida: **script** antes de skill, skill antes de agente, agente antes de MCP sempre ligado.
- Toda melhoria entra com a métrica que ela deve mover.

### Ordem sugerida
| Fase | Melhoria | O que move | Esforço |
|---|---|---|---|
| **0 · Agora** | Rodar o build 0 real e anotar tokens, tempo humano e travamentos | Prova a premissa | — |
| **1** | Coluna de custo por meta no `CICLO.md` (a partir do `/cost`) | Tokens por build | Pequeno |
| **1** | Revisor em duas camadas: script confere o mecânico; o modelo só entra se houver diff que pede julgamento | Tokens | Pequeno |
| **1** | Perfil **jam**: sem Linear, sem história formal, direção de arte de 1 opção mais placeholder, revisão só no fechamento | Velocidade | Pequeno |
| **2** | `ciclo.py importar`: copia a entrega da arte, roda conformidade e marca pedidos | Tempo humano | Pequeno |
| **2** | `revisao` gravada pela saída do próprio revisor | Confiança na trava | Médio |
| **2** | Captura de tela automática da build para o playtest e o revisor | Qualidade | Médio |
| **3** | Conformidade para spritesheet e glTF | Qualidade da arte | Médio |
| **3** | Ler o status do Linear de volta | Tempo humano | Médio |

### O que não recomendo adicionar
- Mais papéis de agente (QA, marketing, produtor sênior) antes de medir o custo dos atuais.
- Orquestrador que encadeia etapas sozinho: remove os portões humanos que são o diferencial.
- MCPs ligados por padrão no template.
- Mais documentos obrigatórios no SOURCE.

## 8. Como saber se está funcionando (3 primeiras builds)
| Métrica | Como medir | Sinal bom |
|---|---|---|
| Tokens por meta concluída | `/cost` anotado | cai ou fica estável |
| Metas reprovadas por entendimento errado | playtest | no máximo 1 por build |
| Tempo humano em gestão × em jogar e criar | anotação simples | gestão abaixo de 20% |
| Assets refeitos por estilo | revisões da arte | cai depois da direção aprovada |
| Etapas puladas | marcos e revisões | nenhuma; se houver, enxugar o processo |
