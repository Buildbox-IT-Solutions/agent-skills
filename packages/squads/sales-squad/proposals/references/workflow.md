# Buildbox — Pipeline de Geração de Propostas v3.1
**Versão:** 3.1 | **Atualizado:** Março de 2026

Este documento descreve o pipeline de geração de propostas usando agents especializados e publicação no sistema Turing via API REST.

> **REGRA FUNDAMENTAL:** O pipeline é orquestrado pelos commands (`/gerar-propostas`, etc.) que delegam para agents. Cada agent opera com contexto isolado. Nunca pule etapas nem misture responsabilidades entre agents.

---

## O Pipeline

```
COMMAND (orquestrador)
  │
  ├─ ETAPA 0: Pergunta nome do cliente/projeto ao usuário
  │
  ├─ AGENT: analista-briefing
  │    Input:  briefing / RFP / transcrição
  │    Output: JSON estruturado com análise
  │
  ├─ INTERAÇÃO: Perguntas P1-P4 (squad, sustain, cronograma, condicionais)
  │
  ├─ AGENTS (paralelo): arquiteto-solucao + especialista-produto
  │    Input:  JSON do analista + briefing original
  │    Output: Assessments em markdown (headings canônicos)
  │
  ├─ INTERAÇÃO: Usuário valida resumo consolidado dos assessments
  │
  ├─ AGENT: gerador-atomico
  │    Input:  JSON do analista + assessments + respostas confirmadas
  │    Output: Documento Atômico (Partes 1, 2, 3)
  │
  ├─ INTERAÇÃO: Usuário aprova Atômico
  │
  ├─ AGENT: gerador-resumo-oportunidade
  │    Input:  Atômico aprovado + assessments
  │    Output: resumo_{CLIENTE}.md (YAML frontmatter + corpo markdown)
  │
  ├─ AGENT: gerador-content-json
  │    Input:  Atômico aprovado + ambos assessments + tipo
  │    Output: content_{CLIENTE}_turing.json (array de slides com layouts)
  │
  ├─ REVIEW GATE (paralelo): revisor-coesao + revisor-estrategico + revisor-viabilidade
  │    Input:  content JSON + Atômico
  │    Output: relatórios de aprovação/revisão
  │
  ├─ AGENT: publicador-deck
  │    Input:  content JSON + Atômico + resumo + cliente_slug + type
  │    Output: arquivos salvos em output/{cliente_slug}/
  │
  └─ ENTREGA: caminhos dos arquivos ao usuário
```

---

## Responsabilidades de cada Agent

### analista-briefing
- Lê o briefing e extrai: cliente, projeto, dor principal, stack, épicos, squad recomendado, cronograma, flags condicionais, premissas implícitas
- Separa output em JSON estruturado + seção de pontos a confirmar
- **Não gera conteúdo de proposta**

### arquiteto-solucao
- Análise técnica profunda com headings canônicos (Seções 1-6)
- Valida e pode ajustar épicos do analista
- Detalha integrações, riscos e kit de diagramas
- Documenta divergências com `especialista-produto` em `## DIVERGÊNCIA`

### especialista-produto
- Análise de produto com headings canônicos (Seções 1-5)
- Problem statement, hipótese, outcomes mensuráveis, jornada UX, riscos de produto
- Documenta divergências com `arquiteto-solucao` em `## DIVERGÊNCIA`

### gerador-atomico
- Integra 3 inputs (analista + arquiteto + especialista)
- Resolve divergências entre assessments com protocolo definido
- Produz fonte única de verdade (Partes 1, 2, 3)
- **O Atômico é imutável após aprovação**

### gerador-content-json
- Transforma Atômico em `content_{CLIENTE}_turing.json`
- Formato: `{ type, briefing.conditional, slides: [{key, layout, data}] }`
- Layouts disponíveis: `cover | bullets | text | two_col | timeline | squad | investment | closing`
- Garante coesão: épicos idênticos entre slide de lista e tags dos sprints

### revisor-coesao
- Valida JSON diretamente (sem PPTX)
- Verifica: estrutura de slides, épicos × sprints, valores numéricos, conditional fields
- Bloqueante: épicos divergentes, valores errados, campos obrigatórios ausentes

### revisor-estrategico
- Rubrica 1-4 por critério, 28 pontos total
- Aprovação: ≥18 / Ajustes: 12-17 / Reposicionar: <12
- Sugestões no formato "Substituir X por Y — motivo"

### revisor-viabilidade
- 5 lenses: arquitetura, integrações, cronograma, time, operação
- Baseline: BX Start ≤ 4m / BX Engage 4-6m / BX Accelerate 6-12m
- Top 3 recomendações específicas e acionáveis

### gerador-resumo-oportunidade
- Ativado logo após aprovação do Atômico, antes do gerador-content-json
- Produz `resumo_{CLIENTE}.md` com YAML frontmatter + corpo markdown
- Frontmatter: `cliente, projeto, slug, data_proposta, setor, tipo_demanda, squad, duracao_meses, investimento_mensal, investimento_total, decisor, epicos[], tags[], status`
- Status inicial sempre `proposta_gerada`; atualizado manualmente ao longo do ciclo de vida

### publicador-deck
- Salva todos os artefatos em `output/{cliente_slug}/`:
  - `content_{cliente_slug}_turing.json` — input para o Turing
  - `atomico_{cliente_slug}.md` — fonte única de verdade
  - `resumo_{cliente_slug}.md` — brief da oportunidade
- Não faz chamadas de API — apenas persiste os arquivos localmente

---

## Regras de Coesão (aplicam-se a todos os agents)

### Regra 1 — Fonte única de verdade
Todo fato é definido UMA VEZ no Atômico. Content JSON deriva do Atômico — nunca cria fatos novos.
> **Validado por:** `revisor-coesao`

### Regra 2 — Terminologia canônica
Nome de sistema/épico/stack definido no Atômico aparece idêntico em todos os slides.
> **Validado por:** `revisor-coesao`

### Regra 3 — Épicos imutáveis
`items[]` do slide de lista de épicos = `tags[]` de todos os entries de timeline. Nenhum sinônimo.
> **Validado por:** `revisor-coesao`

### Regra 4 — Sprints referenciam épicos pelo nome exato
Nenhum sinônimo, abreviação ou reformulação nos `tags[]` da timeline.
> **Validado por:** `revisor-coesao`

### Regra 5 — Valores numéricos consistentes
Investimento mensal × duração = total. Idênticos entre técnica e comercial se ambas geradas.
> **Validado por:** `revisor-coesao`

### Regra 6 — Mensagens-chave resgatadas
Slide de key_messages resgata mensagens do Atômico Parte 2 — nunca cria mensagens novas.
> **Validado por:** `revisor-estrategico`

### Regra 7 — Premissas consistentes
Técnica e comercial derivam das mesmas premissas do Atômico.
> **Validado por:** `revisor-viabilidade`

---

## Preços de Referência

### Value Stream

| Plano | Preço mensal |
|-------|-------------|
| BX Start | R$ 79.600,00 |
| BX Engage | R$ 122.200,00 |
| BX Accelerate | R$ 158.700,00 |
| BX Pro | A definir — Gate de Viabilidade |

### Sustain

| Plano | Preço mensal | Créditos | SLA |
|-------|-------------|---------|-----|
| Essential | R$ 15.900,00 | 20 | 6h |
| Tuning | R$ 31.800,00 | 35 | 4h |
| Growth | R$ 47.700,00 | 65 | 2h |

---

## Checklist de Qualidade — Antes de salvar qualquer proposta

- [ ] Atômico foi aprovado explicitamente pelo usuário?
- [ ] `resumo_{CLIENTE}.md` gerado com frontmatter YAML completo?
- [ ] Todo épico da lista aparece em ao menos uma entry de timeline?
- [ ] Todos os `tags[]` existem na lista canônica de épicos?
- [ ] Valores de investimento idênticos entre técnica e comercial (se ambas)?
- [ ] `briefing.conditional` tem os 3 campos booleanos?
- [ ] Slide `closing` tem ao menos 2 próximos passos?
- [ ] Tom é coerente com o tipo de decisor definido no Atômico?
- [ ] Slides de key_messages resgatam (não criam) mensagens do Atômico?
- [ ] Review gate: coesão ✅ + estratégico ≥18 + viabilidade factível?
- [ ] Pasta `output/{cliente_slug}/` criada com os 3 arquivos?

---

## Erros Comuns e Soluções

### Pasta de output não criada
**Causa:** `publicador-deck` não criou `output/{cliente_slug}/`.
**Solução:** Verificar se o `cliente_slug` foi passado corretamente (lowercase, sem acentos, sem espaços).

### Épicos divergentes no revisor-coesao
**Causa:** `tags[]` da timeline tem nome diferente do `items[]` de épicos.
**Solução:** Copiar nomes literalmente da lista canônica do Atômico — sem sinônimos.

### Atômico sem resolução de divergência
**Causa:** Assessments conflitam e `gerador-atomico` não aplicou o protocolo.
**Solução:** Relembrar o agent do protocolo: arquitetura → segue arquiteto; escopo → segue especialista; ambíguo → apresentar ao usuário.

### resumo_{CLIENTE}.md com campos em branco
**Causa:** Informação não estava no briefing ou no Atômico.
**Solução:** Preencher `"A CONFIRMAR"` no campo — nunca inventar. Atualizar manualmente após confirmação com o cliente.
