# 🚀 COMIENZA AQUÍ - NotebookLM + Claude Code

**¡Hola! Tu integración está lista. Aquí están los pasos para empezar.**

## ✅ Qué ya está instalado

- ✅ Skill de consulta a NotebookLM
- ✅ Scripts de síntesis y registro
- ✅ Autenticación configurada
- ✅ Sistema de memoria por proyecto

## 5 pasos para empezar

### 1️⃣ Abre NotebookLM en tu navegador

```
https://notebooklm.google.com
```

→ Haz login en tu cuenta de Google

### 2️⃣ Crea un nuevo notebook

- Clickea "New Notebook"
- Dale un nombre (ej: "Proyecto PR")
- Sube los archivos que quieras que NotebookLM analice
  - Documentación
  - Especificaciones
  - Notas técnicas
  - Cualquier archivo relevante

### 3️⃣ Copia la URL del notebook

Debería verse así:

```
https://notebooklm.google.com/notebook/abc123xyz...
```

La URL está en la barra de direcciones de tu navegador.

### 4️⃣ Registra el notebook

Abre la terminal y ejecuta:

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "https://notebooklm.google.com/notebook/..."
```

O si prefieres editar manualmente:

```bash
nano ~/.claude/memory-notebooklm/projects.json
```

Agrega:

```json
{
  "mi-proyecto": {
    "url": "https://notebooklm.google.com/notebook/...",
    "created_at": "2026-04-14T00:00:00",
    "last_synced": null
  }
}
```

**Importante:** La carpeta debe coincidir con el nombre de tu directorio de trabajo.

### 5️⃣ ¡Listo! Ahora puedes:

```
/notebooklm-sync    ← Generar síntesis de sesión
```

---

## 🎯 Casos de uso

### Generar síntesis de sesión

```
/notebooklm-sync
```

Esto:
1. Crea un archivo `.md` con lo que trabajaste
2. Abre el notebook en el navegador
3. Tú subes el archivo manualmente al notebook

### Hacer preguntas al notebook

Simplemente escribe preguntas como:

> ¿Cuáles son las decisiones técnicas principales?
> ¿Qué se ha resuelto en los últimos commits?
> ¿Cuáles son los siguientes pasos?

Claude consultará tu notebook y responderá basado en los documentos.

### Ver síntesis anteriores

```bash
ls ~/.claude/memory-notebooklm/syntheses/mi-proyecto/
```

---

## 📚 Más información

| Documento | Para qué | Dónde |
|-----------|----------|-------|
| **QUICKSTART.md** | Resumen rápido (5 min) | Aquí en esta carpeta |
| **SETUP_COMPLETE.md** | Guía detallada | Aquí en esta carpeta |
| **README.md** | Documentación técnica | `~/.claude/skills/notebooklm-sync/` |
| **NOTEBOOKLM_INTEGRATION.md** | Visión general | `~/.claude/` |

---

## 🆘 Problemas comunes

**"El script no funciona"**
→ Asegúrate de estar en tu carpeta de proyecto cuando lo ejecutas

**"No encuentra el notebook"**
→ Revisa que `projects.json` tiene la entrada correcta

**"NotebookLM no responde"**
→ ¿Subiste archivos al notebook? NotebookLM necesita documentos para analizar

**"No veo los síntesis guardados"**
→ Están en: `~/.claude/memory-notebooklm/syntheses/<tu-proyecto>/`

---

## 🎉 ¡Listo!

Ya puedes empezar a usar NotebookLM como memoria persistente de tu proyecto.

**Próximo paso:** Ve a https://notebooklm.google.com y crea tu primer notebook.

Cualquier pregunta, revisa la documentación en las carpetas arriba listadas.

---

*Generado: 2026-04-14*  
*Integración: NotebookLM + Claude Code*
