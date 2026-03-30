---
task: extrairAnalise()
agent: analista-briefing
atomic_layer: Task
elicit: true

Entrada:
  - campo: briefing
    tipo: markdown
    origem: User Input
    obrigatorio: true

Saida:
  - campo: analise_json
    tipo: object
    destino: gerador-atomico, arquiteto-solucao, especialista-produto
    persistido: false

Checklist:
  - "[ ] Cliente e projeto identificados"
  - "[ ] Dor principal extraída em linguagem do cliente"
  - "[ ] Épicos sugeridos (mínimo 3)"
  - "[ ] Squad recomendado com justificativa"
  - "[ ] Cronograma estimado"
  - "[ ] Pontos a confirmar listados"
---

# Task: Extrair Análise do Briefing

**Agent:** analista-briefing
**Command trigger:** todas as variantes (/gerar-propostas, /proposta-tecnica, /proposta-comercial, /proposta-executiva)

Lê o briefing e produz JSON estruturado com análise completa como base para os demais agents.
