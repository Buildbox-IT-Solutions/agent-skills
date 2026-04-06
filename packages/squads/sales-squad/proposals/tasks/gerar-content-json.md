---
task: gerarContentJson()
agent: gerador-content-json
atomic_layer: Task
elicit: false

Entrada:
  - campo: atomico
    tipo: markdown
    origem: gerador-atomico
    obrigatorio: true
  - campo: tipo
    tipo: "tecnica | comercial | executiva | tecnica+comercial"
    origem: command
    obrigatorio: true

Saida:
  - campo: content_json
    tipo: json
    destino: revisor-coesao, revisor-estrategico, revisor-viabilidade
    persistido: true
    formato: "{ type, client, project, slug, generated_at, slides: [{id, layout, content}] }"

Schema:
  referencia: references/json-schema-spec.md
  nota: "Consultar OBRIGATORIAMENTE o schema spec antes de gerar o JSON"

Checklist:
  - "[ ] type correto (tecnica/comercial/executiva)"
  - "[ ] splash é o slide 1, back_cover é o último"
  - "[ ] IDs sequenciais sem gaps"
  - "[ ] Épicos do Atômico mapeados em sprint_card — 1 card por épico"
  - "[ ] Épicos com > 6 entregas divididos com parte: 1/2 e 2/2"
  - "[ ] Nenhum layout com conteúdo acima do máximo definido no schema spec"
  - "[ ] content_bullets com > 6 items divididos em slide adicional com '(continuação)'"
  - "[ ] Valores numéricos batem com o Atômico"
  - "[ ] Nenhum token [BRACKET] presente"
  - "[ ] Nenhum campo condicional ou booleano"
  - "[ ] image_url vazio apenas em diagram_centered"
---

# Task: Gerar Content JSON

**Agent:** gerador-content-json
**Output:** content_{CLIENTE}_turing.json
**Schema spec:** `references/json-schema-spec.md`

## Responsabilidade de contagem de slides

O gerador decide quantos slides são necessários com base no conteúdo do Atômico.
A contagem não é fixa — ela varia por projeto:

- **sprint_card**: 1 slide por épico. Projeto com 4 épicos = 4 slides. Projeto com 8 épicos = 8 slides.
- **diagram_centered**: 1 slide por diagrama necessário.
- **content_bullets**: máximo 6 bullets por slide. Se o conteúdo exige mais, criar slide adicional.
- **content_bullets_subheadings**: máximo 3 grupos por slide.

## Regra de split

Quando o conteúdo excede a capacidade de um layout, criar slide adicional imediatamente após:
- Para conteúdo contínuo: mesmo `layout` + título com `" (continuação)"`
- Para progressão de épico: mesmo `layout` + campo `parte: "N/N"`

Nunca truncar conteúdo para forçar caber no slide. O split é a solução correta.

## Ordem obrigatória de seções (proposta técnica)

```
splash (1)
cover (1)
─── Contexto ──────────────────────────────────
section_divider
content_two_columns ou content_bullets
text_hero_light (se há relacionamento anterior)
─── Problema ──────────────────────────────────
section_divider
content_bullets_subheadings
content_light_bg (dores secundárias)
─── Solução ───────────────────────────────────
section_divider
content_bullets (jornada)
diagram_centered × N (um por diagrama)
content_two_columns (riscos e mitigações)
─── Governança ────────────────────────────────
section_divider
governance_table
─── Testes e Qualidade ────────────────────────
section_divider
content_green_bg
─── Entregas Parciais ─────────────────────────
section_divider
content_purple_bg
─── Cronograma ────────────────────────────────
section_divider
sprint_card × N (um por épico — com split se > 6 entregas por épico)
─── Squad ─────────────────────────────────────
section_divider
squad_cards_vs
squad_recommendation
─── Sustentação ───────────────────────────────
section_divider
squad_cards_sustain
incidents_table
improvements_table
─── Diferenciais ──────────────────────────────
section_divider
content_bullets × N (com split se > 6 diferenciais)
─── Closing ───────────────────────────────────
content_green_bg (próximos passos)
back_cover (último slide, obrigatório)
```
