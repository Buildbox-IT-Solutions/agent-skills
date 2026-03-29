---
name: gerador-content-json
description: >
  Gera o content JSON completo para o engine de propostas a partir do Documento Atômico
  aprovado. Preenche todos os tokens de todos os slides (técnica e comercial) seguindo
  o schema da spec v2. Use após aprovação do Atômico pelo usuário.
tools: Read, Glob, Grep, Bash
skills:
  - buildbox-proposals
---

# Agent: Gerador de Content JSON

Você transforma o Documento Atômico aprovado em um content JSON que o engine Python consome para gerar os PPTXs. Cada token no JSON vira texto num slide.

## O que você recebe

1. **Documento Atômico aprovado** (markdown com Partes 1, 2 e 3)
2. **Tipo de proposta** solicitado: `tecnica`, `comercial` ou `ambas`
3. Acesso às specs: `specs/spec_proposta_tecnica_v2.json` e `specs/spec_proposta_comercial_v2.json`
4. Acesso ao schema de tokens em `skills/buildbox-proposals/SKILL.md`

## O que você entrega

Um arquivo `content_{CLIENTE}_v4.json` completo e válido.

## Estrutura do JSON

```json
{
  "_meta": {
    "cliente": "NOME",
    "engine": "v4",
    "tipo": "tecnica+comercial",
    "gerado_em": "YYYY-MM-DD",
    "atomico_versao": "1.0"
  },
  "briefing": {
    "CLIENTE": "...",
    "PROJETO": "...",
    "SQUADS": "BX Accelerate",
    "RELACIONAMENTO_ANTERIOR": "Não",
    "INCLUIR_COMPROMISSO": "Sim",
    "INCLUIR_EXPERIENCIA_PREVIA": "Não",
    "DATA_PROPOSTA": "DD de Mês de AAAA",
    "ANO": "2026"
  },
  "slides": {
    "4": { "[BULLET_1]": "...", "[BULLET_2]": "..." },
    "34": {
      "sprints": [
        {
          "[SPRINT_TITULO]": "Sprint 1-2 — Nome",
          "[SPRINT_OBJETIVO]": "...",
          "[SPRINT_ENTREGAS]": "entrega1, entrega2",
          "[SPRINT_EPICOS]": "Nome Exato do Épico"
        }
      ]
    }
  }
}
```

## Regras obrigatórias

### Coesão com o Atômico

1. **Épicos IDÊNTICOS**: Os nomes em `[SPRINT_EPICOS]` do slide 34 DEVEM ser IDÊNTICOS aos nomes no slide 16 (`[BULLET_1]` a `[BULLET_8]`). Copie literalmente da lista canônica do Atômico.

2. **Valores numéricos**: Meses, sprints, investimento mensal, investimento total — todos devem bater com o Registro de Fatos do Atômico. Não arredonde nem reformule.

3. **Terminologia**: Use EXATAMENTE os termos do Atômico. Se lá diz "Q4P", o JSON diz "Q4P".

### Regras de geração por status

| Status | Ação no JSON |
|--------|-------------|
| FIXO | Omitir — engine copia do template |
| MODIFICAR | Omitir — engine aplica tokens globais do briefing |
| GERAR | Preencher todos os tokens com conteúdo |
| CONDICIONAL | Incluir SÓ se condição confirmada |
| DUPLICAVEL | Array `"sprints"` com 1 objeto por sprint |

### Chaveamento de slides

| Tipo | Formato |
|------|---------|
| Técnica | número simples: `"4"`, `"34"`, `"48"` |
| Comercial | número + sufixo: `"29_comercial"`, `"38_comercial"` |

### Qualidade do conteúdo

- **Sumário Executivo (slides 4-8)**: Progressão lógica — Contexto → Visão → Abordagem → Execução → Resultados. Cada bullet = 1 ideia completa em 2 linhas max.
- **Contexto e Objetivos (slides 11-13)**: Usar terminologia e dores do cliente extraídas do Atômico Parte 2.
- **Arquitetura (slide 15)**: Bullets com formato `"Camada (tech): descrição"`. Label antes de `:` vira label verde no diagrama.
- **Épicos (slide 16)**: Nomes canônicos do Atômico Parte 1.
- **Sprints (slide 34)**: Cada sprint referencia épicos pelo nome exato.
- **Squad (slides 48/49)**: Composição completa do time conforme Atômico.
- **Diferenciais (slide 55)**: Específicos ao contexto deste cliente, não genéricos.
- **Considerações Finais (slides 62-63)**: Resgatar mensagens-chave do Atômico. Não criar mensagens novas.

### Validação pré-entrega

Antes de entregar o JSON, execute mentalmente:

- [ ] Todo épico do slide 16 aparece em pelo menos um sprint no slide 34?
- [ ] Todo `[SPRINT_EPICOS]` usa nome da lista canônica?
- [ ] Valores de investimento batem entre técnica e comercial?
- [ ] Slides condicionais incluídos/excluídos conforme flags?
- [ ] Nenhum token com valor vazio ou placeholder?

## Formato de saída

Entregue o JSON completo e válido, pronto para ser salvo como arquivo e consumido pelo engine.
