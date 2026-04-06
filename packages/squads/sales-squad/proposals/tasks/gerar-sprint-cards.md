---
task: gerarSprintCards()
agent: gerador-sprint-cards
atomic_layer: Task
elicit: false

Entrada:
  - campo: epicos
    tipo: array[string]
    origem: Atômico Parte 1 ou User Input
    obrigatorio: true
  - campo: duracao_meses
    tipo: integer
    origem: Atômico Parte 1 ou User Input
    obrigatorio: true
  - campo: num_sprints
    tipo: integer
    origem: Atômico Parte 1 ou calculado (meses × 2)
    obrigatorio: true
  - campo: mapeamento_sprint_epico
    tipo: object
    origem: Atômico Parte 1 ou User Input
    obrigatorio: false
  - campo: slug
    tipo: string
    origem: analista-briefing ou User Input
    obrigatorio: true

Saida:
  - campo: sprint_cards_json
    tipo: json
    destino: standalone ou gerador-content-json
    persistido: true
    path: "output/{slug}/sprint_cards_{slug}.json"
  - campo: sprint_planning_md
    tipo: markdown
    destino: review humano
    persistido: true
    path: "output/{slug}/sprint_planning_{slug}.md"

Checklist:
  - "[ ] Todos os épicos cobertos em pelo menos um card"
  - "[ ] Nenhum épico órfão em epicos_relacionados"
  - "[ ] Cards cobrem duração completa (mês 1 a N)"
  - "[ ] Max 6 entregas por card"
  - "[ ] JSON compatível com schema sprint_card do content_json"
  - "[ ] Markdown reflete exatamente os dados do JSON"
---

# Task: Gerar Sprint Cards

**Agent:** gerador-sprint-cards
**Execução:** standalone via /proposta-tecnica:sprint-cards

## Pré-condições

Pelo menos um dos seguintes:
- Atômico existente em `output/{slug}/atomico_{slug}.md` com cronograma
- Input direto do usuário com épicos + duração

## Dependências

- **Pode usar:** Atômico (se existir) — extrai épicos e cronograma
- **Alimenta:** gerador-content-json (sprint cards podem ser importados no content JSON)
