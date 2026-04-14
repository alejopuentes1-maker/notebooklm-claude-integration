#!/usr/bin/env python3
"""
Abre el notebook del proyecto actual en el navegador
"""

import json
import webbrowser
import sys
from pathlib import Path

def load_projects():
    """Carga el archivo de mapeo de proyectos"""
    projects_file = Path.home() / ".claude" / "memory-notebooklm" / "projects.json"

    if not projects_file.exists():
        return {}

    try:
        with open(projects_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def get_current_project_name():
    """Obtiene el nombre del proyecto actual"""
    import os
    cwd = os.getcwd()
    return os.path.basename(cwd)

def open_notebook():
    """Abre el notebook del proyecto actual"""
    import os

    projects = load_projects()
    project_name = get_current_project_name()

    if project_name not in projects:
        print(f"\n[ERROR] No se encontró NotebookLM registrado para: {project_name}")
        print(f"\n[INFO] Para registrar un proyecto:")
        print(f"  1. Crea un notebook en: https://notebooklm.google.com")
        print(f"  2. Ejecuta: /notebooklm-register URL_DEL_NOTEBOOK\n")
        return 1

    notebook_url = projects[project_name].get('url')

    if not notebook_url:
        print(f"\n[ERROR] URL no válida para {project_name}\n")
        return 1

    print(f"\n[OPEN] Abriendo notebook para: {project_name}")
    print(f"[URL]  {notebook_url}\n")

    # Abrir en navegador
    webbrowser.open(notebook_url)

    print(f"[INFO] Instrucciones:")
    print(f"  1. Sube tu síntesis generada con /notebooklm-sync")
    print(f"  2. El archivo estará en: ~/.claude/memory-notebooklm/syntheses/{project_name}/\n")

    return 0

if __name__ == "__main__":
    sys.exit(open_notebook())
