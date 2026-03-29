# Buildbox — Pipeline de Geração de Propostas v2
**Versão:** 2.0 | **Atualizado:** Março de 2026

Este documento descreve o pipeline de geração de propostas usando 4 agents especializados e o motor determinístico `buildbox_engine_v4.py`.

> **REGRA FUNDAMENTAL:** O pipeline é orquestrado pelos commands (`/gerar-propostas`, etc.) que delegam para agents. Cada agent opera com contexto isolado. Nunca pule etapas nem misture responsabilidades entre agents.

---

## O Pipeline — 4 Agents + Orquestrador

```
COMMAND (orquestrador)
  │
  ├─ AGENT: analista-briefing
  │    Input:  briefing / RFP / transcrição
  │    Output: JSON estruturado com análise
  │    Skill:  intelligence.md
  │
  ├─ INTERAÇÃO: Perguntas ao usuário (squad, sustain, cronograma, condicionais)
  │
  ├─ AGENT: gerador-atomico
  │    Input:  JSON do analista + respostas confirmadas
  │    Output: Documento Atômico (Partes 1, 2, 3)
  │    Skill:  intelligence.md
  │
  ├─ INTERAÇÃO: Usuário revisa e aprova Atômico
  │
  ├─ AGENT: gerador-content-json
  │    Input:  Atômico aprovado + tipo de proposta
  │    Output: content_{CLIENTE}_v4.json
  │    Skill:  SKILL.md (schema de tokens)
  │
  ├─ INTERAÇÃO: Usuário valida camadas do diagrama de arquitetura
  │
  ├─ AGENT: executor-engine
  │    Input:  content JSON + caminhos de saída
  │    Output: PPTXs validados
  │    Tools:  Bash (engine Python)
  │
  └─ ENTREGA: PPTXs + resumo ao usuário
```

### Por que agents isolados?

1. **Contexto limpo**: Cada agent entra sem o acúmulo das etapas anteriores. O `executor-engine` não carrega o Atômico inteiro no contexto — só precisa do JSON e dos caminhos.

2. **Qualidade consistente**: O `gerador-content-json` foca exclusivamente em preencher tokens. Não precisa se preocupar com análise de briefing ou execução de engine.

3. **Reuso**: O `analista-briefing` pode ser usado sozinho pra analisar um briefing sem gerar proposta. O `executor-engine` pode re-executar com um JSON corrigido sem refazer tudo.

4. **Paralelismo futuro**: Técnica e comercial podem ser geradas em paralelo pelo `executor-engine` (dois sub-agents simultâneos).

---

## Responsabilidades de cada Agent

### analista-briefing

Lê o briefing e extrai:
- Cliente, Projeto, tipo de demanda
- Dor principal e dores secundárias
- Stack tecnológico (termos exatos do cliente)
- Épicos identificados com nomes canônicos
- Recomendação de squad e justificativa
- Recomendação de cronograma (meses + sprints)
- Flags condicionais (sustain, compromisso, experiência prévia)

**Não gera conteúdo de proposta.** Apenas estrutura fatos.

### gerador-atomico

Recebe a análise + respostas confirmadas e produz o Documento Atômico:

- **Parte 1** — Registro de Fatos Canônicos (dados imutáveis)
- **Parte 2** — Análise Estratégica (posicionamento, mensagens-chave, tom)
- **Parte 3** — Narrativa por Seção (direção de cada capítulo)

**O Atômico é a fonte única de verdade.** Todo conteúdo gerado depois deriva dele.

### gerador-content-json

Transforma o Atômico em tokens preenchidos:

- Consulta a spec do tipo de proposta para saber quais tokens existem
- Preenche cada token respeitando o formato esperado
- Garante coesão: épicos idênticos entre slide 16 e slide 34, valores consistentes entre técnica e comercial
- Valida internamente antes de entregar

### executor-engine

Executa a infraestrutura Python:

1. Setup da pasta do cliente (`setup_cliente.py`)
2. Engine de geração (`buildbox_engine_v4.py`)
3. Diagrama de arquitetura (`draw_architecture.py`)
4. Validação de tokens não substituídos
5. Correção automática (até 2 tentativas)
6. Relatório de execução

---

## Regras de Coesão (aplicam-se a todos os agents)

### Regra 1 — Fonte única de verdade
Todo fato é definido UMA VEZ no Atômico. Slides puxam do Atômico — nunca criam fatos novos.

### Regra 2 — Terminologia canônica
Nome de sistema/épico/stack definido no Atômico aparece idêntico em todos os slides.

### Regra 3 — Épicos imutáveis
Lista de épicos do Atômico aparece idêntica em slide 16 (Épicos), slides de Sprint (34), slide 48 (Squad), slide 34_comercial (Squad Card).

### Regra 4 — Sprints referenciam épicos pelo nome exato
Nenhum sinônimo, abreviação ou reformulação.

### Regra 5 — Valores numéricos consistentes
Meses, sprints, investimento idênticos entre Técnica e Comercial.

### Regra 6 — Mensagens-chave resgatadas
Considerações Finais reforça mensagens do Atômico — nunca cria mensagens novas.

### Regra 7 — Premissas idênticas
Técnica (slide 33) e Comercial (slide 42) têm as mesmas premissas em conteúdo.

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

Cálculo: `valor_mensal × duração_meses`.
BX Pro: "A definir — Gate de Viabilidade em andamento".

---

## Checklist de Qualidade — Antes de entregar qualquer proposta

- [ ] Todo épico mencionado existe na lista canônica do Atômico?
- [ ] Todo sprint referencia épicos pelos nomes exatos?
- [ ] A composição do time é idêntica entre Técnica e Comercial?
- [ ] Os valores de investimento são idênticos entre Técnica e Comercial?
- [ ] As premissas são consistentes entre Técnica e Comercial?
- [ ] O tom é coerente com a calibração definida no Atômico?
- [ ] As mensagens de Considerações Finais resgatam as mensagens-chave?
- [ ] Nenhum slide cria informação nova que contradiga o Atômico?
- [ ] A terminologia é consistente (mesmos nomes para mesmos conceitos)?
- [ ] Os slides condicionais foram incluídos/excluídos conforme as flags?
- [ ] Zero tokens não substituídos nos PPTXs gerados?

---

## Erros Comuns e Soluções

### Tokens não substituídos no output
**Causa:** Chave no content JSON não bate com token no template.
**Solução:** Verificar token exato no spec. Chave deve ser IDÊNTICA: `"[BULLET_1]"`, não `"bullet_1"`.

### Output muito menor que o template
**Causa:** Uso de python-pptx em vez do engine XML.
**Solução:** Sempre usar `buildbox_engine_v4.py`, nunca python-pptx.

### Slide 34 não duplicado
**Causa:** Array `"sprints"` ausente ou vazio.
**Solução:** Chave `"34"` deve ter `{ "sprints": [...] }` com pelo menos 1 objeto.

### Sprint tokens não substituídos
**Causa:** Chaves sem colchetes no array de sprints.
**Solução:** Usar `"[SPRINT_TITULO]"`, não `"titulo"`.

### Squad tokens não substituídos
**Causa:** Chave sem colchetes ou slide errado.
**Solução:** Técnica usa `"48"` e `"49"`. Comercial usa `"34_comercial"` e `"36_comercial"`.
