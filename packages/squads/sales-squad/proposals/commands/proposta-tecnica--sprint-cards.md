---
name: proposta-tecnica:sprint-cards
description: >
  Sub-comando de /proposta-tecnica. Gera sprint cards isoladamente
  a partir de épicos + duração ou de um Atômico existente.
  Produz JSON compatível com o content_json e markdown de sprint planning.
---

# /proposta-tecnica:sprint-cards

Gera sprint cards isoladamente — JSON para o Turing e markdown para review humano.

## Relação com /proposta-tecnica

Sprint cards são parte da **ETAPA 5** do pipeline `/proposta-tecnica` (gerados pelo `gerador-content-json`).

Este sub-comando permite **iterar sobre o cronograma** sem rodar o pipeline inteiro:
- Validar distribuição de épicos antes de gerar o Atômico
- Ajustar sprint cards após feedback do cliente
- Gerar um preview do cronograma para alinhamento

## Uso

```
/proposta-tecnica:sprint-cards
```
Solicita épicos, duração e distribuição interativamente.

```
/proposta-tecnica:sprint-cards {slug}
```
Extrai dados do Atômico existente em `output/{slug}/atomico_{slug}.md`.

## Pipeline

```
1. Receber input:
   a. Se {slug} fornecido: localizar Atômico e extrair cronograma
   b. Se não: perguntar épicos, duração, distribuição
2. Gerar sprint cards (1 card por sprint ou grupo de sprints)
3. Validar cobertura de épicos (todos cobertos, nenhum órfão)
4. Salvar JSON + MD em output/{slug}/
5. Mostrar preview do sprint planning
```

## Agente

Usar o agente `gerador-sprint-cards`.

## Perguntas (quando standalone, sem Atômico)

1. **Nome do cliente/projeto** — para gerar o slug
2. **Lista de épicos** — nomes canônicos do projeto
3. **Duração** — meses de projeto (sprints = meses × 2)
4. **Distribuição** — quais épicos em quais sprints (opcional — se não fornecida, o agente distribui automaticamente)

Se o usuário forneceu épicos e duração na mensagem, não perguntar novamente.

## Output

```
output/{slug}/
├── sprint_cards_{slug}.json     ← array de slides sprint_card (schema content_json)
└── sprint_planning_{slug}.md    ← mapeamento sprint → épicos para review
```

## Convenção de sub-comandos

| Comando | Arquivo | ETAPA no pipeline |
|---------|---------|-------------------|
| `/proposta-tecnica` | `commands/proposta-tecnica.md` | Pipeline completo |
| `/proposta-tecnica:assessment` | `commands/proposta-tecnica--assessment.md` | 3 |
| `/proposta-tecnica:diagrama` | `commands/proposta-tecnica--diagrama.md` | 3b |
| `/proposta-tecnica:sprint-cards` | `commands/proposta-tecnica--sprint-cards.md` | 5 (parcial) |
