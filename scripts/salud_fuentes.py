"""Salud de las fuentes (sin IA): enlaces rotos, copia archivada y muestra semanal para auditar.

Salida: docs/sala/enlaces.json. Uso: python scripts/salud_fuentes.py [--max 2000] [--guardar 10]
--guardar N pide a Internet Archive una copia de hasta N fuentes primarias que aún no la tengan.
"""
import concurrent.futures as cf
import datetime as dt
import json
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "docs" / "sala" / "enlaces.json"
AGENTE = "Mozilla/5.0 (comprobador de enlaces)"
COPIAS = RAIZ / "explorador" / "enlaces-rotos.json"   # lo lee la Órbita: al pulsar, abre la copia
# 404 a los programas pero la página existe en el navegador (comprobado el 24-dic-2026)
ENGANAN = ("www.transportes.gob.es",)
# raíces de API: no son páginas, el 404 es normal
APIS = ("servicios.ine.es/wstempus", "/api/", "/statistics/1.0/", "stablecoins.llama.fi/")


def repasa(rotos):
    """Quita falsos rotos y escribe el mapa roto -> copia archivada (la fuente original no se borra)."""
    buenos = [r for r in rotos if "|" not in r["url"] and urllib.parse.urlsplit(r["url"]).netloc not in ENGANAN
              and not any(a in r["url"] for a in APIS)]
    COPIAS.write_text(json.dumps({r["url"]: r["copia"].replace("http://", "https://", 1) for r in buenos if r["copia"]},
                                 ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return buenos


def recoge():
    """URL -> archivos que la citan."""
    urls = {}

    def baja(o, f):
        if isinstance(o, dict):
            for v in o.values():
                baja(v, f)
        elif isinstance(o, list):
            for v in o:
                baja(v, f)
        elif isinstance(o, str) and re.match(r"https?://\S+$", o) and "{" not in o:
            for u in o.split("|"):
                urls.setdefault(u, set()).add(f)

    for p in sorted((RAIZ / "explorador").glob("*.json")):
        if p.name in ("frescura.json", "paneles.json", "cambios.json", "enlaces-rotos.json"):
            continue
        try:
            baja(json.loads(p.read_text(encoding="utf-8")), p.name)
        except ValueError:
            pass
    return urls


def abre(url, metodo="GET"):
    r = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Accept": "*/*"}, method=metodo)
    with urllib.request.urlopen(r, timeout=25) as f:
        return f.status


def estado(url):
    try:
        abre(url)
        return "ok"
    except urllib.error.HTTPError as e:
        if e.code in (404, 410):
            return "roto"
        return "bloqueado" if e.code in (401, 403, 405, 429, 451) else "error"
    except Exception:
        return "error"


def por_dominio(lista):
    """Un dominio se consulta en serie, con pausa; dominios distintos, en paralelo."""
    dom = {}
    for u in lista:
        dom.setdefault(urllib.parse.urlsplit(u).netloc, []).append(u)

    def uno(urls):
        res = {}
        for u in urls:
            res[u] = estado(u)
            time.sleep(0.5)
        return res

    out = {}
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        for r in ex.map(uno, dom.values()):
            out.update(r)
    return out


def copia(url):
    try:
        with urllib.request.urlopen("https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe=""), timeout=25) as f:
            c = json.load(f).get("archived_snapshots", {}).get("closest", {})
        return c.get("url") if c.get("available") else None
    except Exception:
        return None


def muestra(n=20):
    """Los mismos 20 hechos [P] toda la semana, para releerlos en su fuente."""
    iso = dt.date.today().isocalendar()
    mov = json.loads((RAIZ / "explorador" / "datos.json").read_text(encoding="utf-8"))["movimientos"]
    cand = [m for m in mov if m.get("nivel") == "P" and m.get("url")]
    sel = random.Random("%d-%d" % (iso[0], iso[1])).sample(cand, min(n, len(cand)))
    return [{"fecha": m["fecha"], "actor": m["actor"], "texto": m["texto"], "url": m["url"]} for m in sel]


def arg(nombre, defecto):
    return int(sys.argv[sys.argv.index(nombre) + 1]) if nombre in sys.argv else defecto


def main():
    urls = recoge()
    lista = sorted(urls)[: arg("--max", 5000)]
    res = por_dominio(lista)
    rotos = [{"url": u, "en": sorted(urls[u]), "copia": copia(u)} for u in lista if res[u] == "roto"]
    rotos = repasa(rotos)
    guardadas, tope = [], arg("--guardar", 0)
    if tope:
        movs = muestra(200)
        for m in movs:
            if len(guardadas) >= tope:
                break
            if res.get(m["url"]) == "ok" and not copia(m["url"]):
                try:
                    abre("https://web.archive.org/save/" + m["url"])
                    guardadas.append(m["url"])
                except Exception:
                    pass
                time.sleep(8)
    cuenta = {k: sum(v == k for v in res.values()) for k in ("ok", "roto", "bloqueado", "error")}
    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text(json.dumps({"generado": dt.date.today().isoformat(), "revisadas": len(lista), "cuenta": cuenta,
                                  "rotos": rotos, "guardadas": guardadas, "muestra_semanal": muestra()},
                                 ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("enlaces: %d revisados, %s, %d copias pedidas" % (len(lista), cuenta, len(guardadas)))


if __name__ == "__main__":
    main()
