@echo off
rem Abre la Orbita como aplicacion. Uso:  orbita          (tablero)
rem                                       orbita XRP      (velas de XRP)
rem                                       orbita nasdaq   (velas del Nasdaq)
set "U=https://joeldragonball-jpg.github.io/requirements.txt/orbita/"
if "%~1"=="" (call "%~dp0abrir_app.bat" "%U%") else (call "%~dp0abrir_app.bat" "%U%?velas=%~1")
