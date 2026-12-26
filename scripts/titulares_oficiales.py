#!/usr/bin/env python3
"""Titulares oficiales por RSS (sin IA, sin claves, solo biblioteca estándar).

Lee los RSS públicos de reguladores y bancos centrales (auditoría de fuentes del 15-dic-2026) y guarda los últimos titulares en
explorador/titulares-oficiales.json. No interpreta nada: solo título, enlace y fecha de cada nota, con la fuente. Es el aviso
temprano de «salió algo oficial»; el hecho se lee luego en la página enlazada [P].
Reglas: verificación de certificados SIEMPRE activa; un solo intento por feed; si responde 401/403/429 se anota «bloqueada» y no se evade.
Uso: python scripts/titulares_oficiales.py
"""
import json, re, time, urllib.request, urllib.error, html as _html
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "explorador" / "titulares-oficiales.json"
UA = "cartera-github/1.0 (lectura de RSS publicos; sin IA)"
FEEDS = [
    ("us-whitehouse", "Casa Blanca · acciones presidenciales", "https://www.whitehouse.gov/presidential-actions/feed/"),
    ("us-fed", "Reserva Federal · comunicados", "https://www.federalreserve.gov/feeds/press_all.xml"),
    ("us-sec", "SEC · comunicados", "https://www.sec.gov/news/pressreleases.rss"),
    ("us-occ", "OCC · noticias", "https://www.occ.gov/rss/occ_news.xml"),
    ("eu-ecb", "BCE · comunicados", "https://www.ecb.europa.eu/rss/press.html"),
    ("eu-esma", "ESMA · noticias", "https://www.esma.europa.eu/rss.xml"),
    ("uk-boe", "Banco de Inglaterra · noticias", "https://www.bankofengland.co.uk/rss/news"),
    ("jp-boj", "Banco de Japón · novedades", "https://www.boj.or.jp/en/rss/whatsnew.xml"),
    ("int-bis", "BIS · comunicados", "https://www.bis.org/doclist/all_pressrels.rss"),
    ("int-fsb", "FSB · noticias", "https://www.fsb.org/feed/"),
    ("us-cftc", "CFTC · comunicados", "https://www.cftc.gov/RSS/RSSGP/rssgp.xml"),
    ("us-fed-discursos", "Reserva Federal · discursos y comparecencias", "https://www.federalreserve.gov/feeds/speeches_and_testimony.xml"),
    # 26-dic: discursos (C502). El BIS responde 503 a veces desde GitHub: queda como "error" en el JSON, con lo anterior, y no falla el trabajo.
    ("int-bis-discursos", "BIS · discursos de bancos centrales", "https://www.bis.org/doclist/cbspeeches.rss"),
    ("us-sec-discursos", "SEC · discursos y declaraciones", "https://www.sec.gov/news/speeches-statements.rss"),
]
MAX_ITEMS = 15


def limpia(t):
    return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", "", t or ""))).strip()


def local(tag):
    return tag.rsplit("}", 1)[-1]


def leer(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"})
    with urllib.request.urlopen(req, timeout=25) as r:
        datos = r.read(4_000_000)
    raiz = ET.fromstring(datos)
    items = []
    for el in raiz.iter():
        if local(el.tag) not in ("item", "entry"):
            continue
        d = {"titulo": "", "enlace": "", "fecha": ""}
        for c in el:
            n = local(c.tag)
            if n == "title":
                d["titulo"] = limpia(c.text)
            elif n == "link":
                d["enlace"] = (c.get("href") or c.text or "").strip()
            elif n in ("pubDate", "published", "updated", "date") and not d["fecha"]:
                d["fecha"] = (c.text or "").strip()
        if d["titulo"]:
            items.append(d)
        if len(items) >= MAX_ITEMS:
            break
    return items


def main():
    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    try:
        previo = json.loads(SALIDA.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        previo = {}
    out = {"version": "2026-12-15", "actualizado": ahora,
           "aviso": "Titulares de RSS oficiales sin interpretar [P: la página enlazada manda]. Sin IA. Un feed bloqueado se anota y no se evade.", "feeds": {}}
    for fid, nombre, url in FEEDS:
        ant = (previo.get("feeds") or {}).get(fid, {})
        try:
            items = leer(url)
            out["feeds"][fid] = {"nombre": nombre, "url": url, "estado": "ok", "ultima_lectura_ok": ahora, "items": items}
        except urllib.error.HTTPError as e:
            out["feeds"][fid] = {"nombre": nombre, "url": url, "estado": "bloqueada" if e.code in (401, 403, 429) else "error", "http": e.code,
                                 "ultima_lectura_ok": ant.get("ultima_lectura_ok"), "items": ant.get("items", [])}
        except Exception as e:  # noqa: BLE001
            out["feeds"][fid] = {"nombre": nombre, "url": url, "estado": "error", "error": str(e)[:80],
                                 "ultima_lectura_ok": ant.get("ultima_lectura_ok"), "items": ant.get("items", [])}
        time.sleep(1)
    SALIDA.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ok = sum(1 for f in out["feeds"].values() if f["estado"] == "ok")
    print(f"titulares-oficiales.json: {ok}/{len(FEEDS)} feeds leídos")


if __name__ == "__main__":
    main()
