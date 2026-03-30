---
task: gerarResumo()
agent: gerador-resumo-oportunidade
atomic_layer: Task
elicit: false

Entrada:
  - campo: atomico
    tipo: markdown
    origem: gerador-atomico
    obrigatorio: true

Saida:
  - campo: resumo
    tipo: markdown
    destino: publicador-deck
    persistido: true
    formato: "YAML frontmatter + corpo markdown"

Checklist:
  - "[ ] YAML frontmatter completo (todos os campos)"
  - "[ ] status: proposta_gerada"
  - "[ ] epicos[] extraídos da lista canônica do Atômico"
  - "[ ] tags[] relevantes ao contexto"
---

# Task: Gerar Resumo de Oportunidade

**Agent:** gerador-resumo-oportunidade
**Output:** resumo_{CLIENTE}.md
