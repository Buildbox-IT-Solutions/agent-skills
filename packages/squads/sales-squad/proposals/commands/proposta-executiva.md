---
name: proposta-executiva
description: Gera deck executivo condensado (~12 slides) da Buildbox. Pipeline com agents + revisores.
---

# /proposta-executiva — Orquestrador (deck executivo)

Gera o Deck Executivo Buildbox — ~12 slides otimizados para C-levels e comitês de 20-30 minutos.

**Atalho:** Se já existe Atômico e content JSON aprovados, pule direto para ETAPA 5.

## O que é o Deck Executivo

Não é um resumo da proposta técnica — é uma **narrativa de negócio** que abre portas.

- Foco em valor de negócio, não em arquitetura
- Linguagem executiva, sem jargão técnico excessivo
- Máximo 12 slides, mensagem única por slide
- Termina com proposta de próximo passo concreto

### Slides do deck

| # | Slide template | Conteúdo |
|---|---|---|
| 1 | 3 | Capa |
| 2 | 4 | Quem é a Buildbox |
| 3 | 5 | Nosso entendimento do seu contexto |
| 4 | 6 | A dor que queremos resolver |
| 5 | 8 | Nossa visão da solução |
| 6 | 9 | Por que a Buildbox |
| 7 | 15 | Arquitetura macro (simplificada) |
| 8 | 16 | Épicos / entregas principais |
| 9 | 32 | Cronograma macro |
| 10 | 33 | Squad proposto |
| 11 | 35 | Roadmap de valor |
| 12 | 62 | Próximos passos |

## Pipeline

```
ETAPA 1 → analista-briefing        → Análise (tom = executivo)
ETAPA 2 → 3 perguntas simplificadas
ETAPA 3 → gerador-atomico          → Atômico com tom EXECUTIVO
ETAPA 4 → gerador-content-json     → JSON (tipo=executiva, só slides acima)
ETAPA 5 → executor-engine          → PPTX executiva
ETAPA 6 → REVIEW GATE
         ├─ revisor-coesao          → Dados consistentes
         ├─ revisor-estrategico     → TOM EXECUTIVO (peso extra aqui)
         └─ revisor-viabilidade     → Factível mesmo na versão resumida
ETAPA 7 → Entrega
```

### Perguntas simplificadas (3 em vez de 5)

1. **Squad e investimento** — "Recomendo [squad] a R$ [valor]/mês, [N] meses. Total R$ [total]. Confirmar?"
2. **Cronograma macro** — "[N] meses, [X] sprints. Confirmar?"
3. **Mensagem principal** — "Qual a mensagem que o decisor precisa levar desta reunião?"

### Instrução extra para o gerador-atomico

> "Tom calibrado: EXECUTIVO. Decisor C-level. Foco em risco, valor e diferencial. Sem detalhes técnicos profundos. Cada slide deve ter UMA mensagem clara que o decisor leva da reunião."

### Review Gate — ajuste para executiva

O `revisor-estrategico` recebe peso extra na avaliação executiva:
- Cada slide funciona sozinho? (decisor pode pegar um slide qualquer e entender)
- A mensagem principal da pergunta 3 aparece com clareza?
- O tom é C-level o tempo todo? (sem cair em linguagem técnica)
- O último slide tem um próximo passo CONCRETO (não genérico)?

### Entrega

```
✅ Deck executivo gerado para [CLIENTE]

Slides: [N]
Mensagem principal: [mensagem da pergunta 3]
Próximo passo proposto: [do slide 12]

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️ (tom executivo validado)
Viabilidade: ✅/⚠️

Arquivo salvo em: [caminho]
```
