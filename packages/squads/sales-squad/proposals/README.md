# proposals — Buildbox Proposal Engine v3.1

Squad de geração de propostas técnicas, comerciais e executivas da Buildbox para Claude Code.
Pipeline de 12 agents com assessment arquitetural e de produto em paralelo, diagramas C4 em D2, review gate com 3 revisores e resume capability entre sessões.

## Quick Start

```bash
./install.sh        # Instala globalmente — disponível em qualquer projeto
```

Depois, em qualquer pasta no Claude Code:

```bash
/gerar-propostas      # Técnica + comercial (pipeline completo)
/proposta-tecnica     # Só técnica
/proposta-comercial   # Só comercial
/proposta-executiva   # Deck executivo ~12 slides para C-levels
```

## O que faz

Transforma um briefing de cliente em propostas estruturadas com validações de qualidade em múltiplas camadas.

![Pipeline](docs/diagrams/pipeline.png)

**Saída:** artefatos em `output/{cliente_slug}/`:
- `content_{slug}_turing.json` — input para o Turing (web renderer)
- `atomico_{slug}.md` — fonte única de verdade
- `resumo_{slug}.md` — brief da oportunidade com metadados YAML
- `sprint_planning_{slug}.md` — cronograma detalhado para review
- `diagrams/` — diagramas C4 em D2/SVG/PNG + manifesto

## Interações obrigatórias com o usuário

O pipeline não roda de forma autônoma. Há 4 pontos de parada obrigatórios:

| Etapa | O que valida |
|---|---|
| ETAPA 0 | Nome do cliente e projeto |
| ETAPA 2 | Squad, Sustain, cronograma e condicionais (P1-P4) |
| ETAPA 3 | Resumo consolidado dos assessments — aprovação antes do Atômico |
| ETAPA 4 | Documento Atômico completo — sem aprovação explícita o pipeline não avança |

## Resume entre sessões

Se uma execução for interrompida, o pipeline retoma de onde parou na próxima sessão:

```bash
/gerar-propostas
# → "Encontrei execução pausada para [cliente] em phase_5. Retomar?"
```

O estado é persistido em `output/{slug}/STATE.md` e atualizado a cada fase concluída.

## Agents

![Agents](docs/diagrams/agents.png)

### Tier 1 — Geração (9)

| Agent | Responsabilidade |
|---|---|
| `analista-briefing` | Extrai análise estruturada do briefing, recomenda squad |
| `arquiteto-solucao` | Assessment técnico com 6 seções — integrações, riscos, kit de diagramas |
| `especialista-produto` | Assessment de produto com 5 seções — outcomes, hipótese, jornada UX |
| `gerador-atomico` | Integra assessments, resolve divergências, produz Documento Atômico |
| `gerador-resumo-oportunidade` | Gera `resumo_{slug}.md` com YAML frontmatter para base de conhecimento |
| `gerador-diagrama-c4` | Gera diagramas C4 em D2 com estética Buildbox (PNG transparente) |
| `gerador-sprint-cards` | Sprint planning detalhado com cards por sprint |
| `gerador-content-json` | Transforma Atômico em array de slides com 17 layouts primitivos |
| `publicador-deck` | Salva artefatos em `output/{slug}/` e finaliza STATE.md |

### Tier 2 — Revisão (3)

| Agent | Foco | Decisão |
|---|---|---|
| `revisor-coesao` | Épicos × sprints, valores numéricos, estrutura JSON | APROVADO / REVISÃO / REJEITADO |
| `revisor-estrategico` | Posicionamento, tom, outcomes (rubrica 28 pts) | ≥18 APROVADO / 12-17 AJUSTES / <12 REPOSICIONAR |
| `revisor-viabilidade` | Arquitetura, integrações, cronograma (5 lenses) | FACTÍVEL / COM RESSALVAS / RISCO ALTO |

## Estrutura do projeto

```
proposals/
├── squad.yaml              ← Manifesto Buildbox Squad (padrão reutilizável)
├── SKILL.md                ← Metadata e triggers da skill
├── install.sh              ← Script de instalação
├── agents/                 ← 12 agents (9 geração + 3 revisão)
├── tasks/                  ← 12 definições atômicas de tasks (input/output/checklist)
├── workflows/              ← Fluxos declarativos YAML com fases e checkpoints
│   ├── wf-proposta-completa.yaml
│   ├── wf-proposta-tecnica.yaml
│   ├── wf-proposta-comercial.yaml
│   └── wf-proposta-executiva.yaml
├── checklists/             ← Quality gates declarativos
│   ├── checklist-atomico.md    ← PROPOSALS-CL-001: gate antes do content JSON
│   └── output-quality.md       ← PROPOSALS-CL-002: gate final (3 revisores)
├── commands/               ← 7 slash commands (4 principais + 3 sub-commands)
├── config/
│   └── config.yaml         ← Tiers, handoffs, skip conditions, resume config
├── references/             ← 8 knowledge files (squads, preços, ICP, narrativa, D2...)
├── templates/              ← Templates reutilizáveis (golden template v2)
├── content_examples/       ← Exemplo fictício de content JSON (v5, schema v2)
└── docs/diagrams/          ← Diagramas do projeto (pipeline, agents, output)
```

### Output por execução

![Output](docs/diagrams/output-structure.png)

```
output/{cliente_slug}/
├── STATE.md                        ← Estado da execução (resume capability)
├── content_{slug}_turing.json      ← Input para o Turing
├── atomico_{slug}.md               ← Fonte única de verdade
├── resumo_{slug}.md                ← Brief da oportunidade
├── sprint_planning_{slug}.md       ← Cronograma para review
├── sprint_cards_{slug}.json        ← Sprint cards isolados
├── assessment_arquiteto_{slug}.md  ← Assessment técnico
├── assessment_produto_{slug}.md    ← Assessment de produto
└── diagrams/                       ← Diagramas C4 (D2/SVG/PNG + manifesto)
```

## Instalação

### Global (recomendado)

```bash
./install.sh
```

Instala em:

| O que | Onde |
|---|---|
| 12 agents | `~/.claude/agents/` |
| Skill + 8 references | `~/.claude/skills/buildbox-proposals/` |
| 7 commands | `~/.claude/commands/` |

### Por projeto

```bash
./install.sh --project /caminho/do/projeto
```

Instala em `/caminho/do/projeto/.claude/` em vez de `~/.claude/`.

## Padrão Buildbox Squad

Este projeto segue o padrão Buildbox Squad definido em `squad.yaml`. A estrutura é reutilizável para qualquer squad futuro:

```
{squad-name}/
├── squad.yaml          # buildbox: runtime: claude-code
├── agents/
├── tasks/
├── workflows/
├── checklists/
├── config/
└── references/
```

## Compatibilidade

| Ambiente | Suporte |
|---|---|
| Claude Code (CLI) | ✅ Completo |
| Claude Code (VS Code) | ✅ Completo |
| Cursor / Copilot | ⚠️ Skills funcionam, agents não |
