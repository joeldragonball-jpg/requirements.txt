@echo off
rem Abre la Orbita como aplicacion. Uso:  orbita          (tablero)
rem                                       orbita XRP      (velas de XRP)
rem                                       orbita nasdaq   (velas del Nasdaq)
set "U=https://joeldragonball-jpg.github.io/requirements.txt/orbita/"
if "%~1"=="" (set "APP_URL=%U%") else (set "APP_URL=%U%?velas=%~1")
call "%~dp0abrir_app.bat"
