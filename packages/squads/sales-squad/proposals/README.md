# proposals — Buildbox Proposal Engine v2.3

Skill de geração automática de propostas técnicas, comerciais e executivas da Buildbox para Claude Code.

## Quick Start

```bash
cd packages/skills-catalog/skills/\(sales\)/proposals/
./install.sh        # Instala globalmente — disponível em qualquer projeto
```

Depois, em qualquer pasta no Claude Code:

```bash
claude
/gerar-propostas    # Pipeline completo
```

## O que faz

Pipeline de **9 agents** que transforma um briefing de cliente em propostas PPTX completas:

```
briefing → análise → [arquiteto + produto] → atômico → content JSON → PPTX → review gate
```

### Agents de Geração (6)

- **analista-briefing** — Extrai fatos, recomenda squad
- **arquiteto-solucao** — Assessment técnico com C4, integrações, riscos
- **especialista-produto** — Outcomes, hipótese, jornada UX, MVP
- **gerador-atomico** — Documento Atômico (fonte única de verdade)
- **gerador-content-json** — Preenche tokens dos slides
- **executor-engine** — Gera PPTXs e valida

### Agents de Revisão (3)

- **revisor-coesao** — Dados consistentes entre propostas
- **revisor-estrategico** — Posicionamento vende? Outcomes ou features?
- **revisor-viabilidade** — Buildbox consegue entregar? (5 lenses arquiteturais)

## Instalação

### Default: global (recomendado)

```bash
./install.sh
```

Instala em:

| O que | Onde | Escopo |
|-------|------|--------|
| 9 agents | `~/.claude/agents/` | Qualquer projeto |
| Skill + 6 references | `~/.claude/skills/buildbox-proposals/` | Qualquer projeto |
| 4 commands | `~/.claude/commands/` | Qualquer projeto |
| Engine Python | `~/.buildbox-engine/engine/` | Compartilhado |
| Templates PPTX | `~/.buildbox-engine/templates/` | Compartilhado |
| Specs JSON | `~/.buildbox-engine/specs/` | Compartilhado |

### Alternativa: por projeto

Se quiser versionar os agents junto com um projeto específico:

```bash
./install.sh --project /caminho/do/projeto
```

Instala em `/caminho/do/projeto/.claude/` em vez de `~/.claude/`.

### Outros comandos

```bash
./install.sh --engine-only    # Só instala engine (sem agents/skills)
./install.sh --uninstall      # Remove agents, skills e commands de ~/.claude/
./install.sh --help           # Mostra todas as opções
```

## Estrutura no repositório

```
proposals/
├── SKILL.md              ← Skill principal
├── install.sh            ← Script de instalação
├── README.md
├── TESTING.md
├── agents/               ← 9 agents (Claude Code format)
│   ├── analista-briefing.md
│   ├── arquiteto-solucao.md
│   ├── especialista-produto.md
│   ├── gerador-atomico.md
│   ├── gerador-content-json.md
│   ├── executor-engine.md
│   ├── revisor-coesao.md
│   ├── revisor-estrategico.md
│   └── revisor-viabilidade.md
├── commands/             ← 4 slash commands
│   ├── gerar-propostas.md
│   ├── proposta-tecnica.md
│   ├── proposta-comercial.md
│   └── proposta-executiva.md
├── references/           ← 6 knowledge files
│   ├── squads-precos.md
│   ├── icp-posicionamento.md
│   ├── narrativa-coesao.md
│   ├── arquitetura-decisoes.md
│   ├── produto-discovery-ux.md
│   └── workflow.md
├── engine/               ← Motor Python
├── specs/                ← Mapas de tokens
├── templates/            ← Templates PPTX
└── content_examples/     ← Exemplo fictício
```

## Estrutura após instalação

```
~/.claude/                          ← Global (qualquer projeto)
├── agents/
│   ├── analista-briefing.md
│   ├── arquiteto-solucao.md
│   ├── especialista-produto.md
│   ├── gerador-atomico.md
│   ├── gerador-content-json.md
│   ├── executor-engine.md
│   ├── revisor-coesao.md
│   ├── revisor-estrategico.md
│   └── revisor-viabilidade.md
├── skills/
│   └── buildbox-proposals/
│       ├── SKILL.md
│       └── references/
│           ├── squads-precos.md
│           ├── icp-posicionamento.md
│           ├── narrativa-coesao.md
│           ├── arquitetura-decisoes.md
│           ├── produto-discovery-ux.md
│           └── workflow.md
└── commands/
    ├── gerar-propostas.md
    ├── proposta-tecnica.md
    ├── proposta-comercial.md
    └── proposta-executiva.md

~/.buildbox-engine/                 ← Engine (binários)
├── engine/*.py
├── specs/*.json
├── templates/*.pptx
└── content_examples/*.json
```

## Variáveis de ambiente

| Variável | Default | Descrição |
|----------|---------|-----------|
| `BUILDBOX_ENGINE_DIR` | `~/.buildbox-engine` | Path do engine, specs e templates |

## Dependências

- Python 3.8+
- `lxml` (instalado automaticamente pelo install.sh)

## Atualização

Para atualizar após um `git pull`:

```bash
./install.sh    # Sobrescreve os arquivos em ~/.claude/ e ~/.buildbox-engine/
```

## Compatibilidade

| Ambiente | Suporte |
|----------|---------|
| Claude Code (CLI) | ✅ Completo |
| Claude Code (VS Code) | ✅ Completo |
| Cursor / Copilot | ⚠️ Skills funcionam, agents não |
