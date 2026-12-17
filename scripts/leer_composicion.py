"""Pesos de cada empresa dentro de los ETF/índices de referencia: explorador/composicion.json. Sin IA y sin claves.

Fuentes (datos del propio gestor del fondo, nivel [P] para la composición; el índice real lo calcula S&P / Nasdaq):
  - SPY (State Street, réplica del S&P 500): holdings-daily-us-en-spy.xlsx
  - QQQ (Invesco, réplica del Nasdaq-100): dng-api.invesco.com
  - URTH (iShares, réplica del MSCI World): enlace latest-holdings.csv de la ficha del fondo (las URL .ajax devuelven HTML)
Pendiente: Euro Stoxx 50, Ibex y ETF sectoriales (ver tareas.csv).
Guarda las 25 mayores posiciones y la concentración (cuántas empresas suman la mitad). La contribución a cada caída la calcula medir_composicion.py.

Uso:  python scripts/leer_composicion.py
"""
import csv
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
import io
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA = RAIZ / "explorador" / "composicion.json"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
FONDOS = {
    "SPY": {"nombre": "S&P 500", "indice": "^GSPC", "gestor": "State Street (SPDR S&P 500 ETF)",
            "url": "https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-spy.xlsx"},
    "QQQ": {"nombre": "Nasdaq-100", "indice": "^NDX", "gestor": "Invesco (QQQ)",
            "url": "https://dng-api.invesco.com/cache/v1/accounts/en_US/shareclasses/QQQ/holdings/fund?idType=ticker&productType=ETF"},
    "URTH": {"nombre": "MSCI World", "indice": "^990100-USD-STRD", "gestor": "iShares (URTH)",
             "url": "https://www.ishares.com/us/products/239696/ishares-msci-world-etf/latest-holdings.csv"},
}


def descarga(url):
    peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=60) as r:
        return r.read()


def filas_xlsx(datos):
    z = zipfile.ZipFile(io.BytesIO(datos))
    ss = ["".join(t.itertext()) for t in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS)]
    hoja = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    filas = []
    for r in hoja.iter("{%s}row" % NS["m"]):
        fila = []
        for c in r.findall("m:c", NS):
            v = c.find("m:v", NS)
            fila.append(ss[int(v.text)] if (c.get("t") == "s" and v is not None) else (v.text if v is not None else ""))
        filas.append(fila)
    return filas


def spy():
    filas = filas_xlsx(descarga(FONDOS["SPY"]["url"]))
    fecha = next((f[1].replace("As of", "").strip() for f in filas if f and f[0].startswith("Holdings")), "")
    cab = next(i for i, f in enumerate(filas) if f and f[0] == "Name")
    out = []
    for f in filas[cab + 1:]:
        if len(f) < 5 or not f[1] or f[1] in ("-", "USD") or not f[4]:
            continue
        try:
            out.append({"t": f[1], "n": f[0], "w": float(f[4])})
        except ValueError:
            continue
    try:
        fecha = datetime.strptime(fecha, "%d-%b-%Y").date().isoformat()
    except Exception:
        pass
    return fecha, out


def qqq():
    d = json.loads(descarga(FONDOS["QQQ"]["url"]).decode("utf-8", errors="replace"))
    out = [{"t": h["ticker"], "n": h.get("issuerName", h["ticker"]), "w": float(h["percentageOfTotalNetAssets"])}
           for h in d.get("holdings", []) if h.get("ticker") and h.get("percentageOfTotalNetAssets")]
    return d.get("effectiveBusinessDate") or d.get("effectiveDate"), out


def urth():
    texto = descarga(FONDOS["URTH"]["url"]).decode("utf-8-sig", errors="replace")
    lineas = texto.splitlines()
    fecha = ""
    for ln in lineas[:6]:
        if ln.startswith("Fund Holdings as of"):
            fecha = ln.split(",", 1)[1].strip().strip('"')
    cab = next(i for i, ln in enumerate(lineas) if ln.startswith("Ticker,"))
    out = []
    for f in csv.DictReader(lineas[cab:]):
        if (f.get("Asset Class") or "") != "Equity" or not f.get("Ticker") or f["Ticker"] == "-":
            continue
        try:
            out.append({"t": f["Ticker"], "n": f.get("Name") or f["Ticker"], "w": float(f["Weight (%)"].replace(",", "")),
                        "us": (f.get("Location") or "") == "United States"})
        except ValueError:
            continue
    try:
        fecha = datetime.strptime(fecha, "%b %d, %Y").date().isoformat()
    except Exception:
        pass
    return fecha, out


def yahoo(t):
    return t.replace(".", "-").replace(" ", "-")


def main():
    previo = {}
    try:
        previo = json.loads(RUTA.read_text(encoding="utf-8"))
    except Exception:
        pass
    fondos = previo.get("fondos", {})
    fallos = []
    for clave, fn in (("SPY", spy), ("QQQ", qqq), ("URTH", urth)):
        try:
            fecha, filas = fn()
            filas = [f for f in filas if f["w"] > 0]
            filas.sort(key=lambda f: -f["w"])
            tot = sum(f["w"] for f in filas)
            if len(filas) < 20 or not 80 < tot < 120:
                raise ValueError(f"datos raros: {len(filas)} filas, suma {tot:.1f} %")
            acum, para50 = 0, None
            for i, f in enumerate(filas, 1):
                acum += f["w"]
                if para50 is None and acum >= tot / 2:
                    para50 = i
            tope = lambda n: round(sum(f["w"] for f in filas[:n]), 2)
            info = FONDOS[clave]
            fondos[clave] = {"nombre": info["nombre"], "indice": info["indice"], "gestor": info["gestor"], "url": info["url"], "fecha": fecha,
                             "n": len(filas), "suma_pesos": round(tot, 2),
                             "concentracion": {"top5": tope(5), "top10": tope(10), "top25": tope(25), "empresas_para_la_mitad": para50},
                             "top": [{"t": f["t"], "y": yahoo(f["t"]), "n": f["n"], "w": round(f["w"], 4)} for f in filas[:25]]}
        except Exception as e:
            fallos.append(f"{clave}: {type(e).__name__} {str(e)[:80]}")
    RUTA.write_text(json.dumps({
        "version": 1, "leido": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "aviso": "Pesos actuales del fondo que replica cada índice (no del índice oficial) y solo las 25 mayores posiciones. La contribución a una caída pasada se estima con esos pesos ajustados por lo que subió o bajó cada empresa desde entonces; no incluye entradas/salidas del índice ni recompras.",
        "fondos": fondos, "fallos": fallos}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"composición: {len(fondos)} fondos, {len(fallos)} fallos")
    for f in fallos:
        print("  fallo", f)
    return 1 if fallos and not fondos else 0


if __name__ == "__main__":
    sys.exit(main())
