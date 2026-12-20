"""Abre la Sala de control como página independiente (sin Streamlit ni la app de la cartera).
Mide todo (incluidas tus sesiones de Claude), escribe privado/sala_control.html y lo abre en el navegador.
Uso:  python scripts/abrir_sala.py [--sin-sesiones]   (o doble clic en sala.bat)
El token de la sesión de «gh» (si existe) solo se pasa al proceso en memoria para evitar el límite de la API; no se muestra ni se guarda."""
import os
import subprocess
import sys
import webbrowser

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

if not os.environ.get("GITHUB_TOKEN"):
    try:
        t = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=15).stdout.strip()
        if t:
            os.environ["GITHUB_TOKEN"] = t
    except Exception:
        pass

import sala_control
import sala_control_html

d = sala_control.construir(con_sesiones="--sin-sesiones" not in sys.argv)
ruta = os.path.join(os.path.dirname(AQUI), "privado", "sala_control.html")
pagina = sala_control_html.pagina(d)
open(ruta, "w", encoding="utf8").write(pagina)
print("Listo:", ruta)
webbrowser.open("file:///" + ruta.replace("\\", "/"))
