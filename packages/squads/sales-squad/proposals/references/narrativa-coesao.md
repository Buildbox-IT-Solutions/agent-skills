# Buildbox — Narrativa e Regras de Coesão
**Versão:** 3.0 | **Escopo:** Arco narrativo por seção, regras de coesão, Documento Atômico

---

## Proposta Técnica — Arco Narrativo (11 Seções)

A proposta técnica conta uma história em 11 seções. Cada seção constrói sobre a anterior. O decisor deve conseguir entender o projeto lendo apenas o Sumário Executivo — mas cada capítulo adiciona profundidade.

```
Capa
  Cliente, Projeto, Data
  ↓
1. Sumário Executivo (slides variáveis)
  Contexto → Visão da Build → Abordagem → Estratégia → Resultados → Compromisso
  [O decisor lê só isso e já entende o projeto inteiro]
  ↓
2. Contexto e Objetivos (slides variáveis)
  AS-IS detalhado → objetivos de negócio → objetivos técnicos
  [Do problema para o que precisa mudar]
  ↓
3. Arquitetura e Épicos (slides variáveis)
  Diagrama de arquitetura → lista de épicos
  [Do "o quê" para o "como"]
  ↓
4. Governança de Projeto (slides FIXOS)
  Modelo de governança → gestão de riscos → comunicação → tabela → artefatos
  [Transmitir controle e previsibilidade]
  ↓
5. Estratégia de Testes e Qualidade (slides FIXOS)
  Estratégia → metodologias → homologação
  [Qualidade como pilar]
  ↓
6. Estratégia de Entregas Parciais (slides FIXOS, troca [CLIENTE])
  Conceito → benefícios → redução de risco
  [ROI antecipado, feedback real]
  ↓
7. Plano de Implementação e Cronograma (slides variáveis)
  Premissas → sprint cards (1 por sprint) → evoluções roadmap (opcional) → sustain (opcional)
  [O coração operacional]
  ↓
8. Time de Projeto (slides FIXOS + variáveis)
  Explicação squads (fixo) → infográfico VS (fixo) → detalhes VS (fixo)
  → [bloco Sustain: infográfico + detalhes + tabelas] (OPCIONAL)
  → recomendação VS (variável) → recomendação Sustain (opcional)
  [Pessoas e planos por trás das entregas]
  ↓
9. Hypercare e Transição Operacional (slides FIXOS)
  Go-live → hypercare → transferência para sustain
  [Pós-entrega coberto]
  ↓
10. Diferenciais da Build (slides FIXOS, troca [CLIENTE]/[PROJETO])
  Posicionamento → abordagem → experiência prévia (condicional) → consultiva → parcerias
  [Por que a Buildbox e não outro fornecedor]
  ↓
11. Considerações Finais (slides FIXOS, troca [CLIENTE])
  Compromisso → parceria → próximos passos → agradecimento
  ↓
Encerramento
  Compromisso comercial (CONDICIONAL) → Premissa (fixo) → Contracapa (fixo)
```

---

## Tipos de Slide

| Tipo | O que significa | Ação do gerador |
|------|----------------|-----------------|
| **FIXO** | Texto idêntico em todas as propostas | Copiar literal do golden template |
| **VARIÁVEL** | Gerado pelo robô a partir do Atômico | Preencher com dados do Atômico |
| **OPCIONAL** | Depende de flag da oportunidade | Incluir se condition = true, omitir se false |
| **CONDICIONAL** | Depende de contexto do cliente | Incluir se condition = true |

### Condições

| Flag | Controla |
|------|----------|
| `has_sustain` | Bloco sustain (infográfico, detalhes, tabelas, recomendação) |
| `has_roadmap_extras` | Slide de evoluções de roadmap pós-MVP |
| `has_previous_experience` | Slides de experiência prévia com o cliente |
| `has_compromisso` | Slide de compromisso de revisão comercial |

### Substituições em slides fixos

Mesmo em slides fixos, substituir:
- `[CLIENTE]` → nome do cliente
- `[PROJETO]` → nome do projeto
- `[ANO]` → ano atual

---

## Proposta Comercial — Arco Narrativo

```
Primeira metade: Institucional
  Quem é a Buildbox, como trabalha, modelo de squads, metodologia.
  Slides FIXOS — não mudam entre propostas.
  [Buildbox como parceira estratégica — não fornecedora]
  ↓
Segunda metade: Específica do cliente
  Contexto, objetivos, impacto, squad card, investimento, considerações.
  Conteúdo GERADO a partir do Atômico.
  [Por que a Buildbox PARA ESTE CLIENTE e ESTE PROJETO]
```

A Comercial fala **POR QUE** escolher a Buildbox e **QUANTO** custa.
A Técnica fala **COMO** resolver.
Ambas derivam do mesmo Atômico.

---

## Deck Executivo — Arco Narrativo

```
Capa
  ↓
Contexto e dor (linguagem de negócio — sem jargão técnico)
  ↓
Nossa solução (outcomes, não features)
  ↓
Por que a Buildbox (1-2 diferenciais relevantes para o C-level)
  ↓
Épicos macro e cronograma (fases, não sprints detalhados)
  ↓
Squad e investimento
  ↓
Closing: UMA mensagem + próximo passo concreto
```

---

## 9 Regras de Coesão

### Regra 1 — Fonte única de verdade
Todo fato é definido UMA VEZ no Atômico. Slides derivam do Atômico — nunca criam fatos novos.
> **Quem valida:** `revisor-coesao`

### Regra 2 — Terminologia canônica
Se o Atômico define "Q4P", toda ocorrência usa "Q4P". Sem variações, sem sinônimos.
> **Quem valida:** `revisor-coesao`

### Regra 3 — Épicos são imutáveis
A lista de épicos no slide de seção 3 (formato "Épico [N]. [Nome]") = `epicos_relacionados` de todos os sprint cards (formato "E[N] - [Nome]"). Mesmo nome, mesma grafia.
> **Quem valida:** `revisor-coesao`

### Regra 4 — Sprints referenciam épicos pelo nome exato
`epicos_relacionados` de cada sprint card usa formato "E[N] - [Nome]" com o nome exato da lista canônica. Nenhum sinônimo.
> **Quem valida:** `revisor-coesao`

### Regra 5 — Valores numéricos consistentes
Investimento mensal x duração = total. Idênticos entre técnica e comercial quando ambas existem.
> **Quem valida:** `revisor-coesao`

### Regra 6 — Mensagens-chave são resgatadas, não criadas
Os slides de considerações finais reforçam o que já foi dito no Atômico Parte 2. Nunca inventam.
> **Quem valida:** `revisor-estrategico`

### Regra 7 — Premissas são as mesmas
Técnica e comercial derivam das mesmas premissas do Atômico. Podem diferir em nível de detalhe, nunca em substância.
> **Quem valida:** `revisor-viabilidade`

### Regra 8 — Slides fixos são intocáveis
Slides com `content_type: "fixed"` no template são copiados literal. Só substituir [CLIENTE], [PROJETO], [ANO].
> **Quem valida:** `revisor-coesao`

### Regra 9 — Sprint cards por sprint, não por épico
Cada sprint card representa uma sprint (quinzenal). Uma sprint pode cobrir partes de múltiplos épicos.
> **Quem valida:** `revisor-coesao`

---

## Documento Atômico — Estrutura

### Parte 1 — Registro de Fatos Canônicos
- Cliente, Projeto, Data, Ano
- Squad e composição exata
- Cronograma (meses, sprints)
- Investimento (valores — sem arredondamento)
- **Lista definitiva de épicos** (nomes canônicos, validados pelo arquiteto)
- Mapeamento sprint → épicos
- Stack tecnológico (termos exatos do cliente)
- Premissas
- Flags condicionais (has_sustain, has_roadmap_extras, has_previous_experience, has_compromisso)

### Parte 2 — Análise Estratégica
- Contexto real do cliente (integra visão técnica + visão de produto)
- Dor principal e secundárias
- Posicionamento Buildbox para este caso
- Mensagens-chave (4-5 — verificáveis e específicas)
- Diferenciais relevantes
- Tom calibrado por tipo de decisor

### Parte 3 — Narrativa por Seção
Para cada seção: o que comunicar, quais fatos da Parte 1 usar, como conecta com a seção anterior e a seguinte.

---

## Formato do content_json (v2)

O JSON de output usa um array de slides com layouts do catálogo Turing v2:

```json
{
  "type": "tecnica",
  "client": "Nome do Cliente",
  "project": "Nome do Projeto",
  "slug": "slug-do-cliente",
  "generated_at": "2026-04-01",
  "slides": [
    {
      "id": 1,
      "layout": "cover",
      "section": null,
      "theme": "dark",
      "content": { "tipo_proposta": "Proposta Técnica", "cliente": "...", "projeto": "...", "data": "..." }
    }
  ]
}
```

**Por que este formato:** Cada slide tem `id` sequencial, `layout` do catálogo, `section` para agrupamento, `theme` para aparência visual, e `content` com os dados semânticos. O renderer Turing interpreta layout + theme para decidir a renderização.

Consultar `references/json-schema-spec.md` para especificação completa dos layouts e campos.
