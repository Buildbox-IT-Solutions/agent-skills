---
task: revisarEstrategia()
agent: revisor-estrategico
atomic_layer: Task
elicit: false

Entrada:
  - campo: content_json
    tipo: json
    obrigatorio: true
  - campo: atomico
    tipo: markdown
    obrigatorio: true

Saida:
  - campo: resultado_estrategico
    tipo: object
    campos: {score: integer, status: "APROVADO|AJUSTES|REPOSICIONAR", sugestoes: array}

Checklist:
  - "[ ] 7 critérios avaliados (C1-C7)"
  - "[ ] Sugestões no formato 'Substituir X por Y — motivo'"
---

# Task: Revisar Estratégia

**Agent:** revisor-estrategico
**Rubrica:** 28 pontos | APROVADO ≥18 / AJUSTES 12-17 / REPOSICIONAR <12
