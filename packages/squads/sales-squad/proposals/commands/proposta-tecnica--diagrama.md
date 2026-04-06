---
name: proposta-tecnica:diagrama
description: >
  Sub-comando de /proposta-tecnica. Gera diagramas C4 de arquitetura
  em D2 (d2lang.com) com estética Buildbox e fundo transparente.
  Pode ser chamado isoladamente ou é invocado automaticamente na ETAPA 3b.
---

# /proposta-tecnica:diagrama

Gera diagramas C4 em D2 com estética Buildbox, renderiza como PNG transparente e salva em `output/{slug}/diagrams/`.

## Relação com /proposta-tecnica

Este comando é a **ETAPA 3b** do pipeline `/proposta-tecnica`.

- **Dentro do pipeline:** recebe o assessment do `arquiteto-solucao` e gera diagramas a partir da arquitetura descrita.
- **Standalone:** analisa o briefing do zero, identifica elementos C4 e gera os diagramas diretamente.

## Uso

```
/proposta-tecnica:diagrama
```
Solicita briefing ou descrição do sistema e gera diagramas.

```
/proposta-tecnica:diagrama {slug}
```
Localiza assessment existente em `output/{slug}/` e gera diagramas a partir dele.

## Pipeline

```
1. Receber briefing OU localizar assessment em output/{slug}/
2. Determinar kit (enxuto/intermediário/robusto) pela complexidade
3. Gerar código D2 para cada diagrama
4. Renderizar: d2 → SVG → sed (transparência) → rsvg-convert → PNG
5. Salvar em output/{slug}/diagrams/
6. Gerar diagrams_manifest.json
7. Mostrar paths das imagens
```

## Pré-requisitos

```bash
brew install d2        # renderer D2
brew install librsvg   # rsvg-convert para SVG → PNG transparente
```

## Regras visuais

- **SEMPRE** horizontal/widescreen (`direction: right`)
- **SEMPRE** fundo transparente (PNG com canal alpha)
- **SEMPRE** sem título/subtítulo no diagrama
- **NUNCA** usar `shape: person` — usar `rectangle` com `border-radius: 20`
- **NUNCA** usar `|md ... |` dentro de containers aninhados

## Agente

Usar o agente `gerador-diagrama-c4`.

## Referência

Consultar `references/d2-architecture-reference.md` para sintaxe, paleta de cores e exemplos.

## Perguntas (quando standalone, sem slug)

1. **Nome do cliente/projeto** — para gerar o slug
2. **Briefing do sistema** — descrição do que está sendo construído, integrações, usuários

Se o usuário forneceu briefing na mensagem, não perguntar novamente.

## Output

```
output/{slug}/diagrams/
├── c4_context.d2 / .svg / .png
├── c4_container.d2 / .svg / .png
├── [auth_data_flow.d2 / .svg / .png]
├── [c4_component.d2 / .svg / .png]
├── [c4_deployment.d2 / .svg / .png]
├── [integration_flow.d2 / .svg / .png]
└── diagrams_manifest.json
```
