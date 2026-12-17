@echo off
rem Abre la Orbita en el navegador. Uso:  orbita        (tablero)
rem                                    orbita XRP    (velas de XRP)
rem                                    orbita nasdaq (velas del Nasdaq)
set "U=https://joeldragonball-jpg.github.io/requirements.txt/orbita/"
if "%~1"=="" (start "" "%U%") else (start "" "%U%?velas=%~1")
