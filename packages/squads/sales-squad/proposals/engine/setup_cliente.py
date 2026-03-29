#!/usr/bin/env python3
"""
setup_cliente.py — Cria estrutura de pasta padronizada para um novo cliente.

Uso:
    python3 engine/setup_cliente.py --cliente ACME --base ./clientes

Cria:
    clientes/ACME/2026-03/
        briefing_ACME.md         ← template de briefing pré-preenchido
        content_ACME_v4.json     ← placeholder (será gerado pelo agente)
        atomico_ACME.md          ← placeholder (será gerado pelo agente)
        README.md               ← índice dos arquivos do cliente
"""

import argparse
import json
from datetime import datetime
from pathlib import Path


BRIEFING_TEMPLATE = """\
# Briefing — {CLIENTE}

## CLIENTE
{CLIENTE}

## PROJETO
[Nome do projeto / sistema a ser desenvolvido ou modernizado]

## TIPO DE DEMANDA
[ ] Desenvolvimento de novo produto
[ ] Modernização / migração de sistema legado
[ ] Expansão de plataforma existente
[ ] Discovery técnico
[ ] Outro: ___

## CONTEXTO
[O que está acontecendo no negócio do cliente que gerou esta demanda?
 Inclua: sistemas envolvidos, integrações críticas, histórico relevante]

## DOR PRINCIPAL
[Em 1-2 frases: qual o problema central que precisa ser resolvido?]

## OBJETIVOS DO PROJETO
1.
2.
3.

## SQUAD(S) SUGERIDO(S)
[ ] BX Start       — R$ 79.600/mês  — projetos iniciais, times menores
[ ] BX Engage      — R$ 122.200/mês — média complexidade
[ ] BX Accelerate  — R$ 158.700,00/mês — alta complexidade, squads sêniores
[ ] BX Pro         — A definir (Gate de Viabilidade)
[ ] Sustain Essential — R$ 15.900/mês — 20 créditos, SLA 6h
[ ] Sustain Tuning    — R$ 31.800/mês — 35 créditos, SLA 4h
[ ] Sustain Growth    — R$ 47.700/mês — 65 créditos, SLA 2h

## ROADMAP MACRO
[Liste os épicos/módulos principais do projeto. Estes nomes serão CANÔNICOS
 e aparecerão idênticos nos slides de Épicos e em todos os Sprints.]

Épicos:
1.
2.
3.
4.

Duração estimada: ___ meses / ___ sprints quinzenais

## STACK TECNOLÓGICO
Frontend:
Backend:
Banco de dados:
Infraestrutura / cloud:
Integrações:

## RELACIONAMENTO ANTERIOR COM BUILDBOX
[ ] Não  [ ] Sim — projeto: ___ / ano: ___

## SLIDES CONDICIONAIS
Incluir slide Compromisso de Parceria? [ ] Sim  [ ] Não
Incluir slide Experiência Prévia?      [ ] Sim  [ ] Não

## DECISOR / PERFIL DO DECK COMERCIAL
[ ] CTO / VP Tecnologia (tom técnico-executivo)
[ ] CEO / CFO (tom negócio + ROI)
[ ] Comitê misto (equilibrado)

## PRÓXIMOS PASSOS PROPOSTOS (para fechar)
1. [Ex: Alinhamento de premissas até DD/MM]
2. [Ex: Kickoff discovery: DD/MM]
3. [Ex: Início Sprint 1: DD/MM]

## OBSERVAÇÕES ADICIONAIS
"""

README_TEMPLATE = """\
# Proposta — {CLIENTE} ({DATA})

## Arquivos

| Arquivo | Status | Descrição |
|---------|--------|-----------|
| `briefing_{CLIENTE}.md` | ✅ | Briefing estruturado do cliente |
| `atomico_{CLIENTE}.md` | ⬜ gerado pelo agente | Documento de Raciocínio Atômico |
| `content_{CLIENTE}_v4.json` | ⬜ gerado pelo agente | Content JSON para o engine |
| `proposta_tecnica_{CLIENTE}.pptx` | ⬜ gerado pelo engine | Proposta Técnica |
| `proposta_comercial_{CLIENTE}.pptx` | ⬜ gerado pelo engine | Proposta Comercial |

## Como usar

1. Preencha `briefing_{CLIENTE}.md`
2. Rode `/gerar-propostas` no Claude Code passando este briefing
3. Revise o Atômico e aprove
4. O Claude gera o content JSON e executa o engine automaticamente

## Histórico de versões

| Data | Arquivo | Alteração |
|------|---------|-----------|
| {DATA} | — | Pasta criada |
"""


def setup_cliente(cliente: str, base: Path, data: str = None):
    if data is None:
        data = datetime.now().strftime("%Y-%m")

    pasta = base / cliente / data
    pasta.mkdir(parents=True, exist_ok=True)

    # Briefing template
    briefing_path = pasta / f"briefing_{cliente}.md"
    if not briefing_path.exists():
        briefing_path.write_text(
            BRIEFING_TEMPLATE.format(CLIENTE=cliente),
            encoding="utf-8"
        )
        print(f"  ✅ {briefing_path}")
    else:
        print(f"  ⚠️  {briefing_path} já existe — não sobrescrito")

    # Placeholders
    for nome, conteudo in [
        (f"atomico_{cliente}.md", f"# Documento Atômico — {cliente}\n\n> Gerado pelo agente após revisão do briefing.\n"),
        (f"content_{cliente}_v4.json", json.dumps({
            "_meta": {"cliente": cliente, "engine": "v4", "status": "pendente"},
            "briefing": {},
            "slides": {}
        }, ensure_ascii=False, indent=2)),
    ]:
        path = pasta / nome
        if not path.exists():
            path.write_text(conteudo, encoding="utf-8")
            print(f"  ✅ {path} (placeholder)")

    # README
    readme_path = pasta / "README.md"
    if not readme_path.exists():
        readme_path.write_text(
            README_TEMPLATE.format(CLIENTE=cliente, DATA=data),
            encoding="utf-8"
        )
        print(f"  ✅ {readme_path}")

    print(f"\nPasta criada: {pasta}")
    return pasta


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cria estrutura de pasta para novo cliente Buildbox")
    parser.add_argument("--cliente", required=True, help="Nome do cliente (ex: AcmeCorp, NovaTech)")
    parser.add_argument("--base", default="./clientes", help="Pasta raiz de clientes (padrão: ./clientes)")
    parser.add_argument("--data", default=None, help="YYYY-MM (padrão: mês atual)")
    args = parser.parse_args()

    print(f"\nCriando estrutura para cliente: {args.cliente}")
    setup_cliente(args.cliente, Path(args.base), args.data)
