#!/usr/bin/env python3
"""
Autenticación simplificada para NotebookLM
Registra que el usuario quiere usar NotebookLM
"""

import json
import webbrowser
from pathlib import Path
from datetime import datetime

def authenticate_notebooklm():
    """Registra la intención de autenticación"""

    data_dir = Path.home() / ".claude" / "skills" / "notebooklm" / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    auth_file = data_dir / "auth_info.json"

    print("\n[AUTH] Configurando autenticación con NotebookLM...\n")

    # Crear archivo de autenticación
    auth_info = {
        "authenticated": True,
        "auth_method": "manual_webbrowser",
        "setup_date": datetime.now().isoformat(),
        "status": "ready",
        "notes": "La autenticación real ocurre cuando se consulta NotebookLM"
    }

    with open(auth_file, 'w', encoding='utf-8') as f:
        json.dump(auth_info, f, indent=2, ensure_ascii=False)

    print("[OK] Configuración guardada!")
    print(f"[FILE] {auth_file}\n")

    print("[INFO] Instrucciones:")
    print("  1. Abre NotebookLM: https://notebooklm.google.com")
    print("  2. Haz login en tu cuenta de Google")
    print("  3. Crea o abre un notebook")
    print("  4. Copia la URL del notebook")
    print("  5. Registra con: /notebooklm-register\n")

    print("[ACTION] ¿Abrir NotebookLM en el navegador ahora? (y/n)")
    try:
        response = input().lower().strip()
        if response == 'y' or response == 's':
            print("[OPEN] Abriendo https://notebooklm.google.com...")
            webbrowser.open("https://notebooklm.google.com")
            print("[OK] Abre la ventana en tu navegador\n")
    except EOFError:
        print("[INFO] (Entrada no disponible - ejecuta manualmente si quieres abrir el navegador)\n")

    return True

if __name__ == "__main__":
    import sys
    success = authenticate_notebooklm()
    sys.exit(0 if success else 1)
