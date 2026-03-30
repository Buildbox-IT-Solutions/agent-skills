---
name: proposta-comercial
description: Gera apenas a proposta comercial da Buildbox. Pipeline com agents de geração + review gate + publicador.
---

# /proposta-comercial — Orquestrador (só comercial)

Gera apenas a proposta comercial com pipeline completo, review gate e salvamento dos arquivos de output.

**Atalho:** Se já existem `content_{CLIENTE}_turing.json` e `atomico_{CLIENTE}.md` aprovados, pule direto para ETAPA 6 (review gate).

## Pipeline

```
ETAPA 0 → Perguntas iniciais (nome do cliente/projeto + perfil do decisor)
ETAPA 1 → analista-briefing          → Análise
ETAPA 2 → Perguntas de confirmação (P1-P4 + P-decisor)
ETAPA 3 → especialista-produto (paralelo opcional)
ETAPA 4 → gerador-atomico            → Atômico com tom calibrado (usuário aprova)
ETAPA 4b → gerador-resumo-oportunidade → resumo_{CLIENTE}.md
ETAPA 5 → gerador-content-json       → content_{CLIENTE}_turing.json (tipo=comercial)
ETAPA 6 → REVIEW GATE (3 revisores em paralelo)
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

SE não existe: criar STATE.md com status: in_progress, command: /proposta-comercial
```

Atualizar STATE.md ao concluir cada fase: marcar `[x]`, atualizar `current_phase`, registrar outputs.

**P-decisor. Perfil do decisor**
> "Qual o perfil do decisor que vai receber esta proposta?
> - CTO / VP Tecnologia → tom técnico-executivo
> - CEO / CFO → tom negócio + ROI
> - Comitê misto → equilibrado"

O tom do decisor é passado ao `gerador-atomico` para calibrar a Parte 2.

**P1. Squad** — confirmar ou ajustar
**P2. Sustain** — confirmar ou escolher
**P3. Cronograma** — confirmar ou ajustar
**P4. Condicionais** — compromisso, experiência prévia, **exibir investimento** (peso extra aqui — decisor comercial geralmente quer ver)

### Diferenças do `/gerar-propostas`

1. P-decisor adicional — calibra tom do Atômico Parte 2
2. `arquiteto-solucao` pode ser pulado — comercial tem menos foco técnico profundo
3. `gerador-content-json` recebe `tipo = comercial`
4. `revisor-estrategico` dá peso extra ao tom vs. perfil do decisor (C3 da rubrica)
5. `revisor-viabilidade` mantém avaliação completa — comercial não pode prometer o que não entrega

### Atalho com content JSON existente

Se o usuário informar que já tem JSON aprovado:
1. Confirme que o arquivo existe e que `"type"` = `"comercial"`
2. Confirme o `cliente_slug` para montar o caminho de output
3. Pule direto para ETAPA 6

### Entrega

```
✅ Proposta comercial gerada

Cliente: [CLIENTE] / [PROJETO]
Squad: [plano]
Investimento: R$ [mensal]/mês × [N] meses = R$ [total]
Decisor alvo: [perfil]

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️ ([score]/28) — tom para [perfil do decisor]
Viabilidade: ✅/⚠️

--- Arquivos salvos ---
output/{cliente_slug}/content_{cliente_slug}_turing.json
output/{cliente_slug}/atomico_{cliente_slug}.md
output/{cliente_slug}/resumo_{cliente_slug}.md
```
