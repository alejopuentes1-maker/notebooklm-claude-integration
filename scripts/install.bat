@echo off
REM NotebookLM + Claude Code Integration - Installation Script for Windows

setlocal enabledelayedexpansion

echo.
echo ╔═══════════════════════════════════════════════════════════════╗
echo ║   NotebookLM + Claude Code Integration - Instalador Windows  ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.

REM Get repo directory
set REPO_DIR=%~dp0..
set CLAUDE_DIR=%USERPROFILE%\.claude
set SKILLS_DIR=%CLAUDE_DIR%\skills
set MEMORY_DIR=%CLAUDE_DIR%\memory-notebooklm

echo [INFO] Directorio del repositorio: %REPO_DIR%
echo [INFO] Directorio de instalación: %CLAUDE_DIR%
echo.

REM Create directories
echo [SETUP] Creando directorios...
if not exist "%SKILLS_DIR%" mkdir "%SKILLS_DIR%"
if not exist "%MEMORY_DIR%\syntheses" mkdir "%MEMORY_DIR%\syntheses"

REM Install notebooklm skill from GitHub
if not exist "%SKILLS_DIR%\notebooklm" (
    echo [INSTALL] Descargando skill notebooklm desde GitHub...
    git clone https://github.com/PleasePrompto/notebooklm-skill "%SKILLS_DIR%\notebooklm"

    echo [SETUP] Creando venv para notebooklm...
    cd "%SKILLS_DIR%\notebooklm"
    python -m venv .venv
    call .venv\Scripts\activate.bat
    pip install -q patchright==1.55.2 python-dotenv==1.0.0
    echo [INFO] Para instalar Chrome: python -m patchright install chrome
) else (
    echo [SKIP] notebooklm ya está instalado
)

REM Install custom skill
echo [INSTALL] Instalando skill notebooklm-sync...
if not exist "%SKILLS_DIR%\notebooklm-sync" mkdir "%SKILLS_DIR%\notebooklm-sync"
xcopy /Y "%REPO_DIR%\skills\*.py" "%SKILLS_DIR%\notebooklm-sync\"
xcopy /Y "%REPO_DIR%\skills\*.md" "%SKILLS_DIR%\notebooklm-sync\"

REM Install documentation
echo [INSTALL] Instalando documentación...
xcopy /Y "%REPO_DIR%\memory\*.md" "%MEMORY_DIR%\"

REM Create projects.json if not exists
if not exist "%MEMORY_DIR%\projects.json" (
    echo [CREATE] Creando projects.json...
    (
        echo {
        echo   "mi-proyecto": {
        echo     "url": "https://notebooklm.google.com/",
        echo     "created_at": "2026-04-14T00:00:00",
        echo     "last_synced": null
        echo   }
        echo }
    ) > "%MEMORY_DIR%\projects.json"
)

REM Create venv for notebooklm-sync
echo [SETUP] Creando venv para notebooklm-sync...
cd "%SKILLS_DIR%\notebooklm-sync"
python -m venv .venv
call .venv\Scripts\activate.bat
pip install -q patchright==1.55.2

echo.
echo ╔═══════════════════════════════════════════════════════════════╗
echo ║   ✅ INSTALACIÓN COMPLETADA                                   ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.
echo [INFO] Próximos pasos:
echo.
echo   1. Lee la documentación:
echo      type "%MEMORY_DIR%\COMIENZA_AQUI.md"
echo.
echo   2. Autentica con Google:
echo      python "%SKILLS_DIR%\notebooklm-sync\simple_auth.py"
echo.
echo   3. Crea un notebook en https://notebooklm.google.com
echo.
echo   4. Registra el notebook:
echo      python "%SKILLS_DIR%\notebooklm-sync\register_notebook.py" "URL"
echo.
echo   5. ¡Usa la integración!:
echo      /notebooklm-sync
echo.

pause
