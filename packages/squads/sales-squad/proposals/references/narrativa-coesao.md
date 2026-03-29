# Buildbox — Narrativa e Regras de Coesão
**Versão:** 2.0 | **Escopo:** Arco narrativo por seção, regras de coesão, Documento Atômico

---

## Proposta Técnica — Arco Narrativo

A proposta técnica conta uma história em sequência lógica. Cada seção constrói sobre a anterior. O decisor deve conseguir entender o projeto lendo apenas o sumário executivo — mas cada capítulo adiciona profundidade.

```
Sumário Executivo
  Contexto → Visão → Abordagem → Execução → Resultados
  [O decisor lê só isso e já entende o projeto inteiro]
  ↓
Contexto e Objetivos
  Demonstrar que a Buildbox entendeu profundamente o cenário.
  AS-IS detalhado → objetivos de negócio → objetivos técnicos
  [Do problema para o que precisa mudar]
  ↓
Arquitetura e Épicos
  Mostrar competência técnica e visão de solução.
  Abordagem macro → lista de épicos → detalhamento por épico
  [Do "o quê" para o "como"]
  ↓
Governança e Riscos
  Transmitir controle e previsibilidade.
  Metodologia → gestão de riscos → comunicação → artefatos
  [Reduzir percepção de risco do decisor]
  ↓
Plano de Implementação
  O coração operacional — cronograma, sprints, premissas.
  Sprints → épicos referenciados → entregas por sprint
  [Épicos e sprints DEVEM ser idênticos ao Atômico]
  ↓
Time de Projeto
  Justificar a composição do squad e o plano escolhido.
  [Pessoas por trás das entregas]
  ↓
Diferenciais e Mensagens-Chave
  Por que a Buildbox e não outro fornecedor.
  [Diferenciais ESPECÍFICOS ao contexto, nunca genéricos]
  ↓
Considerações Finais
  Fechar com compromisso e próximos passos.
  [RESGATA mensagens do Atômico — NUNCA cria mensagens novas]
```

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

Cada slide tem uma mensagem. O decisor pode entrar no meio e entender.

---

## 7 Regras de Coesão

### Regra 1 — Fonte única de verdade
Todo fato é definido UMA VEZ no Atômico. Slides derivam do Atômico — nunca criam fatos novos.
> **Quem valida:** `revisor-coesao`

### Regra 2 — Terminologia canônica
Se o Atômico define "Q4P", toda ocorrência usa "Q4P". Sem variações, sem sinônimos, sem abreviações não documentadas.
> **Quem valida:** `revisor-coesao`

### Regra 3 — Épicos são imutáveis
`items[]` do slide de lista de épicos = `tags[]` de todos os entries de timeline. Mesmo nome, mesma grafia.
> **Quem valida:** `revisor-coesao`

### Regra 4 — Sprints referenciam épicos pelo nome exato
`tags[]` de cada sprint = nome exato da lista canônica. Nenhum sinônimo, abreviação ou reformulação.
> **Quem valida:** `revisor-coesao`

### Regra 5 — Valores numéricos consistentes
Investimento mensal × duração = total. Idênticos entre técnica e comercial quando ambas existem.
> **Quem valida:** `revisor-coesao`

### Regra 6 — Mensagens-chave são resgatadas, não criadas
O slide de mensagens-chave e o closing reforçam o que já foi dito no Atômico Parte 2. Nunca inventam.
> **Quem valida:** `revisor-estrategico`

### Regra 7 — Premissas são as mesmas
Técnica e comercial derivam das mesmas premissas do Atômico. Podem diferir em nível de detalhe, nunca em substância.
> **Quem valida:** `revisor-viabilidade`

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
- Flags condicionais (compromisso, experiência prévia, exibir investimento)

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

## Formato do content_json

O JSON de output usa um array de slides com primitivos de layout:

```json
{
  "type": "tecnica|comercial|executiva",
  "briefing": {
    "conditional": { "compromisso": false, "experiencia_previa": false, "exibir_investimento": false },
    "squads": []
  },
  "slides": [
    { "key": "nome_livre", "layout": "um_dos_8_primitivos", "data": { ... } }
  ]
}
```

**Por que este formato:** O `key` é semântico e livre — se a proposta evoluir e uma seção deixar de existir ou mudar de nome, basta alterar o objeto no array. Nenhum schema externo quebra. Os 8 layouts (`cover`, `bullets`, `text`, `two_col`, `timeline`, `squad`, `investment`, `closing`) são primitivos estáveis do renderer Turing.
