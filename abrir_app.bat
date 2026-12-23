@echo off
rem Abre una pagina como aplicacion: ventana propia, sin pestanas ni barra de direcciones.  Uso: abrir_app.bat "URL"
for %%P in ("%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe" "%ProgramFiles%\Google\Chrome\Application\chrome.exe" "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe") do if exist %%P (
  start "" %%P --app="%~1"
  exit /b 0
)
start "" "%~1"
