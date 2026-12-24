"""Historia larga (sin IA, sin claves): series de décadas, «parecido a…», cronología y reacción de precios.

Lee explorador/cronologia.json (hitos con fuente) y escribe explorador/historia.json.
Uso: python scripts/leer_historia.py
"""
import bisect
import datetime as dt
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXP = RAIZ / "explorador"
HOY = dt.date.today()

# (id FRED, nombre, unidad, grupo, transformación)
SERIES = [
    ("FEDFUNDS", "Tipo de la Fed (efectivo)", "%", "Tipos", None),
    ("ECBDFR", "Tipo de depósito del BCE", "%", "Tipos", None),
    ("GS10", "Bono EE. UU. a 10 años", "%", "Tipos", None),
    ("IRLTLT01ESM156N", "Bono de España a 10 años", "%", "Tipos", None),
    ("IRLTLT01JPM156N", "Bono de Japón a 10 años", "%", "Tipos", None),
    ("CPIAUCSL", "Inflación EE. UU. (IPC interanual)", "%", "Precios y empleo", "interanual"),
    ("CP0000EZ19M086NEST", "Inflación zona euro (IPCA interanual)", "%", "Precios y empleo", "interanual"),
    ("LRHUTTTTESM156S", "Paro en España", "%", "Precios y empleo", None),
    ("GFDEGDQ188S", "Deuda federal de EE. UU. sobre PIB", "% PIB", "Deuda y liquidez", None),
    ("WALCL", "Balance de la Fed", "miles de M$", "Deuda y liquidez", "millones_a_miles"),
    ("M2SL", "Masa monetaria M2 de EE. UU.", "miles de M$", "Deuda y liquidez", None),
    ("DTWEXBGS", "Dólar frente a una cesta amplia", "índice", "Mercado y energía", None),
    ("MCOILBRENTEU", "Petróleo Brent", "$/barril", "Mercado y energía", None),
    ("VIXCLS", "VIX (volatilidad esperada)", "índice", "Mercado y energía", None),
]
ACTIVOS = [("^GSPC", "S&P 500"), ("^IBEX", "IBEX 35"), ("BTC-USD", "Bitcoin"), ("XRP-USD", "XRP")]


def baja(url):
    # FRED deja colgada la petición si lleva User-Agent de navegador; Yahoo, en cambio, lo pide
    r = urllib.request.Request(url, headers={} if "stlouisfed.org" in url else {"User-Agent": "Mozilla/5.0"})
    for intento in (1, 2, 3):
        try:
            with urllib.request.urlopen(r, timeout=60) as f:
                return f.read().decode("utf-8")
        except Exception:
            if intento == 3:
                raise
            time.sleep(5 * intento)


def fred(sid):
    out = []
    for fila in baja("https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + sid).strip().split("\n")[1:]:
        f, _, v = fila.strip().partition(",")
        try:
            out.append((f, float(v)))
        except ValueError:
            pass
    return out


def mensual(datos):
    """Último dato de cada mes."""
    m = {}
    for f, v in datos:
        m[f[:7]] = v
    return sorted(m.items())


def serie(sid, nombre, unidad, grupo, modo):
    d = mensual(fred(sid))
    if modo == "interanual":
        ix = dict(d)
        d = [(m, round((v / ix["%d%s" % (int(m[:4]) - 1, m[4:])] - 1) * 100, 2)) for m, v in d if "%d%s" % (int(m[:4]) - 1, m[4:]) in ix]
    elif modo == "millones_a_miles":
        d = [(m, round(v / 1000, 1)) for m, v in d]
    elif sid == "M2SL":
        d = [(m, round(v, 1)) for m, v in d]
    ult_mes, ult = d[-1]
    valores = [v for _, v in d]
    pct = round(100 * sum(v <= ult for v in valores) / len(valores))
    # «parecido a…»: última vez, fuera de los últimos 12 meses, en que estuvo igual de alto (o igual de bajo)
    alto = pct >= 50
    previos = [m for m, v in d[:-12] if (v >= ult if alto else v <= ult)]
    return {"id": sid, "nombre": nombre, "unidad": unidad, "grupo": grupo, "desde": d[0][0], "mes": ult_mes, "valor": round(ult, 2),
            "percentil": pct, "max": round(max(valores), 2), "min": round(min(valores), 2), "lado": "alto" if alto else "bajo",
            "ultima_vez": previos[-1] if previos else None, "puntos": [[m, round(v, 2)] for m, v in d if m >= "1990"],
            "url": "https://fred.stlouisfed.org/series/" + sid, "nivel": "P"}


def precios(simbolo):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?period1=1167609600&period2=%d&interval=1d" % (
        urllib.parse.quote(simbolo), int(time.time()))
    r = json.loads(baja(url))["chart"]["result"][0]
    return [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat(), c)
            for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c]


def reaccion(serie_p, fecha):
    """Variación desde el cierre ANTERIOR al hito hasta 1, 5 y 20 sesiones después."""
    fechas = [f for f, _ in serie_p]
    i = bisect.bisect_left(fechas, fecha)
    if i == 0 or i >= len(serie_p) or (dt.date.fromisoformat(fechas[i]) - dt.date.fromisoformat(fecha)).days > 7:
        return None
    base = serie_p[i - 1][1]
    return [round((serie_p[i + n - 1][1] / base - 1) * 100, 1) + 0.0 if i + n - 1 < len(serie_p) else None for n in (1, 5, 20)]


def main():
    previo = {}
    ruta = EXP / "historia.json"
    if ruta.exists():
        previo = json.loads(ruta.read_text(encoding="utf-8"))
    viejas = {s["id"]: s for s in previo.get("series", [])}
    series, fallos = [], []
    for s in SERIES:
        try:
            series.append(serie(*s))
        except Exception as e:
            fallos.append("%s: %s" % (s[0], e))
            if s[0] in viejas:
                series.append(viejas[s[0]])
    px = {}
    for sim, nom in ACTIVOS:
        try:
            px[nom] = precios(sim)
        except Exception as e:
            fallos.append("%s: %s" % (sim, e))
    crono = json.loads((EXP / "cronologia.json").read_text(encoding="utf-8"))
    for h in crono["hitos"]:
        h["reaccion"] = {n: r for n, r in ((n, reaccion(p, h["fecha"])) for n, p in px.items()) if r}
    ruta.write_text(json.dumps({"generado": HOY.isoformat(), "nota": crono["nota"], "series": series, "hitos": crono["hitos"],
                                "fallos": fallos}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print("historia.json: %d series, %d hitos, %d fallos %s" % (len(series), len(crono["hitos"]), len(fallos), fallos[:3]))


if __name__ == "__main__":
    main()
