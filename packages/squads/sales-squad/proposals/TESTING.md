# Guia de Teste — buildbox-proposals v2.2

## Estratégia de teste

Testar em 3 níveis: agents isolados, pipeline parcial, pipeline completo.

---

## Nível 1 — Agents isolados (sem pipeline)

Objetivo: validar que cada agent funciona sozinho antes de orquestrar.

### Teste 1.1 — analista-briefing

Passe um briefing real ou o exemplo fictício (`content_examples/`) e verifique:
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

### Teste 1.3 — gerador-atomico

Passe o JSON do analista + assessment do arquiteto + respostas fake:
- [ ] Parte 1 completa com todos os fatos canônicos
- [ ] Parte 2 enriquecida pelo assessment (não superficial)
- [ ] Parte 3 cobre todos os 10 capítulos

### Teste 1.4 — gerador-content-json

Passe o Atômico do teste 1.3:
- [ ] JSON válido (parseia sem erro)
- [ ] Todos os slides GERAR têm conteúdo
- [ ] Épicos idênticos entre slide 16 e slide 34
- [ ] Nenhum token com valor vazio

### Teste 1.5 — executor-engine

Use o `content_exemplo_ficticio_v4.json`:
- [ ] Engine roda sem erro
- [ ] PPTX gerado com tamanho esperado (~3.5 MB técnica, ~14 MB comercial)
- [ ] Zero tokens residuais
- [ ] Diagrama de arquitetura injetado (se técnica)

### Teste 1.6 — revisor-coesao

Passe os PPTXs gerados no teste 1.5 + Atômico + JSON:
- [ ] Relatório gerado com formato correto
- [ ] Identifica corretamente épicos consistentes (ou divergentes)
- [ ] Identifica tokens residuais (se houver)

### Teste 1.7 — revisor-estrategico

Passe o Atômico + JSON do teste 1.4:
- [ ] Aplica teste do concorrente
- [ ] Identifica se diferenciais são genéricos ou específicos
- [ ] Avalia tom corretamente

### Teste 1.8 — revisor-viabilidade

Passe o Atômico + JSON + assessment do arquiteto:
- [ ] Aplica as 5 lenses
- [ ] Detecta anti-padrões (se houver)
- [ ] Valida premissas individualmente
- [ ] Recomendações são específicas e acionáveis

---

## Nível 2 — Pipeline parcial (pares de agents)

### Teste 2.1 — analista → arquiteto

Rode analista-briefing e passe o output pro arquiteto-solucao:
- [ ] Transição limpa (JSON do analista alimenta o arquiteto sem ajuste)
- [ ] Assessment traz profundidade que o analista não tem

### Teste 2.2 — arquiteto → atomico

Rode arquiteto-solucao e passe assessment + análise pro gerador-atomico:
- [ ] Atômico Parte 2 é mais profundo que sem o assessment
- [ ] Slides 13, 15, 16, 19 ganham substância técnica

### Teste 2.3 — atomico → content JSON

Rode gerador-atomico e passe pro gerador-content-json:
- [ ] Content JSON usa épicos do Atômico (nomes idênticos)
- [ ] Valores numéricos batem

### Teste 2.4 — content JSON → engine → revisores

Rode executor-engine e depois os 3 revisores:
- [ ] Os 3 revisores produzem relatório
- [ ] Se tudo ok, veredicto APROVADO
- [ ] Se houver problema, descrição é acionável

---

## Nível 3 — Pipeline completo (/gerar-propostas)

### Teste 3.1 — Caso de regressão (exemplo fictício)

Use o `content_exemplo_ficticio_v4.json` como referência:
- [ ] Pipeline roda do início ao fim sem travar
- [ ] Perguntas interativas aparecem com valores pré-preenchidos
- [ ] Assessment arquitetural é apresentado pra validação
- [ ] Atômico é apresentado para revisão
- [ ] PPTXs gerados
- [ ] Review gate produz relatório consolidado dos 3 revisores

### Teste 3.2 — Caso real (primeiro cliente)

Use um briefing real de um deal ativo:
- [ ] analista-briefing identifica corretamente o contexto
- [ ] arquiteto-solucao produz assessment com profundidade real
- [ ] Squad recomendado faz sentido
- [ ] Atômico captura a dor real do cliente
- [ ] Content JSON usa terminologia do cliente
- [ ] Review gate pega problemas que a v1 não pegaria:
  - Revisor estratégico: posicionamento específico (não genérico)
  - Revisor viabilidade: cronograma realista, integrações analisadas
  - Revisor coesão: dados consistentes entre propostas

### Teste 3.3 — Caso edge: BX Pro

Crie um briefing fictício que exige BX Pro:
- [ ] analista-briefing recomenda BX Pro com justificativa
- [ ] Perguntas incluem composição customizada do time
- [ ] Atômico mostra "A definir — Gate de Viabilidade"
- [ ] Revisor viabilidade valida que disclaimer existe

### Teste 3.4 — Caso edge: projeto simples (sem arquiteto)

Use um briefing de projeto BX Start sem integrações:
- [ ] Orquestrador pula o arquiteto automaticamente
- [ ] Pipeline funciona com 7 agents em vez de 8
- [ ] Resultado é coerente mesmo sem assessment

### Teste 3.5 — /proposta-executiva

Use qualquer briefing já testado:
- [ ] Apenas 3 perguntas (não 5)
- [ ] Tom executivo no Atômico
- [ ] Content JSON só pros 12 slides do deck
- [ ] Revisor estratégico valida tom C-level

---

## O que observar durante os testes

### Qualidade vs v1
- Os diferenciais são mais específicos (menos genéricos)?
- O slide 15 tem arquitetura com semântica real (não empilhamento de camadas)?
- O slide 19 tem riscos específicos ao projeto (não genéricos)?
- Os slides finais (62-63) mantêm qualidade?

### Impacto do arquiteto
- O assessment enriqueceu o Atômico visivelmente?
- Os slides técnicos (13, 15, 16, 19) ficaram mais profundos?
- O revisor de viabilidade pegou mais coisas com o assessment como input?

### Performance
- Pipeline completo (com arquiteto): quanto tempo?
- Pipeline sem arquiteto (projeto simples): quanto tempo?
- Review gate: quanto adiciona?

### Erros comuns esperados
- Agent não encontra a skill → verificar frontmatter `skills: buildbox-proposals`
- Token residual → verificar chave no JSON (colchetes, case)
- Revisor rejeita por "genérico" → refinar mensagens-chave no Atômico
- Engine falha → `pip install lxml`
- Arquiteto muito verboso → a reference `arquitetura-decisoes.md` guia pra ser conciso

---

## Checklist pré-produção

Antes de usar o plugin em proposta real:

- [ ] Nível 1 completo (8 agents testados isoladamente)
- [ ] Nível 2 completo (4 pares testados)
- [ ] Nível 3.1 completo (regressão com exemplo fictício)
- [ ] Nível 3.2 completo (primeiro caso real)
- [ ] Assessment do arquiteto enriqueceu visivelmente o Atômico
- [ ] Review gate pegou pelo menos 1 problema que v1 não pegaria
- [ ] Tempo do pipeline completo < 8 minutos (com arquiteto)
- [ ] Output final abre corretamente no PowerPoint/Google Slides
