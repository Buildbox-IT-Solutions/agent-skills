# Checklist: Documento Atômico

**Checklist ID:** PROPOSALS-CL-001
**Referenced by:** workflows/wf-proposta-completa.yaml (phase_4b)
**Purpose:** Validar completude do Documento Atômico antes de gerar o Content JSON.

[[LLM: INSTRUÇÕES DE EXECUÇÃO

Execute este checklist antes de invocar o gerador-content-json.
Bloqueie a progressão se qualquer item CRITICAL falhar — retorne ao gerador-atomico
com a lista exata de campos faltantes ou inconsistentes.

Marque cada item como:
- [x] Presente e correto
- [ ] Ausente ou incorreto
- [N/A] Não aplicável para este tipo de proposta]]

---

## 1. Parte 1 — Fatos Canônicos

- [ ] Squad definido com plano explícito (BX Start / BX Engage / BX Accelerate / BX Pro) (CRITICAL)
- [ ] Duração em meses e número de sprints quinzenais definida (CRITICAL)
- [ ] Investimento mensal calculado com valor numérico (CRITICAL)
- [ ] Investimento total = mensal × meses (CRITICAL)
- [ ] Lista de épicos com nomes canônicos definida — mínimo 3 épicos (CRITICAL)
- [ ] Mapeamento sprint → épico presente para todos os sprints (CRITICAL)
- [ ] Stack tecnológico listado em termos do cliente (não jargão interno)
- [ ] Premissas explicitamente listadas (mínimo 2)
- [ ] Condicionais definidos: compromisso, experiência prévia, exibir investimento

## 2. Parte 2 — Análise Estratégica

- [ ] Dor principal em linguagem do cliente — sem paráfrase técnica (CRITICAL)
- [ ] Posicionamento Buildbox específico ao contexto do cliente — não genérico (CRITICAL)
- [ ] Tom calibrado e declarado: técnico / comercial / executivo
- [ ] Mensagens-chave listadas (4-5 frases verificáveis e não genéricas)
- [ ] Dores secundárias identificadas (mínimo 1)
- [ ] Diferenciais relevantes para este cliente específico

## 3. Parte 3 — Narrativa por Seção

- [ ] Narrativa de abertura (contexto do cliente) presente
- [ ] Seções conectadas logicamente — cada uma referencia a anterior
- [ ] Sem contradições com os fatos da Parte 1
- [ ] Sem mensagens novas que não estejam na Parte 2

---

## PASS/FAIL

**PASS:** Todos os itens CRITICAL marcados como [x].
**FAIL:** Qualquer item CRITICAL sem [x].

**Ação em FAIL:** Retornar ao gerador-atomico com mensagem:
> "Atômico incompleto. Campos faltantes: [lista dos CRITICAL não marcados].
> Refaça considerando as seções indicadas."
