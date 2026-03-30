---
task: publicarDeck()
agent: publicador-deck
atomic_layer: Task
elicit: false

Entrada:
  - campo: content_json
    tipo: object
    obrigatorio: true
  - campo: atomico
    tipo: markdown
    obrigatorio: true
  - campo: resumo
    tipo: markdown
    obrigatorio: true
  - campo: cliente_slug
    tipo: string
    obrigatorio: true
  - campo: type
    tipo: "tecnica | comercial | executiva | ambas"
    obrigatorio: true

Saida:
  - campo: output_path
    tipo: string
    valor: "output/{cliente_slug}/"
    persistido: true

Checklist:
  - "[ ] Pasta output/{cliente_slug}/ criada"
  - "[ ] content_{slug}_turing.json salvo"
  - "[ ] atomico_{slug}.md salvo"
  - "[ ] resumo_{slug}.md salvo"
  - "[ ] STATE.md atualizado para status: completed"
---

# Task: Publicar Deck

**Agent:** publicador-deck
**Nota:** Não faz chamadas de API — apenas persiste arquivos localmente.
