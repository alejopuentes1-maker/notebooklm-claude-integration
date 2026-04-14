# Guía de uso

## Flujo básico

### 1. Crear un notebook en NotebookLM

1. Ve a https://notebooklm.google.com
2. Haz login en tu cuenta de Google
3. Click en "New Notebook"
4. Dale un nombre (ej: "Proyecto PR")
5. Sube archivos que quieras analizar
   - Documentación
   - Especificaciones
   - Notas técnicas
   - Código (en archivos .txt)

### 2. Registrar el notebook en Claude Code

Copia la URL de tu notebook (se ve así):
```
https://notebooklm.google.com/notebook/abc123xyz...
```

Luego ejecuta:

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "https://notebooklm.google.com/notebook/..."
```

O edita manualmente:

```bash
nano ~/.claude/memory-notebooklm/projects.json
```

Agrega tu proyecto:

```json
{
  "mi-proyecto": {
    "url": "https://notebooklm.google.com/notebook/...",
    "created_at": "2026-04-14T00:00:00",
    "last_synced": null
  }
}
```

### 3. Usar la integración

#### Generar síntesis

```
/notebooklm-sync
```

Esto:
1. Crea un archivo `.md` con lo que trabajaste
2. Abre el notebook en el navegador
3. Tú subes el archivo manualmente al notebook

#### Hacer preguntas

Simplemente escribe una pregunta:

> ¿Cuáles fueron las decisiones técnicas principales?

Claude consultará tu notebook y responderá basado en los documentos.

#### Ver síntesis anteriores

```bash
ls ~/.claude/memory-notebooklm/syntheses/<tu-proyecto>/
```

## Casos de uso comunes

### Caso 1: Iniciar proyecto nuevo

1. Crea carpeta de proyecto
2. Ve a https://notebooklm.google.com
3. Crea nuevo notebook
4. Sube especificación y documentación
5. Copia URL del notebook
6. Registra con `register_notebook.py`
7. Empieza a trabajar

Ahora Claude recordará todo lo que hiciste.

### Caso 2: Recordar decisiones técnicas

Durante desarrollo:

> ¿Por qué elegimos usar Redis en lugar de Memcached?

Claude consultará tu notebook y te dará la respuesta basada en los documentos.

### Caso 3: Generar reportes de sesión

Al terminar una sesión importante:

```
/notebooklm-sync
```

1. Se genera resumen
2. Subes el archivo al notebook
3. Próximo desarrollador tiene todo el contexto

### Caso 4: Onboarding de nuevo desarrollador

1. Nuevo dev clona tu proyecto
2. Lee el notebook en NotebookLM
3. Pregunta a Claude (que consulta el notebook)
4. Tiene todo el contexto arquitectónico

## Comandos disponibles

### Generar síntesis

```bash
# Con interfaz gráfica
/notebooklm-sync

# Sin interfaz gráfica
python ~/.claude/skills/notebooklm-sync/synthesize.py
```

### Abrir notebook

```bash
python ~/.claude/skills/notebooklm-sync/open_notebook.py
```

Abre automáticamente el notebook del proyecto actual.

### Registrar notebook

```bash
python ~/.claude/skills/notebooklm-sync/register_notebook.py "URL" "nombre-proyecto"
```

### Ver proyectos registrados

```bash
cat ~/.claude/memory-notebooklm/projects.json
```

### Ver síntesis de un proyecto

```bash
ls -la ~/.claude/memory-notebooklm/syntheses/mi-proyecto/
```

### Re-autenticar

```bash
python ~/.claude/skills/notebooklm-sync/simple_auth.py
```

## Consejos y buenas prácticas

### 1. Organiza tus notebooks

```
NotebookLM Projects:
├── Proyecto Backend
│   ├── API Endpoints
│   ├── Database Schema
│   └── Architecture Decisions
├── Proyecto Frontend
│   ├── Component Library
│   ├── State Management
│   └── Performance Notes
└── Shared Documentation
    ├── Company Standards
    ├── Design System
    └── Coding Guidelines
```

### 2. Sube documentación relevante

**Buenos archivos para subir:**
- Especificaciones de requirements
- Diagramas de arquitectura (como imágenes)
- Notas de decisiones técnicas
- Documentación de API
- Diagramas de flujo

**Evita subir:**
- Código fuente completo (en notebook, reference desde otro lado)
- Información sensible (passwords, keys)
- Archivos muy grandes (>100MB)

### 3. Haz síntesis regularmente

Recomendado:
- Después de completar un feature
- Antes de cambiar de rama
- Al final del sprint
- Cuando investigaste algo complejo

### 4. Haz preguntas específicas

**Buenas preguntas:**
> ¿Cuál es la arquitectura de la base de datos?
> ¿Qué decisiones se tomaron sobre autenticación?
> ¿Cuáles son las próximas prioridades?

**Preguntas vagas:**
> ¿Qué?
> ¿Cómo?
> Cuéntame del proyecto

### 5. Actualiza projects.json

Cuando cambies de proyecto o agregues uno nuevo:

```bash
# Ver actual
cat ~/.claude/memory-notebooklm/projects.json

# Editar
nano ~/.claude/memory-notebooklm/projects.json

# Registrar nuevo
python ~/.claude/skills/notebooklm-sync/register_notebook.py "URL"
```

## Limitaciones a recordar

⚠️ **NotebookLM sin API oficial**
- Los uploads de síntesis son manuales
- Máximo 50 consultas/día (cuenta gratuita)
- Solo en Claude Code local

✅ **Lo que sí funciona**
- Hacer preguntas al notebook
- Generar síntesis automáticas
- Registrar múltiples proyectos
- Consultar entre sesiones

## Solución de problemas

### El notebook no responde

**Causas comunes:**
1. No has subido documentos al notebook
2. NotebookLM tarda en procesar (espera 30 seg)
3. Alcanzaste límite de 50 consultas diarias

**Solución:**
- Sube archivos al notebook
- Espera a que NotebookLM procese
- Vuelve a intentar mañana

### El comando `/notebooklm-sync` no funciona

Asegúrate de:
1. Estar en un directorio de proyecto
2. Estar en una sesión de Claude Code
3. El proyecto esté registrado en `projects.json`

### No encuentra el proyecto

```bash
# Ver proyecto actual
pwd

# Ver proyectos registrados
cat ~/.claude/memory-notebooklm/projects.json

# El nombre debe coincidir con basename del directorio
```

## Próximos pasos

- Lee [../memory/COMIENZA_AQUI.md](../memory/COMIENZA_AQUI.md)
- Ve a https://notebooklm.google.com y crea tu primer notebook
- Registra el notebook con `register_notebook.py`
- ¡Empieza a usar!
