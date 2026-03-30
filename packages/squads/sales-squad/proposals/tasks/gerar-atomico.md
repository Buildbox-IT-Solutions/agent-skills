---
task: gerarAtomico()
agent: gerador-atomico
atomic_layer: Task
elicit: true

Entrada:
  - campo: analise_json
    tipo: object
    origem: analista-briefing
    obrigatorio: true
  - campo: assessment_arquitetural
    tipo: markdown
    origem: arquiteto-solucao
    obrigatorio: false
  - campo: assessment_produto
    tipo: markdown
    origem: especialista-produto
    obrigatorio: false
  - campo: confirmacoes
    tipo: object
    origem: User Input (P1-P4)
    obrigatorio: true

Saida:
  - campo: atomico
    tipo: markdown
    destino: gerador-resumo-oportunidade, gerador-content-json
    persistido: true
    nota: "Imutável após aprovação do usuário"

Checklist:
  - "[ ] Parte 1 completa (fatos canônicos)"
  - "[ ] Parte 2 completa (análise estratégica)"
  - "[ ] Parte 3 completa (narrativa por seção)"
  - "[ ] Divergências entre assessments resolvidas com protocolo"
  - "[ ] Aprovado explicitamente pelo usuário"
---

# Task: Gerar Documento Atômico

**Agent:** gerador-atomico
**Nota:** Fonte única de verdade — imutável após aprovação.
