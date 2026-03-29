---
name: buildbox-proposals
description: >
  Motor de propostas Buildbox v3.1. Pipeline de 10 agents (7 geração + 3 revisão)
  com arquiteto de soluções e especialista de produto em paralelo.
  Gera propostas técnicas, comerciais e executivas automatizadas como JSON para o Turing.
  Triggers: "proposta", "briefing", "squad", "sprint", "gerar proposta",
  "proposta técnica", "proposta comercial", "BX Accelerate", "Sustain".
allowed-tools: Read, Bash, Glob, Grep
---

# Buildbox Proposal Engine v3.1

Motor de geração automática de propostas com pipeline de 10 agents, assessment arquitetural, visão de produto e review gate. Output: `content_json` para o Turing (web renderer interno).

## Instalação

```bash
./install.sh    # Instala globalmente em ~/.claude/ (disponível em qualquer projeto)
```

Isso cria:
- `~/.claude/agents/` — 10 agents
- `~/.claude/skills/buildbox-proposals/` — Skill + 6 references
- `~/.claude/commands/` — 4 slash commands

## Pipeline

```
                    ┌─ arquiteto-solucao ────┐
analista-briefing ──┤     (paralelo)          ├── gerador-atomico → gerador-resumo → gerador-content-json
                    └─ especialista-produto ──┘                                              ↓
                                                       revisor-coesao + revisor-estrategico + revisor-viabilidade
                                                                                             ↓
                                                                                    publicador-deck
                                                                               output/{cliente_slug}/
```

## Commands

| Comando | O que faz |
|---------|-----------|
| `/gerar-propostas` | Pipeline completo (10 agents) |
| `/proposta-tecnica` | Só técnica |
| `/proposta-comercial` | Só comercial + tom por decisor |
| `/proposta-executiva` | Deck ~12 slides para C-levels |

## Agents (10)

### Geração (7)

| Agent | Papel |
|-------|-------|
| `analista-briefing` | Extrai fatos do briefing, recomenda squad |
| `arquiteto-solucao` | Assessment técnico: integrações, riscos, diagramas |
| `especialista-produto` | Assessment de produto: outcomes, hipótese, jornada UX, MVP |
| `gerador-atomico` | Fonte única de verdade (enriquecido por ambos assessments) |
| `gerador-resumo-oportunidade` | `resumo_{CLIENTE}.md` com YAML frontmatter para base de conhecimento |
| `gerador-content-json` | Array de slides com 8 layouts para o Turing |
| `publicador-deck` | Salva artefatos em `output/{cliente_slug}/` |

### Revisão (3)

| Agent | Pergunta central |
|-------|-------------------|
| `revisor-coesao` | JSON estruturado? Épicos consistentes? Valores corretos? |
| `revisor-estrategico` | Posicionamento vende? Outcomes ou features? (rubrica 28 pts) |
| `revisor-viabilidade` | Buildbox consegue entregar? (5 lenses) |

## Output

Cada proposta gera 3 arquivos em `output/{cliente_slug}/`:

| Arquivo | Descrição |
|---------|-----------|
| `content_{slug}_turing.json` | Input para o Turing (array de slides com layouts) |
| `atomico_{slug}.md` | Documento Atômico — fonte única de verdade |
| `resumo_{slug}.md` | Brief da oportunidade com YAML frontmatter |

## References

| Arquivo | Conteúdo |
|---------|----------|
| `references/squads-precos.md` | Planos, preços, composições |
| `references/icp-posicionamento.md` | ICP, posicionamento, tom |
| `references/narrativa-coesao.md` | Arco narrativo, 7 regras coesão |
| `references/arquitetura-decisoes.md` | Princípios, lenses, anti-padrões |
| `references/produto-discovery-ux.md` | Produto, discovery, MVP, jornada, UX |
| `references/workflow.md` | Pipeline, erros comuns, checklist |
