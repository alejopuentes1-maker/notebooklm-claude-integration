# NotebookLM Sync Skill

Skill personalizado para crear síntesis automáticas de sesiones y sincronizarlas con NotebookLM.

## Comandos disponibles

### `/notebooklm-sync` - Generar y sincronizar síntesis

Crea una síntesis de la sesión actual (decisiones, comandos, código) y la guarda como markdown. Luego abre automáticamente el notebook del proyecto actual en el navegador para que subas el archivo.

**Uso:**
```
/notebooklm-sync
```

**Qué hace:**
1. Genera un resumen de la conversación actual
2. Guarda el resumen en `~/.claude/memory/syntheses/<proyecto>/<fecha>.md`
3. Abre el notebook del proyecto en NotebookLM (si está registrado)
4. Imprime instrucciones para subir el archivo al notebook

**Ejemplo:**
```
User: /notebooklm-sync
Claude: [Genera síntesis] ✓ Síntesis guardada en ~/.claude/memory/syntheses/mi-proyecto/2026-04-14.md
         [Abre navegador con el notebook]
         Ahora sube el archivo a tu notebook de NotebookLM para que pueda acceder a esta información
```

### `/notebooklm-auth` - Autenticar con Google

Abre el navegador para que hagas login en tu cuenta de Google y guardes las credenciales.

**Uso:**
```
/notebooklm-auth
```

### `/notebooklm-ask` - Preguntar al notebook

Hace una pregunta al notebook del proyecto actual (requiere autenticación previa).

**Uso:**
```
/notebooklm-ask ¿Cuáles fueron las decisiones técnicas principales?
```

## Configuración

El archivo `~/.claude/memory/projects.json` mapea proyectos con sus URLs de NotebookLM:

```json
{
  "mi-proyecto": {
    "url": "https://notebooklm.google.com/notebook/...",
    "created_at": "2026-04-14"
  }
}
```

Para registrar un nuevo proyecto, crea el notebook en NotebookLM y ejecuta:
```
/notebooklm-register URL_DEL_NOTEBOOK
```

## Requisitos

- Cuenta de Google con acceso a NotebookLM
- Autenticación previa con `/notebooklm-auth`
- Patchright y dependencias de navegador instaladas

## Notas

- Las síntesis se guardan localmente en markdown
- El upload al notebook debe hacerse manualmente en la web de NotebookLM
- Las consultas al notebook requieren que hayas subido documentos previamente en NotebookLM
