---
task: revisarViabilidade()
agent: revisor-viabilidade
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
  - campo: resultado_viabilidade
    tipo: object
    campos: {status: "FACTÍVEL|FACTÍVEL COM RESSALVAS|RISCO ALTO", recomendacoes: array}

Checklist:
  - "[ ] 5 lenses avaliadas"
  - "[ ] Top 3 recomendações específicas e acionáveis"
---

# Task: Revisar Viabilidade

**Agent:** revisor-viabilidade
**5 Lenses:** arquitetura, integrações, cronograma, time, operação
