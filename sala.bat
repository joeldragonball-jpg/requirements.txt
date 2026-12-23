@echo off
rem Sala de control como aplicacion.   sala          la publicada (se renueva sola cada 30 min)
rem                                    sala local    mide ahora en este PC, con tus sesiones (tarda ~1 min)
cd /d "%~dp0"
if /i "%~1"=="local" (
  python scripts\abrir_sala.py
) else (
  call abrir_app.bat "https://joeldragonball-jpg.github.io/requirements.txt/sala/"
)
