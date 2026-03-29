# Buildbox — Referência de Produto, Discovery e UX para Propostas
**Versão:** 1.0 | **Escopo:** Princípios de produto, discovery, MVP, faseamento, UX, anti-padrões

---

## Princípios de produto para propostas

### Problema antes de solução
Toda proposta começa com problem statement claro. Não listar features — descrever a dor, quem sente, como se manifesta e por que importa resolver agora.

### Outcome antes de output
A proposta deve comunicar RESULTADO esperado, não lista de entregas. "Reduzir ciclo de cotação de 5 dias pra 4 horas" é outcome. "Construir portal de cotações" é output. O ICP da Buildbox (CIO/CTO) compra outcomes.

### Pedido do stakeholder ≠ necessidade do usuário
O briefing descreve o que o cliente quer. A proposta deve mostrar que a Buildbox entendeu o que o cliente PRECISA. Às vezes são a mesma coisa. Frequentemente não são.

### MVP é validação de hipótese, não versão barata
- MVP sério: menor escopo que valida se a solução resolve o problema
- Protótipo: descartável, só pra aprender
- Piloto: MVP em ambiente controlado com usuários reais
- Fase 1: primeiro bloco de um produto planejado

A proposta deve deixar claro qual desses estamos fazendo e por quê.

### Faseamento orientado a valor
Cada fase deve entregar valor perceptível pro usuário ou pro negócio. Não faz sentido entregar "backend completo" na fase 1 e "frontend" na fase 2 — o usuário não vê valor até a fase 2.

---

## Heurísticas de produto

### Antes de definir escopo
1. Qual resultado de negócio se busca?
2. Qual problema do usuário precisa ser resolvido?
3. Quem sente essa dor e em que contexto?
4. Como esse problema é resolvido hoje?
5. O que bloqueia valor ou crescimento?
6. O que precisa ser aprendido antes de construir?
7. Qual é o menor escopo com valor real?
8. Como medir se funcionou?

### Priorização de épicos
Avaliar cada épico por:
- Valor de negócio (impacto no outcome)
- Valor pro usuário (resolve dor direta?)
- Risco (o que pode dar errado?)
- Esforço (complexidade real)
- Dependências (bloqueia ou é bloqueado?)
- Aprendizado (gera informação que muda decisões futuras?)

### Discovery vs delivery
- Discovery: descobrir o problema certo e a solução adequada
- Delivery: construir e entregar a solução
- Na proposta, os sprints de Discovery devem ter entregas de aprendizado (não só "mapeamento")
- Discovery sem impacto na priorização é desperdício elegante

---

## UX em propostas

### O que a proposta deve mostrar sobre UX
- Que a Buildbox pensa experiência de ponta a ponta (não só tela)
- Que jornada do usuário foi considerada (não só features)
- Que fricções críticas foram identificadas
- Que o design vai ser testado com usuários reais

### Jornada vs features
A proposta ganha quando descreve a jornada (o caminho do usuário pra resolver o problema) em vez de listar telas. "O representante abre o portal, busca o produto, gera cotação e envia pro cliente em 3 cliques" é mais poderoso que "Tela de busca, Tela de cotação, Tela de envio".

### Service blueprint em propostas complexas
Quando o projeto envolve backstage operacional (equipe interna, processos manuais, integrações), um service blueprint mostra maturidade: frontstage (o que o usuário vê) + backstage (o que acontece por trás) + sistemas de suporte.

---

## Anti-padrões de produto em propostas

- **Build trap**: proposta que lista features sem conectar com resultado de negócio
- **Roadmap como promessa**: fases com datas fixas pra escopo que ainda tem incerteza alta
- **MVP capenga**: reduz escopo a ponto de não validar nada relevante
- **Feature factory**: cada sprint entrega feature sem medir se resolveu o problema
- **Discovery teatral**: sprint de Discovery que não muda nenhuma decisão
- **Backlog sem tese**: lista de itens sem hipótese sobre por que cada um importa
- **Escopo inflado por otimismo**: tudo cabe no prazo porque ninguém questionou

---

## Checklists

### Checklist de produto na proposta
- [ ] Problem statement claro (quem, dor, impacto)?
- [ ] Outcomes definidos (não só lista de features)?
- [ ] Hipótese central do projeto explícita?
- [ ] MVP/fase 1 valida a hipótese ou só entrega pouco?
- [ ] Faseamento orientado a valor (cada fase entrega valor perceptível)?
- [ ] Métricas de sucesso definidas (como saber se funcionou)?
- [ ] Diferença entre o que o cliente pediu e o que ele precisa está endereçada?

### Checklist de UX na proposta
- [ ] Jornada do usuário considerada (não só telas)?
- [ ] Fricções críticas identificadas?
- [ ] Discovery com UX previsto nos sprints iniciais?
- [ ] Design system ou consistência visual mencionados?
- [ ] Handoff design-engenharia planejado?
