---
name: proposta-tecnica:assessment
description: >
  Sub-comando de /proposta-tecnica. Roda os assessments arquitetural e de produto
  em paralelo, persiste os markdowns em disco. Pode ser chamado isoladamente
  ou é invocado automaticamente na ETAPA 3 da proposta técnica.
---

# /proposta-tecnica:assessment

Roda os assessments técnico (arquiteto-solucao) e de produto (especialista-produto) em paralelo e salva os resultados em `output/{slug}/`.

## Relação com /proposta-tecnica

Este comando corresponde à **ETAPA 3** do pipeline `/proposta-tecnica`.

- **Dentro do pipeline:** os assessments são gerados e passados ao `gerador-atomico`. Com este sub-comando, passam a ser **também persistidos em disco**.
- **Standalone:** recebe briefing, roda o `analista-briefing` internamente e depois os dois assessments.

## Uso

```
/proposta-tecnica:assessment
```
Solicita briefing e gera ambos os assessments.

```
/proposta-tecnica:assessment {slug}
```
Localiza briefing/análise existente em `output/{slug}/` e gera os assessments a partir dele.

```
/proposta-tecnica:assessment --only=arquitetural
/proposta-tecnica:assessment --only=produto
```
Gera apenas um dos dois assessments.

## Pipeline standalone

```
1. Receber briefing OU localizar análise existente em output/{slug}/
2. Se não há análise: rodar analista-briefing para extrair análise estruturada
3. Rodar em PARALELO:
   a. arquiteto-solucao → assessment arquitetural (6 seções)
   b. especialista-produto → assessment de produto (5 seções)
4. Salvar em output/{slug}/
5. Mostrar resumo consolidado dos dois assessments
```

## Agentes

- `analista-briefing` — análise estruturada do briefing (se necessário)
- `arquiteto-solucao` — assessment arquitetural (6 seções canônicas)
- `especialista-produto` — assessment de produto (5 seções canônicas)

## Perguntas (quando standalone, sem slug)

1. **Nome do cliente/projeto** — para gerar o slug
2. **Briefing** — descrição do projeto, integrações, contexto

Se o usuário forneceu briefing na mensagem, não perguntar novamente.

## Output

```
output/{slug}/
├── assessment_arquitetural_{slug}.md    ← 6 seções canônicas
└── assessment_produto_{slug}.md         ← 5 seções canônicas
```

### Assessment Arquitetural (6 seções)

1. Leitura Arquitetural do Problema
2. Drivers Arquiteturais (tabela com prioridade e justificativa)
3. Recomendação Arquitetural (opções com trade-offs)
4. Análise de Integrações (tabela por integração)
5. Riscos Técnicos e Premissas
6. Kit de Diagramas (descrição textual — D2 gerado automaticamente na ETAPA 3b)

### Assessment de Produto (5 seções)

1. Problem Statement (personas, dores, estado atual)
2. Hipótese Central e Outcomes (mensuráveis)
3. Avaliação do MVP/Faseamento
4. Jornada do Usuário e UX
5. Riscos de Produto

### Resumo de entrega

```
Assessments gerados

Cliente: {cliente} / {projeto}
Slug: {slug}

Assessment Arquitetural:
  - Arquitetura recomendada: {resumo}
  - Integrações: {N} mapeadas
  - Riscos: {top 3}
  - Kit de diagramas: {enxuto|intermediário|robusto}

Assessment de Produto:
  - Hipótese central: {resumo}
  - Outcomes: {N} definidos
  - Faseamento: {recomendação}

Arquivos:
  output/{slug}/assessment_arquitetural_{slug}.md
  output/{slug}/assessment_produto_{slug}.md

Próximo passo: /proposta-tecnica:diagrama {slug} ou /proposta-tecnica completo
```

## Convenção de sub-comandos

| Comando | Arquivo | ETAPA no pipeline |
|---------|---------|-------------------|
| `/proposta-tecnica` | `commands/proposta-tecnica.md` | Pipeline completo |
| `/proposta-tecnica:assessment` | `commands/proposta-tecnica--assessment.md` | 3 |
| `/proposta-tecnica:diagrama` | `commands/proposta-tecnica--diagrama.md` | 3b |
| `/proposta-tecnica:sprint-cards` | `commands/proposta-tecnica--sprint-cards.md` | 5 (parcial) |
