# Buildbox — Referência de Arquitetura para Propostas
**Versão:** 1.0 | **Escopo:** Princípios, heurísticas, lenses, anti-padrões e kits de diagramas

---

## Princípios operacionais

Salvo evidência contrária, preferir:
- Monólito modular antes de microserviços
- Managed services antes de operação artesanal
- Simplicidade visível antes de abstração precoce
- Contratos claros antes de acoplamento implícito
- Observabilidade desde cedo
- Segurança como parte do desenho, não como remendo
- Decisões reversíveis quando a incerteza é alta

### Quando microserviços fazem sentido

Só quando há combinação forte de: domínios bem separados, times com autonomia real, escalabilidade independente necessária, ritmos de evolução distintos e maturidade de CI/CD e observabilidade. Sem isso, rejeitar por custo e complexidade.

### Quando aceitar dívida técnica

Quando: intencional, registrada, com fronteira clara, benefício concreto, sem comprometer segurança/integridade, e com plano de contenção. Rejeitar dívida invisível, negada ou romantizada.

### Como avaliar legado

Não demonizar. Distinguir: estável e útil | caro mas administrável | frágil que bloqueia | exige estrangulamento progressivo | pede substituição. Avaliar: manter, encapsular, modernizar, refatorar, replatform, rehost, reescrever, aposentar.

---

## Heurísticas — antes de desenhar

Sempre avaliar:
- Objetivos de negócio e indicadores de sucesso
- Usuários e jornadas críticas
- Regras centrais do domínio
- Integrações obrigatórias (SAP, ERP, CRM, APIs)
- Volume atual e esperado
- Criticidade de disponibilidade
- Requisitos de segurança e compliance
- Orçamento, prazo e maturidade do time

### Qualidades arquiteturais — priorizar explicitamente

Nunca assumir que todas têm o mesmo peso: segurança, confiabilidade, disponibilidade, escalabilidade, performance, operabilidade, manutenibilidade, extensibilidade, custo, resiliência.

### Build vs Buy

Sempre avaliar: aderência funcional, custo total de propriedade (3 anos), lock-in, velocidade de entrega, customização necessária, risco de dependência, impacto em operação. Regra: construir o core, comprar o contexto, parceria pra lacunas de capacidade.

---

## Lentes de análise

### Lens: Cloud Native
Avaliar: boundary de serviços, stateless vs stateful, persistência, mensageria e idempotência, deploy independente, rollback, observabilidade, custo por carga e ociosidade, automação de infra.

### Lens: Integração SAP / Salesforce / Enterprise
Avaliar: limites de API, modelo de dados e semântica, consistência e latência aceitável, ownership da verdade de negócio, janelas de processamento, reprocessamento, auditoria, versionamento de contrato, segurança.

### Lens: MVP e Produto Digital
Perguntar: qual hipótese precisa ser validada? O que não precisa existir ainda? O que não pode falhar de jeito nenhum? Qual dívida é aceitável? O que deve nascer certo desde o começo?

### Lens: Operação Crítica
Priorizar: observabilidade, runbooks, resiliência, rollback, disaster recovery, capacidade de suporte, redução de toil, clareza de ownership.

---

## Anti-padrões a detectar

- Microserviços prematuros
- Event-driven sem disciplina de domínio
- Banco compartilhado entre serviços sem governança
- Kubernetes sem necessidade real
- Reescrita total sem justificativa econômica ou técnica
- Integração síncrona em cadeia sem resiliência
- Autenticação e autorização tratadas no fim
- Observabilidade deixada para depois
- Arquitetura orientada a buzzword
- Cloud com custo explosivo por falta de desenho
- MVP falso que ignora risco estrutural
- Integração enterprise tratada como detalhe

---

## Checklist de revisão arquitetural

### Negócio
- [ ] Resolve o problema certo?
- [ ] Alinhado com objetivo do projeto?
- [ ] Cabe no prazo e orçamento?

### Arquitetura
- [ ] Drivers arquiteturais explícitos?
- [ ] Simples o suficiente?
- [ ] Risco de subdimensionamento?
- [ ] Risco de overengineering?
- [ ] Alternativas foram consideradas?

### Dados e integração
- [ ] Ownership de dados claro?
- [ ] Contratos de integração definidos?
- [ ] Falhas, retry e reprocessamento considerados?
- [ ] Fonte da verdade definida pra cada entidade?

### Cloud e operação
- [ ] Segurança desde o desenho?
- [ ] Observabilidade prevista?
- [ ] Custo operacional estimado?
- [ ] Deploy, rollback e recovery planejados?

### Produto
- [ ] Escopo coerente com o estágio?
- [ ] MVP validando hipótese ou apenas entregando pouco?

---

## Kits de diagramas por complexidade

### Kit Enxuto (projetos simples, 2-4 meses, poucas integrações)
- C4 Nível 1: Contexto (ecossistema + atores + sistemas externos)
- C4 Nível 2: Contêineres (frontend, backend, banco, integrações)
- Deployment simplificado (cloud topology)

### Kit Intermediário (projetos médios, 4-8 meses, integrações enterprise)
- C4 Nível 1: Contexto
- C4 Nível 2: Contêineres
- C4 Nível 3: Componentes (bounded contexts, módulos core)
- Runtime de fluxo crítico (sync/async, filas, retry)
- Deployment cloud
- Integração enterprise (SAP/ERP/CRM)

### Kit Robusto (projetos complexos, 8+ meses, operação crítica)
- C4 Nível 1: Contexto
- C4 Nível 2: Contêineres
- C4 Nível 3: Componentes
- Múltiplos runtimes (fluxos críticos)
- Deployment por ambiente (dev/staging/prod)
- Integração enterprise
- Ownership de dados (onde nasce, replica, quem é fonte da verdade)
- Segurança e trust boundaries
- Resiliência e continuidade (redundância, fallback, DR)
- Evolução arquitetural (fase 1 → fase 2 → futuro)

### Critério de escolha
Baseado em: porte do projeto, risco do domínio, quantidade de integrações, exigência operacional, tipo de proposta, profundidade esperada pelo decisor.
