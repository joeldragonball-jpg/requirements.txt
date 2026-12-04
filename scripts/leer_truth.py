"""Lector de los posts de Trump en Truth Social (sin IA, solo stdlib, una descarga, timeout 30 s).

truthsocial.com pone una verificación de Cloudflare y NO se salta. Se lee el RSS público del archivo
trumpstruth.org (archivo no oficial), que da el texto, la fecha y el enlace al post original.
Solo se guardan los posts que tocan temas del tablero (cripto, Fed, aranceles, Congreso, sanciones,
geopolítica, presupuesto), con un extracto corto y el enlace al original para cotejarlo.

Salida: explorador/truth-trump.json (la Órbita lo muestra en Matriz › Leyes de mercado por país › EE. UU.).
Uso:  python scripts/leer_truth.py           -> descarga y escribe
      python scripts/leer_truth.py --seco    -> descarga y muestra, sin escribir
      python scripts/leer_truth.py --archivo=feed.xml   -> lee un RSS ya descargado (3-dic: el archivo
      responde 403 al cliente de Python; no se cambia el User-Agent para saltarlo)
Si la descarga o el formato fallan (menos de 10 posts en el feed): sale con código 1 y NO toca nada.
El User-Agent es el normal de Python (no se finge un navegador)."""
import html
import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

URL = "https://www.trumpstruth.org/feed"
RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "explorador" / "truth-trump.json"
MAX_GUARDADOS = 150      # posts guardados en total (los más recientes)
MAX_TEXTO = 420          # extracto corto; el texto completo está en el enlace

TEMAS = {
    "cripto": r"crypto|bitcoin|stablecoin|digital asset|blockchain|\bCLARITY\b|GENIUS Act|World Liberty|\bWLF\b|\$TRUMP|memecoin",
    "fed": r"\bFed\b|Federal Reserve|interest rate|rate cut|Powell|Warsh|Hassett|inflation",
    "aranceles": r"tariff|trade deal|trade agreement|import|export|Section 232|reciprocal",
    "congreso": r"\bSenate\b|\bthe House\b|House of Representatives|Congress|filibuster|\bbill\b|\b[A-Z][a-z]+ Act\b|Thune|Schumer|Speaker Johnson|shutdown|\bveto",
    "sanciones": r"sanction|OFAC|embargo|blockade",
    "geopolitica": r"China|\bXi\b|Russia|Putin|Ukraine|Zelensky|Iran|Israel|NATO|Venezuela|Taiwan|North Korea|India|Brazil|BRICS",
    "fiscal": r"budget|deficit|debt ceiling|Treasury|appropriation|spending|tax",
}
RE_TEMAS = {k: re.compile(v, re.I) for k, v in TEMAS.items()}


def hora_madrid(dt_utc):
    """Hora de España sin depender de tzdata: CET (+1) y CEST (+2) del último domingo de marzo al último de octubre a la 01:00 UTC."""
    def ultimo_domingo(anio, mes):
        d = datetime(anio, mes + 1, 1, tzinfo=timezone.utc) - timedelta(days=1)
        return d - timedelta(days=(d.weekday() + 1) % 7)
    a = dt_utc.year
    ini = ultimo_domingo(a, 3).replace(hour=1)
    fin = ultimo_domingo(a, 10).replace(hour=1)
    return dt_utc + timedelta(hours=2 if ini <= dt_utc < fin else 1)


def limpiar(s):
    s = re.sub(r"<!\[CDATA\[|\]\]>", "", s or "")
    s = re.sub(r"<br\s*/?>|</p>", " ", s)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def campo(item, etiqueta):
    m = re.search(r"<" + etiqueta + r"[^>]*>(.*?)</" + etiqueta + ">", item, re.S)
    return m.group(1).strip() if m else ""


def leer():
    peticion = urllib.request.Request(URL)
    with urllib.request.urlopen(peticion, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def analizar(xml):
    posts = []
    for item in re.findall(r"<item>(.*?)</item>", xml, re.S):
        texto = limpiar(campo(item, "description")) or limpiar(campo(item, "title"))
        try:
            dt = parsedate_to_datetime(campo(item, "pubDate")).astimezone(timezone.utc)
        except (TypeError, ValueError):
            continue
        temas = [k for k, rx in RE_TEMAS.items() if rx.search(texto)]
        orig = limpiar(campo(item, "truth:originalUrl"))
        if not orig.startswith("https://truthsocial.com/"):
            orig = ""
        archivo = limpiar(campo(item, "link"))
        if not archivo.startswith("https://www.trumpstruth.org/"):
            archivo = ""
        posts.append({
            "id": limpiar(campo(item, "truth:originalId")) or archivo,
            "fecha_utc": dt.strftime("%Y-%m-%dT%H:%MZ"),
            "fecha": hora_madrid(dt).strftime("%Y-%m-%d"),
            "hora_es": hora_madrid(dt).strftime("%H:%M"),
            "tipo": limpiar(campo(item, "archive:postType")) or "original",
            "borrado": limpiar(campo(item, "archive:removed")) == "true",
            "temas": temas,
            "texto": texto[:MAX_TEXTO] + ("…" if len(texto) > MAX_TEXTO else ""),
            "url": orig,
            "url_archivo": archivo,
        })
    return posts


def main():
    seco = "--seco" in sys.argv
    archivo = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--archivo=")), None)
    try:
        posts = analizar(Path(archivo).read_text(encoding="utf-8") if archivo else leer())
    except Exception as e:  # red, formato
        print("Error al leer el feed:", type(e).__name__, e)
        return 1
    if len(posts) < 10:
        print("Feed raro: solo", len(posts), "posts; no se escribe nada.")
        return 1
    utiles = [p for p in posts if p["temas"] and p["texto"]]
    previo = {}
    if DESTINO.exists():
        try:
            previo = json.loads(DESTINO.read_text(encoding="utf-8"))
        except ValueError:
            previo = {}
    juntos = {p["id"]: p for p in previo.get("posts", [])}
    nuevos = [p for p in utiles if p["id"] not in juntos]
    for p in utiles:
        viejo = juntos.get(p["id"], {})
        for k in ("texto_es", "traducido_el"):   # la traducción la añade la sesión programada: no se pierde al releer
            if viejo.get(k):
                p[k] = viejo[k]
        juntos[p["id"]] = p   # actualiza «borrado» si cambió
    lista = sorted(juntos.values(), key=lambda p: p["fecha_utc"], reverse=True)[:MAX_GUARDADOS]
    print(f"{len(posts)} posts en el feed, {len(utiles)} con temas del tablero, {len(nuevos)} nuevos.")
    for p in nuevos[:8]:
        print(" -", p["fecha"], p["hora_es"], ",".join(p["temas"]), "|", p["texto"][:110])
    if seco:
        return 0
    salida = {
        "_actualizado": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "fuente": "Archivo público trumpstruth.org (no oficial) de los posts de Donald Trump en Truth Social; cada post enlaza al original.",
        "traduccion": "texto_es lo añade una sesión programada (traducción al español); el original en inglés se mantiene porque una traducción rápida puede cambiar el matiz.",
        "aviso": "Nivel D: declaración escrita de Trump en su red, no un hecho. Lo que anuncia se vigila en «dicho → hecho» hasta que una ley, una orden o un dato lo confirma. Solo se guardan los posts con temas del tablero; extracto corto, el texto completo está en el enlace.",
        "temas": list(TEMAS),
        "posts": lista,
    }
    DESTINO.write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
