---
name: proposta-tecnica
description: Gera apenas a proposta técnica da Buildbox. Pipeline com agents de geração + review gate + publicador.
---

# /proposta-tecnica — Orquestrador (só técnica)

Gera apenas a proposta técnica seguindo o pipeline completo com review gate e salvamento dos arquivos de output.

**Atalho:** Se já existem `content_{CLIENTE}_turing.json` e `atomico_{CLIENTE}.md` aprovados, pule direto para ETAPA 6 (review gate).

## Pipeline

```
ETAPA 0 → Perguntas iniciais (nome do cliente/projeto)
ETAPA 1 → analista-briefing          → Análise
ETAPA 2 → Perguntas de confirmação (P1-P4, sem pergunta de tipo)
ETAPA 3 → arquiteto-solucao + especialista-produto (paralelo, se aplicável)
ETAPA 4 → gerador-atomico            → Atômico (usuário aprova)
ETAPA 4b → gerador-resumo-oportunidade → resumo_{CLIENTE}.md
ETAPA 5 → gerador-content-json       → content_{CLIENTE}_turing.json (tipo=tecnica)
ETAPA 6 → REVIEW GATE (3 revisores em paralelo)
         ├─ revisor-coesao
         ├─ revisor-estrategico
         └─ revisor-viabilidade
ETAPA 7 → publicador-deck            → output/{cliente_slug}/
ETAPA 8 → Entrega com caminhos dos arquivos
```

### Perguntas iniciais (ETAPA 0)

**P0. Cliente e projeto**
> "Qual o nome do cliente e do projeto? (usado como slug para a pasta de output)"

**Após receber o slug**, verifique se existe `output/{slug}/STATE.md` com `status: in_progress`:

```
SE output/{slug}/STATE.md existe E status != "completed":
  → Informar: "Encontrei uma execução pausada para [cliente] em [current_phase]. Deseja retomar de onde parou ou iniciar do zero?"
  → SE retomar: carregar outputs disponíveis e pular fases já marcadas [x]
  → SE iniciar do zero: prosseguir normalmente

SE não existe: criar STATE.md com status: in_progress, command: /proposta-tecnica
```

Atualizar STATE.md ao concluir cada fase: marcar `[x]`, atualizar `current_phase`, registrar outputs.

**P1. Squad Value Stream** — confirmar ou ajustar
**P2. Sustain** — confirmar ou escolher
**P3. Cronograma** — confirmar ou ajustar
**P4. Condicionais** — compromisso, experiência prévia, exibir investimento

### Diferenças do `/gerar-propostas`

1. Tipo fixo em "tecnica" — não há pergunta de tipo
2. `gerador-content-json` recebe `tipo = tecnica`
3. `revisor-coesao` valida apenas o JSON técnico (sem cruzar com comercial)
4. `revisor-estrategico` avalia com peso normal (sem reforço executivo)

### Atalho com content JSON existente

Se o usuário informar que já tem JSON aprovado:
1. Confirme que o arquivo existe e que `"type"` = `"tecnica"`
2. Confirme o `cliente_slug` para montar o caminho de output
3. Pule direto para ETAPA 6 (review gate → publicador)

### Entrega

```
✅ Proposta técnica gerada

Cliente: [CLIENTE] / [PROJETO]
Squad: [plano] — [composição]
Duração: [N] meses | [X] sprints

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️ ([score]/28)
Viabilidade: ✅/⚠️

--- Arquivos salvos ---
output/{cliente_slug}/content_{cliente_slug}_turing.json
output/{cliente_slug}/atomico_{cliente_slug}.md
output/{cliente_slug}/resumo_{cliente_slug}.md
```
