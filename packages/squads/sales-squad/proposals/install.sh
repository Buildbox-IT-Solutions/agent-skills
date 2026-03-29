#!/bin/bash
# install.sh — Instala o skill buildbox-proposals no Claude Code
#
# Uso:
#   ./install.sh                  # Instala globalmente em ~/.claude/ (recomendado)
#   ./install.sh --project PATH   # Instala num projeto específico em PATH/.claude/
#   ./install.sh --engine-only    # Só instala o engine Python (sem agents/skills)
#   ./install.sh --uninstall      # Remove agents, skills e commands de ~/.claude/
#
# O que é instalado onde:
#   ~/.claude/agents/              ← 9 agents (disponíveis em qualquer projeto)
#   ~/.claude/skills/              ← Skill + 6 references (disponíveis em qualquer projeto)
#   ~/.claude/commands/            ← 4 slash commands (disponíveis em qualquer projeto)
#   ~/.buildbox-engine/            ← Engine Python, templates PPTX, specs (binários)

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ENGINE_DIR="$HOME/.buildbox-engine"
CLAUDE_DIR="$HOME/.claude"
SCOPE="global"
ENGINE_ONLY=false
UNINSTALL=false

# Parse args
while [[ $# -gt 0 ]]; do
  case $1 in
    --project)
      CLAUDE_DIR="$2/.claude"
      SCOPE="project"
      shift 2;;
    --engine-only)
      ENGINE_ONLY=true
      shift;;
    --engine-dir)
      ENGINE_DIR="$2"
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
      echo "  --engine-only       Só instala engine Python em ~/.buildbox-engine/"
      echo "  --engine-dir PATH   Customiza onde instalar o engine"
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
echo "=== Buildbox Proposals — Instalação Claude Code ==="
echo ""

# ─── UNINSTALL ─────────────────────────────────────────────────
if $UNINSTALL; then
  echo "Removendo instalação de $CLAUDE_DIR..."
  
  # Remove agents
  for agent in analista-briefing arquiteto-solucao especialista-produto gerador-atomico gerador-content-json executor-engine revisor-coesao revisor-estrategico revisor-viabilidade; do
    rm -f "$CLAUDE_DIR/agents/$agent.md" 2>/dev/null && echo "  Removido: agents/$agent.md"
  done
  
  # Remove skill
  rm -rf "$CLAUDE_DIR/skills/buildbox-proposals" 2>/dev/null && echo "  Removido: skills/buildbox-proposals/"
  
  # Remove commands
  for cmd in gerar-propostas proposta-tecnica proposta-comercial proposta-executiva; do
    rm -f "$CLAUDE_DIR/commands/$cmd.md" 2>/dev/null && echo "  Removido: commands/$cmd.md"
  done
  
  echo ""
  echo "✅ Agents, skills e commands removidos de $CLAUDE_DIR"
  echo "   Engine em $ENGINE_DIR não foi removido (use rm -rf $ENGINE_DIR se quiser)."
  exit 0
fi

# ─── ENGINE (sempre instala) ──────────────────────────────────
echo "[1/2] Instalando engine em $ENGINE_DIR..."

mkdir -p "$ENGINE_DIR/engine" "$ENGINE_DIR/specs" "$ENGINE_DIR/templates" "$ENGINE_DIR/content_examples"

cp "$SCRIPT_DIR/engine/"*.py "$ENGINE_DIR/engine/"
cp "$SCRIPT_DIR/specs/"*.json "$ENGINE_DIR/specs/"
cp "$SCRIPT_DIR/templates/"*.pptx "$ENGINE_DIR/templates/"
cp "$SCRIPT_DIR/templates/"*.md "$ENGINE_DIR/templates/" 2>/dev/null || true
cp "$SCRIPT_DIR/content_examples/"*.json "$ENGINE_DIR/content_examples/" 2>/dev/null || true

# Verificar lxml
if python3 -c "import lxml" 2>/dev/null; then
  echo "  lxml: OK"
else
  echo "  Instalando lxml..."
  pip3 install lxml --quiet 2>/dev/null || pip install lxml --quiet 2>/dev/null || \
    echo "  ⚠️ Rode manualmente: pip install lxml"
fi

echo "  ✅ Engine instalado"

if $ENGINE_ONLY; then
  echo ""
  echo "✅ Engine instalado em $ENGINE_DIR"
  echo "   Rode ./install.sh (sem --engine-only) para instalar agents e skills."
  exit 0
fi

# ─── AGENTS, SKILLS, COMMANDS ─────────────────────────────────
echo ""
echo "[2/2] Instalando em $CLAUDE_DIR ($SCOPE)..."

# Agents
mkdir -p "$CLAUDE_DIR/agents"
cp "$SCRIPT_DIR/agents/"*.md "$CLAUDE_DIR/agents/"
echo "  ✅ 9 agents → $CLAUDE_DIR/agents/"

# Skills
mkdir -p "$CLAUDE_DIR/skills/buildbox-proposals/references"
cp "$SCRIPT_DIR/SKILL.md" "$CLAUDE_DIR/skills/buildbox-proposals/"
cp "$SCRIPT_DIR/references/"*.md "$CLAUDE_DIR/skills/buildbox-proposals/references/"
echo "  ✅ Skill + 6 references → $CLAUDE_DIR/skills/buildbox-proposals/"

# Commands
mkdir -p "$CLAUDE_DIR/commands"
cp "$SCRIPT_DIR/commands/"*.md "$CLAUDE_DIR/commands/"
echo "  ✅ 4 commands → $CLAUDE_DIR/commands/"

# ─── VERIFICAÇÃO ──────────────────────────────────────────────
echo ""
echo "=== Verificação ==="

AGENTS=$(ls "$CLAUDE_DIR/agents/"*.md 2>/dev/null | wc -l | tr -d ' ')
REFS=$(ls "$CLAUDE_DIR/skills/buildbox-proposals/references/"*.md 2>/dev/null | wc -l | tr -d ' ')
CMDS=$(ls "$CLAUDE_DIR/commands/"*.md 2>/dev/null | wc -l | tr -d ' ')
ENGINE_FILES=$(ls "$ENGINE_DIR/engine/"*.py 2>/dev/null | wc -l | tr -d ' ')
TEMPLATES=$(ls "$ENGINE_DIR/templates/"*.pptx 2>/dev/null | wc -l | tr -d ' ')

echo "  Agents:     $AGENTS instalados em $CLAUDE_DIR/agents/"
echo "  Skill:      1 + $REFS references em $CLAUDE_DIR/skills/buildbox-proposals/"
echo "  Commands:   $CMDS em $CLAUDE_DIR/commands/"
echo "  Engine:     $ENGINE_FILES scripts em $ENGINE_DIR/engine/"
echo "  Templates:  $TEMPLATES PPTXs em $ENGINE_DIR/templates/"

echo ""
if [ "$AGENTS" -ge 9 ] && [ "$REFS" -ge 6 ] && [ "$CMDS" -ge 4 ] && [ "$ENGINE_FILES" -ge 3 ]; then
  echo "✅ Instalação completa! ($SCOPE)"
  echo ""
  echo "Os agents e commands estão disponíveis em qualquer pasta que"
  echo "você abrir no Claude Code. Abra um terminal e rode:"
  echo ""
  echo "  claude"
  echo ""
  echo "Depois use:"
  echo "  /gerar-propostas       # Pipeline completo (9 agents)"
  echo "  /proposta-tecnica      # Só técnica"
  echo "  /proposta-comercial    # Só comercial"
  echo "  /proposta-executiva    # Deck executivo (~12 slides)"
  echo ""
  echo "Para ver os agents disponíveis:"
  echo "  /agents"
  echo ""
  if [ "$SCOPE" = "global" ]; then
    echo "Nota: instalação global. Se quiser instalar num projeto"
    echo "específico (versionado no Git), use:"
    echo "  ./install.sh --project /caminho/do/projeto"
  fi
else
  echo "⚠️ Instalação incompleta — verifique os números acima"
  exit 1
fi
