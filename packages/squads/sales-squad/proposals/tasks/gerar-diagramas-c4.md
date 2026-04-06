---
task: gerarDiagramasC4()
agent: gerador-diagrama-c4
atomic_layer: Task
elicit: false

Entrada:
  - campo: assessment_arquitetural
    tipo: markdown
    origem: arquiteto-solucao (descrição de arquitetura)
    obrigatorio: false
  - campo: briefing_original
    tipo: markdown
    origem: User Input
    obrigatorio: false
  - campo: slug
    tipo: string
    origem: analista-briefing ou User Input
    obrigatorio: true

Saida:
  - campo: diagrams_manifest
    tipo: json
    destino: gerador-content-json
    persistido: true
    path: "output/{slug}/diagrams/diagrams_manifest.json"

Checklist:
  - "[ ] Kit de diagramas determinado (enxuto/intermediário/robusto)"
  - "[ ] Código D2 gerado para cada diagrama do kit"
  - "[ ] direction: right (horizontal/widescreen) em todos"
  - "[ ] Sem título/subtítulo nos diagramas"
  - "[ ] Sem shape: person (usar rectangle com border-radius: 20)"
  - "[ ] Max 15 elementos por diagrama"
  - "[ ] Textos em português"
  - "[ ] Renderização: d2 → SVG → sed transparência → rsvg-convert → PNG"
  - "[ ] PNGs com fundo transparente (TrueColorAlpha)"
  - "[ ] Arquivos .d2, .svg, .png salvos em output/{slug}/diagrams/"
  - "[ ] diagrams_manifest.json gerado com metadados"
---

# Task: Gerar Diagramas C4

**Agent:** gerador-diagrama-c4
**Ferramenta:** D2 (d2lang.com) + rsvg-convert
**Execução:** sequencial, após assessment arquitetural (ETAPA 3b)
**Alternativa:** standalone via /proposta-tecnica:diagrama

## Pré-condições

Pelo menos um dos inputs deve estar presente:
- Assessment arquitetural (modo pipeline)
- Briefing ou descrição do sistema (modo standalone)

Se nenhum estiver disponível, a task é pulada (`skip_if: "assessment_arquitetural is null AND briefing is null"`).

## Pré-requisitos de sistema

```bash
brew install d2        # renderer D2 v0.7+
brew install librsvg   # rsvg-convert para SVG → PNG transparente
```

## Dependências

- **Depende de:** assessment-arquitetural.md (quando no pipeline)
- **Alimenta:** gerar-content-json.md (diagrams_manifest → image_url dos slides diagram_centered)

## Referências

- `references/d2-architecture-reference.md` — sintaxe D2, paleta Buildbox, exemplos, pipeline de renderização
