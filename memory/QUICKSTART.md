# NotebookLM + Claude Code - Guía rápida

## ¿Qué acabas de instalar?

Un sistema que conecta **Claude Code** con **Google NotebookLM** para tener memoria persistente por proyecto:

✅ Claude puede **recordar decisiones** entre sesiones
✅ Claude **consulta documentos** de tu proyecto automáticamente  
✅ Generas **síntesis de sesiones** con un comando
✅ Haces **preguntas** y obtienes respuestas basadas en documentos reales

## Instalación rápida (5 min)

### 1️⃣ Autenticar con Google (una sola vez)

```bash
cd ~/.claude/skills/notebooklm-sync
python simple_auth.py
```

- Se abrirá un navegador → Haz login en Google
- Cuando veas NotebookLM → Presiona ENTER en la consola
- ✅ Cookies guardadas automáticamente

### 2️⃣ Crear notebook en NotebookLM

1. Ve a https://notebooklm.google.com
2. Clickea "New Notebook"
3. Sube archivos que quieras que analice

### 3️⃣ Registrar el notebook

Copia URL del notebook y corre:

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "https://notebooklm.google.com/notebook/..."
```

## Uso

### Generar síntesis de sesión

```
/notebooklm-sync
```

→ Genera resumen, abre notebook, tú subes el archivo

### Hacer preguntas al proyecto

Simplemente pregunta:

> ¿Cuáles fueron las decisiones técnicas principales?

Claude consultará tu notebook y responderá basado en documentos.

### Ver síntesis guardadas

```bash
ls ~/.claude/memory-notebooklm/syntheses/<proyecto>/
```

## Carpetas clave

```
~/.claude/
├── skills/
│   ├── notebooklm/              ← Skill de consulta
│   └── notebooklm-sync/         ← Skill personalizado
│       ├── skill.md
│       ├── simple_auth.py
│       ├── synthesize.py
│       ├── open_notebook.py
│       ├── register_notebook.py
│       └── README.md             ← Documentación completa
└── memory-notebooklm/           ← ⚠️ DIFERENTE de "memory" (nativa de Claude)
    ├── projects.json            ← Mapeo proyectos → notebooks
    └── syntheses/               ← Síntesis guardadas
```

## Limitaciones

⚠️ NotebookLM no tiene API oficial, así que:

- **Uploads manuales** - Subes los .md a mano a NotebookLM
- **Máximo 50 consultas/día** en cuenta gratuita
- **Solo Claude Code local** (no web)
- **Necesitas documentos** subidos al notebook para que funcione

## Troubleshooting

**"ModuleNotFoundError: patchright"**
```bash
cd ~/.claude/skills/notebooklm
pip install patchright==1.55.2
```

**"El notebook no responde"**
- ¿Subiste documentos al notebook?
- NotebookLM necesita archivos para analizar

**"No encuentra el proyecto"**
- ¿Estás en el directorio correcto?
- Revisa `projects.json`

## Documentación completa

Mira [README.md](../skills/notebooklm-sync/README.md) para más detalles.

---

🎉 ¡Listo! Ahora corre `/notebooklm-sync` para crear tu primera síntesis.
