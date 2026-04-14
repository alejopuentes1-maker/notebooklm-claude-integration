# NotebookLM + Claude Code Integration

Sistema de **memoria persistente por proyecto** que conecta Google NotebookLM con Claude Code para recordar decisiones técnicas, documentación y contexto entre sesiones.

## ¿Qué es esto?

Una integración bidireccional que permite:

✅ **Consultar notebooks** desde Claude Code  
✅ **Generar síntesis automáticas** de sesiones  
✅ **Recordar decisiones técnicas** entre sesiones  
✅ **Mapear proyectos** con notebooks en la nube  
✅ **Hacer preguntas** a tu base de conocimiento  

## Instalación rápida (5 minutos)

### Opción 1: Clone desde este repositorio

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
bash scripts/install.sh
```

### Opción 2: Instalación manual

1. **Copiar los scripts**

```bash
cp -r skills/* ~/.claude/skills/notebooklm-sync/
cp -r memory/* ~/.claude/memory-notebooklm/
```

2. **Instalar dependencias**

```bash
cd ~/.claude/skills/notebooklm
pip install patchright==1.55.2
python -m patchright install chrome
```

3. **Autenticar con Google**

```bash
python ~/.claude/skills/notebooklm-sync/simple_auth.py
```

4. **Registrar tu primer notebook**

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "https://notebooklm.google.com/notebook/..."
```

## Estructura del repositorio

```
notebooklm-claude-integration/
├── README.md                    ← Estás aquí
├── .gitignore                   ← Git config
├── LICENSE
│
├── scripts/
│   ├── install.sh              ← Script de instalación automática
│   ├── install-windows.bat     ← Instalación en Windows
│   └── setup.py                ← Setup Python
│
├── skills/
│   ├── skill.md                ← Definición del skill
│   ├── synthesize.py           ← Genera síntesis
│   ├── open_notebook.py        ← Abre notebook
│   ├── register_notebook.py    ← Registra proyectos
│   ├── simple_auth.py          ← Autentica con Google
│   └── README.md               ← Documentación técnica
│
├── memory/
│   ├── COMIENZA_AQUI.md        ← Instrucciones de inicio
│   ├── QUICKSTART.md           ← Guía rápida
│   ├── SETUP_COMPLETE.md       ← Setup detallado
│   ├── INDEX.md                ← Índice de docs
│   ├── README.md               ← Documentación
│   └── projects.json.template  ← Template de proyectos
│
└── docs/
    ├── INSTALLATION.md          ← Guía de instalación
    ├── USAGE.md                 ← Cómo usar
    ├── TROUBLESHOOTING.md       ← Solución de problemas
    └── ARCHITECTURE.md          ← Arquitectura técnica
```

## Uso

### Generar síntesis de sesión

```
/notebooklm-sync
```

Genera un resumen markdown y abre tu notebook para que subas el archivo.

### Hacer preguntas

Simplemente pregunta:

> ¿Cuáles fueron las decisiones técnicas principales?

Claude consultará tu notebook y responderá.

### Registrar nuevo proyecto

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "URL"
```

## Requisitos

- Python 3.8+
- Google Chrome o Chromium
- Cuenta de Google con acceso a NotebookLM
- Claude Code instalado

## Instalación en otro equipo

### Windows

```bash
cd notebooklm-claude-integration
bash scripts/install-windows.bat
```

### macOS / Linux

```bash
cd notebooklm-claude-integration
bash scripts/install.sh
```

## Limitaciones

⚠️ **NotebookLM no tiene API oficial**, entonces:

- Los **uploads de síntesis** deben ser **manuales**
- Máximo **50 consultas/día** en cuentas gratuitas
- Solo funciona en **Claude Code local** (no web)
- Necesitas **documentos subidos** al notebook

## Documentación

- **Cómo instalar:** [INSTALLATION.md](./docs/INSTALLATION.md)
- **Cómo usar:** [USAGE.md](./docs/USAGE.md)
- **Troubleshooting:** [TROUBLESHOOTING.md](./docs/TROUBLESHOOTING.md)
- **Arquitectura:** [ARCHITECTURE.md](./docs/ARCHITECTURE.md)

## Roadmap

Cuando NotebookLM tenga API oficial:

- ✨ Auto-upload de síntesis
- ✨ Sincronización programada
- ✨ Integración más profunda
- ✨ Chat persistente

## Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/nueva-feature`)
3. Commit tus cambios (`git commit -m 'Add nueva-feature'`)
4. Push a la rama (`git push origin feature/nueva-feature`)
5. Abre un Pull Request

## Licencia

MIT - Ver [LICENSE](./LICENSE) para detalles

## Soporte

- 📖 Lee la documentación en [memory/](./memory/)
- 🔗 [NotebookLM oficial](https://notebooklm.google.com)
- 💻 [Skill original en GitHub](https://github.com/PleasePrompto/notebooklm-skill)
- 📚 [Claude Code Docs](https://code.claude.com)

---

**¿Primeros pasos?**

1. Lee [memory/COMIENZA_AQUI.md](./memory/COMIENZA_AQUI.md)
2. Ejecuta `bash scripts/install.sh`
3. Crea un notebook en https://notebooklm.google.com
4. ¡Listo! Usa `/notebooklm-sync`

---

Hecho con ❤️ para Claude Code
