# JSON Schema Spec — Turing Renderer
**Versão:** 2.0 | **Escopo:** Contrato entre gerador-content-json e o renderer Turing

---

## Estrutura raiz

```json
{
  "type": "tecnica | comercial | executiva",
  "client": "Nome do cliente",
  "project": "Nome do projeto",
  "slug": "slug-do-cliente",
  "generated_at": "YYYY-MM-DD",
  "slides": [ ...array de slides... ]
}
```

**8 regras do Turing (invioláveis):**
1. `slides` é sempre um array
2. IDs sequenciais iniciando em 1
3. Sem tokens `[BRACKET]` — textos direto nos valores
4. Sem campos condicionais (ex: `show_investment: false`)
5. O nome do `layout` descreve o template — o renderer decide a aparência
6. Textos direto nos valores — sem placeholders
7. Contagem de slides é livre — o gerador decide quantos são necessários
8. `back_cover` é sempre o último slide

---

## Campos obrigatórios de cada slide

Todo slide no array `slides` tem estes campos:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | number | Sequencial a partir de 1, sem gaps |
| `layout` | string | Nome do layout (ver catálogo abaixo) |
| `section` | number \| null | Número da seção (1-11) ou null para slides fora de seção |
| `theme` | string | `dark`, `green`, `purple`, `light` |
| `content_type` | string | `fixed`, `variable`, `optional`, `conditional` |
| `content` | object | Conteúdo do slide (campos variam por layout) |
| `condition` | string | *Apenas para optional/conditional.* Flag que determina inclusão |
| `_notes` | string | *Opcional.* Instruções internas para o gerador, ignoradas pelo renderer |

### Temas visuais

| Tema | Aparência |
|------|-----------|
| `dark` | Fundo preto com gradiente roxo lateral, textos brancos |
| `green` | Fundo verde menta (#3EB489), textos pretos |
| `purple` | Fundo roxo, textos brancos |
| `light` | Fundo branco/cinza com textura sutil, textos pretos |

### Tipos de conteúdo

| Tipo | Significado |
|------|-------------|
| `fixed` | Texto idêntico em todas as propostas. Gerador copia literal do template. |
| `variable` | Gerado pelo robô a partir do Documento Atômico. |
| `optional` | Incluído apenas se `condition` for true na oportunidade. Pode ser fixed ou variable internamente. |
| `conditional` | Similar a optional — slide aparece apenas quando condição é satisfeita. |

### Condições disponíveis

| Condição | Quando é true |
|----------|---------------|
| `has_sustain` | Oportunidade inclui Squad Sustain pós-projeto |
| `has_roadmap_extras` | Há itens de roadmap fora do escopo das sprints mapeadas |
| `has_previous_experience` | Existe relacionamento anterior Buildbox–cliente |
| `has_compromisso` | Incluir slide de compromisso de parceria comercial |

---

## Catálogo de layouts

### `cover`
Capa da proposta.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `tipo_proposta` | string | sim | "Proposta Técnica", "Proposta Comercial", etc. |
| `cliente` | string | sim | Nome do cliente |
| `projeto` | string | sim | Nome do projeto |
| `data` | string | sim | Data por extenso (ex: "1 de abril de 2026") |

```json
{
  "id": 1, "layout": "cover", "section": null, "theme": "dark",
  "content_type": "variable",
  "content": {
    "tipo_proposta": "Proposta Técnica",
    "cliente": "Rede ANCORA",
    "projeto": "Plataforma Digital de Vendas",
    "data": "1 de abril de 2026"
  }
}
```

---

### `section_divider`
Divisor de seção numerado. Sempre theme `dark`.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `secao` | string | sim | Número da seção ("1" a "11") |
| `titulo` | string | sim | Título da seção |

```json
{
  "id": 2, "layout": "section_divider", "section": 1, "theme": "dark",
  "content_type": "fixed",
  "content": { "secao": "1", "titulo": "Sumário Executivo" }
}
```

---

### `section_divider_with_subtitle`
Variante do section_divider com subtítulo adicional.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `secao` | string | sim | Número da seção |
| `titulo` | string | sim | Título da seção |
| `subtitulo` | string | sim | Texto complementar abaixo do título |

```json
{
  "id": 36, "layout": "section_divider_with_subtitle", "section": 8,
  "theme": "dark", "content_type": "fixed",
  "content": {
    "secao": "8", "titulo": "Time de Projeto",
    "subtitulo": "Como funcionam os Squads da Buildbox e o que estamos sugerindo para o projeto?"
  }
}
```

---

### `content_bullets`
Slide de bullets com título e tag opcional. O layout mais usado — aparece em todos os temas.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo (geralmente "N. Nome da Seção") |
| `tag` | string | não | Label/tag verde (ou roxo em fundo verde) como subtítulo |
| `intro` | string | não | Parágrafo introdutório antes dos bullets |
| `bullets` | string[] | sim | Lista de bullets (máximo 6 por slide) |

**Split:** se > 6 bullets, criar slide adicional com `titulo` + `" (continuação)"`.

```json
{
  "id": 3, "layout": "content_bullets", "section": 1, "theme": "dark",
  "content_type": "variable",
  "content": {
    "titulo": "1. Sumário Executivo",
    "tag": "Contexto do Projeto",
    "bullets": [
      "O cliente enfrenta desafios de digitalização no processo de vendas...",
      "A operação atual depende de processos manuais...",
      "A Buildbox propõe uma solução integrada..."
    ]
  }
}
```

---

### `content_bullets_subheadings`
Slide com múltiplos grupos de conteúdo, cada um com subtítulo próprio.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `tag` | string | não | Label/tag como subtítulo do slide |
| `intro` | string | não | Parágrafo introdutório antes dos grupos |
| `grupos` | array | sim | Array de grupos (máximo 3 por slide) |
| `grupos[].subtitulo` | string | sim | Título do grupo |
| `grupos[].bullets` | string[] | sim | Bullets do grupo |

**Split:** se > 3 grupos, criar slide adicional.

```json
{
  "id": 17, "layout": "content_bullets_subheadings", "section": 4,
  "theme": "dark", "content_type": "fixed",
  "content": {
    "titulo": "4. Governança de Projeto",
    "tag": "Modelo de Governança Sugerido",
    "grupos": [
      {
        "subtitulo": "Objetivo da Governança",
        "bullets": [
          "Garantir previsibilidade e controle sem travar a execução.",
          "Assegurar alinhamento contínuo entre negócio e tecnologia."
        ]
      },
      {
        "subtitulo": "Proposta de Modelo de Governança 'híbrido'",
        "bullets": [
          "Governança preditiva (PMI) para marcos, orçamento e riscos.",
          "Execução iterativa e incremental (Ágil) para entregas.",
          "Entregas incrementais em produção com janelas de aprovação."
        ]
      }
    ]
  }
}
```

---

### `content_paragraph`
Slide de texto corrido (parágrafos, NÃO bullets). Usado para posicionamento, compromissos e textos narrativos.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `tag` | string | não | Label/tag como subtítulo |
| `subtitulo_destaque` | string | não | Subtítulo em negrito/destaque |
| `paragrafos` | string[] | sim | Array de parágrafos de texto corrido |
| `bullets` | string[] | não | Bullets opcionais após os parágrafos |

```json
{
  "id": 8, "layout": "content_paragraph", "section": 1, "theme": "dark",
  "content_type": "variable",
  "content": {
    "titulo": "1. Sumário Executivo",
    "tag": "Compromisso",
    "paragrafos": [
      "A Build deseja se consolidar como a **parceira estratégica do Cliente**, comprometida não apenas com a entrega dos projetos, mas com a construção de soluções sustentáveis e escaláveis que **tragam o sucesso de curto e longo prazo** da organização."
    ]
  }
}
```

---

### `content_long_text`
Slide de texto denso e longo, sem bullets. Usado para premissas e disclaimers.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `subtitulo` | string | não | Subtítulo em destaque (verde) |
| `paragrafos` | string[] | sim | Array de parágrafos longos |

```json
{
  "id": 64, "layout": "content_long_text", "section": null, "theme": "dark",
  "content_type": "fixed",
  "content": {
    "titulo": "Premissa",
    "subtitulo": "Execução ágil com escopo controlado",
    "paragrafos": [
      "A Buildbox trabalha com metodologia ágil...",
      "Durante a fase de discovery...",
      "O escopo descrito nesta proposta..."
    ]
  }
}
```

---

### `content_two_columns`
Slide com duas colunas de bullets lado a lado.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `tag` | string | não | Label/tag como subtítulo |
| `coluna_esquerda` | object | sim | `{ subtitulo, bullets[] }` |
| `coluna_direita` | object | sim | `{ subtitulo, bullets[] }` |

**Máximo:** 5 bullets por coluna.

```json
{
  "id": 19, "layout": "content_two_columns", "section": 4, "theme": "dark",
  "content_type": "fixed",
  "content": {
    "titulo": "4. Governança de Projeto",
    "tag": "Gestão de Riscos e Issues",
    "coluna_esquerda": {
      "subtitulo": "Processo de Gestão",
      "bullets": ["Identificação", "Classificação", "Definição de plano"]
    },
    "coluna_direita": {
      "subtitulo": "Resultados Esperados",
      "bullets": ["Antecipação", "Redução de impactos", "Maior previsibilidade"]
    }
  }
}
```

---

### `diagram_centered`
Espaço para diagrama ou imagem centralizada.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título do diagrama |
| `descricao` | string | não | Descrição textual do diagrama |
| `image_url` | string | sim | URL da imagem ou `""` para upload manual posterior |
| `legenda` | string | não | Legenda abaixo do diagrama |

**Duplicável:** projeto com N diagramas = N slides `diagram_centered`.

```json
{
  "id": 14, "layout": "diagram_centered", "section": 3, "theme": "dark",
  "content_type": "variable",
  "content": {
    "titulo": "Arquitetura Geral da Solução",
    "descricao": "Diagrama de arquitetura cloud AWS com microserviços.",
    "image_url": "",
    "legenda": "Este slide pode ser quebrado em mais slides se necessário."
  }
}
```

---

### `sprint_card`
Card de sprint individual. Sempre theme `green`. **1 slide por sprint** (não por épico).

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título da seção (ex: "7. Plano de Implementação...") |
| `tag` | string | sim | Label com info do MVP (ex: "Plano de Implementação \| MVP em 4 meses") |
| `sprint_numero` | string | sim | Número da sprint ("1", "2", etc.) |
| `sprint_nome` | string | sim | Nome descritivo da sprint |
| `objetivo` | string | sim | Objetivo principal da sprint |
| `entregas` | string[] | sim | Lista de entregas (máximo 6) |
| `epicos_relacionados` | string | sim | Épicos endereçados nesta sprint (formato: "E[N] - [Nome] \| E[N] - [Nome]") |

**Duplicável:** projeto com N sprints = N slides `sprint_card`.
**Split de entregas:** se > 6 entregas, criar segundo sprint_card com mesmo sprint_numero + `"parte": "2/2"`.

```json
{
  "id": 33, "layout": "sprint_card", "section": 7, "theme": "green",
  "content_type": "variable",
  "content": {
    "titulo": "7. Plano de Implementação e Cronograma Macro",
    "tag": "Plano de Implementação | MVP em 4 meses (8 Sprints quinzenais)",
    "sprint_numero": "1",
    "sprint_nome": "Foundation & Discovery",
    "objetivo": "Estabelecer fundações técnicas e realizar discovery profunda.",
    "entregas": [
      "Setup de infraestrutura cloud",
      "Pipeline CI/CD configurado",
      "Discovery de produto concluída",
      "Protótipos de alta fidelidade validados"
    ],
    "epicos_relacionados": "E1 - Infraestrutura | E2 - Discovery"
  }
}
```

---

### `governance_table`
Tabela de governança com múltiplas colunas. Sempre theme `purple`.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `subtitulo` | string | não | Subtítulo da tabela |
| `colunas` | string[] | sim | Headers das colunas |
| `linhas` | array[] | sim | Array de arrays (cada sub-array = 1 linha da tabela) |
| `rodape` | object | não | `{ titulo, bullets[] }` — conteúdo abaixo da tabela |

```json
{
  "id": 21, "layout": "governance_table", "section": 4, "theme": "purple",
  "content_type": "fixed",
  "content": {
    "titulo": "4. Governança de Projeto",
    "subtitulo": "Comunicação & Cadência",
    "colunas": ["Instância", "Finalidade", "Participantes", "Periodicidade"],
    "linhas": [
      ["Comitê Executivo", "Decisões estratégicas", "C-Level + PM", "Mensal"],
      ["Comitê Operacional", "Acompanhamento tático", "PM + TL + PO", "Quinzenal"]
    ],
    "rodape": {
      "titulo": "Fluxo de Escalonamento",
      "bullets": ["Time → Comitê Operacional → Comitê Executivo"]
    }
  }
}
```

---

### `incidents_table`
Tabela de chamados de incidentes (bloco Sustain). Sempre theme `light`.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `tag` | string | não | Label/tag |
| `intro` | string | não | Texto explicativo antes da tabela |
| `colunas` | string[] | sim | Headers |
| `linhas` | array[] | sim | Linhas da tabela |

---

### `improvements_table`
Tabela de chamados de melhorias (bloco Sustain). Sempre theme `light`.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Título no topo |
| `subtitulo` | string | não | Subtítulo |
| `intro` | string | não | Texto explicativo antes da tabela |
| `colunas` | string[] | sim | Headers |
| `linhas` | array[] | sim | Linhas da tabela |

---

### `squad_plans_infographic`
Infográfico dos planos de Squad Value Stream. Usa imagem pronta + dados estruturados.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Pergunta/título no topo |
| `image_url` | string | sim | URL da imagem do infográfico ou `""` |
| `planos` | array | sim | Array de planos com nome, descricao, preco |
| `equipe_apoio` | string[] | sim | Lista de papéis da equipe de apoio |

```json
{
  "id": 38, "layout": "squad_plans_infographic", "section": 8,
  "theme": "dark", "content_type": "fixed",
  "content": {
    "titulo": "Como funcionam os Squads de Value Stream da Buildbox?",
    "image_url": "",
    "planos": [
      { "nome": "Start", "preco": "R$ 79.600" },
      { "nome": "Engage", "preco": "R$ 122.200" },
      { "nome": "Accelerate", "preco": "R$ 158.700" },
      { "nome": "Pro", "preco": "customizada" }
    ],
    "equipe_apoio": ["Product Manager", "Tech Lead", "QA", "Arquiteto Cloud"]
  }
}
```

---

### `sustain_plans_infographic`
Infográfico dos planos de Squad Sustain. Usa imagem pronta.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | Pergunta/título no topo |
| `image_url` | string | sim | URL da imagem ou `""` |
| `planos` | array | sim | Array de planos com nome, descricao, preco |

---

### `squad_recommendation_card`
Card de recomendação de squad (VS ou Sustain).

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `titulo` | string | sim | "Time de Projeto Sugerido" |
| `subtitulo` | string | sim | "Plano para o Squad Value Stream" ou "Plano para o Squad Sustain" |
| `plano` | string | sim | Nome do plano recomendado (Start, Engage, Accelerate, Pro, Essential, Tuning, Growth) |
| `descricao` | string | sim | Descrição do squad no contexto do projeto |
| `justificativa` | string | sim | Por que este plano foi recomendado |

```json
{
  "id": 47, "layout": "squad_recommendation_card", "section": 8,
  "theme": "dark", "content_type": "variable",
  "content": {
    "titulo": "Time de Projeto Sugerido",
    "subtitulo": "Plano para o Squad Value Stream",
    "plano": "Engage",
    "descricao": "Squad multidisciplinar com 6 profissionais dedicados.",
    "justificativa": "O plano Engage é ideal para projetos de médio porte que exigem entregas contínuas com acompanhamento de produto."
  }
}
```

---

### `back_cover`
Contracapa. Sempre o último slide, sempre theme `dark`.

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `logo` | string | sim | "buildbox" |
| `tagline` | string | sim | "Building Impact, Driven by Purpose" |
| `enderecos` | string[] | sim | Lista de endereços |
| `ano` | string | sim | Ano atual |

---

## Layouts removidos (v1 → v2)

| Layout antigo | Substituído por |
|---------------|-----------------|
| `splash` | Removido — não entra na proposta |
| `content_green_bg` | `content_bullets` com `theme: "green"` |
| `content_purple_bg` | `content_bullets` com `theme: "purple"` |
| `content_light_bg` | `content_bullets` com `theme: "light"` |
| `squad_cards_vs` | `squad_plans_infographic` (imagem pronta) |
| `squad_cards_sustain` | `sustain_plans_infographic` (imagem pronta) |
| `squad_recommendation` | `squad_recommendation_card` |
| `text_hero_light` | `content_paragraph` |

**Decisão:** Na v1, o tema (green, purple, light) era codificado no nome do layout. Na v2, o tema é um campo separado (`theme`), e o layout descreve apenas a estrutura. Isso reduz a quantidade de layouts e unifica o comportamento.

---

## Regra de split

Quando o conteúdo de um slide excede a capacidade do layout:

1. **Criar slide adicional imediatamente após** com o mesmo `layout`
2. **No título do slide adicional**: acrescentar `" (continuação)"` ao titulo, OU usar campo `parte: "N/N"` para sprint_cards
3. **IDs continuam sequenciais** — o split é transparente para o renderer

### Quando aplicar split

| Situação | Ação |
|----------|------|
| `content_bullets` com > 6 items | Dividir em 2 slides, título do segundo com `" (continuação)"` |
| `sprint_card` com > 6 entregas | Segundo card com mesmo sprint_numero + `parte: "2/2"` |
| `content_bullets_subheadings` com > 3 grupos | Dividir em 2 slides |
| Coluna de `content_two_columns` com > 5 bullets | Considerar split em dois slides de bullets simples |

### Quando NÃO aplicar split

- Para layouts fixos: `back_cover`, `cover`, `section_divider`
- Para tabelas com linhas ≤ ao máximo definido
- Prefira bullets concisos a split desnecessário

---

## Estrutura de seções da proposta técnica

| Seção | Título | Slides típicos |
|-------|--------|----------------|
| null | Capa | 1 |
| 1 | Sumário Executivo | 2-8 |
| 2 | Contexto e Objetivos do Projeto | 9-12 |
| 3 | Arquitetura Geral da Solução | 13-15 |
| 4 | Governança de Projeto | 16-22 |
| 5 | Estratégia de Testes e Qualidade | 23-26 |
| 6 | Estratégia de Entregas Parciais | 27-30 |
| 7 | Plano de Implementação e Cronograma | 31-35 |
| 8 | Time de Projeto | 36-48 |
| 9 | Hypercare e Transição Operacional | 49-52 |
| 10 | Diferenciais da Build | 53-59 |
| 11 | Considerações Finais | 60-62 |
| null | Compromisso / Premissa / Contracapa | 63-65 |

---

## Checklist do gerador antes de salvar o JSON

- [ ] Nenhum bullet excede o máximo do layout
- [ ] Sprint cards organizados por sprint (não por épico)
- [ ] `back_cover` é o último slide do array
- [ ] IDs sequenciais de 1 a N sem gaps
- [ ] Nenhum campo tem valor vazio exceto `image_url` em `diagram_centered`
- [ ] Nenhum token `[BRACKET]` ou `{{placeholder}}` presente
- [ ] Nenhum campo booleano ou condicional no root ou nos slides
- [ ] Slides fixos copiados literalmente do template (com substituição de [CLIENTE]/[PROJETO] apenas)
- [ ] Slides opcionais incluídos/excluídos conforme condições da oportunidade
- [ ] Todos os slides têm `theme` definido
- [ ] Todos os slides têm `content_type` definido
- [ ] Seções na ordem correta (1 a 11)
