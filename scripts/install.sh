#!/bin/bash

# NotebookLM + Claude Code Integration - Installation Script
# Instala automáticamente la integración en ~/.claude/

set -e

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║   NotebookLM + Claude Code Integration - Instalador          ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Detectar directorio de instalación
REPO_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )/.." && pwd )"
CLAUDE_DIR="$HOME/.claude"
SKILLS_DIR="$CLAUDE_DIR/skills"
MEMORY_DIR="$CLAUDE_DIR/memory-notebooklm"

echo "[INFO] Directorio del repositorio: $REPO_DIR"
echo "[INFO] Directorio de instalación: $CLAUDE_DIR"
echo ""

# Crear directorios si no existen
echo "[SETUP] Creando directorios..."
mkdir -p "$SKILLS_DIR"
mkdir -p "$MEMORY_DIR/syntheses"

# Instalar skill de consulta (desde GitHub)
if [ ! -d "$SKILLS_DIR/notebooklm" ]; then
    echo "[INSTALL] Descargando skill notebooklm desde GitHub..."
    git clone https://github.com/PleasePrompto/notebooklm-skill "$SKILLS_DIR/notebooklm"

    echo "[SETUP] Creando venv para notebooklm..."
    cd "$SKILLS_DIR/notebooklm"
    python -m venv .venv
    source .venv/bin/activate
    pip install -q patchright==1.55.2 python-dotenv==1.0.0

    echo "[INFO] Para instalar Chrome: python -m patchright install chrome"
else
    echo "[SKIP] notebooklm ya está instalado"
fi

# Copiar skill personalizado
echo "[INSTALL] Instalando skill notebooklm-sync..."
mkdir -p "$SKILLS_DIR/notebooklm-sync"
cp -v "$REPO_DIR/skills"/*.py "$SKILLS_DIR/notebooklm-sync/"
cp -v "$REPO_DIR/skills"/*.md "$SKILLS_DIR/notebooklm-sync/"

# Copiar documentación
echo "[INSTALL] Instalando documentación..."
cp -v "$REPO_DIR/memory"/*.md "$MEMORY_DIR/"

# Crear projects.json si no existe
if [ ! -f "$MEMORY_DIR/projects.json" ]; then
    echo "[CREATE] Creando projects.json..."
    cat > "$MEMORY_DIR/projects.json" << 'EOF'
{
  "mi-proyecto": {
    "url": "https://notebooklm.google.com/",
    "created_at": "2026-04-14T00:00:00",
    "last_synced": null
  }
}
EOF
fi

# Crear venv para notebooklm-sync
echo "[SETUP] Creando venv para notebooklm-sync..."
cd "$SKILLS_DIR/notebooklm-sync"
python -m venv .venv
source .venv/bin/activate
pip install -q patchright==1.55.2

# Hacer scripts ejecutables
echo "[CHMOD] Haciendo scripts ejecutables..."
chmod +x "$SKILLS_DIR/notebooklm-sync"/*.py

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║   ✅ INSTALACIÓN COMPLETADA                                   ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""
echo "[INFO] Próximos pasos:"
echo ""
echo "  1. Lee la documentación:"
echo "     cat $MEMORY_DIR/COMIENZA_AQUI.md"
echo ""
echo "  2. Autentica con Google:"
echo "     python $SKILLS_DIR/notebooklm-sync/simple_auth.py"
echo ""
echo "  3. Crea un notebook en https://notebooklm.google.com"
echo ""
echo "  4. Registra el notebook:"
echo "     python $SKILLS_DIR/notebooklm-sync/register_notebook.py \"URL\""
echo ""
echo "  5. ¡Usa la integración!:"
echo "     /notebooklm-sync"
echo ""
