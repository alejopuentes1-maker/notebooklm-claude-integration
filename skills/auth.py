#!/usr/bin/env python3
"""
Wrapper para ejecutar simple_auth.py con el venv correcto
"""
import sys
import os

# Agregar el venv de notebooklm al path
venv_path = os.path.expanduser("~/.claude/skills/notebooklm/.venv/lib/python3.12/site-packages")
if os.path.exists(venv_path):
    sys.path.insert(0, venv_path)

# Ahora ejecutar simple_auth
exec(open(__file__.replace('auth.py', 'simple_auth.py')).read())
