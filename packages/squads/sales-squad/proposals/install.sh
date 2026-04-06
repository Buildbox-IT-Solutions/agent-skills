#!/bin/bash
# install.sh — Instala o squad buildbox-proposals no Claude Code
#
# Uso:
#   ./install.sh                  # Instala globalmente em ~/.claude/ (recomendado)
#   ./install.sh --project PATH   # Instala num projeto específico em PATH/.claude/
#   ./install.sh --uninstall      # Remove agents, skills e commands de ~/.claude/
#
# O que é instalado onde:
#   ~/.claude/agents/              ← 12 agents (disponíveis em qualquer projeto)
#   ~/.claude/skills/              ← Skill + 8 references (disponíveis em qualquer projeto)
#   ~/.claude/commands/            ← 7 slash commands (disponíveis em qualquer projeto)

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
CLAUDE_DIR="$HOME/.claude"
SCOPE="global"
UNINSTALL=false

# Parse args
while [[ $# -gt 0 ]]; do
  case $1 in
    --project)
      CLAUDE_DIR="$2/.claude"
      SCOPE="project"
      shift 2;;
    --uninstall)
      UNINSTALL=true
      shift;;
    -h|--help)
      echo "Uso: ./install.sh [opções]"
      echo ""
      echo "Opções:"
      echo "  (sem opções)        Instala globalmente em ~/.claude/ (recomendado)"
      echo "  --project PATH      Instala em PATH/.claude/ (por projeto)"
      echo "  --uninstall         Remove agents, skills e commands instalados"
      echo "  -h, --help          Mostra esta ajuda"
      exit 0;;
    *)
      echo "Opção desconhecida: $1"
      echo "Use ./install.sh --help para ver as opções."
      exit 1;;
  esac
done

echo ""
echo "=== Buildbox Proposals Squad v3.1 — Instalação Claude Code ==="
echo ""

# ─── UNINSTALL ─────────────────────────────────────────────────
if $UNINSTALL; then
  echo "Removendo instalação de $CLAUDE_DIR..."

  for agent in analista-briefing arquiteto-solucao especialista-produto gerador-atomico gerador-content-json gerador-diagrama-c4 gerador-resumo-oportunidade gerador-sprint-cards publicador-deck revisor-coesao revisor-estrategico revisor-viabilidade; do
    rm -f "$CLAUDE_DIR/agents/$agent.md" 2>/dev/null && echo "  Removido: agents/$agent.md"
  done

  rm -rf "$CLAUDE_DIR/skills/buildbox-proposals" 2>/dev/null && echo "  Removido: skills/buildbox-proposals/"

  for cmd in gerar-propostas proposta-tecnica proposta-comercial proposta-executiva proposta-tecnica--assessment proposta-tecnica--diagrama proposta-tecnica--sprint-cards; do
    rm -f "$CLAUDE_DIR/commands/$cmd.md" 2>/dev/null && echo "  Removido: commands/$cmd.md"
  done

  echo ""
  echo "✅ Agents, skills e commands removidos de $CLAUDE_DIR"
  exit 0
fi

# ─── AGENTS ───────────────────────────────────────────────────
echo "[1/3] Instalando agents em $CLAUDE_DIR/agents/..."
mkdir -p "$CLAUDE_DIR/agents"
cp "$SCRIPT_DIR/agents/"*.md "$CLAUDE_DIR/agents/"
AGENTS=$(ls "$SCRIPT_DIR/agents/"*.md | wc -l | tr -d ' ')
echo "  ✅ $AGENTS agents instalados"

# ─── SKILLS + REFERENCES ──────────────────────────────────────
echo ""
echo "[2/3] Instalando skill + references em $CLAUDE_DIR/skills/buildbox-proposals/..."
mkdir -p "$CLAUDE_DIR/skills/buildbox-proposals/references"
cp "$SCRIPT_DIR/SKILL.md" "$CLAUDE_DIR/skills/buildbox-proposals/"
cp "$SCRIPT_DIR/references/"*.md "$CLAUDE_DIR/skills/buildbox-proposals/references/"
REFS=$(ls "$SCRIPT_DIR/references/"*.md | wc -l | tr -d ' ')
echo "  ✅ Skill + $REFS references instaladas"

# ─── COMMANDS ─────────────────────────────────────────────────
echo ""
echo "[3/3] Instalando commands em $CLAUDE_DIR/commands/..."
mkdir -p "$CLAUDE_DIR/commands"
cp "$SCRIPT_DIR/commands/"*.md "$CLAUDE_DIR/commands/"
CMDS=$(ls "$SCRIPT_DIR/commands/"*.md | wc -l | tr -d ' ')
echo "  ✅ $CMDS commands instalados"

# ─── VERIFICAÇÃO ──────────────────────────────────────────────
echo ""
echo "=== Verificação ==="

AGENTS_INST=$(ls "$CLAUDE_DIR/agents/"*-briefing.md "$CLAUDE_DIR/agents/"*-solucao.md "$CLAUDE_DIR/agents/"*-produto.md "$CLAUDE_DIR/agents/gerador-"*.md "$CLAUDE_DIR/agents/revisor-"*.md "$CLAUDE_DIR/agents/publicador-"*.md 2>/dev/null | wc -l | tr -d ' ')
REFS_INST=$(ls "$CLAUDE_DIR/skills/buildbox-proposals/references/"*.md 2>/dev/null | wc -l | tr -d ' ')
CMDS_INST=$(ls "$CLAUDE_DIR/commands/gerar-propostas.md" "$CLAUDE_DIR/commands/proposta-"*.md 2>/dev/null | wc -l | tr -d ' ')

echo "  Agents:    $AGENTS_INST/12 em $CLAUDE_DIR/agents/"
echo "  Skill:     1 + $REFS_INST references em $CLAUDE_DIR/skills/buildbox-proposals/"
echo "  Commands:  $CMDS_INST/7 em $CLAUDE_DIR/commands/"

echo ""
if [ "$AGENTS_INST" -ge 12 ] && [ "$REFS_INST" -ge 8 ] && [ "$CMDS_INST" -ge 7 ]; then
  echo "✅ Instalação completa! ($SCOPE)"
  echo ""
  echo "Abra qualquer pasta no Claude Code e use:"
  echo ""
  echo "  /gerar-propostas       # Técnica + comercial (pipeline completo)"
  echo "  /proposta-tecnica      # Só técnica"
  echo "  /proposta-comercial    # Só comercial"
  echo "  /proposta-executiva    # Deck executivo (~12 slides, C-levels)"
  echo ""
else
  echo "⚠️  Instalação incompleta — verifique os números acima"
  exit 1
fi
