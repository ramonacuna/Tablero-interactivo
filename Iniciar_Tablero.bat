@echo off
echo =================================================================
echo   Iniciando Sistema Inteligente de Comunicacion Funcional...
echo =================================================================
echo.

:: Cambiar al directorio donde se encuentra este archivo .bat
cd /d "%~dp0"

:: 1. Verificar si Python esta instalado
call python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado en este sistema.
    echo Por favor, instale Python 3.10 o superior para ejecutar esta aplicacion.
    echo.
    echo Abriendo la pagina web de descargas de Python...
    start https://www.python.org/downloads/
    echo.
    pause
    exit /b
)

:: 2. Crear entorno virtual .venv si no existe
if not exist ".venv" (
    echo [INFO] Creando entorno virtual de Python .venv para aislar dependencias...
    call python -m venv .venv
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual.
        pause
        exit /b
    )
)

:: 3. Instalar dependencias si no se ha completado antes
if not exist ".venv\.installed" (
    echo [INFO] Instalando dependencias necesarias: Kivy, Pillow, etc...
    echo Esto puede demorar unos minutos en la primera ejecucion. Por favor espere...
    echo.
    call .venv\Scripts\python -m pip install --upgrade pip
    call .venv\Scripts\pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Ocurrio un error al instalar las dependencias.
        echo Asegurese de estar conectado a Internet e intente de nuevo.
        pause
        exit /b
    )
    echo listocargado > ".venv\.installed"
    echo.
    echo [INFO] Instalacion completada con exito!
)

:: 4. Ejecutar la aplicacion en segundo plano (sin ventana de consola)
echo [INFO] Iniciando el tablero interactivo...
start "" /B ".venv\Scripts\pythonw.exe" src\main.py

:: Si todo salio bien, la consola se cierra inmediatamente
exit /b
