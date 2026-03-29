---
name: proposta-tecnica
description: Gera apenas a proposta técnica da Buildbox. Pipeline com 4 agents de geração + 3 revisores.
---

# /proposta-tecnica — Orquestrador (só técnica)

Gera apenas a proposta técnica seguindo o pipeline completo com review gate.

**Atalho:** Se já existe `content_{CLIENTE}_v4.json` e `atomico_{CLIENTE}.md` aprovados, pule direto para ETAPA 4 (executor-engine).

## Pipeline

```
ETAPA 1 → analista-briefing        → Análise
ETAPA 2 → Perguntas (sem Pergunta 5 — tipo já é "tecnica")
ETAPA 3 → gerador-atomico          → Atômico (usuário aprova)
ETAPA 4 → gerador-content-json     → JSON (tipo=tecnica)
         → Validar camadas arquitetura com usuário
ETAPA 5 → executor-engine          → PPTX técnica + diagrama
ETAPA 6 → REVIEW GATE (3 revisores)
         ├─ revisor-coesao          → Tokens, épicos, dados
         ├─ revisor-estrategico     → Posicionamento, narrativa
         └─ revisor-viabilidade     → Arquitetura, cronograma, composição
ETAPA 7 → Entrega (se aprovado) ou correções
```

### Diferenças do `/gerar-propostas`

1. Pergunta 5 omitida (tipo já definido)
2. Pergunta 2 (Sustain) simplificada — Sustain é slide condicional na técnica mas não é central
3. `gerador-content-json` recebe `tipo = tecnica`
4. `executor-engine` gera PPTX técnica + diagrama de arquitetura
5. `revisor-coesao` roda apenas sobre a proposta técnica (sem cruzar com comercial)

### Atalho com content JSON existente

Se o usuário informar que já tem content JSON:

1. Leia e confirme formato v4
2. Valide campos obrigatórios
3. Confirme: "Encontrei content JSON para [CLIENTE]. Pular para execução?"
4. Se sim → ETAPA 5 direto (executor-engine → review gate → entrega)

### Entrega

```
✅ Proposta técnica gerada para [CLIENTE]

Slides: [N]
Squad: [plano] — [composição]
Duração: [N] meses | [X] sprints

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️
Viabilidade: ✅/⚠️

Arquivo salvo em: [caminho]
```
