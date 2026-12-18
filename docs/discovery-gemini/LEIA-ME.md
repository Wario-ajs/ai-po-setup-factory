# Discovery com o Gemini (v5.8) · Linear opcional

## Fontes do notebook
| Notebook | Envie | Arquivo principal |
|---|---|---|
| Hipótese de SaaS | `comum/` + os `.md` soltos de `saas/` + a `ficha.md` | `23-contexto-gemini-discovery-saas.md` |
| Ideia de jogo | `comum/` + os `.md` soltos de `games/` + a `ficha.md` | `22-contexto-gemini-discovery-games.md` |

Não envie `cards/` nem o modelo como fontes: cada card é **anexado no chat** em que será trabalhado.

## Como trabalhar
1. Copie `saas/modelo-discovery-nome-do-projeto/` (ou o de games) para onde guarda seus projetos e renomeie para `discovery-<nome>`.
2. Preencha um card, anexe a um chat novo, pesquise e envie `/fechar`.
3. Salve o card completo que o Gemini devolver por cima do original e atualize a `ficha.md`.
4. No Go (SaaS): copie a pasta para o projeto como `discovery/` e rode `/startup discovery`.

Se o Gemini não gerar arquivo para baixar, copie o bloco e salve com o mesmo nome do card.

## Cards de SaaS
| Arquivo | Para quê |
|---|---|
| `S01-problema-e-publico.md` | Problema e público |
| `S02-benchmark-de-concorrentes-e-ferramentas-similares.md` | Benchmark de concorrentes e ferramentas similares |
| `S03-features-e-escopo-do-mvp.md` | Features e escopo do MVP |
| `S04-requisitos-candidatos.md` | Requisitos candidatos |
| `S05-negocio-e-planos.md` | Negócio e planos |
| `S06-tecnico-dados-e-integracoes.md` | Técnico, dados e integrações |
| `S07-riscos-e-premissas.md` | Riscos e premissas |
| `S08-validacao-com-pessoas.md` | Validação com pessoas (opcional) |
| `S09-gate-e-handoff.md` | Gate e handoff |

## Cards de jogos
| Arquivo | Para quê |
|---|---|
| `G01-conceito-e-pilares.md` | Conceito e pilares |
| `G02-benchmark-de-referencias.md` | Benchmark de referências |
| `G03-core-loop-e-mecanicas.md` | Core loop e mecânicas |
| `G04-narrativa-e-mundo.md` | Narrativa e mundo |
| `G05-direcao-de-arte-e-audio.md` | Direção de arte e áudio |
| `G06-plataforma-e-tecnologia.md` | Plataforma e tecnologia |
| `G07-mercado-e-publico.md` | Mercado e público |
| `G08-plano-de-negocio.md` | Plano de negócio |
| `G09-escopo-equipe-e-estimativa.md` | Escopo, equipe e estimativa |
| `G10-prototipo-greybox.md` | Protótipo greybox |
| `G11-teste-com-pessoas.md` | Teste com pessoas |
| `G12-legal-e-licencas.md` | Legal e licenças |
| `G13-gate-go-no-go.md` | Gate Go/No-Go |
| `G14-handoff-para-o-template.md` | Handoff para o template |

## Manutenção
Os docs aqui são **cópias** de `05`, `06` e `07`; os cards foram gerados dos docs 11 e 19. Ao mudar um template, gere a pasta de novo. O `CONTEXTO-FRAMEWORKS.md` daqui está sem nome e empresa.
