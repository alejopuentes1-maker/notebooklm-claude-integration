# memory-notebooklm

## ¿Qué es esta carpeta?

Sistema de **memoria persistente por proyecto** que integra Claude Code con Google NotebookLM.

⚠️ **NOTA:** Esta carpeta es **DIFERENTE** de `~/.claude/memory/` (la memoria nativa de Claude Code)

- `~/.claude/memory/` → Memoria automática de Claude Code
- `~/.claude/memory-notebooklm/` → Memoria manual con NotebookLM

## Archivos

| Archivo | Propósito |
|---------|-----------|
| `QUICKSTART.md` | Guía rápida de 5 minutos |
| `SETUP_COMPLETE.md` | Instrucciones detalladas de setup |
| `projects.json` | Mapeo de proyectos → URLs de notebooks |
| `syntheses/` | Síntesis generadas de sesiones |

## Cómo empezar

1. Lee `QUICKSTART.md`
2. Ejecuta autenticación: `python ~/.claude/skills/notebooklm-sync/simple_auth.py`
3. Crea notebook en https://notebooklm.google.com
4. Registra con: `python ~/.claude/skills/notebooklm-sync/register_notebook.py URL`
5. Usa: `/notebooklm-sync`

## Documentación

- **Guía rápida:** `QUICKSTART.md`
- **Setup detallado:** `SETUP_COMPLETE.md`
- **Resumen ejecutivo:** `~/.claude/NOTEBOOKLM_INTEGRATION.md`
- **Documentación técnica:** `~/.claude/skills/notebooklm-sync/README.md`

## Comandos útiles

```bash
# Generar síntesis
python ~/.claude/skills/notebooklm-sync/synthesize.py

# Abrir notebook
python ~/.claude/skills/notebooklm-sync/open_notebook.py

# Registrar nuevo proyecto
python ~/.claude/skills/notebooklm-sync/register_notebook.py "URL"

# Ver síntesis guardadas
ls syntheses/*/
```

## Estructura de projects.json

```json
{
  "nombre-proyecto": {
    "url": "https://notebooklm.google.com/notebook/...",
    "created_at": "2026-04-14T00:00:00",
    "last_synced": null
  }
}
```

## Links útiles

- 🔗 [NotebookLM](https://notebooklm.google.com)
- 💻 [Skill en GitHub](https://github.com/PleasePrompto/notebooklm-skill)
- 📚 [Claude Code Docs](https://code.claude.com)

---

Creado: 2026-04-14  
Setup: ✅ Completado
