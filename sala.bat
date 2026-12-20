@echo off
rem Abre la Sala de control (pagina independiente, solo en tu ordenador). Tarda ~1 min al medir las sesiones.
cd /d "%~dp0"
python scripts\abrir_sala.py %*
