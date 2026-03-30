---
name: proposta-executiva
description: Gera deck executivo condensado (~12 slides) da Buildbox para C-levels. Pipeline enxuto + review gate + publicador.
---

# /proposta-executiva — Orquestrador (deck executivo)

Gera o Deck Executivo Buildbox — ~12 slides otimizados para C-levels e comitês de 20-30 minutos.

**Atalho:** Se já existem Atômico e content JSON aprovados, pule direto para ETAPA 6 (review gate).

## O que é o Deck Executivo

Não é um resumo da proposta técnica — é uma **narrativa de negócio** que abre portas.

- Foco em valor de negócio, não em arquitetura
- Linguagem executiva, sem jargão técnico
- Máximo 12 slides, **uma mensagem por slide**
- Termina com próximo passo concreto e específico

## Pipeline

```
ETAPA 0 → Perguntas iniciais (nome do cliente/projeto + mensagem principal)
ETAPA 1 → analista-briefing          → Análise (tom = executivo)
ETAPA 2 → 3 perguntas simplificadas
ETAPA 3 → [especialistas opcionais]
ETAPA 4 → gerador-atomico            → Atômico com tom EXECUTIVO (usuário aprova)
ETAPA 4b → gerador-resumo-oportunidade → resumo_{CLIENTE}.md
ETAPA 5 → gerador-content-json       → content_{CLIENTE}_turing.json (tipo=executiva, ~12 slides)
ETAPA 6 → REVIEW GATE
         ├─ revisor-coesao
         ├─ revisor-estrategico       → PESO EXTRA em tom C-level
         └─ revisor-viabilidade
ETAPA 7 → publicador-deck            → output/{cliente_slug}/
ETAPA 8 → Entrega com caminhos dos arquivos
```

## Perguntas iniciais (ETAPA 0)

**P0. Cliente e projeto**
> "Qual o nome do cliente e do projeto? (usado como slug para a pasta de output)"

**Após receber o slug**, verifique se existe `output/{slug}/STATE.md` com `status: in_progress`:

```
SE output/{slug}/STATE.md existe E status != "completed":
  → Informar: "Encontrei uma execução pausada para [cliente] em [current_phase]. Deseja retomar de onde parou ou iniciar do zero?"
  → SE retomar: carregar outputs disponíveis e pular fases já marcadas [x]
  → SE iniciar do zero: prosseguir normalmente

SE não existe: criar STATE.md com status: in_progress, command: /proposta-executiva
```

Atualizar STATE.md ao concluir cada fase: marcar `[x]`, atualizar `current_phase`, registrar outputs.

**P-exec. Mensagem principal**
> "Qual a UMA mensagem que o decisor C-level precisa levar desta reunião?"
> (Esta mensagem deve aparecer com destaque no closing e guiar o arco narrativo)

## Perguntas simplificadas (ETAPA 2 — apenas 3)

**P1. Squad e investimento**
> "Recomendo [squad] a R$ [valor]/mês, [N] meses. Total R$ [total]. Confirmar?"

**P2. Cronograma macro**
> "[N] meses, [X] sprints. Confirmar?"

**P3. Condicionais**
> "Exibir valores de investimento? [Sim / Não]"

*(Sustain e condicionais de compromisso/experiência omitidos — executiva tem foco máximo)*

## Instrução extra para o gerador-atomico

> "Tom calibrado: EXECUTIVO. Decisor C-level. Foco em risco, valor de negócio e diferencial estratégico. Sem detalhes técnicos profundos. Cada slide deve ter UMA mensagem que o decisor leva da reunião. A mensagem principal da P-exec deve aparecer explicitamente no Atômico Parte 2 e ser resgatada no closing."

## Instrução para o gerador-content-json

Gerar array de ~12 slides com foco em:
- `cover` — capa
- `bullets` — contexto e dor (linguagem de negócio)
- `text` — entendimento do problema (narrativo, sem jargão técnico)
- `bullets` — visão da solução (outcomes, não features)
- `bullets` — por que a Buildbox (diferenciais relevantes para este C-level)
- `bullets` — épicos macro (2-3 linhas por épico, valor de negócio)
- `timeline` — cronograma macro simplificado (fases, não sprints detalhados)
- `squad` — squad e investimento
- `bullets` ou `text` — mensagens-chave
- `closing` — próximo passo CONCRETO (não "entraremos em contato")

## Review Gate — ajuste para executiva

O `revisor-estrategico` avalia com critérios adicionais específicos para deck executivo:

- C3 (tom) tem peso MÁXIMO — qualquer linguagem técnica profunda é nota 1
- Cada slide funciona sozinho? O decisor pode entrar no meio da apresentação e entender?
- A mensagem principal da P-exec aparece com clareza no closing?
- O closing tem próximo passo concreto — data, ação, responsável?

### Matriz de decisão (mesma do /gerar-propostas)

## Entrega

```
✅ Deck executivo gerado

Cliente: [CLIENTE] / [PROJETO]
Slides: ~12
Mensagem principal: [mensagem da P-exec]
Próximo passo proposto: [do slide closing]

--- Review Gate ---
Coesão: ✅/⚠️
Estratégico: ✅/⚠️ ([score]/28) — tom executivo validado
Viabilidade: ✅/⚠️

--- Arquivos salvos ---
output/{cliente_slug}/content_{cliente_slug}_turing.json
output/{cliente_slug}/atomico_{cliente_slug}.md
output/{cliente_slug}/resumo_{cliente_slug}.md
```
