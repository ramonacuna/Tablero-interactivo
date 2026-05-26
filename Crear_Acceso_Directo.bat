@echo off
echo =================================================================
echo       Creando Acceso Directo en el Escritorio...
echo =================================================================
echo.

:: Cambiar al directorio donde se encuentra este archivo .bat
cd /d "%~dp0"

:: Ejecutar script de PowerShell para crear el acceso directo de forma segura
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
    "$s = New-Object -ComObject WScript.Shell; " ^
    "$shortcutPath = [System.IO.Path]::Combine([System.Environment]::GetFolderPath('Desktop'), 'Tablero Interactivo.lnk'); " ^
    "$lnk = $s.CreateShortcut($shortcutPath); " ^
    "$lnk.TargetPath = '%~dp0Iniciar_Tablero.bat'; " ^
    "$lnk.WorkingDirectory = '%~dp0'; " ^
    "$lnk.IconLocation = 'shell32.dll,277'; " ^
    "$lnk.Description = 'Tablero de Comunicacion Aumentativa y Alternativa'; " ^
    "$lnk.Save();"

if %errorlevel% equ 0 (
    echo [INFO] Acceso directo creado con exito en tu Escritorio!
    echo.
    echo Ahora puedes iniciar el programa haciendo doble clic en el icono 
    echo "Tablero Interactivo" que se encuentra en tu Escritorio.
) else (
    echo [ERROR] No se pudo crear el acceso directo.
)

echo.
pause
