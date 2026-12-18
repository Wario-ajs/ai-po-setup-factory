#!/usr/bin/env python3
"""ai-po-setup-factory: gera os templates (genérico, games, SaaS) com os pacotes por nível.

Uso:  python build.py            # gera dist/<repo>/ para cada config/*.json
Edite só bases/<repo>/ (estrutura completa), config/<repo>.json (níveis, pontuação, IDs, textos)
e comum/ (ferramentas e arquivos gerados iguais nos três templates: PROCESSO.md, skills padrão, contexto.py).
Template novo ou novo equipamento: siga CRIAR-TEMPLATE.md (etapa "Equipar").
Nunca edite dist/ à mão: rode o build de novo.
"""
import glob
import json
import os
import re
import shutil
import sys
import zipfile

F = os.path.dirname(os.path.abspath(__file__))
NIVEIS = ["SIMPLES", "MEDIO", "COMPLEXO"]
ROT = {"SIMPLES": "🟢 SIMPLES", "MEDIO": "🟡 MÉDIO", "COMPLEXO": "🔴 COMPLEXO"}
VERSAO = "5.8"
DATA_FIXA = (2026, 1, 1, 0, 0, 0)


# ------------------------------------------------------------------ util
def ler(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def gravar(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(t.rstrip("\n") + "\n")


def zipar(origem, destino):
    """zip determinístico (ordem e datas fixas), conteúdo na raiz do zip."""
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    arquivos = []
    for d, dirs, fs in os.walk(origem):
        dirs.sort()
        for f in sorted(fs):
            arquivos.append(os.path.join(d, f))
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for a in arquivos:
            rel = os.path.relpath(a, origem).replace(os.sep, "/")
            info = zipfile.ZipInfo(rel, DATA_FIXA)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(a, "rb") as fh:
                z.writestr(info, fh.read())


def acumulado(cfg):
    """níveis cumulativos: MEDIO herda SIMPLES etc."""
    out, base = {}, []
    for n in NIVEIS:
        d = cfg["niveis"][n]
        base = base + [x for x in d["adiciona"] if x not in base]
        out[n] = {"obrigatorios": list(base), "opcionais": list(d.get("opcionais", []))}
    return out


def niveis_json(cfg):
    return {
        "tipo": cfg["tipo"], "repo": cfg["repo"], "versao_template": VERSAO,
        "niveis": acumulado(cfg),
        "limite_linhas_contexto_master": cfg["limite_linhas_contexto_master"],
        "ignorar_placeholders": cfg["ignorar_placeholders"],
        "pontuacao": cfg["pontuacao"],
        "prefixos": cfg["prefixos"],
        "ids": cfg.get("ids", {}),
        "chave_exemplo": cfg.get("chave_exemplo", "ABC-123"),
        "ficha": cfg.get("ficha", {}),
        "gate_por_ciclo": cfg.get("gate_por_ciclo", {}),
    }


def curto(path):
    return path.replace("SOURCE/", "", 1)


# ------------------------------------------------------------------ arquivos comuns gerados (comum/)
def render(modelo, vars_):
    t = ler(os.path.join(F, "comum", modelo))
    for k, v in vars_.items():
        t = t.replace("{{" + k + "}}", v)
    faltam = re.findall(r"\{\{[A-Z_]+\}\}", t)
    assert not faltam, f"{modelo}: variáveis sem valor {faltam}"
    return t


def gerados(cfg, manter):
    """Arquivos iguais nos três templates, gerados de comum/ com os dados do config.
    Não existem em bases/: são escritos em cada pacote de nível."""
    ids = cfg.get("ids", {})
    pr = cfg.get("processo", {})
    ag = cfg["pasta_agentes"]
    primeiro = next(iter(ids), "RF")
    tabela = ["| Prefixo | O que identifica | Onde fica |", "|---|---|---|"]
    for k, v in ids.items():
        tabela.append(f"| `{k}-nn` | {v['nome']} | " + ", ".join(f"`{curto(a)}`" for a in v["arquivos"]) + " |")
    pastas = sorted({curto(x).split("/")[0] + "/" for x in manter if curto(x).count("/") >= 1})
    v = {
        "REPO": cfg["repo"], "AGENTES": ag, "CHAVE": cfg.get("chave_exemplo", "ABC-123"),
        "IDS_TABELA": "\n".join(tabela), "IDS_LISTA": ", ".join(ids) or "IDs",
        "ID_EX": f"{primeiro}-04", "PRIMEIRO_TIPO": primeiro,
        "ARQ_EX": next(iter(ids.values()), {"arquivos": ["SOURCE/contexto-master.md"]})["arquivos"][0],
        "SAIDA": pr.get("saida", "`ARTEFATO/`"),
        "EXTRA_EXEC": "\n".join("- " + x for x in pr.get("extra_exec", [])),
        "REVIEW_EXTRA": "\n".join("- [ ] " + x for x in pr.get("review_extra", [])),
        "PASTAS_EPICOS": ", ".join(f"`{x}`" for x in pastas),
        "GATE_EXTRA": cfg.get("gate_extra", "núcleo preenchido"),
        "LINEAR_TIME": cfg.get("linear", {}).get("time", "a definir"),
        "LINEAR_DISC": cfg.get("linear", {}).get("discovery", "a definir"),
        "FICHA": cfg.get("ficha", {}).get("nome", "Ficha"),
    }
    skill = f"{ag}/skills/trabalhar-issue.md"
    return {
        "PROCESSO.md": render("PROCESSO.md", v),
        skill: render("trabalhar-issue.md", v),
        ".claude/skills/trabalhar-issue/SKILL.md": f"""---
name: trabalhar-issue
description: Use quando o usuário colar uma issue (Linear, Jira, GitHub, planilha ou texto) ou pedir para trabalhar uma tarefa por issue, em PLANEJAMENTO ou EXECUÇÃO.
---
Siga `{skill}` (leia `MODO.md` antes). Termine com o relatório da seção 4 da skill.
""",
        ".claude/commands/issue.md": f"""---
description: Trabalha uma issue colada (planejamento ou execução) com a skill trabalhar-issue
---
Siga `{skill}` com a issue abaixo (o estado do projeto já veio no resumo da sessão). Não acesse a ferramenta de gestão.

$ARGUMENTS
""",
        ".claude/settings.json": json.dumps(SETTINGS, ensure_ascii=False, indent=2),
        "EQUIPAMENTO.md": equipamento_md(cfg),
        ".claude/skills/revisar-entrega/SKILL.md": f"""---
name: revisar-entrega
description: Use antes de mover um rascunho de ARTEFATO/_rascunhos/ para a pasta final ou quando o usuário pedir para revisar uma entrega.
---
Siga `{ag}/skills/revisar-entrega.md`.
""",
        **skills_padrao(v),
    }


SETTINGS = {
    "hooks": {
        "SessionStart": [{"hooks": [{"type": "command", "command": 'python "$CLAUDE_PROJECT_DIR/tools/contexto.py" resumo'}]}],
        "PreToolUse": [{"matcher": "Edit|Write|MultiEdit|NotebookEdit",
                        "hooks": [{"type": "command", "command": 'python "$CLAUDE_PROJECT_DIR/tools/contexto.py" guarda'}]}],
    }
}

COMANDOS = {
    "status": ("Retoma a sessão: estado do projeto e próximo passo, gastando poucos tokens", "retomar-sessao"),
    "fechar": ("Fecha a sessão gravando a nota de passagem para a próxima", "fechar-sessao"),
    "manter-contexto": ("Analisa e enxuga o contexto do projeto (limite, duplicação, mapa)", "manter-contexto"),
    "equipar": ("Rodada de equipamento: propõe skills, plugins, MCP e hooks para este projeto", "equipar-projeto"),
}


def skills_padrao(v):
    """Skills de boas práticas iguais em todo projeto (comum/skills/*.md) + comandos curtos."""
    out = {}
    pasta = os.path.join(F, "comum", "skills")
    for f in sorted(os.listdir(pasta)):
        nome = f[:-3]
        out[f".claude/skills/{nome}/SKILL.md"] = render(os.path.join("skills", f), v)
    for cmd, (desc, skill) in COMANDOS.items():
        out[f".claude/commands/{cmd}.md"] = f"---\ndescription: {desc}\n---\nUse a skill `{skill}` (`.claude/skills/{skill}/SKILL.md`). $ARGUMENTS\n"
    return out


def equipamento_md(cfg):
    cat = cfg.get("equipamento", [])
    linhas = "\n".join(f"| {i} | {e['nome']} | {e['tipo']} | {e['para_que']} | {e['quando']} | {e['custo']} | {e['fonte']} |"
                       for i, e in enumerate(cat, 1)) or "| - | (nenhum) | | | | | |"
    pesq = "\n".join(f"- **{x['tema']}:** {x['como']}" for x in cfg.get("equipamento_pesquisar", [])) or "- (nada específico: pesquise pela stack e integrações do projeto)"
    return f"""# 🧰 EQUIPAMENTO — skills, plugins, MCP e hooks

> **Quem lê:** humanos, e o agente só quando rodar a skill `equipar-projeto` (`/equipar`).
> Três camadas: o **padrão** (vem instalado em todo projeto), o **catálogo do template** (generalista, escolhido na factory para `{cfg['repo']}`) e o **equipamento do projeto** (escolhido no startup e revisto a cada ciclo).

## 1. Padrão (já instalado)

| Item | Tipo | Para que |
|---|---|---|
| `trabalhar-issue` · `/issue` | skill + comando | Issue colada vira prompt (PLANEJAMENTO e EXECUÇÃO) |
| `retomar-sessao` · `/status` | skill + comando | Retomar o trabalho lendo só o resumo |
| `fechar-sessao` · `/fechar` | skill + comando | Nota de passagem em `ARTEFATO/_logs/sessoes.md` |
| `manter-contexto` · `/manter-contexto` | skill + comando | Enxugar o SOURCE (limite, duplicação, mapa) |
| `equipar-projeto` · `/equipar` | skill + comando | Esta rodada de equipamento |
| `revisar-entrega` | skill (ponteiro) | Checklist antes de entregar |
| Hook **SessionStart** | hook | `tools/contexto.py resumo` no início de cada sessão |
| Hook **PreToolUse** | hook | `tools/contexto.py guarda`: bloqueia edição proibida pelo modo |
| `tools/contexto.py` | CLI | `resumo`, `mapa`, `refs`, `orcamento`, `sessao` |

## 2. Catálogo do template (generalista)

Sugestões para qualquer projeto `{cfg['repo']}`. **Nada aqui vem instalado**: a rodada de equipamento escolhe o que serve.

| # | Item | Tipo | Para que | Quando | Custo de tokens / risco | Fonte |
|---|---|---|---|---|---|---|
{linhas}

> Comandos de instalação mudam: confirme sempre na fonte oficial no momento de instalar.

### Pesquisar na rodada do projeto (depende das escolhas do projeto)

{pesq}

## 3. Equipamento do projeto

Preenchido pela skill `equipar-projeto` (no startup e em cada `/equipar`).

| Data | Item | Tipo | Motivo neste projeto | Onde ficou (`.mcp.json`, `.claude/settings.json`, skill, comando) | Aprovado por |
|---|---|---|---|---|---|

**Pendências do humano** (login OAuth, chaves, reiniciar sessão):

## 4. Regras

1. Só entra o que alguém **escolheu**; cada item com motivo.
2. Prefira **CLI ou skill** a MCP quando fizerem o mesmo: cada servidor MCP carrega as definições das ferramentas em toda sessão.
3. **Sem segredos** no repositório: `.mcp.json` usa `${{VARIAVEL}}`; as variáveis vão no `.env.example`.
4. MCP que escreve em sistema real (banco, pagamento, deploy) só em leitura ou ambiente de teste.
5. Item sem uso há um ciclo sai (remova e registre aqui).
"""


def startup_ficha_md(cfg):
    fc = cfg.get("ficha") or {}
    campos = "\n".join(f"| {c['chave']} | {c['rotulo']} | {('§' + c['secao']) if c['secao'] else 'qualquer seção'} | {'**sim**' if c['bloqueia'] else 'não (vira pendência)'} |"
                        for c in fc.get("campos", []))
    mapa = "\n".join(f"| {a} | {b} |" for a, b in fc.get("source", []))
    pont = f"seção **{fc['secao_pontuacao']}** (C1 a C5)" if fc.get("secao_pontuacao") else "não há seção de pontuação: faça as perguntas do bloco C"
    dec = f"seção **{fc['secao_decisao']}**" if fc.get("secao_decisao") else "não exigida neste template"
    return f"""# 🧾 STARTUP-FICHA — iniciar o projeto a partir da {fc.get('nome', 'Ficha')}

> **Agente:** leia este arquivo **só** quando o usuário entregar uma Ficha do Discovery (`/startup ficha.md`, "startup com a ficha", arquivo anexado ou colado). Ele substitui as seções 2 e 3 do `STARTUP.md`; o resto do `STARTUP.md` continua valendo (pontuação, diagnóstico, aplicar).
> **Origem da Ficha:** {fc.get('origem', '-')}. Pontuação: {pont}. Decisão do Gate: {dec}.

## 1. Receber
1. Arquivo `.md` no disco: use o caminho. Colada no chat: grave em `ficha-discovery.md` na raiz **só depois** de dizer ao usuário que vai gravar (é o único arquivo criado antes do diagnóstico) ou peça o arquivo.
2. Ficha em Google Docs: peça o download em Markdown (Arquivo → Fazer download → Markdown).

## 1.1 Pasta de discovery (recomendado)
Em vez de um arquivo, o usuário pode entregar a **pasta** (`/startup discovery`), com `ficha.md` e `cards/*.md`.
- `python tools/startup.py ficha discovery` lista os cards e analisa a `ficha.md`.
- Os cards são **referência** para o pré-preenchimento: leia só o card ligado à seção que está preenchendo (problema, features, requisitos, técnico, riscos). A Ficha vale sobre o card em caso de conflito.
- Rode `aplicar` com `--ficha discovery`: a pasta inteira é arquivada em `ARTEFATO/_logs/discovery/arquivo/`. Depois do startup ela não é relida.

## 2. Analisar (sem ler a Ficha inteira duas vezes)
Rode `python tools/startup.py ficha <arquivo>`. A saída traz: respostas do formulário já mapeadas, pontuação e nível pela Ficha, **BLOQUEIOS**, **PENDÊNCIAS**, campos ❔ por seção e o mapa Ficha → SOURCE.
Leia a Ficha em si só para entender o conteúdo das seções que alimentam o pré-preenchimento (seção 4). Sem terminal: aplique as regras abaixo lendo a Ficha.

| Chave | Campo do startup | Onde na Ficha | Bloqueia? |
|---|---|---|---|
{campos}

**Sempre bloqueiam:** decisão do Gate diferente de Go / Go com condições; Ficha não congelada (v1.0); pontuação C1 a C5 incompleta (quando a Ficha tem a seção); nome do repositório fora da NOMENCLATURA; tipo de projeto de outro template.

## 3. Embasar e questionar (antes de começar)
1. **Há BLOQUEIO?** Pare. Mostre a lista e pergunte **só** isso, em **uma** rodada (ferramenta de perguntas com opções, quando existir). Ficha não congelada ou sem Go só segue com liberação **explícita** do humano, registrada no diagnóstico.
2. **Confira a coerência**, sem inventar: nível pela Ficha × respostas (ex.: Ficha diz "sem online" mas C3 = 2); prazo × escopo do MVP; stack/engine × plataforma; regras inegociáveis × modelo de negócio. Cada incoerência vira **uma** pergunta na mesma rodada ou uma premissa explícita no diagnóstico.
3. **Pendências** (❔, condições do Go, campos não obrigatórios vazios) não bloqueiam: entram em `pendencias-startup.md` como `a confirmar`.
4. Com os bloqueios resolvidos, siga para a **pontuação** (`STARTUP.md` §4, com os C1 a C5 da Ficha) e o **diagnóstico** (§6), acrescentando estas linhas:
```
Fonte: {fc.get('nome', 'Ficha')} <arquivo> · versão <v> · decisão <Go | Go com condições>
Nível pela Ficha: <nível> · nível calculado: <nível> · divergência: <não | sim: motivo>
Bloqueios resolvidos: <lista e como> · Liberações explícitas: <nenhuma | quais, por quem>
Pendências da Ficha (a confirmar): <n> itens
```

## 4. Agregar ao projeto (depois do "aprovado")
1. Rode `aplicar` com `--ficha <arquivo>`: a Ficha vai para `ARTEFATO/_logs/discovery/ficha.md` (com `ficha-resumo.md`) e as pendências entram em `pendencias-startup.md`. A Ficha é **histórico**, não SOURCE: o agente não a relê nas sessões seguintes.
2. **Pré-preencha** pelo mapa abaixo, um arquivo por vez, só com o que a Ficha diz (✅). Cada trecho vindo da Ficha registra a origem no `changelog-source.md` (`startup · ficha §X`). Códigos provisórios (`F-01`, `F-R01`, `M-01`) viram IDs novos do framework.

| Seção da Ficha | Arquivo do SOURCE (se existir no nível) |
|---|---|
{mapa}

3. O que a Ficha traz e o nível não tem arquivo para guardar: uma linha em `pendencias-startup.md` ("guardar no PLANEJAMENTO: ...") — não crie arquivos fora do nível.
4. Siga para a **rodada de equipamento** (`STARTUP.md` §7, passo 5) usando a stack, a plataforma e as integrações da Ficha.
"""


def validar_ids(cfg):
    """Cada tipo de ID precisa ter um modelo (linha de tabela ou título) no arquivo indicado da base."""
    base = os.path.join(F, "bases", cfg["repo"])
    todos = {x for n in cfg["niveis"].values() for x in n["adiciona"] + n.get("opcionais", [])}
    for k, v in cfg.get("ids", {}).items():
        for a in v["arquivos"]:
            assert a in todos, f"{cfg['repo']}: ids.{k} aponta para {a}, que não está em nenhum nível"
            t = ler(os.path.join(base, a))
            assert re.search(r"^(\|\s*|#{2,4}\s+)(\*\*)?" + k + r"-\d{2,4}", t, re.M), \
                f"{cfg['repo']}: {a} não tem nenhuma linha {k}-nn (coluna ID ou título)"


# ------------------------------------------------------------------ textos
def tabela_perguntas(cfg):
    rows = ["| # | Pergunta | 0 ponto | 1 ponto | 2 pontos |", "|---|---|---|---|---|"]
    for i, q in enumerate(cfg["pontuacao"]["perguntas"], 1):
        rows.append(f"| {i} | **{q['tema']}** | {q['opcoes'][0]} | {q['opcoes'][1]} | {q['opcoes'][2]} |")
    return "\n".join(rows)


def regras_pontuacao(cfg):
    pt = cfg["pontuacao"]
    fx = pt["faixas"]
    linhas = [f"| {a} a {b} | {ROT[n]} |" for n, (a, b) in fx.items()]
    pisos = [f"- Pergunta {x['pergunta']} com resposta **{x['a_partir_de']}{' ou mais' if x['a_partir_de'] < 2 else ''}**: no mínimo **{x['minimo']}** ({x['motivo']})."
             for x in pt["pisos"]]
    return ("| Pontos | Nível |\n|---|---|\n" + "\n".join(linhas) + "\n\n**Ajustes obrigatórios**\n\n" + "\n".join(pisos) +
            f"\n- Três ou mais respostas **2**: **COMPLEXO**.\n- Na dúvida entre dois níveis, fique no **menor** e promova depois (é barato; o inverso gera retrabalho).")


def matriz(niv):
    todos = sorted({x for n in NIVEIS for x in niv[n]["obrigatorios"] + niv[n]["opcionais"]})
    rows = ["| Arquivo | 🟢 Simples | 🟡 Médio | 🔴 Complexo |", "|---|:-:|:-:|:-:|"]
    for x in todos:
        m = ["✅" if x in niv[n]["obrigatorios"] else ("➖" if x in niv[n]["opcionais"] else "—") for n in NIVEIS]
        rows.append(f"| `{curto(x)}` | {' | '.join(m)} |")
    return "\n".join(rows)


def manifesto(niv):
    """lista compacta por pasta, em deltas, para o STARTUP.md."""
    def agrupar(lista):
        g = {}
        for x in lista:
            c = curto(x)
            pasta, _, arq = c.rpartition("/")
            g.setdefault(pasta or "(raiz)", []).append(arq)
        return "\n".join(f"  - `{k}/`: " + ", ".join(f"`{v}`" for v in vs) if k != "(raiz)" else "  - " + ", ".join(f"`{v}`" for v in vs)
                         for k, vs in g.items())
    out, ant = [], []
    for n in NIVEIS:
        novos = [x for x in niv[n]["obrigatorios"] if x not in ant]
        cab = f"**{ROT[n]}** — {len(niv[n]['obrigatorios'])} obrigatórios" + ("" if n == "SIMPLES" else f" (= nível anterior +)")
        out.append(cab + "\n" + agrupar(novos))
        if niv[n]["opcionais"]:
            out.append(f"  - *opcionais (vêm no pacote; o diagnóstico decide se ficam):* " + ", ".join(f"`{curto(x)}`" for x in niv[n]["opcionais"]))
        ant = niv[n]["obrigatorios"]
    return "\n\n".join(out)


def prompt_arquivo(path, inputs, instr):
    dados = "; ".join("[[" + i + "]]" for i in inputs)
    return (f"Modo PLANEJAMENTO: edite {path}. Dados: {dados}. {instr} Siga o template do arquivo, troque os exemplos pelos meus dados, "
            f"não invente (use 'a confirmar') e registre no ARTEFATO/_logs/changelog-source.md.")


def prompt_unico(cfg, niv):
    arqs = ", ".join(curto(x) for x in niv["SIMPLES"]["obrigatorios"])
    lim = cfg["limite_linhas_contexto_master"]["SIMPLES"]
    return (f"Modo PLANEJAMENTO, nível SIMPLES. O startup já pré-preencheu parte do SOURCE. Complete somente estes arquivos do SOURCE: {arqs}. "
            f"Dados: {cfg['unico_dados']}. Siga o template de cada arquivo, não invente (use 'a confirmar'), mantenha o contexto-master em até "
            f"{lim} linhas, atualize ARTEFATO/_logs/pendencias-startup.md e registre tudo em ARTEFATO/_logs/changelog-source.md.")


def controles(cfg):
    return f"""| Momento | Prompt direto |
|---|---|
| **P0 — Abrir sessão de planejamento** | /status (ou: rode python tools/contexto.py resumo). Confirme em uma linha o modo e o nível. Liste os arquivos do SOURCE que ainda têm placeholders <...> (python tools/contexto.py orcamento) e as pendências de ARTEFATO/_logs/pendencias-startup.md. Não edite nada até eu indicar o arquivo. |
| **PC — Checar consistência** | Modo PLANEJAMENTO. Leia todo o SOURCE e escreva em ARTEFATO/_rascunhos/relatorio-consistencia.md: contradições entre arquivos, lacunas, termos fora do glossário e números duplicados. Não edite o SOURCE. |
| **PG — Gate de congelamento** | Aplique o gate de congelamento do PROCESSO.md (§5) ({cfg['gate_extra']}; todo requisito com ID e `python tools/cobertura.py checar` sem erros) e responda se o SOURCE está pronto para EXECUÇÃO, listando pendências. Não altere o MODO.md. |
| **PE — Abrir sessão de execução** | /status. Confirme que o modo é EXECUCAO. Não edite nada em SOURCE. Se encontrar erro ou lacuna, crie uma proposta em ARTEFATO/_propostas-source/. Tarefa: [[tarefa]]. |
| **PI — Trabalhar uma issue** | Siga {cfg['pasta_agentes']}/skills/trabalhar-issue.md com esta issue: [[cole a issue]]. (No Claude Code: /issue + a issue.) |
| **PL — Propor issues do ciclo** | Modo PLANEJAMENTO. Leia o mapa do contexto-master e os arquivos com IDs. Proponha um épico por pasta e as sub-issues de execução (título no padrão do PROCESSO.md, Refs com IDs, objetivo, fora do escopo, critérios de aceite, como testar). Não crie nada e não edite o SOURCE; aponte IDs sem issue e itens 'a confirmar'. |
| **PM — Manter o contexto** | /manter-contexto (ou: siga .claude/skills/manter-contexto/SKILL.md). |
| **PF — Fechar a sessão** | /fechar (nota de passagem para a próxima sessão). |
| **PV — Voltar ao planejamento** | (Primeiro eu mudo MODO.md para PLANEJAMENTO.) Modo PLANEJAMENTO retomado. Motivo: [[motivo]]. Edite apenas [[arquivo(s)]] com base em [[propostas aceitas / decisão]] e registre no changelog-source. |"""


def prompts_planejamento(cfg, niv, nivel):
    existentes = set(niv[nivel]["obrigatorios"]) | set(niv[nivel]["opcionais"])
    rows = ["| # | Arquivo | Informações cruciais a fornecer | Prompt direto (copie e preencha os [[campos]]) |", "|---|---|---|---|"]
    n = 0
    for path, inputs, instr in cfg["prompts"]:
        if path in existentes:
            n += 1
            rows.append(f"| {n} | `{path}` | {'; '.join(inputs)} | {prompt_arquivo(path, inputs, instr)} |")
    if nivel == "SIMPLES":
        bloco = "### 🟢 Prompt único do nível SIMPLES\nUse este prompt primeiro; a tabela por arquivo serve para refinar um arquivo específico.\n\n> " + prompt_unico(cfg, niv)
    elif nivel == "MEDIO":
        linhas = ["| Pasta | Prompt direto |", "|---|---|"]
        for pasta, arqs, info in cfg["pastas"]:
            linhas.append(f"| `{pasta}` | Modo PLANEJAMENTO, nível MEDIO. Edite em SOURCE/{pasta}/ somente: {arqs}. Dados: {info} [[preencha com seus dados]]. "
                          f"Siga os templates, não invente (use 'a confirmar') e registre em ARTEFATO/_logs/changelog-source.md. |")
        bloco = "### 🟡 Um prompt por pasta (nível MÉDIO)\nExecute na ordem; use a tabela por arquivo para refinar.\n\n" + "\n".join(linhas)
    else:
        bloco = "### 🔴 Nível COMPLEXO\nUse a tabela por arquivo, **na ordem** (ela segue as dependências). Antes de congelar, rode **PC** e **PG**."
    return f"""# 🧩 Prompts de planejamento — nível {ROT[nivel]}

> Gerado para o nível do projeto: só aparecem os arquivos que existem no seu SOURCE. Troque os `[[campos]]` pelos seus dados.
> O startup já pré-preencheu o que você respondeu; comece pelo **P0** para ver o que falta.

## Prompts de controle

{controles(cfg)}

## Planejamento do nível

{bloco}

## Prompts por arquivo

""" + "\n".join(rows) + """

**Como usar bem**
1. Um arquivo (ou uma pasta, no MÉDIO) por vez; revise antes de seguir.
2. Dado que falta vira `a confirmar` e entra em `ARTEFATO/_logs/pendencias-startup.md`.
3. Ao final, reexecute o prompt do `contexto-master.md` para atualizar o mapa.
4. **Numere os requisitos** com IDs ({ids}) e rode `python tools/cobertura.py matriz`: cada ID precisa de uma issue antes da EXECUÇÃO (`PROCESSO.md`).
5. Trabalhando com issues? Detalhe a issue e use o prompt **PI**: a issue vira o prompt.
""".replace("{ids}", ", ".join(cfg.get("ids", {})))


def niveis_md(cfg, niv):
    c = {n: len(niv[n]["obrigatorios"]) for n in NIVEIS}
    ex = cfg["exemplos"]
    sinais = "\n".join(f"- {s}" for s in cfg["sinais"])
    lim = cfg["limite_linhas_contexto_master"]
    return f"""# 🎚️ Níveis de complexidade — `{cfg['repo']}`

> Objetivo: **agilidade e economia de tokens**. Quanto menos arquivos a IA lê e mantém, menos contexto gasto e menos retrabalho. Cada projeto usa **o menor nível que o protege de erros**. O nível é definido no **Startup building** (veja a seção 4).

## 1. Os três níveis

| | 🟢 SIMPLES | 🟡 MÉDIO | 🔴 COMPLEXO |
|---|---|---|---|
| **Exemplos** | {ex['SIMPLES']} | {ex['MEDIO']} | {ex['COMPLEXO']} |
| **Arquivos obrigatórios no SOURCE** | {c['SIMPLES']} | {c['MEDIO']} | {c['COMPLEXO']} (+ módulos opcionais) |
| **Congelamento do SOURCE** | opcional | por tag | gate completo (PC + PG), revisão humana |
| **Prompts de planejamento** | 1 prompt único | 1 por pasta | 1 por arquivo |
| **Limite do `contexto-master.md`** | {lim['SIMPLES']} linhas | {lim['MEDIO']} linhas | {lim['COMPLEXO']} linhas |

> As permissões do `MODO.md` valem **nos três níveis**: em EXECUÇÃO a IA nunca edita o SOURCE.

## 2. Pontuação (5 perguntas)

Cada resposta vale 0, 1 ou 2 pontos.

{tabela_perguntas(cfg)}

{regras_pontuacao(cfg)}

## 3. Arquivos por nível

✅ obrigatório · ➖ opcional (vem no pacote; mantenha só se usar) · — não existe neste nível

{matriz(niv)}

> Fonte: `niveis.json` (gerado pela factory). Não edite à mão.

## 4. Como o nível é definido

**Automático (recomendado): Startup building.** O template nasce em `modo: STARTUP`. Ao abrir o projeto e digitar `/startup` (Claude Code) ou "startup" (Cowork/outros agentes), o agente faz até 2 rodadas de perguntas, calcula a pontuação com `tools/startup.py pontuar`, mostra o **diagnóstico** para você aprovar, cria a estrutura do nível a partir de `niveis/<nivel>.zip`, pré-preenche o SOURCE, renomeia a pasta e entra em **PLANEJAMENTO**.

**Manual:** baixe `niveis/<nivel>.zip` do repositório do template, descompacte numa pasta com o nome do projeto (`NOMENCLATURA.md`) e preencha `projeto:` no `MODO.md`.

## 5. Prompts por nível
Os prompts do seu nível estão em `PROMPTS-PLANEJAMENTO.md` (gerado só com os arquivos que você tem).

## 6. Promoção de nível

**Quando promover**

{sinais}

**Como promover** (humano roda; baixe `niveis/complexo.zip` do template):
```
python tools/nivel.py promover --nivel MEDIO --origem complexo.zip
python tools/nivel.py promover --nivel MEDIO --origem complexo.zip --aplicar
```
1. O comando copia os arquivos que faltam e atualiza o `nivel:` do `MODO.md`.
2. Volte `modo:` para `PLANEJAMENTO` (registre o motivo no `MODO.md`).
3. Gere só os arquivos novos com os prompts do novo nível e atualize o mapa do `contexto-master.md`.
4. Rode `verificar`, congele de novo e incremente a versão do SOURCE.

## 7. Regras de economia de tokens

1. **Contexto-master curto**: respeite o limite do nível; detalhe vai nos outros arquivos.
2. **Mapa "leia quando..."**: a IA lê só o que a tarefa pede.
3. **Um arquivo por vez** em PLANEJAMENTO (no MÉDIO, uma pasta por vez).
4. **Sem duplicação**: um fato mora em um arquivo; os outros apontam para ele.
5. **Sem arquivo vazio**: módulo opcional que você não usa deve ser apagado, junto com a linha dele no mapa do `contexto-master.md`.
6. **Exemplos reais curtos** valem mais que instruções longas.
7. **Não reexplique o projeto na conversa**: melhore o SOURCE em PLANEJAMENTO e congele.
8. **Pergunte à ferramenta, não ao arquivo**: `python tools/contexto.py resumo` (estado), `mapa` (o que ler) e `refs ID` (só o trecho do ID). O hook de início de sessão já roda o `resumo`.
9. **Feche a sessão com `/fechar`**: a próxima começa pela nota de passagem, sem redescobrir o contexto.
10. **Meça**: `python tools/contexto.py orcamento` mostra os tokens por arquivo e a leitura fixa de cada sessão; rode `/manter-contexto` quando algo passar do limite.

## 8. Conformidade automática

| Comando | O que faz |
|---|---|
| `python tools/nivel.py verificar` | Confere `modo:` e `nivel:`, arquivos obrigatórios, placeholders `<...>` (erro em EXECUÇÃO, aviso em PLANEJAMENTO) e tamanho do contexto-master |
| `python tools/nivel.py proteger --base origin/main` | Se a base está em EXECUÇÃO, **bloqueia** PRs que alterem `SOURCE/`, `niveis.json` ou `tools/` |
| `python tools/cobertura.py matriz` / `checar` | IDs de requisito do SOURCE × issues: gera a matriz e acusa IDs sem issue (bloqueia no CI só em EXECUÇÃO). Veja `PROCESSO.md` |

O workflow `.github/workflows/verificar-nivel.yml` roda os três a cada push e PR. Ative **branch protection** na `main` exigindo esse check.
"""


def startup_md(cfg, niv):
    pt = cfg["pontuacao"]
    blocoC = ["| # | Pergunta | A (0) | B (1) | C (2) |", "|---|---|---|---|---|"]
    for i, q in enumerate(pt["perguntas"], 1):
        blocoC.append(f"| C{i} | {q['tema']} | {q['opcoes'][0]} | {q['opcoes'][1]} | {q['opcoes'][2]} |")
    rota = "\n".join(f"| {k} | `{v}` |" for k, v in cfg["roteamento"].items())
    tecnicas = "\n".join(f"| D{i} | {t} | {o} |" for i, (t, o) in enumerate(cfg["perguntas_tecnicas"], 1))
    extras = "\n".join(f"- {x}" for x in cfg["rodada2_extras"])
    prefill = "\n".join(f"| `{curto(x)}` | {cfg['prefill'][x]} |" for x in cfg["prefill"])
    prefixos = " · ".join(f"`{k}-` ({v})" for k, v in cfg["prefixos"].items())
    ids = ", ".join(f"`{k}-nn`" for k in cfg.get("ids", {})) or "nenhum"
    ficha = (cfg.get("ficha") or {}).get("nome", "Ficha do Discovery")
    return f"""---
tipo_template: {cfg['repo']}
versao_template: {VERSAO}
---

# 🚀 STARTUP — modo "Startup building" · `{cfg['repo']}`

> **Agente:** este é o **único** arquivo que você lê para iniciar o projeto (além de `MODO.md` e `AGENTS.md`). **Não abra `niveis/*.zip`** e não crie arquivos do SOURCE à mão: a estrutura vem pronta do pacote do nível.
> **Veio do Discovery?** Se o usuário entregou a **{ficha}** (arquivo `.md`, anexo ou texto colado), leia também **`STARTUP-FICHA.md`**: ela substitui as rodadas de perguntas (seções 2 e 3) pela análise da Ficha.

## 0. Regras do modo STARTUP
1. **Gatilho:** `MODO.md` com `modo: STARTUP`, o comando `/startup` ou o usuário escrever "startup". Com Ficha: `/startup caminho/ficha.md`.
2. Até o diagnóstico ser **aprovado**, não crie, edite, mova nem apague nada.
3. **Formulário:** use a ferramenta de perguntas com opções quando existir (até 4 perguntas por bloco); senão, numere as perguntas e peça respostas curtas.
4. **No máximo 2 rodadas** (com Ficha: **uma**, só para bloqueios). Só é bloqueante a dúvida que muda o **tipo**, a **pontuação** ou o **nome** (com Ficha, também as regras de `STARTUP-FICHA.md`). O resto vira `a confirmar` e entra nas pendências.
5. **Não invente.** Use só o que o usuário respondeu.
6. Os passos 5 e 6 precisam de terminal (Claude Code, Cowork, Codex). Sem terminal, entregue o diagnóstico e os **passos manuais** da seção 7.

## 1. Fluxo
1. Rodada 1 (seção 2) → 2. Rodada 2, se preciso (seção 3) — **ou**, com Ficha, análise e uma rodada de bloqueios (`STARTUP-FICHA.md`) → 3. Pontuação (seção 4) → 4. **Diagnóstico para aprovação** (seção 6) → 5. Aplicar estrutura (seção 7) → 6. Pré-preencher → 7. **Rodada de equipamento** → 8. Concluir → modo **PLANEJAMENTO**.

## 2. Rodada 1

**Bloco A — Tipo (opções).** Se a resposta não for deste template, **pare** e indique o template certo:

| Tipo de projeto | Template |
|---|---|
{rota}

**Bloco B — Identidade (texto curto):** B1 nome provisório · B2 objetivo em 1 a 3 frases · B3 quem usa e qual problema resolve · B4 prazo da primeira entrega.

**Bloco C — Pontuação (opções):**

""" + "\n".join(blocoC) + f"""

**Bloco D — Contexto técnico (opções + "não sei"):**

| # | Pergunta | Opções sugeridas |
|---|---|---|
{tecnicas}

## 3. Rodada 2 (só se necessário)
Pergunte apenas o que ficou bloqueante e complete o contexto base:
- Fora do escopo (até 3 itens) · regras inegociáveis (até 3) · métrica de sucesso · quem aprova as entregas
{extras}

## 4. Pontuação
Rode `python tools/startup.py pontuar C1,C2,C3,C4,C5` (ex.: `pontuar 1,2,0,1,2`) e use o `NIVEL_RECOMENDADO`. Sem terminal, aplique a tabela:

{regras_pontuacao(cfg)}

O usuário pode **sobrescrever** o nível no diagnóstico; registre o motivo.

## 5. Manifesto de níveis (arquivos do SOURCE criados pelo pacote)

{manifesto(niv)}

## 6. Diagnóstico (mensagem para aprovação)

```
🩺 DIAGNÓSTICO DO STARTUP
Projeto: <nome provisório>  →  pasta/repositório: <prefixo-nome>
Tipo: <tipo> (template {cfg['repo']})
Objetivo: <1 a 3 frases>
Usuários e problema: <resumo>
Pontuação: C1=<n> C2=<n> C3=<n> C4=<n> C5=<n>  → total <n>
Regras aplicadas: <faixa, pisos, 3×2>
Nível recomendado: <NIVEL>   (sobrescrito? <não | sim: motivo>)
Arquivos do SOURCE: <n> obrigatórios; opcionais mantidos: <lista ou nenhum>; opcionais removidos: <lista>
Contexto técnico: <respostas do bloco D>
Pré-preenchimento previsto: <arquivos da seção 7>
Premissas: <o que assumi a partir das respostas>
Pendências (a confirmar): <lista>
Responda "aprovado" ou diga o que ajustar.
```

## 7. Aplicar (somente depois de "aprovado")
1. Se for repositório git com commits, o script cria a tag `template-original`. Sem git, ele guarda o template em `.startup-backup/`.
2. Grave o diagnóstico aprovado em `diagnostico-startup.md` (na raiz).
3. Rode: `python tools/startup.py aplicar --nivel <NIVEL> --nome <prefixo-nome> [--remover caminho1,caminho2] [--ficha caminho/ficha.md]` (`--remover` só aceita opcionais do nível; `--ficha` guarda a Ficha do Discovery em `ARTEFATO/_logs/discovery/`).
4. **Pré-preencha** com as respostas, um arquivo por vez. **IDs de requisito** ({ids}): mantenha a coluna ID e o formato `TIPO-nn`; dê ID a cada item real que você preencher (próximo livre: `python tools/cobertura.py proximo TIPO`), nunca renumere. Troque `<...>` só onde houver dado; o resto fica para o planejamento e entra em `ARTEFATO/_logs/pendencias-startup.md`. Registre cada arquivo em `ARTEFATO/_logs/changelog-source.md` com origem `startup`. Respeite o limite do contexto-master do nível.

| Arquivo (se existir no nível) | O que preencher |
|---|---|
{prefill}

5. **Rodada de equipamento** (skill `.claude/skills/equipar-projeto/SKILL.md`, já extraída do pacote): com base no diagnóstico (e na Ficha, se houver), proponha até 8 itens — do catálogo de `EQUIPAMENTO.md` §2 e da pesquisa para a stack/plataforma do projeto —, cada um com motivo, custo de tokens e fonte oficial. O usuário escolhe (pode ser "nenhum"); aplique só o escolhido e registre em `EQUIPAMENTO.md` §3.
6. Rode `python tools/startup.py concluir`: apaga o script de startup e **renomeia a pasta** para o nome do projeto.
7. Mensagem final: resumo do que foi criado, pendências, equipamento instalado (e o que o humano ainda precisa fazer: login, chaves) e o **próximo prompt** (P0 de `PROMPTS-PLANEJAMENTO.md`). Avise que a sessão deve ser reaberta na pasta nova (os hooks passam a valer) e que o projeto está no **ciclo v0** (`PROCESSO.md`).

**Passos manuais (sem terminal):** descompacte `niveis/<nivel>.zip` numa pasta nova `<prefixo-nome>`; no `MODO.md` dela preencha `projeto:` e `modo: PLANEJAMENTO`; apague os opcionais não mantidos e as linhas deles no mapa do `contexto-master.md`; cole o diagnóstico em `ARTEFATO/_logs/diagnostico-startup.md`.

## 8. Nomenclatura (pasta e repositório)
Padrão `<prefixo>-<nome-curto>`: minúsculas, números e hífens, sem acento, até 40 caracteres. Prefixos deste template: {prefixos}. Exemplos: {cfg['exemplos_nome']}. O repositório no GitHub é criado só depois, já em PLANEJAMENTO, com o mesmo nome.
"""


def raiz_modo(cfg):
    return f"""---
modo: STARTUP              # STARTUP | PLANEJAMENTO | EXECUCAO
nivel: A_DEFINIR           # definido no startup
projeto: A_DEFINIR         # nome da pasta/repositório (NOMENCLATURA)
tipo: {cfg['tipo']}
---

# 🚦 MODO — template em STARTUP

Este repositório é o **template** `{cfg['repo']}`. Ele ainda não é um projeto.

| Modo | Quem faz o quê |
|---|---|
| 🚀 **STARTUP** | O agente segue `STARTUP.md`: perguntas → pontuação → **diagnóstico aprovado por humano** → estrutura do nível |
| 📝 **PLANEJAMENTO** | Começa automaticamente quando o startup é aplicado (a aprovação do diagnóstico é a autorização humana) |
| ⚙️ **EXECUÇÃO** | Só um humano muda, depois de congelar o SOURCE |

> Antes da aprovação do diagnóstico, o agente não cria, edita nem apaga nada.
"""


def raiz_agents(cfg):
    return f"""# AGENTS.md — template `{cfg['repo']}` (modo STARTUP)

1. Leia `MODO.md`. Se `modo: STARTUP`, ou se o usuário pedir "startup" ou `/startup`, siga **`STARTUP.md`** (modo *Startup building*).
2. Se o usuário entregar a Ficha do Discovery, leia também **`STARTUP-FICHA.md`**. Não leia outros arquivos nem abra `niveis/*.zip`.
3. Nada é criado, alterado ou apagado antes do usuário **aprovar o diagnóstico**.
4. Quem cria a estrutura é `tools/startup.py`; você não monta pastas à mão.
5. Nunca edite `STARTUP.md`, `MODO.md`, `AGENTS.md`, `niveis/` nem `tools/`.
"""


def raiz_readme(cfg, niv):
    c = {n: len(niv[n]["obrigatorios"]) for n in NIVEIS}
    outros = ", ".join(f"`{v}`" for k, v in cfg["roteamento"].items() if v != cfg["repo"])
    return f"""# 🧩 {cfg['repo']}

> Template para {cfg['descricao']}. Arquitetura **SOURCE / ARTEFATO**, modos **PLANEJAMENTO / EXECUÇÃO** e **3 níveis de complexidade** escolhidos automaticamente no *Startup building*.

## Como iniciar um projeto
1. No GitHub, **Use this template** → *Download ZIP* (ou clone) e abra a pasta **localmente**.
2. Abra o agente na pasta:
   - **Claude Code:** digite `/startup`
   - **Cowork / Codex / outros:** digite `startup`
3. Responda as perguntas (até 2 rodadas) **ou entregue a Ficha do Discovery** (`/startup caminho/ficha.md`): o agente valida a Ficha, pergunta só o que bloqueia e monta o diagnóstico a partir dela. **Aprove o diagnóstico.**
4. O agente cria a estrutura do nível, pré-preenche o SOURCE, faz a **rodada de equipamento** (skills, plugins, MCP para este projeto; você escolhe), renomeia a pasta (ex.: {cfg['exemplos_nome']}) e entra em **PLANEJAMENTO**.
5. Termine o planejamento e só então suba o projeto para o GitHub com o mesmo nome.
6. A partir daí o projeto evolui em **ciclos** (v0, v1...): PLANEJAMENTO → EXECUÇÃO → review humano. A gestão é humana e a IA trabalha com a **issue colada no chat** (skill `trabalhar-issue`, `/issue`). Tudo em `PROCESSO.md`, dentro do projeto.

## Níveis

| Nível | Exemplos | Arquivos no SOURCE |
|---|---|---|
| 🟢 SIMPLES | {cfg['exemplos']['SIMPLES']} | {c['SIMPLES']} |
| 🟡 MÉDIO | {cfg['exemplos']['MEDIO']} | {c['MEDIO']} |
| 🔴 COMPLEXO | {cfg['exemplos']['COMPLEXO']} | {c['COMPLEXO']} + opcionais |

## Estrutura do template
```
📦 {cfg['repo']}/
├── 📄 README.md         → este arquivo (humanos)
├── 🚀 STARTUP.md        → instruções do Startup building (o agente lê só ele)
├── 🧾 STARTUP-FICHA.md  → startup a partir da Ficha do Discovery (lido só se houver Ficha)
├── 🚦 MODO.md           → modo: STARTUP
├── 📄 AGENTS.md · CLAUDE.md · .claude/commands/startup.md
├── 📁 niveis/           → simples.zip · medio.zip · complexo.zip · niveis.json
├── 📁 tools/startup.py  → aplica o nível, renomeia a pasta, checa os pacotes
└── 📁 .github/workflows/checar-template.yml
```

## Uso manual (sem agente)
Baixe `niveis/<nivel>.zip`, descompacte numa pasta `<prefixo>-<nome>` e siga o `README.md` de dentro do pacote.

## Outros templates
{outros}

## Manutenção
Os pacotes são **gerados** pelo repositório `ai-po-setup-factory` (`python build.py`). Não edite os zips à mão; o check `checar-template` falha se pacote, `niveis.json` e `STARTUP.md` divergirem.
"""


CMD_STARTUP = """---
description: Inicia o modo Startup building (cria o projeto a partir do template)
---
Leia `STARTUP.md` e execute o modo **Startup building** a partir da seção 0, seguindo o fluxo da seção 1.
Se o argumento for (ou citar) um arquivo de Ficha ou uma pasta de discovery, leia também `STARTUP-FICHA.md` e comece por `python tools/startup.py ficha <arquivo>`.
Informações já dadas pelo usuário (se houver): $ARGUMENTS
"""

WF_TEMPLATE = """name: checar-template
on:
  push:
  pull_request:
jobs:
  checar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Pacotes x niveis.json x STARTUP.md
        run: python tools/startup.py checar
"""


# ------------------------------------------------------------------ montagem
def limpar_mapa(raiz):
    cm = os.path.join(raiz, "SOURCE", "contexto-master.md")
    linhas = ler(cm).split("\n")
    out = []
    for ln in linhas:
        m = re.match(r"^\| `([^`]+)` \|", ln)
        if m:
            alvo = os.path.join(raiz, "SOURCE", m.group(1))
            if "*" in alvo:
                alvo = os.path.dirname(alvo)
            if not os.path.exists(alvo):
                continue
        out.append(ln)
    gravar(cm, "\n".join(out))


def montar_nivel(cfg, niv, nivel, tmp):
    base = os.path.join(F, "bases", cfg["repo"])
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.copytree(base, tmp)
    manter = set(niv[nivel]["obrigatorios"]) | set(niv[nivel]["opcionais"])
    for rel, conteudo in gerados(cfg, manter).items():
        gravar(os.path.join(tmp, rel), conteudo)
    faltando = [x for x in manter if not os.path.exists(os.path.join(tmp, x))]
    assert not faltando, f"{cfg['repo']}: base sem {faltando}"
    for d, _, fs in os.walk(os.path.join(tmp, "SOURCE")):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), tmp).replace(os.sep, "/")
            if rel not in manter:
                os.remove(os.path.join(d, f))
    for d, _, _ in os.walk(os.path.join(tmp, "SOURCE"), topdown=False):
        if not os.listdir(d):
            os.rmdir(d)
    limpar_mapa(tmp)
    m = os.path.join(tmp, "MODO.md")
    gravar(m, re.sub(r"^nivel:[^\n#]*", f"nivel: {nivel}   ", ler(m), count=1, flags=re.M))
    gravar(os.path.join(tmp, "niveis.json"), json.dumps(niveis_json(cfg), ensure_ascii=False, indent=2))
    gravar(os.path.join(tmp, "NIVEIS.md"), niveis_md(cfg, niv))
    gravar(os.path.join(tmp, "PROMPTS-PLANEJAMENTO.md"), prompts_planejamento(cfg, niv, nivel))
    os.makedirs(os.path.join(tmp, "tools"), exist_ok=True)
    for ferramenta in ("nivel.py", "cobertura.py", "contexto.py"):
        shutil.copyfile(os.path.join(F, "comum", ferramenta), os.path.join(tmp, "tools", ferramenta))
    gravar(os.path.join(tmp, ".github", "workflows", "verificar-nivel.yml"), ler(os.path.join(F, "comum", "verificar-nivel.yml")))
    cat = os.path.join(F, "catalogo", cfg["repo"], "projeto")
    if os.path.isdir(cat):
        shutil.copytree(cat, tmp, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.rmtree(os.path.join(tmp, ".claude", "skills", "revisar-entrega"))  # absorvida por verificar-pronto
        extra = os.path.join(tmp, ".claude", "settings.extra.json")
        if os.path.exists(extra):  # hooks do catálogo somados aos padrão (nenhum é substituído)
            base_s = json.loads(ler(os.path.join(tmp, ".claude", "settings.json")))
            dados_extra = json.loads(ler(extra))
            for evento, lista in dados_extra.pop("hooks", {}).items():
                base_s.setdefault("hooks", {}).setdefault(evento, []).extend(lista)
            for chave, valor in dados_extra.items():  # outras chaves (ex.: statusLine) só entram se não existirem
                base_s.setdefault(chave, valor)
            gravar(os.path.join(tmp, ".claude", "settings.json"), json.dumps(base_s, ensure_ascii=False, indent=2))
            os.remove(extra)
        eq = os.path.join(tmp, "EQUIPAMENTO.md")
        linha = "| `revisar-entrega` | skill (ponteiro) | Checklist antes de entregar |"
        novas = ("| `ponytail` | skill | Código enxuto |\n| `versionar` | skill | Repositório no GitHub, commit e push |\n"
                 "| `priorizar-backlog` | skill | P.O. sobre o `BACKLOG.md` |\n"
                 "| `tools/cockpit.py` · `/cockpit` | CLI + comando | Painel local: tokens gastos, fatias, kanban e biblioteca (não gasta tokens) |\n"
                 "| `tools/overlay.py` · `/overlay` | CLI + comando | Janela sempre visível no Windows: tokens, tarefa atual, fatia e subagentes |\n"
                 "| `tools/statusline.py` | barra de status | Rodapé do Claude Code: modelo, tarefa, fatia e custo da sessão (fora do contexto) |\n"
                 "| `tools/vscode-cockpit/` · `tools/extensao.py` | extensão do VS Code | Painel do cockpit numa aba e resumo na barra de status; instale com `python tools/extensao.py instalar` |\n"
                 "| `tools/produto.py` · aba PRODUTO | CLI | Hipótese, prontidão para lançamento, burnup, tempo de ciclo, previsão, escopo e custo por entrega |\n"
                 "| Hooks de eventos | hook | `tools/eventos.py` grava skills, subagentes e ferramentas em `ARTEFATO/_logs/eventos.jsonl` |\n"
                 "| `tools/equipar.py` | CLI | Instala itens de `catalogo/` e mede o orçamento (padrão 3%, extras 2%; subagentes até 20% da fatia) |")
        gravar(eq, ler(eq).replace(linha, novas))
        sk = os.path.join(tmp, ".claude", "skills", "equipar-projeto", "SKILL.md")
        txt = ler(sk)
        assert "no máximo 8 itens" in txt
        gravar(sk, txt.replace("no máximo 8 itens", "sem teto de quantidade, dentro do orçamento (`python tools/equipar.py orcamento`: "
                               "padrão 3%, extras 2%; mostre o % de cada item e o total)") +
               "\nO catálogo local está em `catalogo/` (instale com `python tools/equipar.py adicionar <nome>`). "
               "Use Superpowers e ECC como referência para recomendar skills e agentes além dele.\n"
               "Projeto com tela: no máximo UMA skill de direção e UMA de polimento (EQUIPAMENTO.md §2); Playwright MCP só nas fatias com tela.\n")
        pr = os.path.join(tmp, "PROCESSO.md")
        gravar(pr, "> **Neste setup:** as tarefas vivem no `BACKLOG.md`, entregues em fatias, e Linear ou Trello são opcionais. "
                   "Isso vale sobre o que este documento disser sobre gestão em ferramenta externa.\n\n" + ler(pr))


def construir(cfg):
    validar_ids(cfg)
    niv = acumulado(cfg)
    dist = os.path.join(F, "dist", cfg["repo"])
    shutil.rmtree(dist, ignore_errors=True)
    os.makedirs(dist)
    tmp = os.path.join(F, "dist", "_tmp")
    for n in NIVEIS:
        montar_nivel(cfg, niv, n, tmp)
        zipar(tmp, os.path.join(dist, "niveis", n.lower() + ".zip"))
    shutil.rmtree(tmp)
    base = os.path.join(F, "bases", cfg["repo"])
    for extra in (".gitignore", ".gitattributes"):
        if os.path.exists(os.path.join(base, extra)):
            shutil.copyfile(os.path.join(base, extra), os.path.join(dist, extra))
    gravar(os.path.join(dist, "niveis", "niveis.json"), json.dumps(niveis_json(cfg), ensure_ascii=False, indent=2))
    gravar(os.path.join(dist, "STARTUP.md"), startup_md(cfg, niv))
    gravar(os.path.join(dist, "STARTUP-FICHA.md"), startup_ficha_md(cfg))
    gravar(os.path.join(dist, "MODO.md"), raiz_modo(cfg))
    gravar(os.path.join(dist, "AGENTS.md"), raiz_agents(cfg))
    gravar(os.path.join(dist, "CLAUDE.md"), "@AGENTS.md")
    gravar(os.path.join(dist, "README.md"), raiz_readme(cfg, niv))
    gravar(os.path.join(dist, ".claude", "commands", "startup.md"), CMD_STARTUP)
    gravar(os.path.join(dist, ".github", "workflows", "checar-template.yml"), WF_TEMPLATE)
    os.makedirs(os.path.join(dist, "tools"), exist_ok=True)
    shutil.copyfile(os.path.join(F, "comum", "startup.py"), os.path.join(dist, "tools", "startup.py"))
    cat = os.path.join(F, "catalogo", cfg["repo"], "template")
    if os.path.isdir(cat):
        shutil.copytree(os.path.join(cat, ".claude"), os.path.join(dist, ".claude"), dirs_exist_ok=True)
        st = os.path.join(dist, "STARTUP.md")
        gravar(st, ler(st) + "\n" + ler(os.path.join(cat, "STARTUP-SETUP.md")))
        for nome, antigo, novo in (
                ("README.md", "5. Termine o planejamento e só então suba o projeto para o GitHub com o mesmo nome.",
                 "5. Logo após o startup e o equipamento, o projeto vira um repositório privado no GitHub (skill `versionar`)."),
                ("STARTUP.md", "O repositório no GitHub é criado só depois, já em PLANEJAMENTO, com o mesmo nome.",
                 "O repositório no GitHub é obrigatório e criado logo após o equipamento (seção 9).")):
            alvo = os.path.join(dist, nome)
            t = ler(alvo)
            assert antigo in t, (nome, antigo)
            gravar(alvo, t.replace(antigo, novo))
    return niv


def main():
    for c in sorted(glob.glob(os.path.join(F, "config", "*.json"))):
        cfg = json.loads(ler(c))
        niv = construir(cfg)
        print(cfg["repo"], {n: len(niv[n]["obrigatorios"]) for n in NIVEIS})
    return 0


if __name__ == "__main__":
    sys.exit(main())
