# 26 · Antes do build 0 — tudo que é obrigatório

> O mesmo conteúdo vem em `ANTES-DE-COMECAR.md` dentro de cada template. Parte 1: jogo. Parte 2: arte.

# Parte 1 · Jogo (`ai-game-framework`)

> Tudo que é **obrigatório** e o que é **preenchido à mão** antes de rodar o projeto. Faça na ordem. Itens opcionais estão marcados.

## Ordem
`1 máquina` → `2 Linear` → `3 repositórios` → `4 Ficha` → `5 startup` → `6 preencher o SOURCE do build 0` → `7 rodar o build 0`

## 1. Máquina (cada pessoa, uma vez)

| Item | Obrigatório? | Como instalar | Como conferir (terminal) |
|---|---|---|---|
| **Python 3.10 ou mais novo** | **Sim** (ferramentas e hooks) | python.org; marque **Add python.exe to PATH**. No Windows, o atalho da Microsoft Store **não serve** (Configurações → Aplicativos → Aliases de execução: desligue `python.exe` e `python3.exe`) | `python --version` |
| **Git** | **Sim** | git-scm.com | `git --version` |
| **Git LFS** | **Sim** (imagens, áudio, modelos) | vem no Git para Windows; rode uma vez `git lfs install` | `git lfs version` |
| **Claude Code** | **Sim** | extensão do VS Code ou terminal, com a conta logada | abrir numa pasta e digitar `/` |
| **Engine do jogo (linha de comando)** | **Sim** para produzir | a engine da Ficha (§F). Deixe o executável no PATH ou defina `GODOT_PATH` / `UNITY_PATH` | `godot --version` (Godot) |
| Node.js | Só para jogo web ou MCP que peça | nodejs.org | `node --version` |
| `LINEAR_API_KEY` | Opcional (sem ela, o Linear é por CSV) | seção 2 | `python tools/linear.py teste` |

Se o seu comando for `py` ou `python3`, troque `python` em `.claude/settings.json` depois do startup (senão os hooks não rodam).

## 2. Linear (opcional, recomendado)
1. Monte o time **`GAM`** com os status e labels do doc **06** (nomes **exatos**).
2. Crie a sua chave: Linear → Settings → Account → Security & access → **API keys**.
3. Defina no sistema (PowerShell), feche **todo** o VS Code e abra de novo:
   ```
   setx LINEAR_API_KEY "cole-a-chave-aqui"
   setx LINEAR_TEAM_KEY "GAM"
   ```
   `LINEAR_TEAM_KEY` só é necessária se o time não for `GAM`. **Nunca** cole a chave no chat nem em arquivo do repositório.

## 3. Repositórios
1. No GitHub, abra o `ai-game-framework` → **Use this template** → repositório privado `game-<nome>` (ou `jam-<nome>`).
2. `git clone` do repositório novo (com o Git LFS instalado).
3. Se houver produção de arte, faça o mesmo com o `ai-art-pipeline` → `art-<nome>` (veja o `ANTES-DE-COMECAR.md` dele).

## 4. Ficha de Início (do Discovery)
Baixe em Markdown (Google Docs → Arquivo → Fazer download → Markdown), nomeie `ficha.md` e copie para a pasta do jogo. **Não renomeie os campos.**

**Sem isto o startup para e pergunta:**

| Onde | O que precisa estar | Detalhe |
|---|---|---|
| Cabeçalho | `Status da ficha: Congelada v1.0` | só isso, sem as outras opções separadas por `/` |
| §A | Tipo de projeto, Nome provisório, Nome do repositório, Pitch em 1 frase | nome: `game-` ou `jam-`, minúsculas, sem acento, até 40 caracteres |
| §F | Engine e versão | não pode estar marcada ❔ |
| §L | C1 a C5 preenchidos com 0, 1 ou 2 | define o nível |
| §N | Decisão: `Go` ou `Go com condições` | só a escolhida |

**Não bloqueia, mas faz muita falta:**

| Onde | Para quê |
|---|---|
| §C Loop de 30 segundos e Ação principal | viram as **metas do build 0** (sem isso saem metas genéricas) |
| §D Premissa, mundo, personagens | primeira versão da **história** |
| §B Jogos de referência · §E Direção visual, paleta, resolução, contagem de assets | **direção de arte** e lista de assets |
| §I Escopo e prazo · §M Regras para o agente | escopo do MVP e guardrails |

Conferência opcional antes do startup: `python tools/startup.py ficha ficha.md` (mostra bloqueios e pendências).

## 5. Startup
1. Abra o Claude Code na pasta e digite `/startup ficha.md`.
2. **Você faz:** responde os bloqueios, lê o diagnóstico e responde **"aprovado"**, escolhe o equipamento (pode ser "nenhum").
3. Ao final a pasta é renomeada. Com o VS Code aberto o Windows pode recusar: feche o VS Code e renomeie à mão (o comando aparece na mensagem).
4. Abra o Claude Code na pasta nova. Se pedir para confiar na pasta ou nos hooks, leia e aceite.
5. Confira: o início da sessão mostra o resumo (modo `PLANEJAMENTO`, ciclo `build-0`). Se não aparecer, o Python não está no PATH.

## 6. Preencher à mão antes de produzir (build 0)

**Obrigatórios no build 0** (sem `<...>`; o que não souber, escreva `a confirmar`). Peça ao agente um arquivo por vez (prompts no `GUIA-DA-ARQUITETURA-GAMES.md`) e revise.

| Arquivo (`SOURCE/`) | O que precisa dizer para o greybox |
|---|---|
| `contexto-master.md` | jogo em poucas linhas, pilares, engine, regras inegociáveis |
| `00-conceito/game-concept.md` | fantasia, diferencial, referências, escopo-alvo |
| `01-design/core-loop.md` | loop de 30 segundos |
| `01-design/mecanicas.md` | só as mecânicas do greybox (`MEC-nn`) |
| `03-tecnico/engine-e-stack.md` | engine e versão exata |
| `03-tecnico/arquitetura-de-codigo.md` | pastas e sistemas do greybox |
| `03-tecnico/mapa-cenas-nodos.md` | cenas do greybox |
| `03-tecnico/contrato-de-eventos.md` | eventos entre os sistemas (`EVT-nn`) |
| `05-agentes/guardrails.md` | o que o agente não faz e o que exige sua aprovação |

Os demais arquivos do seu nível (história, qualidade, escopo, cabeçalho `responsavel:` das skills...) **só avisam** no build 0 e passam a **bloquear a partir do build 1**.

**Também à mão:**
- `MODO.md`: preencha `alterado_por` e a linha do histórico.
- `03-tecnico/pipeline-de-build.md` (se existir no nível): o comando headless exato da sua engine.
- `ARTEFATO/_logs/pendencias-startup.md`: leia e decida o que bloqueia.

## 7. Rodar o build 0

| # | Você faz | Conferência |
|---|---|---|
| 1 | `/ciclo-abrir 0` (o ciclo já tem metas: o agente revisa, sincroniza o Linear e chama o revisor) | metas fazem sentido |
| 2 | `python tools/nivel.py verificar` (com o modo ainda em PLANEJAMENTO, tudo aparece como aviso) | nenhum `<...>` nos 9 obrigatórios |
| 3 | Commit; mude `modo: EXECUCAO` no `MODO.md` | `verificar` sem `ERRO` |
| 4 | `/meta M0-01`, depois `M0-02` e `M0-03` | build roda ao fim de cada uma |
| 5 | `/build` → `/playtest` (jogue e responda) | decisão em cada meta |
| 6 | `/ciclo-fechar`; `git tag build-0` | fechamento sem pendências |
| 7 | Mude `ciclo: build-1` e `modo: PLANEJAMENTO` | próximo ciclo |

**Anote** tokens (`/cost`), tempo seu e onde travou.

## Checklist final
- [ ] `python --version`, `git lfs version` e a engine respondem no terminal
- [ ] Time `GAM` montado e `linear.py teste` ok (se usar Linear)
- [ ] `ficha.md` congelada, com Go, §A, §F e §L completos
- [ ] Startup concluído e resumo aparecendo no início da sessão
- [ ] 9 arquivos obrigatórios do build 0 preenchidos
- [ ] Revisão de abertura registrada e `modo: EXECUCAO`

## Se der errado
| Sintoma | Causa provável | Solução |
|---|---|---|
| "Python não foi encontrado" | atalho da Microsoft Store | instale do python.org e desligue o alias |
| Resumo não aparece na sessão | Python fora do PATH ou comando diferente | ajuste `.claude/settings.json` |
| Startup bloqueia a Ficha | campo renomeado, não congelada, sem Go | corrija a Ficha e rode de novo |
| `linear.py`: time não encontrado ou status faltando | chave do time ou nomes diferentes | confira o doc 06 |
| Imagens aparecem como texto de poucas linhas | Git LFS não instalado antes do clone | `git lfs install` e `git lfs pull` |
| CI falha no build 1 | arquivos que eram só aviso no build 0 | preencha-os na abertura do build 1 |

---

# Parte 2 · Arte (`ai-art-pipeline`)

> O que é obrigatório e preenchido à mão antes de produzir arte. Os programas básicos são os mesmos do jogo.

## 1. Máquina
| Item | Obrigatório? | Conferência |
|---|---|---|
| Python 3.10+ no PATH (não o atalho da Microsoft Store) | **Sim** | `python --version` |
| Git e Git LFS (`git lfs install` antes do clone) | **Sim** | `git lfs version` |
| Claude Code | **Sim** | — |
| Ferramentas de arte do fluxo (gerador de imagem com IA, Aseprite, Krita, Blender...) com conta e licença de **uso comercial** | **Sim** antes da etapa 3 da direção | amostra gerada |
| Chaves das ferramentas | Se a ferramenta exigir | variáveis de ambiente, nunca no repositório |
| `LINEAR_API_KEY` | Opcional | `setx LINEAR_API_KEY "..."` e reabrir o VS Code |

## 2. Repositório e Ficha
1. **Use this template** no `ai-art-pipeline` → repositório **privado** `art-<nome>` → clone.
2. Copie a mesma `ficha.md` do jogo. O startup bloqueia só se faltarem **Nome provisório** (§A) e **Direção visual** (§E). Ajudam muito: jogos de referência (§B), paleta, resolução, quem produz, contagem e licenças (§E, §K).

## 3. Separe à mão antes do startup
- [ ] Imagens de referência (Pinterest, capturas, paletas) com o **link de origem** anotado
- [ ] Decisão: tipo de arte (**pixel art 2D**, **2D ilustrado** ou **3D**), que define o fluxo de produção
- [ ] Quem é o **diretor de arte** (quem escolhe o estilo e aprova os cores)
- [ ] Nome do repositório do jogo

## 4. Startup
`/startup ficha.md` → responda → "aprovado" → escolha o equipamento (ferramentas) → reabra na pasta `art-<nome>`.

## 5. Direção de arte (obrigatória antes de qualquer pedido)
| # | Você faz | Comando |
|---|---|---|
| 1 | Coloca as imagens em `ARTEFATO/direcao/referencias/<categoria>/` e preenche `referencias.csv` (fonte, o que pegar, o que evitar) | `/direcao` |
| 2 | Revisa o moodbook (precisa de paleta P1 com HEX) | `/direcao` |
| 3 | Confirma o teste de cada ferramenta | `/direcao` |
| 4 | Avalia 2 ou 3 opções (personagem, cenário e item) | `/direcao` |
| 5 | **Escolhe** (só você) | `python tools/direcao.py escolher A --por "seu nome"` |

Linear (opcional): `python tools/direcao.py linear`.

## 6. Preencher antes de mudar para EXECUÇÃO
Sem `<...>` em todos os arquivos obrigatórios do seu nível. Principais: `contexto-master.md`, `00-direcao/art-bible.md` (paleta e regras `EST`), `01-pipeline/convencoes-de-assets.md` (categorias `CAT`), `01-pipeline/fluxo-de-producao.md` (deixe só o fluxo usado), `01-pipeline/contrato-com-o-jogo.md` (repositório do jogo), `02-agentes/guardrails.md`, `04-qualidade/definicao-de-pronto.md`.
Também: licença das bases no `ARTEFATO/producao/manifesto-de-assets.csv` (nascem `a confirmar`).

Depois: `python tools/nivel.py verificar` sem `ERRO`, `python tools/direcao.py exigir` ok, mude `modo: EXECUCAO` e use `/pedidos`.
