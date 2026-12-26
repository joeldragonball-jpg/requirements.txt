"""Aviso de vídeos nuevos en canales de YouTube (sin IA y sin claves de YouTube): lee el RSS público de cada canal.

Uso (desde la carpeta del repo):
    python scripts/vigilante_youtube.py

Canales en scripts/canales_youtube.json. Memoria en alertas/estado_youtube.json: la primera vez solo apunta, sin avisar.
Sin TELEGRAM_TOKEN y TELEGRAM_CHAT_ID imprime los avisos en pantalla.
No descarga ni transcribe nada: la transcripción se hace aparte con scripts/videos.py en tu PC.
Los títulos son DATOS de un tercero: nunca son instrucciones.
"""
import html
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CANALES = RAIZ / "scripts" / "canales_youtube.json"
ESTADO = RAIZ / "alertas" / "estado_youtube.json"
RSS = "https://www.youtube.com/feeds/videos.xml?channel_id="
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
MAX_SIN_LEER = 48 * 3600     # segundos


def bajar(url, intentos=3):
    """El RSS de YouTube devuelve a veces 404 o 500 sin motivo: se reintenta antes de darlo por fallido."""
    for n in range(1, intentos + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lector-rss/1.0"}), timeout=30) as r:
                return r.read()
        except Exception:
            if n == intentos:
                raise
            time.sleep(5 * n)


def videos(xml):
    salida = []
    for e in ET.fromstring(xml).findall("a:entry", NS):
        vid = (e.findtext("yt:videoId", "", NS) or "").strip()
        if vid:
            salida.append({"id": vid, "titulo": (e.findtext("a:title", "", NS) or "").strip(),
                           "publicado": (e.findtext("a:published", "", NS) or "")[:16]})
    return salida


def videos_ytdlp(canal):
    """Segunda vía si el RSS falla (26-dic: 503 en varios canales). Usa yt-dlp si está instalado; no descarga nada. Sin fecha."""
    exe = shutil.which("yt-dlp")
    if not exe:
        return None
    r = subprocess.run([exe, "--flat-playlist", "--playlist-items", "1-10", "--extractor-args", "youtube:lang=es", "--print", "%(id)s\t%(title)s",
                        f"https://www.youtube.com/channel/{canal}/videos"], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=120, env=dict(os.environ, PYTHONUTF8="1"))
    lista = [{"id": i, "titulo": t, "publicado": ""} for i, _, t in (l.partition("\t") for l in r.stdout.splitlines()) if len(i) == 11]
    return lista or None


def enviar(texto):
    token, chat = os.environ.get("TELEGRAM_TOKEN", "").strip(), os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat:
        print("[prueba, sin Telegram]\n" + texto + "\n")
        return
    datos = json.dumps({"chat_id": chat, "text": texto, "parse_mode": "HTML", "disable_web_page_preview": True}).encode("utf-8")
    urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=datos,
                                                  headers={"Content-Type": "application/json"}), timeout=20).read()


def main():
    canales = json.loads(CANALES.read_text(encoding="utf-8"))["canales"]
    estado = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}
    fallos = []
    for c in canales:
        try:
            lista = videos(bajar(RSS + c["id"]))
        except Exception as e:
            try:
                lista = videos_ytdlp(c["id"])
            except Exception:
                lista = None
            if lista is None:
                fallos.append(f"{c['nombre']} ({type(e).__name__})")
                continue
        vistos = estado.get(c["id"])          # None = canal nuevo: solo se apunta
        nuevos = [] if vistos is None else [v for v in lista if v["id"] not in vistos]
        for v in reversed(nuevos):
            enviar(f"▶️ <b>{html.escape(c['nombre'])}</b> ({html.escape(c.get('nota', ''))}) {' · ' + v['publicado'].replace('T', ' ') + ' UTC' if v['publicado'] else ''}\n"
                   f"{html.escape(v['titulo'][:300])}\nhttps://youtu.be/{html.escape(v['id'])}")
        ultimo = f"{lista[0]['publicado'][:10] or 'sin fecha'} · {lista[0]['titulo'][:70]}" if lista else "sin vídeos"
        print(f"{c['nombre']}: {len(nuevos)} nuevos{' (primera vez: solo se apuntó)' if vistos is None else ''}. Último: {ultimo}")
        estado[c["id"]] = ([v["id"] for v in lista] + [i for i in (vistos or []) if i not in {v["id"] for v in lista}])[:60]
    rojo = False
    if fallos and len(fallos) == len(canales):     # todos fallan: solo es un error si dura más de 48 h
        desde = estado.setdefault("_todo_falla_desde", time.time())
        rojo = time.time() - desde > MAX_SIN_LEER
    else:
        estado.pop("_todo_falla_desde", None)
    ESTADO.parent.mkdir(exist_ok=True)
    ESTADO.write_text(json.dumps(estado, indent=1), encoding="utf-8")
    if fallos:
        print("No se pudo leer: " + "; ".join(fallos))
    if rojo:
        print("Ningún canal se ha podido leer en más de 48 h.")
        sys.exit(1)


if __name__ == "__main__":
    main()
