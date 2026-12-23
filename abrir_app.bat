@echo off
rem Abre una pagina como aplicacion: ventana propia, sin pestanas ni barra de direcciones.  Uso: abrir_app.bat "URL"
rem Sin argumento usa la variable APP_URL: call duplicaria el ^ de los indices (^N225) si fuera como argumento.
if not "%~1"=="" set "APP_URL=%~1"
for %%P in ("%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe" "%ProgramFiles%\Google\Chrome\Application\chrome.exe" "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe") do if exist %%P (
  start "" %%P --app="%APP_URL%"
  exit /b 0
)
start "" "%APP_URL%"
