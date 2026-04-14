# Cómo publicar en GitHub

Este repositorio está listo para ser publicado en GitHub. Aquí están los pasos para hacerlo.

## Prerrequisitos

- Cuenta en GitHub
- Git instalado
- SSH keys configuradas (opcional, pero recomendado)

## Pasos para publicar

### 1. Crear repositorio en GitHub

1. Ve a https://github.com/new
2. Nombre del repositorio: `notebooklm-claude-integration`
3. Descripción: `Sistema de memoria persistente que integra Google NotebookLM con Claude Code`
4. Selecciona "Public" (o "Private" si lo prefieres)
5. **NO** inicialices con README (ya tienes uno)
6. Click "Create repository"

### 2. Conectar repositorio local con GitHub

En la carpeta del repositorio:

```bash
cd /c/Users/USUARIO/Desktop/notebooklm-claude-integration

# Agregar el remote de GitHub
git remote add origin https://github.com/tu-usuario/notebooklm-claude-integration.git

# Cambiar rama a 'main' si no estás en ella
git branch -M main

# Push al servidor
git push -u origin main
```

### 3. Alternativa: Con SSH (más seguro)

Si tienes SSH keys configuradas:

```bash
# En lugar del HTTPS arriba, usa SSH
git remote add origin git@github.com:tu-usuario/notebooklm-claude-integration.git
git branch -M main
git push -u origin main
```

## Verificar que funcionó

```bash
# Ver el remote
git remote -v

# Debería mostrar:
# origin  https://github.com/tu-usuario/notebooklm-claude-integration.git (fetch)
# origin  https://github.com/tu-usuario/notebooklm-claude-integration.git (push)
```

## Ahora otros pueden clonar

En cualquier otra máquina:

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
bash scripts/install.sh  # O scripts\install.bat en Windows
```

## Flujo de trabajo futuro

### Para hacer cambios locales

```bash
git status
git add .
git commit -m "Descripción de cambios"
git push origin main
```

### En otra máquina, obtener actualizaciones

```bash
cd notebooklm-claude-integration
git pull origin main
bash scripts/install.sh  # Si hay cambios en instalación
```

## Configuración adicional recomendada

### 1. Agregar temas a GitHub

En GitHub > Settings > Topics, agrega:

- `notebooklm`
- `claude-code`
- `memory`
- `knowledge-base`
- `integration`
- `python`

### 2. Configurar descripción del repo

En GitHub > Edit > About:

```
Sistema de memoria persistente para Claude Code usando Google NotebookLM
```

### 3. Crear Release

Para versiones importantes:

```bash
git tag v1.0.0
git push origin v1.0.0
```

Luego en GitHub > Releases, crea una release con notas.

### 4. Habilitar Discussions (opcional)

En GitHub > Settings > Features, habilita "Discussions" para que otros puedan hacer preguntas.

## Estructura en GitHub

Tu repositorio verá así:

```
notebooklm-claude-integration/
├── README.md                    ← Primer documento
├── .gitignore
├── LICENSE
├── SETUP_GITHUB.md             ← Este archivo
├── requirements.txt
├── docs/
│   ├── INSTALLATION.md
│   ├── USAGE.md
│   └── ...
├── skills/
│   ├── *.py
│   └── README.md
└── memory/
    ├── *.md
    └── projects.json.template
```

## Compartir con otros

Una vez en GitHub, puedes compartir el enlace:

```
https://github.com/tu-usuario/notebooklm-claude-integration
```

O la instrucción de instalación rápida:

```bash
git clone https://github.com/tu-usuario/notebooklm-claude-integration.git
cd notebooklm-claude-integration
bash scripts/install.sh
```

## Futuras actualizaciones

Cuando quieras actualizar el repositorio con nuevas features:

```bash
# Hacer cambios locales
# ... editar archivos ...

# Commit y push
git add -A
git commit -m "Add nueva feature"
git push origin main

# En otras máquinas, simplemente:
cd notebooklm-claude-integration
git pull origin main
bash scripts/install.sh
```

---

**¡Listo! Tu repositorio está publicado en GitHub y otros pueden clonar e instalar fácilmente.**
