#!/usr/bin/env python3
"""
Registra un nuevo notebook para un proyecto
"""

import json
import sys
from pathlib import Path
from datetime import datetime

def register_notebook(notebook_url, project_name=None):
    """
    Registra un notebook para un proyecto

    Args:
        notebook_url: URL del notebook de NotebookLM
        project_name: Nombre del proyecto (opcional, usa el directorio actual si no se proporciona)

    Returns:
        0 si exitoso, 1 si error
    """
    import os

    if not project_name:
        project_name = os.path.basename(os.getcwd())

    # Validar URL
    if not notebook_url.startswith("https://notebooklm.google.com/"):
        print(f"\n[ERROR] URL inválida. Debe comenzar con: https://notebooklm.google.com/")
        print(f"[ERROR] URL proporcionada: {notebook_url}\n")
        return 1

    # Crear archivo de proyectos si no existe
    projects_file = Path.home() / ".claude" / "memory-notebooklm" / "projects.json"
    projects_file.parent.mkdir(parents=True, exist_ok=True)

    # Cargar proyectos existentes
    if projects_file.exists():
        try:
            with open(projects_file, 'r', encoding='utf-8') as f:
                projects = json.load(f)
        except:
            projects = {}
    else:
        projects = {}

    # Registrar el notebook
    projects[project_name] = {
        "url": notebook_url,
        "created_at": datetime.now().isoformat(),
        "last_synced": None
    }

    # Guardar
    with open(projects_file, 'w', encoding='utf-8') as f:
        json.dump(projects, f, indent=2, ensure_ascii=False)

    print(f"\n[OK] Notebook registrado para: {project_name}")
    print(f"[URL] {notebook_url}")
    print(f"[FILE] Guardado en: {projects_file}\n")

    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"\n[ERROR] Uso: python register_notebook.py <URL_DEL_NOTEBOOK> [nombre_proyecto]\n")
        sys.exit(1)

    notebook_url = sys.argv[1]
    project_name = sys.argv[2] if len(sys.argv) > 2 else None

    sys.exit(register_notebook(notebook_url, project_name))
