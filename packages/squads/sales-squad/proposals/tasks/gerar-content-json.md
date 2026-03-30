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
    formato: "{ type, briefing.conditional, slides: [{key, layout, data}] }"

Checklist:
  - "[ ] type correto (tecnica/comercial/executiva)"
  - "[ ] briefing.conditional com 3 campos booleanos"
  - "[ ] Épicos idênticos entre items[] e tags[]"
  - "[ ] Valores numéricos batem com o Atômico"
  - "[ ] Layouts válidos: cover|bullets|text|two_col|timeline|squad|investment|closing"
---

# Task: Gerar Content JSON

**Agent:** gerador-content-json
**Output:** content_{CLIENTE}_turing.json
