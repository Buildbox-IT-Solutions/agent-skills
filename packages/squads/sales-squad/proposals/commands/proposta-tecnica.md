---
name: proposta-tecnica
description: Gera apenas a proposta técnica da Buildbox. Pipeline com agents de geração + review gate + publicador.
---

# /proposta-tecnica — Orquestrador (só técnica)

Gera apenas a proposta técnica seguindo o pipeline completo com review gate e salvamento dos arquivos de output.

**Atalho:** Se já existem `content_{CLIENTE}_turing.json` e `atomico_{CLIENTE}.md` aprovados, pule direto para ETAPA 6 (review gate).

### Sub-comandos

Cada etapa pode ser executada isoladamente via sub-comando:

| Comando | ETAPA | O que faz | Output |
|---------|-------|-----------|--------|
| `/proposta-tecnica:assessment` | 3 | Assessments arquitetural + produto | 2 markdowns |
| `/proposta-tecnica:diagrama` | 3b | Diagramas C4 em D2 | PNG transparente + SVG + manifesto |
| `/proposta-tecnica:sprint-cards` | 5 (parcial) | Sprint cards isolados | JSON + markdown |

## Pipeline

```
ETAPA 0 → Perguntas iniciais (nome do cliente/projeto)
ETAPA 1 → analista-briefing          → Análise
ETAPA 2 → Perguntas de confirmação (P1-P4, sem pergunta de tipo)
ETAPA 3  → arquiteto-solucao + especialista-produto (paralelo, se aplicável)
           → PERSISTIR: assessment_arquitetural_{slug}.md + assessment_produto_{slug}.md
ETAPA 3b → gerador-diagrama-c4       → Diagramas C4 (output/{slug}/diagrams/)
ETAPA 4  → gerador-atomico            → Atômico (usuário aprova)
ETAPA 4b → gerador-resumo-oportunidade → resumo_{CLIENTE}.md
ETAPA 5  → gerador-content-json       → content_{CLIENTE}_turing.json (tipo=tecnica)
ETAPA 5b → gerador-sprint-cards      → sprint_planning_{slug}.md (review do cronograma)
ETAPA 6  → REVIEW GATE (3 revisores em paralelo)
         ├─ revisor-coesao
         ├─ revisor-estrategico
         └─ revisor-viabilidade
ETAPA 7 → publicador-deck            → output/{cliente_slug}/
ETAPA 8 → Entrega com caminhos dos arquivos
```

### Perguntas iniciais (ETAPA 0)

**P0. Cliente e projeto**
> "Qual o nome do cliente e do projeto? (usado como slug para a pasta de output)"

**Após receber o slug**, verifique se existe `output/{slug}/STATE.md` com `status: in_progress`:

```
SE output/{slug}/STATE.md existe E status != "completed":
  → Informar: "Encontrei uma execução pausada para [cliente] em [current_phase]. Deseja retomar de onde parou ou iniciar do zero?"
  → SE retomar: carregar outputs disponíveis e pular fases já marcadas [x]
  → SE iniciar do zero: prosseguir normalmente

SE não existe: criar STATE.md com status: in_progress, command: /proposta-tecnica
```

Atualizar STATE.md ao concluir cada fase: marcar `[x]`, atualizar `current_phase`, registrar outputs.

**P1. Squad Value Stream** — confirmar ou ajustar
**P2. Sustain** — confirmar ou escolher
**P3. Cronograma** — confirmar ou ajustar
**P4. Condicionais** — compromisso, experiência prévia, exibir investimento

### Persistência dos Assessments (ETAPA 3)

Ao concluir os assessments, **salvar os markdowns em disco** antes de passar para o Atômico:
- `output/{slug}/assessment_arquitetural_{slug}.md`
- `output/{slug}/assessment_produto_{slug}.md`

Isso permite review posterior e reuso sem reexecutar o pipeline. O sub-comando `/proposta-tecnica:assessment` executa apenas esta etapa.

### Diagramas C4 (ETAPA 3b)

Após os assessments (ETAPA 3), invocar o agente `gerador-diagrama-c4`:
- Lê o assessment arquitetural e extrai atores, camadas, integrações, fluxos
- Gera código D2 para cada diagrama do kit (enxuto/intermediário/robusto)
- Renderiza: D2 → SVG → fundo transparente → PNG (via d2 + rsvg-convert)
- Salva `.d2`, `.svg`, `.png` em `output/{slug}/diagrams/`
- Gera `diagrams_manifest.json` consumido pelo `gerador-content-json` na ETAPA 5

Se não há assessment arquitetural, pular esta etapa.

O sub-comando `/proposta-tecnica:diagrama` executa apenas esta etapa de forma isolada.

### Sprint Planning (ETAPA 5b)

Após gerar o content JSON, invocar o `gerador-sprint-cards` para produzir o markdown de sprint planning:
- Extrai os sprint cards já gerados no content JSON
- Gera `output/{slug}/sprint_planning_{slug}.md` para review humano do cronograma
- Gera `output/{slug}/sprint_cards_{slug}.json` como fragmento isolado dos cards

O sub-comando `/proposta-tecnica:sprint-cards` executa apenas esta etapa de forma isolada.

### Diferenças do `/gerar-propostas`

1. Tipo fixo em "tecnica" — não há pergunta de tipo
2. `gerador-content-json` recebe `tipo = tecnica`
3. `revisor-coesao` valida apenas o JSON técnico (sem cruzar com comercial)
4. `revisor-estrategico` avalia com peso normal (sem reforço executivo)

### Atalho com content JSON existente

Se o usuário informar que já tem JSON aprovado:
1. Confirme que o arquivo existe e que `"type"` = `"tecnica"`
2. Confirme o `cliente_slug` para montar o caminho de output
3. Pule direto para ETAPA 6 (review gate → publicador)

### Entrega

```
✅ Proposta técnica gerada

Cliente: [CLIENTE] / [PROJETO]
Squad: [plano] — [composição]
Duração: [N] meses | [X] sprints

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️ ([score]/28)
Viabilidade: ✅/⚠️

--- Arquivos salvos ---
output/{slug}/content_{slug}_turing.json          ← content JSON para o Turing
output/{slug}/atomico_{slug}.md                    ← Documento Atômico
output/{slug}/resumo_{slug}.md                     ← resumo de oportunidade
output/{slug}/assessment_arquitetural_{slug}.md    ← assessment técnico
output/{slug}/assessment_produto_{slug}.md         ← assessment de produto
output/{slug}/sprint_planning_{slug}.md            ← cronograma para review
output/{slug}/sprint_cards_{slug}.json             ← sprint cards isolados
output/{slug}/diagrams/                            ← diagramas C4 (se gerados)
  ├── diagrams_manifest.json
  ├── c4_context.d2 / .svg / .png
  └── c4_container.d2 / .svg / .png
```
