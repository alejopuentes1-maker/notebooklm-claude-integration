# Guía de Instalación

## Instalación en tu máquina actual

### Opción A: Instalación automática (recomendado)

#### Linux / macOS

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
bash scripts/install.sh
```

#### Windows

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
scripts\install.bat
```

### Opción B: Instalación manual

#### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
```

#### 2. Crear directorios

```bash
mkdir -p ~/.claude/skills
mkdir -p ~/.claude/memory-notebooklm/syntheses
```

#### 3. Instalar skill de consulta

```bash
# Clonar desde GitHub
git clone https://github.com/PleasePrompto/notebooklm-skill ~/.claude/skills/notebooklm

# Crear venv e instalar dependencias
cd ~/.claude/skills/notebooklm
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install patchright==1.55.2 python-dotenv==1.0.0

# Instalar Chrome
python -m patchright install chrome
```

#### 4. Copiar skill personalizado

```bash
# Desde el directorio del repositorio
cp -r skills/* ~/.claude/skills/notebooklm-sync/
```

#### 5. Instalar venv para skill personalizado

```bash
cd ~/.claude/skills/notebooklm-sync
python -m venv .venv
source .venv/bin/activate
pip install patchright==1.55.2
```

#### 6. Copiar documentación y configuración

```bash
cp -r memory/* ~/.claude/memory-notebooklm/
```

#### 7. Crear projects.json

```bash
cat > ~/.claude/memory-notebooklm/projects.json << 'EOF'
{
  "mi-proyecto": {
    "url": "https://notebooklm.google.com/",
    "created_at": "2026-04-14T00:00:00",
    "last_synced": null
  }
}
EOF
```

## Instalación en otro equipo

### Requisitos previos

- **Git** instalado
- **Python 3.8+**
- **Google Chrome o Chromium**
- **Claude Code** instalado

### Paso a paso

#### 1. Clonar el repositorio

En la nueva máquina:

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
```

#### 2. Ejecutar instalador automático

**En Linux/macOS:**

```bash
bash scripts/install.sh
```

**En Windows:**

```bash
scripts\install.bat
```

El script hará automáticamente:
- ✅ Crear directorios necesarios
- ✅ Clonar skill de consulta desde GitHub
- ✅ Copiar skill personalizado
- ✅ Instalar dependencias Python
- ✅ Copiar documentación
- ✅ Crear `projects.json`

#### 3. Autenticar con Google

```bash
python ~/.claude/skills/notebooklm-sync/simple_auth.py
```

Esto:
1. Abre un navegador
2. Haz login en tu cuenta de Google
3. Presiona ENTER cuando veas NotebookLM

#### 4. Registrar tu primer notebook

Ve a https://notebooklm.google.com y crea un notebook.

Luego registra la URL:

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "https://notebooklm.google.com/notebook/..."
```

#### 5. ¡Listo!

Ya puedes usar la integración:

```
/notebooklm-sync
```

## Distribución entre equipos

### Escenario: Quieres usar lo mismo en 3 equipos

**Opción 1: Usar GitHub (recomendado)**

1. Crea repositorio en GitHub
2. Haz push del código
3. En cada equipo: `git clone` + `bash scripts/install.sh`

**Opción 2: Usar un USB o Dropbox**

1. Guarda la carpeta en USB/Dropbox
2. En otro equipo, copia la carpeta
3. Ejecuta el script de instalación

### Actualizar en múltiples equipos

Una vez que clones en los otros equipos:

```bash
cd notebooklm-claude-integration
git pull origin main  # Obtener últimas actualizaciones
bash scripts/install.sh  # Re-instalar
```

## Estructura tras instalación

```
~/.claude/
├── skills/
│   ├── notebooklm/              ← Descargado de GitHub
│   │   ├── scripts/
│   │   ├── .venv/
│   │   └── data/                ← Autenticación (gitignore)
│   │
│   └── notebooklm-sync/         ← Del repositorio
│       ├── synthesize.py
│       ├── open_notebook.py
│       ├── register_notebook.py
│       ├── simple_auth.py
│       └── .venv/
│
└── memory-notebooklm/           ← Del repositorio
    ├── COMIENZA_AQUI.md
    ├── projects.json            ← Gitignore (no versionado)
    └── syntheses/               ← Gitignore (no versionado)
```

## Troubleshooting

### "git: command not found"

Instala Git:
- **Windows:** https://git-scm.com/download/win
- **macOS:** `brew install git`
- **Linux:** `sudo apt install git`

### "python: command not found"

Instala Python 3.8+:
- **Windows:** https://www.python.org/downloads/
- **macOS:** `brew install python3`
- **Linux:** `sudo apt install python3`

### "ModuleNotFoundError: patchright"

```bash
cd ~/.claude/skills/notebooklm-sync
source .venv/bin/activate
pip install patchright==1.55.2
```

### "Chrome no encontrado"

```bash
cd ~/.claude/skills/notebooklm
source .venv/bin/activate
python -m patchright install chrome
```

### Los scripts no son ejecutables

```bash
chmod +x ~/.claude/skills/notebooklm-sync/*.py
chmod +x scripts/*.sh
```

## Siguiente paso

Lee [../memory/COMIENZA_AQUI.md](../memory/COMIENZA_AQUI.md) para los próximos pasos.
