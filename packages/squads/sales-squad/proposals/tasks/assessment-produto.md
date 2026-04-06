---
task: assessmentProduto()
agent: especialista-produto
atomic_layer: Task
elicit: false

Entrada:
  - campo: analise_json
    tipo: object
    origem: analista-briefing
    obrigatorio: true
  - campo: briefing_original
    tipo: markdown
    origem: User Input
    obrigatorio: true

Saida:
  - campo: assessment_produto
    tipo: markdown
    destino: gerador-atomico
    persistido: true
    path: "output/{slug}/assessment_produto_{slug}.md"

Checklist:
  - "[ ] 5 seções canônicas presentes"
  - "[ ] Problem statement em linguagem do usuário"
  - "[ ] Hipótese central formulada"
  - "[ ] Outcomes mensuráveis definidos"
  - "[ ] Jornada UX mapeada"
  - "[ ] Divergências com arquiteto-solucao documentadas em ## DIVERGÊNCIA"
---

# Task: Assessment de Produto

**Agent:** especialista-produto
**Execução:** paralela com assessment-arquitetural.md
