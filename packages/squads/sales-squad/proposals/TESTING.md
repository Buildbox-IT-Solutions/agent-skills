# Guia de Teste — buildbox-proposals v3.1

## Estratégia de teste

Testar em 3 níveis: agents isolados, pipeline parcial, pipeline completo.

---

## Nível 1 — Agents isolados (sem pipeline)

Objetivo: validar que cada agent funciona sozinho antes de orquestrar.

### Teste 1.1 — analista-briefing

Passe um briefing real ou o exemplo fictício (`content_examples/content_exemplo_ficticio_v5.json`) e verifique:
- [ ] Retorna JSON estruturado com todos os campos
- [ ] Squad recomendado faz sentido pro escopo
- [ ] Épicos extraídos cobrem o briefing
- [ ] Terminologia usa os termos do cliente (não jargão Buildbox)

### Teste 1.2 — arquiteto-solucao

Passe o JSON do teste 1.1 + respostas confirmadas (squad, cronograma):
- [ ] Assessment tem as 6 seções completas
- [ ] Drivers priorizados (não todos com peso igual)
- [ ] Integrações analisadas individualmente com complexidade real
- [ ] Riscos específicos ao projeto (não genéricos)
- [ ] Kit de diagramas recomendado coerente com complexidade
- [ ] Seção 6 contém descrição textual dos diagramas (sem código)

### Teste 1.3 — especialista-produto

Passe o JSON do teste 1.1 + respostas confirmadas:
- [ ] Assessment tem as 5 seções completas
- [ ] Problem statement com personas e dores reais
- [ ] Outcomes mensuráveis (não vagos)
- [ ] Jornada do usuário com pontos de fricção

### Teste 1.4 — gerador-atomico

Passe o JSON do analista + assessment do arquiteto + assessment do produto + respostas:
- [ ] Parte 1 completa com todos os fatos canônicos
- [ ] Parte 2 enriquecida pelos assessments (não superficial)
- [ ] Parte 3 cobre todos os 10 capítulos

### Teste 1.5 — gerador-diagrama-c4

Passe o assessment arquitetural com seção 6 preenchida:
- [ ] Kit determinado corretamente (enxuto/intermediário/robusto)
- [ ] Arquivos `.d2`, `.svg`, `.png` gerados em `output/{slug}/diagrams/`
- [ ] PNGs com fundo transparente (TrueColorAlpha)
- [ ] `diagrams_manifest.json` gerado com metadados corretos
- [ ] Layout horizontal/widescreen (`direction: right`)
- [ ] Sem título/subtítulo nos diagramas
- [ ] Sem `shape: person` (usa rectangle com border-radius)

### Teste 1.6 — gerador-content-json

Passe o Atômico do teste 1.4:
- [ ] JSON válido (parseia sem erro)
- [ ] Schema v2: slides com `id`, `layout`, `section`, `theme`, `content`
- [ ] Nenhum campo v1 residual (`_notes`, `condition`, `content_type`, `key`, `data`)
- [ ] Todos os slides têm conteúdo preenchido
- [ ] Épicos consistentes entre slide de roadmap e sprint cards
- [ ] `back_cover` é o último slide

### Teste 1.7 — gerador-sprint-cards

Passe o Atômico + content JSON:
- [ ] Sprint cards gerados para todas as sprints
- [ ] `sprint_planning_{slug}.md` legível e coerente
- [ ] Épicos cobertos por sprint batem com o roadmap

### Teste 1.8 — revisor-coesao

Passe o content JSON + Atômico:
- [ ] Relatório gerado com formato correto
- [ ] Identifica corretamente épicos consistentes (ou divergentes)
- [ ] Valida estrutura JSON e campos obrigatórios

### Teste 1.9 — revisor-estrategico

Passe o Atômico + content JSON:
- [ ] Aplica teste do concorrente
- [ ] Identifica se diferenciais são genéricos ou específicos
- [ ] Avalia tom corretamente
- [ ] Score numérico na rubrica de 28 pontos

### Teste 1.10 — revisor-viabilidade

Passe o Atômico + content JSON + assessment do arquiteto:
- [ ] Aplica as 5 lenses
- [ ] Detecta anti-padrões (se houver)
- [ ] Valida premissas individualmente
- [ ] Recomendações são específicas e acionáveis

---

## Nível 2 — Pipeline parcial (pares de agents)

### Teste 2.1 — analista → arquiteto + produto

Rode analista-briefing e passe o output pros dois assessments:
- [ ] Transição limpa (JSON do analista alimenta os assessments sem ajuste)
- [ ] Assessments trazem profundidade que o analista não tem

### Teste 2.2 — assessments → atomico

Rode ambos assessments e passe pro gerador-atomico:
- [ ] Atômico Parte 2 é mais profundo que sem os assessments
- [ ] Divergências entre arquiteto e produto foram resolvidas

### Teste 2.3 — assessment → diagramas

Rode arquiteto-solucao e passe pro gerador-diagrama-c4:
- [ ] D2 gerado reflete a arquitetura descrita no assessment
- [ ] Kit correto (enxuto para BX Start, intermediário para BX Engage)
- [ ] Diagramas renderizados sem erro

### Teste 2.4 — atomico → content JSON

Rode gerador-atomico e passe pro gerador-content-json:
- [ ] Content JSON usa épicos do Atômico (nomes idênticos)
- [ ] Valores numéricos batem
- [ ] Slides diagram_centered referenciados no manifesto

### Teste 2.5 — content JSON → review gate

Rode gerador-content-json e depois os 3 revisores:
- [ ] Os 3 revisores produzem relatório
- [ ] Se tudo ok, veredicto APROVADO
- [ ] Se houver problema, descrição é acionável

---

## Nível 3 — Pipeline completo (/gerar-propostas)

### Teste 3.1 — Caso de regressão (exemplo fictício)

Use o `content_exemplo_ficticio_v5.json` como referência:
- [ ] Pipeline roda do início ao fim sem travar
- [ ] Perguntas interativas aparecem com valores pré-preenchidos
- [ ] Assessments apresentados para validação
- [ ] Diagramas C4 gerados automaticamente (ETAPA 3b)
- [ ] Atômico apresentado para revisão
- [ ] Content JSON gerado (schema v2)
- [ ] Sprint planning gerado
- [ ] Review gate produz relatório consolidado dos 3 revisores
- [ ] Artefatos salvos em `output/{slug}/`

### Teste 3.2 — Caso real (primeiro cliente)

Use um briefing real de um deal ativo:
- [ ] analista-briefing identifica corretamente o contexto
- [ ] arquiteto-solucao produz assessment com profundidade real
- [ ] Diagramas C4 refletem a arquitetura real
- [ ] Squad recomendado faz sentido
- [ ] Atômico captura a dor real do cliente
- [ ] Content JSON usa terminologia do cliente
- [ ] Review gate pega problemas reais:
  - Revisor estratégico: posicionamento específico (não genérico)
  - Revisor viabilidade: cronograma realista, integrações analisadas
  - Revisor coesão: dados consistentes

### Teste 3.3 — Caso edge: BX Pro

Crie um briefing fictício que exige BX Pro:
- [ ] analista-briefing recomenda BX Pro com justificativa
- [ ] Perguntas incluem composição customizada do time
- [ ] Atômico mostra "A definir — Gate de Viabilidade"
- [ ] Revisor viabilidade valida que disclaimer existe

### Teste 3.4 — Caso edge: projeto simples (sem arquiteto)

Use um briefing de projeto BX Start sem integrações:
- [ ] Orquestrador pula o arquiteto automaticamente
- [ ] Diagramas C4 pulados (sem assessment)
- [ ] Resultado é coerente mesmo sem assessment

### Teste 3.5 — /proposta-executiva

Use qualquer briefing já testado:
- [ ] Apenas 3 perguntas (não 5)
- [ ] Tom executivo no Atômico
- [ ] Content JSON com ~12 slides
- [ ] Revisor estratégico valida tom C-level

### Teste 3.6 — Resume capability

Interrompa um pipeline pela metade e retome:
- [ ] STATE.md criado com fases marcadas
- [ ] Na retomada, pipeline pergunta se quer continuar
- [ ] Fases já concluídas são puladas
- [ ] Outputs anteriores são reaproveitados

---

## O que observar durante os testes

### Qualidade vs v1
- Os diferenciais são mais específicos (menos genéricos)?
- Os diagramas C4 comunicam a arquitetura de forma clara?
- Os slides técnicos ficaram mais profundos com os assessments?
- Os slides finais mantêm qualidade?

### Impacto do arquiteto
- O assessment enriqueceu o Atômico visivelmente?
- Os diagramas refletem a arquitetura descrita?
- O revisor de viabilidade pegou mais coisas com o assessment como input?

### Performance
- Pipeline completo (com arquiteto): quanto tempo?
- Pipeline sem arquiteto (projeto simples): quanto tempo?
- Review gate: quanto adiciona?

### Erros comuns esperados
- Agent não encontra a skill → verificar frontmatter `skills: buildbox-proposals`
- Token residual → verificar chave no JSON
- Revisor rejeita por "genérico" → refinar mensagens-chave no Atômico
- D2 syntax error → verificar blocos md em containers aninhados
- rsvg-convert não instalado → `brew install librsvg`

---

## Checklist pré-produção

Antes de usar em proposta real:

- [ ] Nível 1 completo (12 agents testados isoladamente)
- [ ] Nível 2 completo (5 pares testados)
- [ ] Nível 3.1 completo (regressão com exemplo fictício)
- [ ] Nível 3.2 completo (primeiro caso real)
- [ ] Assessment do arquiteto enriqueceu visivelmente o Atômico
- [ ] Diagramas C4 gerados com qualidade profissional
- [ ] Review gate pegou pelo menos 1 problema que v1 não pegaria
- [ ] Resume capability funciona (interromper e retomar)
- [ ] Tempo do pipeline completo < 8 minutos (com arquiteto)
