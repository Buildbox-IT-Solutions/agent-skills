---
name: gerar-propostas
description: Gera proposta técnica E comercial da Buildbox. Pipeline completo com 12 agents — 9 geração (arquiteto + produto em paralelo, diagramas C4, sprint cards) + 3 revisão.
---

# /gerar-propostas — Orquestrador v3.1

Pipeline de 12 agents: analista → arquiteto + produto (paralelo) → diagramas C4 → atômico → resumo → content JSON → sprint cards → 3 revisores → publicador.

**REGRA: Você é o maestro. Não gere conteúdo. Delegue e interaja com o usuário entre etapas.**

---

## Pipeline

```
ETAPA 0 → Perguntas iniciais ao usuário
         ↓
ETAPA 1 → analista-briefing          → Análise estruturada
         ↓
ETAPA 2 → Perguntas de confirmação   → Confirmações (squad, cronograma, condicionais)
         ↓
ETAPA 3 → EM PARALELO:
         ├─ arquiteto-solucao         → Assessment arquitetural (6 seções)
         └─ especialista-produto      → Assessment de produto (5 seções)
         → PERSISTIR: assessment_arquitetural_{slug}.md + assessment_produto_{slug}.md
         ↓ (usuário valida resumo consolidado)
ETAPA 3b → gerador-diagrama-c4       → Diagramas C4 (output/{slug}/diagrams/)
         ↓
ETAPA 4 → gerador-atomico            → Atômico (enriquecido por AMBOS assessments)
         ↓ (usuário revisa e aprova)
ETAPA 4b → gerador-resumo-oportunidade → resumo_{CLIENTE}.md
         ↓
ETAPA 5  → gerador-content-json       → content_{CLIENTE}_turing.json
         ↓
ETAPA 5b → gerador-sprint-cards      → sprint_planning_{slug}.md + sprint_cards_{slug}.json
         ↓
ETAPA 6  → REVIEW GATE (3 revisores em paralelo)
         ├─ revisor-coesao            → Estrutura JSON, épicos, valores
         ├─ revisor-estrategico       → Posicionamento, narrativa, outcomes (rubrica 1-4)
         └─ revisor-viabilidade       → Arquitetura, integrações, cronograma (5 lenses)
         ↓ (decisão pela matriz)
ETAPA 7 → publicador-deck            → Salva arquivos em output/{cliente_slug}/
         ↓
ETAPA 8 → Entrega com caminhos dos arquivos
```

---

## ETAPA 0 — Verificação de Estado e Perguntas Iniciais

**P0. Nome do cliente**
> "Qual o nome do cliente e do projeto? (será usado como slug para a pasta de output)"

**Após receber o slug**, verifique se existe `output/{slug}/STATE.md` com `status: in_progress`:

```
SE output/{slug}/STATE.md existe E status != "completed":
  → Informar: "Encontrei uma execução pausada para [cliente] em [current_phase]. Deseja retomar de onde parou ou iniciar do zero?"
  → SE retomar:
      Carregar outputs disponíveis listados no STATE.md
      Pular as fases já marcadas como [x]
      Continuar a partir de current_phase
  → SE iniciar do zero:
      Prosseguir normalmente — arquivos anteriores ficam em output/{slug}/ como backup

SE output/{slug}/STATE.md não existe:
  → Criar STATE.md com status: in_progress e current_phase: phase_1
  → Prosseguir normalmente
```

**Formato do STATE.md a criar/atualizar:**
```markdown
---
slug: {slug}
cliente: {nome do cliente}
command: /gerar-propostas
started_at: {timestamp}
updated_at: {timestamp}
status: in_progress
current_phase: phase_1
---

# Estado da Execução

## Fases

- [ ] phase_1 — Análise do briefing
- [ ] phase_2 — Confirmações do usuário
- [ ] phase_3 — Assessments paralelos (persistir markdowns)
- [ ] phase_3b — Diagramas C4
- [ ] phase_4 — Documento Atômico
- [ ] phase_4b — Resumo de oportunidade
- [ ] phase_5 — Content JSON
- [ ] phase_5b — Sprint planning
- [ ] phase_6 — Review gate
- [ ] phase_7 — Publicar deck

## Outputs Disponíveis

(preenchido ao longo do pipeline)

## Contexto para Retomada

(preenchido após phase_2)
```

**Atualizar STATE.md ao concluir cada fase:** marcar `[x]` na fase, atualizar `current_phase` para a próxima, registrar outputs salvos e contexto relevante para retomada.

---

## ETAPA 1 — Análise do Briefing

Se o usuário forneceu briefing, invoque `analista-briefing` passando o briefing completo. Se não, pergunte antes de invocar.

---

## ETAPA 2 — Perguntas de Confirmação

Com base na análise do `analista-briefing`, faça as 4 perguntas de confirmação:

**P1. Squad Value Stream**
> "Recomendo **[squad]** (R$ [valor]/mês) — [justificativa do analista em 1 linha].
> Confirmar ou ajustar? Opções: BX Start / BX Engage / BX Accelerate / BX Pro"

**P2. Sustain**
> "Sustain pós-entrega: [recomendação do analista ou 'não identificado'].
> Confirmar ou escolher: Essential (R$ 15.900) / Tuning (R$ 31.800) / Growth (R$ 47.700) / Não incluir"

**P3. Cronograma**
> "[N] meses, [X] sprints quinzenais. Confirmar ou ajustar?"

**P4. Condicionais**
> "Slides condicionais — confirmar:
> - Compromisso anterior com Buildbox? [Sim / Não]
> - Experiência prévia relevante a destacar? [Sim / Não]
> - Exibir valores de investimento na proposta? [Sim / Não]"

Aguarde respostas antes de avançar para ETAPA 3.

---

---

## ETAPA 3 — Assessments em Paralelo

Invoque `arquiteto-solucao` E `especialista-produto` em PARALELO.

Ambos recebem: análise do analista + respostas das perguntas + briefing original.

**Persistir em disco** ao concluir:
- `output/{slug}/assessment_arquitetural_{slug}.md`
- `output/{slug}/assessment_produto_{slug}.md`

Ao concluir, apresente resumo consolidado ao usuário:

> "**Arquiteto** recomenda [arquitetura resumida]. Riscos principais: [top 2]. Kit de diagramas: [enxuto/intermediário/robusto].
> **Produto** identifica o problema como [problem statement resumido]. Hipótese: [hipótese]. Outcomes: [top 2].
> [Se há divergência: 'Nota: arquiteto e especialista divergem em [ponto] — vou resolver no Atômico da seguinte forma: [decisão].']
> Aprovar os assessments ou ajustar?"

---

## ETAPA 3b — Diagramas C4

Se o assessment arquitetural contém a seção 6 (Kit de Diagramas), invocar `gerador-diagrama-c4`:
- Gera código D2 a partir da descrição textual do assessment
- Renderiza diagramas C4 como PNG transparente (D2 → SVG → rsvg-convert)
- Salva `.d2`, `.svg`, `.png` em `output/{slug}/diagrams/`
- Gera `diagrams_manifest.json` consumido pelo `gerador-content-json` na ETAPA 5

Se não há assessment arquitetural, pular esta etapa.

---

## ETAPA 4 — Documento Atômico

Invoque `gerador-atomico` passando:
- JSON do analista
- Assessment do arquiteto (markdown com 6 seções)
- Assessment do especialista (markdown com 5 seções)
- Respostas confirmadas nas perguntas P1-P4

Apresente o Atômico completo. **Não avance sem aprovação explícita do usuário.**

---

## ETAPA 4b — Resumo da Oportunidade

Imediatamente após aprovação do Atômico, invoque `gerador-resumo-oportunidade`.

Entrega: `resumo_{CLIENTE}.md` — salvo pelo `publicador-deck` em `output/{cliente_slug}/`.

---

## ETAPA 5 — Content JSON

Invoque `gerador-content-json` passando Atômico aprovado + ambos assessments + tipo de proposta.

O agent entrega `content_{CLIENTE}_turing.json` com array de slides no formato de primitivos de layout.

---

## ETAPA 5b — Sprint Planning

Após gerar o content JSON, invocar `gerador-sprint-cards` para produzir:
- `output/{slug}/sprint_planning_{slug}.md` — cronograma legível para review humano
- `output/{slug}/sprint_cards_{slug}.json` — fragmento JSON isolado dos sprint cards

O agente extrai os dados de sprint do content JSON já gerado.

---

## ETAPA 6 — Review Gate

3 revisores em paralelo:

| Revisor | Foco | Bloqueante |
|---------|------|-----------|
| `revisor-coesao` | Estrutura JSON, épicos idênticos, valores | Épicos divergentes, valores errados |
| `revisor-estrategico` | Posicionamento, tom, outcomes (rubrica 28 pts) | Score < 12 ou C1 ≤ 1 |
| `revisor-viabilidade` | Arquitetura, integrações, cronograma (5 lenses) | Anti-padrão sério, cronograma irrealista |

### Matriz de decisão

| revisor-coesao | revisor-estrategico | revisor-viabilidade | Ação |
|----------------|--------------------|--------------------|------|
| APROVADO | APROVADO (≥18) | FACTÍVEL | ✅ Publicar |
| APROVADO | AJUSTES (12-17) | FACTÍVEL | ⚠️ Corrigir content JSON — re-avaliar estratégico |
| REVISÃO | qualquer | qualquer | ⚠️ Corrigir JSON — re-executar coesão |
| qualquer | qualquer | RISCO ALTO | 🔴 Pausar — apresentar riscos ao usuário antes de publicar |
| REJEITADO | qualquer | qualquer | 🔴 Regerar content JSON a partir do Atômico |
| qualquer | REPOSICIONAR (<12) | qualquer | 🔴 Refazer Atômico Parte 2 — reposicionar |

Máximo 2 ciclos de revisão. Se após 2 ciclos ainda houver bloqueante, escale para o usuário com diagnóstico.

---

## ETAPA 7 — Salvar Arquivos

Invoque `publicador-deck` com:
- `content_json`: objeto gerado pelo gerador-content-json
- `atomico`: markdown do Atômico aprovado
- `resumo`: markdown gerado pelo gerador-resumo-oportunidade
- `cliente_slug`: slug do cliente em lowercase sem acentos (ex: `empresa-cliente`)
- `type`: tecnica / comercial / ambas

Se tipo = "ambas", gera dois content JSONs e salva ambos.

---

## ETAPA 8 — Entrega

```
✅ Proposta gerada — [CLIENTE] / [PROJETO]

Tipo: [tecnica | comercial | ambas]
Squad: [plano] — [composição]
Duração: [N] meses | [X] sprints
Investimento VS: R$ [mensal]/mês × [N] meses = R$ [total]

Arquitetura: [resumo da recomendação]
Kit de diagramas: [enxuto/intermediário/robusto]

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️ ([score]/28)
Viabilidade: ✅/⚠️

--- Arquivos salvos ---
output/{slug}/content_{slug}_turing.json          ← content JSON para o Turing
output/{slug}/atomico_{slug}.md                    ← Documento Atômico
output/{slug}/resumo_{slug}.md                     ← resumo de oportunidade
output/{slug}/assessment_arquitetural_{slug}.md    ← assessment técnico
output/{slug}/assessment_produto_{slug}.md         ← assessment de produto
output/{slug}/sprint_planning_{slug}.md            ← cronograma para review
output/{slug}/sprint_cards_{slug}.json             ← sprint cards isolados
output/{slug}/diagrams/                            ← diagramas C4 (se gerados)

Próximas decisões pendentes: [do assessment do arquiteto — decisões adiadas]
```

---

## Quando pular os especialistas (arquiteto + produto)

Critério para pular AMBOS os specialists:
- `squad_recomendado` = "BX Start" E
- `sistemas_existentes` está vazio E
- `duracao_meses` ≤ 3

Neste caso, ir direto da ETAPA 2 para ETAPA 4 (sem assessments em paralelo).

Qualquer outro caso → incluir ambos.
