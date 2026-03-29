---
name: proposta-comercial
description: Gera apenas a proposta comercial da Buildbox. Pipeline com agents de geração + revisores.
---

# /proposta-comercial — Orquestrador (só comercial)

Gera apenas a proposta comercial com pipeline completo e review gate.

**Atalho:** Se já existe `content_{CLIENTE}_v4.json` e `atomico_{CLIENTE}.md` aprovados, pule direto para ETAPA 5.

## Pipeline

```
ETAPA 1 → analista-briefing        → Análise
ETAPA 2 → Perguntas (sem Pergunta 5 + Pergunta extra: tom do decisor)
ETAPA 3 → gerador-atomico          → Atômico com tom calibrado (usuário aprova)
ETAPA 4 → gerador-content-json     → JSON (tipo=comercial)
ETAPA 5 → executor-engine          → PPTX comercial (sem diagrama)
ETAPA 6 → REVIEW GATE (3 revisores)
ETAPA 7 → Entrega ou correções
```

### Diferenças do `/gerar-propostas`

1. Pergunta 5 omitida (tipo = comercial)
2. **Pergunta extra** — Tom do deck:
   > "Qual o perfil do decisor?"
   - CTO / VP Tecnologia → tom técnico-executivo
   - CEO / CFO → tom negócio + ROI
   - Comitê misto → equilibrado
3. Tom passado ao `gerador-atomico` para calibrar Parte 2
4. `executor-engine` gera só PPTX comercial (sem diagrama de arquitetura)
5. `revisor-estrategico` dá peso extra ao tom vs perfil do decisor

### Atalho com content JSON existente

Se já tem JSON:
1. Valide que slides comerciais existem (chaves com `_comercial`)
2. Confirme e pule para ETAPA 5

### Entrega

```
✅ Proposta comercial gerada para [CLIENTE]

Slides: [N]
Squad: [plano]
Investimento: R$ [mensal]/mês × [N] meses = R$ [total]
Decisor alvo: [perfil]

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️
Viabilidade: ✅/⚠️

Arquivo salvo em: [caminho]
```
