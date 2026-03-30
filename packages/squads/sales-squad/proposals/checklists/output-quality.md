# Checklist: Output Quality Gate

**Checklist ID:** PROPOSALS-CL-002
**Referenced by:** workflows/wf-proposta-completa.yaml (phase_6)
**Purpose:** Quality gate final antes da publicação — consolida os 3 revisores.

[[LLM: INSTRUÇÕES DE EXECUÇÃO

Execute em paralelo com revisor-coesao, revisor-estrategico e revisor-viabilidade.
Cada revisor valida sua seção. O resultado agregado determina a ação.

Após execução dos 3 revisores, aplique a matriz de decisão abaixo.
Bloqueie a publicação se qualquer item CRITICAL falhar.]]

---

## Seção 1 — Coesão (revisor-coesao)

- [ ] Todos os épicos da lista `items[]` aparecem em ao menos uma entry de `tags[]` na timeline (CRITICAL)
- [ ] Todos os `tags[]` dos sprints existem na lista canônica de épicos (CRITICAL)
- [ ] Valores numéricos idênticos entre JSON e Atômico: mensal, total, duração (CRITICAL)
- [ ] `briefing.conditional` contém os 3 campos booleanos: compromisso, experiência prévia, exibir investimento (CRITICAL)
- [ ] Terminologia canônica: nomes de sistemas e épicos idênticos em todos os slides
- [ ] Slide `closing` com ao menos 2 próximos passos

## Seção 2 — Posicionamento Estratégico (revisor-estrategico)

- [ ] Score C1 (especificidade ao cliente) >= 2 de 4 (CRITICAL)
- [ ] Score total >= 18 de 28
- [ ] Tom calibrado ao perfil do decisor definido no Atômico
- [ ] Slides comunicam outcomes (resultados), não apenas features (funcionalidades)
- [ ] Mensagens-chave resgatam o Atômico — sem mensagens novas criadas no JSON
- [ ] Nenhum slide com linguagem genérica que poderia ser de qualquer empresa

## Seção 3 — Viabilidade (revisor-viabilidade)

- [ ] Sem anti-padrões arquiteturais críticos (CRITICAL)
- [ ] Cronograma defensável vs. baselines da Buildbox (CRITICAL)
- [ ] Premissas explícitas e plausíveis para o contexto do cliente
- [ ] Composição do squad adequada à complexidade técnica declarada
- [ ] Buffers adequados — sem cronograma otimista irreal
- [ ] Integrações com dependências externas têm premissas declaradas

---

## Matriz de Decisão

| Coesão | Estratégico | Viabilidade | Ação |
|--------|-------------|-------------|------|
| APROVADO | ≥ 18 pts | FACTÍVEL | ✅ Publicar |
| APROVADO | 12-17 pts | FACTÍVEL | ⚠️ Corrigir JSON — re-avaliar estratégico |
| REVISÃO | qualquer | qualquer | ⚠️ Corrigir JSON — re-executar coesão |
| qualquer | < 12 pts | qualquer | 🔴 Refazer Atômico Parte 2 — reposicionar |
| qualquer | qualquer | RISCO ALTO | 🔴 Pausar — apresentar riscos ao usuário antes de publicar |
| REJEITADO | qualquer | qualquer | 🔴 Regenerar JSON a partir do Atômico |

**Máximo 2 ciclos de revisão.** Após isso, escalar para o usuário com diagnóstico.

---

## PASS/FAIL

**PASS:** Todos os CRITICAL marcados E score estratégico ≥ 18.
**REVISÃO:** Todos os CRITICAL ok mas score estratégico 12-17.
**FAIL:** Qualquer CRITICAL não marcado OU score estratégico < 12.
