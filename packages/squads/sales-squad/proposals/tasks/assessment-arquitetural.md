---
task: assessmentArquitetural()
agent: arquiteto-solucao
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
  - campo: assessment_arquitetural
    tipo: markdown
    destino: gerador-atomico
    persistido: true
    path: "output/{slug}/assessment_arquitetural_{slug}.md"

Checklist:
  - "[ ] 6 seções canônicas presentes"
  - "[ ] Recomendação arquitetural com trade-offs"
  - "[ ] Integrações mapeadas com premissas"
  - "[ ] Top 3 riscos identificados"
  - "[ ] Kit de diagramas definido (enxuto/intermediário/robusto)"
  - "[ ] Divergências com especialista-produto documentadas em ## DIVERGÊNCIA"
---

# Task: Assessment Arquitetural

**Agent:** arquiteto-solucao
**Execução:** paralela com assessment-produto.md
