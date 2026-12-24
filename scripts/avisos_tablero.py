"""Avisos del tablero a Telegram (sin IA). Solo escribe cuando algo cruza un umbral; si no, calla.

Umbrales: grado poscuántico que cambia (ayer u hoy), stablecoins o TVL de una red ±15 % en 7 días (con más de 100 M$),
cifras que no coinciden entre capas y, los lunes, enlaces rotos. Sin TELEGRAM_TOKEN solo imprime.
Uso: python scripts/avisos_tablero.py
"""
import datetime as dt
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
HOY = dt.date.today()
UMBRAL, MINIMO_M = 15, 100


def lee(ruta):
    try:
        return json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def avisos():
    h = lee("explorador/cadenas-historial.json")
    ayer = (HOY - dt.timedelta(days=1)).isoformat()
    for g in h.get("grados", []):
        if g.get("antes") and g["fecha"] >= ayer:
            yield "Seguridad cuántica: %s pasa de %s a %s" % (g["red"], g["antes"], g["ahora"])
    uso = h.get("uso", [])
    if uso:
        u = uso[-1]
        lim = (dt.date.fromisoformat(u["fecha"]) - dt.timedelta(days=7)).isoformat()
        antes = ([x for x in uso if x["fecha"] <= lim] or [None])[-1]
        # solo lunes: la ventana es de 7 días y a diario repetiría el mismo aviso toda la semana
        if antes and HOY.weekday() == 0:
            for red, val in u["redes"].items():
                for i, nom in enumerate(("TVL", "stablecoins")):
                    a, b = antes["redes"].get(red, [None, None])[i], val[i]
                    if a and b and max(a, b) >= MINIMO_M and abs(b / a - 1) * 100 >= UMBRAL:
                        yield "%s: %s %+.0f %% en 7 días (%.0f M$, DefiLlama)" % (red, nom, (b / a - 1) * 100, b)
    for red, x in lee("explorador/cadenas-gobernanza.json").get("redes", {}).items():
        for rel in x.get("releases", []):
            u = rel.get("ultima_oficial") or {}
            if str(u.get("fecha", "")) >= ayer:
                yield "Versión nueva en %s: %s %s" % (red, rel["repo"], u["version"])
    r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "coherencia.py")], capture_output=True)
    if r.returncode:
        for linea in r.stdout.decode("utf-8", "replace").split("\n"):
            if linea.startswith(" - "):
                yield "Cifra que no coincide: " + linea[3:].strip()
    if HOY.weekday() == 0:
        rotos = lee("docs/sala/enlaces.json").get("rotos", [])
        if rotos:
            yield "%d enlaces de fuentes rotos (detalle en docs/sala/enlaces.json)" % len(rotos)


def main():
    lista = list(avisos())
    if not lista:
        print("avisos: nada que avisar")
        return
    texto = "Tablero de inteligencia\n\n" + "\n".join("• " + a for a in lista[:15])
    token, chat = os.environ.get("TELEGRAM_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat:
        print(texto)
        return
    datos = urllib.parse.urlencode({"chat_id": chat, "text": texto, "disable_web_page_preview": "true"}).encode()
    try:
        urllib.request.urlopen("https://api.telegram.org/bot%s/sendMessage" % token, datos, timeout=20)
        print("avisos: %d enviados" % len(lista))
    except Exception as e:                      # nunca imprimir la URL: lleva la clave
        print("avisos: Telegram no respondió (%s)" % type(e).__name__)
        sys.exit(1)


if __name__ == "__main__":
    main()
