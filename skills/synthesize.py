#!/usr/bin/env python3
"""
Sintetizador de sesiones para NotebookLM
Crea un resumen markdown de la sesión actual
"""

import json
import os
import subprocess
from pathlib import Path
from datetime import datetime
import sys

def get_current_project_name():
    """Obtiene el nombre del proyecto actual basado en el directorio de trabajo"""
    cwd = os.getcwd()
    project_name = os.path.basename(cwd)
    return project_name

def get_git_info():
    """Obtiene info del repositorio git si existe"""
    try:
        result = subprocess.run(
            ["git", "log", "--oneline", "-10"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass
    return None

def get_changed_files():
    """Obtiene los archivos modificados/creados"""
    try:
        result = subprocess.run(
            ["git", "status", "--short"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass
    return None

def generate_synthesis(project_name, summary_points=None):
    """
    Genera un markdown de síntesis de sesión

    Args:
        project_name: Nombre del proyecto
        summary_points: Lista de puntos clave (opcional)

    Returns:
        Contenido markdown de la síntesis
    """
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")

    synthesis = f"""# Síntesis de Sesión - {project_name}

**Fecha:** {date_str}
**Hora:** {time_str}

## Resumen de la Sesión

[Aquí irá la síntesis generada automáticamente]

## Información del Repositorio

"""

    git_log = get_git_info()
    if git_log:
        synthesis += f"""### Últimos commits:
```
{git_log}
```

"""

    changed_files = get_changed_files()
    if changed_files:
        synthesis += f"""### Archivos modificados:
```
{changed_files}
```

"""

    synthesis += """## Decisiones Técnicas

[Aquí van las decisiones técnicas principales]

## Comandos Ejecutados

[Aquí van los comandos importantes ejecutados]

## Problemas Resueltos

[Aquí van los problemas que se resolvieron]

## Próximos Pasos

[Aquí van los siguientes pasos recomendados]

---

*Síntesis generada automáticamente por Claude Code + NotebookLM*
"""

    return synthesis

def save_synthesis(project_name, content):
    """
    Guarda la síntesis en el sistema de archivos

    Args:
        project_name: Nombre del proyecto
        content: Contenido markdown de la síntesis

    Returns:
        Ruta del archivo guardado
    """
    syntheses_dir = Path.home() / ".claude" / "memory-notebooklm" / "syntheses" / project_name
    syntheses_dir.mkdir(parents=True, exist_ok=True)

    date_str = datetime.now().strftime("%Y-%m-%d")
    file_path = syntheses_dir / f"{date_str}.md"

    # Si el archivo ya existe, crear una versión numerada
    if file_path.exists():
        counter = 1
        while (syntheses_dir / f"{date_str}_{counter}.md").exists():
            counter += 1
        file_path = syntheses_dir / f"{date_str}_{counter}.md"

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

    return file_path

def main():
    """Función principal"""
    project_name = get_current_project_name()

    print(f"\n[SYNC] Generando síntesis para proyecto: {project_name}")

    # Generar síntesis
    synthesis = generate_synthesis(project_name)

    # Guardar síntesis
    file_path = save_synthesis(project_name, synthesis)

    print(f"[OK] Síntesis guardada en: {file_path}")
    print(f"\n[INFO] Próximos pasos:")
    print(f"  1. Abre NotebookLM: https://notebooklm.google.com")
    print(f"  2. Sube el archivo: {file_path}")
    print(f"  3. Edita la síntesis con los detalles específicos de la sesión")
    print(f"  4. Claude Code podrá consultar esta información automáticamente\n")

    return 0

if __name__ == "__main__":
    sys.exit(main())
