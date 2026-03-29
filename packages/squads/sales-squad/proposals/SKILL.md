---
name: buildbox-proposals
description: >
  Motor de propostas Buildbox v2.3. Pipeline de 9 agents (6 geração + 3 revisão)
  com arquiteto de soluções e especialista de produto em paralelo.
  Gera propostas técnicas, comerciais e executivas automatizadas.
  Triggers: "proposta", "briefing", "squad", "sprint", "gerar proposta",
  "proposta técnica", "proposta comercial", "BX Accelerate", "Sustain".
allowed-tools: Read, Bash, Glob, Grep
---

# Buildbox Proposal Engine v2.3

Motor de geração automática de propostas com pipeline de 9 agents, assessment arquitetural, visão de produto e review gate.

## Instalação

```bash
./install.sh    # Instala globalmente em ~/.claude/ (disponível em qualquer projeto)
```

Isso cria:
- `~/.claude/agents/` — 9 agents
- `~/.claude/skills/buildbox-proposals/` — Skill + 6 references
- `~/.claude/commands/` — 4 slash commands
- `~/.buildbox-engine/` — Engine Python, templates PPTX, specs

## Pipeline

```
                    ┌─ arquiteto-solucao ──┐
analista-briefing ──┤     (paralelo)       ├── gerador-atomico → content-json → engine
                    └─ especialista-produto┘                                      ↓
                                                    revisor-coesao + revisor-estrategico + revisor-viabilidade
```

## Commands

| Comando | O que faz |
|---------|-----------|
| `/gerar-propostas` | Pipeline completo (9 agents) |
| `/proposta-tecnica` | Só técnica |
| `/proposta-comercial` | Só comercial + tom por decisor |
| `/proposta-executiva` | Deck ~12 slides para C-levels |

## Agents (9)

### Geração (6)

| Agent | Papel |
|-------|-------|
| `analista-briefing` | Extrai fatos do briefing, recomenda squad |
| `arquiteto-solucao` | Assessment técnico: C4, integrações, riscos, diagramas |
| `especialista-produto` | Assessment de produto: outcomes, hipótese, jornada UX, MVP |
| `gerador-atomico` | Fonte única de verdade (enriquecido por ambos assessments) |
| `gerador-content-json` | Preenche tokens dos slides |
| `executor-engine` | Gera PPTXs e valida output |

### Revisão (3)

| Agent | Pergunta central |
|-------|-------------------|
| `revisor-coesao` | Dados consistentes entre propostas? |
| `revisor-estrategico` | Posicionamento vende? Outcomes ou features? |
| `revisor-viabilidade` | Buildbox consegue entregar? (5 lenses) |

## References

| Arquivo | Conteúdo |
|---------|----------|
| `references/squads-precos.md` | Planos, preços, composições |
| `references/icp-posicionamento.md` | ICP, posicionamento, tom |
| `references/narrativa-coesao.md` | Arco narrativo, 7 regras coesão |
| `references/arquitetura-decisoes.md` | Princípios, lenses, anti-padrões, C4 |
| `references/produto-discovery-ux.md` | Produto, discovery, MVP, jornada, UX |
| `references/workflow.md` | Pipeline, erros comuns, checklist |

## Engine

Instalado em `~/.buildbox-engine/`. Customizável via variável:

```bash
export BUILDBOX_ENGINE_DIR=/outro/caminho
```
