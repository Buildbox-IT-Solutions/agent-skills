---
task: revisarCoesao()
agent: revisor-coesao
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
  - campo: resultado_coesao
    tipo: "APROVADO | REVISÃO | REJEITADO"
    destino: orquestrador (via command)

Checklist:
  - "[ ] Épicos da lista aparecem em sprints"
  - "[ ] Tags de sprints existem na lista canônica"
  - "[ ] Valores numéricos batem com o Atômico"
  - "[ ] briefing.conditional completo"
---

# Task: Revisar Coesão

**Agent:** revisor-coesao
**Execução:** paralela com revisar-estrategia.md e revisar-viabilidade.md
