# Buildbox — Narrativa e Regras de Coesão
**Versão:** 1.0 | **Escopo:** Arco narrativo por capítulo, regras de coesão, Documento Atômico

---

## Proposta Técnica — Arco Narrativo (10 capítulos)

```
Cap 1. Sumário Executivo
  O decisor lê só isso e já entende o projeto inteiro.
  Arco: Contexto → Visão → Abordagem → Execução → Resultados → Compromisso

Cap 2. Contexto e Objetivos
  Demonstrar que a Buildbox entendeu profundamente o cenário.
  Detalhar AS-IS, objetivos de negócio e objetivos técnicos separadamente.

Cap 3. Arquitetura
  Mostrar competência técnica e visão de solução.
  Diagrama + sugestão de épicos.

Cap 4. Governança
  Transmitir controle e previsibilidade.
  Metodologia, gestão de riscos, comunicação, artefatos.

Cap 5. Estratégia de Testes
  Reforçar qualidade e maturidade.
  QA como pilar, shift-left, ambientes.

Cap 6. Entregas Parciais
  Mostrar que o cliente vê valor antes do final.
  Entregas incrementais em produção.

Cap 7. Plano de Implementação
  O coração operacional — cronograma, sprints, premissas.
  Épicos e sprints DEVEM ser idênticos ao Atômico.

Cap 8. Time de Projeto
  Justificar a composição do squad e o plano escolhido.
  Planos disponíveis + squad recomendado com justificativa.

Cap 9. Diferenciais
  Por que a Buildbox e não outro fornecedor.
  Diferenciais ESPECÍFICOS ao contexto, não genéricos.

Cap 10. Considerações Finais
  Fechar com compromisso e próximos passos.
  RESGATA mensagens-chave do Atômico — NÃO cria mensagens novas.
```

---

## Proposta Comercial — Arco Narrativo

```
Primeira metade (slides 1-27): Institucional fixa
  Quem é a Buildbox, como trabalha, modelo de squads, metodologia.
  Slides FIXOS — não mudam entre propostas.

Segunda metade (slides 28-43): Específica do cliente
  Contexto, objetivos, impacto, squad card, investimento, considerações.
  Slides GERAR — preenchidos a partir do Atômico.
```

A Comercial fala POR QUE escolher a Buildbox e QUANTO custa.
A Técnica fala COMO resolver.
Ambas derivam do mesmo Atômico.

---

## 7 Regras de Coesão

### Regra 1 — Fonte única de verdade
Todo fato é definido UMA VEZ no Atômico. Slides puxam do Atômico — nunca criam fatos novos.

### Regra 2 — Terminologia canônica
Se o Atômico define "Q4P", toda menção usa "Q4P". Primeira ocorrência pode trazer o termo completo com abreviação entre parênteses. Depois, consistência absoluta.

### Regra 3 — Épicos são imutáveis
Lista do Atômico aparece idêntica em: slide de Épicos (Técnica), slides de Sprint (Técnica), Squad Card (Comercial), Investimento (Comercial).

### Regra 4 — Sprints referenciam épicos pelo nome exato
Nenhum sinônimo, abreviação ou reformulação.

### Regra 5 — Valores numéricos consistentes
Meses, sprints, investimento mensal, investimento total, composição do time — todos idênticos entre Técnica, Comercial e Executiva.

### Regra 6 — Mensagens-chave são resgatadas, não criadas
Considerações Finais e Compromisso reforçam mensagens do Atômico. Nunca inventam.

### Regra 7 — Premissas são as mesmas
Técnica e Comercial têm mesmas premissas em conteúdo. Podem diferir em nível de detalhe, nunca em substância.

---

## Documento Atômico — Estrutura

### Parte 1 — Registro de Fatos Canônicos
- Cliente, Projeto, Data, Ano
- Squad e composição exata
- Cronograma (meses, sprints)
- Investimento (valores, disclaimers)
- Lista definitiva de épicos
- Mapeamento sprint → épicos
- Stack tecnológico (termos exatos)
- Premissas
- Flags condicionais

### Parte 2 — Análise Estratégica
- Contexto real do cliente
- Dor principal e secundárias
- Posicionamento Buildbox para este caso
- Mensagens-chave (4-5)
- Diferenciais relevantes
- Tom calibrado

### Parte 3 — Narrativa por Seção
Para cada capítulo: o que comunicar, quais fatos puxar do Registro, como se conecta ao capítulo anterior e seguinte.
