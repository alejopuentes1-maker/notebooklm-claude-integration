# ✅ Integración NotebookLM + Claude Code - Setup Completado

## Qué se instaló

### 1. **Skill de Consulta** (`notebooklm-skill`)
```
~/.claude/skills/notebooklm/
```
- Permite a Claude Code **consultar** tus notebooks de NotebookLM
- Usa automatización de navegador con Patchright
- Requiere autenticación previa con Google

### 2. **Skill Personalizado** (`notebooklm-sync`)
```
~/.claude/skills/notebooklm-sync/
├── skill.md                 ← Definición del skill
├── synthesize.py            ← Genera síntesis
├── open_notebook.py         ← Abre notebook en navegador
├── register_notebook.py     ← Registra nuevos notebooks
├── simple_auth.py           ← Autentica con Google
└── README.md                ← Documentación completa
```

### 3. **Sistema de Memoria**
```
~/.claude/memory-notebooklm/
├── QUICKSTART.md            ← Guía rápida
├── projects.json            ← Mapa proyectos → notebooks
└── syntheses/               ← Síntesis generadas
    └── pr/
        └── 2026-04-14.md
```

⚠️ **Nota:** Esto es **separado** de `~/.claude/memory/` (la memoria nativa de Claude Code)

## Próximos pasos

### 1️⃣ Autenticar (una sola vez)

```bash
cd ~/.claude/skills/notebooklm-sync
python simple_auth.py
```

- Se abrirá Chrome
- Haz login en Google
- Presiona ENTER cuando veas NotebookLM

### 2️⃣ Crear un notebook en NotebookLM

1. Ve a https://notebooklm.google.com
2. Crea un nuevo notebook (ej: "Proyecto PR")
3. Sube archivos/documentos que quieras analizar

### 3️⃣ Registrar el notebook

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "https://notebooklm.google.com/notebook/..."
```

O edita `~/.claude/memory-notebooklm/projects.json` manualmente.

## Usar la integración

### Generar síntesis de sesión

```
/notebooklm-sync
```

Esto:
1. Crea un archivo `.md` con síntesis de la sesión
2. Abre el notebook en el navegador
3. Tú subes manualmente el archivo al notebook

### Hacer preguntas

Simplemente pregunta como siempre:

> ¿Cuáles fueron las decisiones técnicas principales?

Claude consultará tu notebook (si has subido documentos) y responderá basado en ellos.

### Registrar nuevo proyecto

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "URL" "nombre-proyecto"
```

## Archivos clave

| Archivo | Propósito |
|---------|----------|
| `~/.claude/skills/notebooklm/scripts/ask_question.py` | Consulta un notebook |
| `~/.claude/skills/notebooklm/scripts/notebook_manager.py` | Gestiona library de notebooks |
| `~/.claude/skills/notebooklm-sync/synthesize.py` | Genera síntesis |
| `~/.claude/memory-notebooklm/projects.json` | Mapeo de proyectos |

## Comandos útiles

```bash
# Ver síntesis de un proyecto
ls ~/.claude/memory-notebooklm/syntheses/pr/

# Generar síntesis manualmente
python ~/.claude/skills/notebooklm-sync/synthesize.py

# Abrir notebook
python ~/.claude/skills/notebooklm-sync/open_notebook.py

# Registrar nuevo notebook
python ~/.claude/skills/notebooklm-sync/register_notebook.py "URL"

# Autenticar de nuevo
cd ~/.claude/skills/notebooklm-sync && python simple_auth.py
```

## Limitaciones actuales

⚠️ **NotebookLM no tiene API oficial**, entonces:

- **Uploads manuales** - Los archivos .md se suben a mano
- **50 consultas/día** máximo en cuentas gratuitas
- **Solo Claude Code local** (no funciona en web)
- **Necesitas documentos** subidos al notebook para que responda

## Solución de problemas

**"patchright not found"**
```bash
cd ~/.claude/skills/notebooklm && pip install patchright==1.55.2
```

**"El notebook no responde"**
→ Asegúrate de haber subido documentos al notebook

**"No encuentra el proyecto"**
→ Verifica que `projects.json` tiene la entrada correcta

## Documentación

- 📖 [README completo](./skills/notebooklm-sync/README.md)
- ⚡ [Guía rápida](./QUICKSTART.md)
- 🔗 [NotebookLM oficial](https://notebooklm.google.com)
- 💻 [Skill en GitHub](https://github.com/PleasePrompto/notebooklm-skill)

---

**¡Listo para empezar! Ejecuta `/notebooklm-sync` para crear tu primera síntesis.**
