"""Estudio de caídas diarias (borrador del apartado «Mercados»). Sin IA, sin claves, sin red.

Lee explorador/precios_historico.json (cierres diarios de Yahoo Finance, nivel S) y, para cada serie:
  - situación actual: último cierre, variación a 1, 7 y 30 sesiones, distancia al máximo de la serie;
  - episodios anteriores: sesiones con caída diaria <= umbral (cripto -8 %, bolsa -2 %, VIX +20 %)
    y qué hizo el precio 7 y 30 sesiones después (dato, no predicción).

Uso:
  python scripts/estudio_caidas.py            -> tabla Markdown por pantalla
  python scripts/estudio_caidas.py --json F   -> además guarda el resultado en el archivo F

Avisos: Yahoo es un agregador [S]; los cierres cripto son a 00:00 UTC y los de bolsa, de la sesión local;
el máximo es el de la serie descargada (≈13 meses), no el histórico. Pocos episodios = muestra pequeña:
no sirve para predecir. Informativo, no es recomendación.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = RAIZ / "explorador" / "precios_historico.json"
UMBRAL = {"cripto": -8.0, "macro": -2.0}
SERIES = ["BTC-USD", "ETH-USD", "XRP-USD", "XLM-USD", "^IXIC", "^GSPC", "^VIX", "GC=F", "BZ=F", "^TNX", "DX-Y.NYB"]


def pct(a, b):
    return (b / a - 1) * 100 if a else None


def analizar(sid, s):
    datos = [(f, v) for f, v in s["datos"] if v is not None]
    if len(datos) < 31:
        return None
    vals = [v for _, v in datos]
    ult_f, ult = datos[-1]
    maxv = max(vals)
    maxf = datos[vals.index(maxv)][0]
    res = {
        "id": sid, "nombre": s["nombre"], "unidad": s.get("unidad", ""), "fecha": ult_f, "cierre": ult,
        "v1": pct(vals[-2], ult), "v7": pct(vals[-8], ult), "v30": pct(vals[-31], ult),
        "max": maxv, "max_fecha": maxf, "desde_max": pct(maxv, ult), "episodios": [],
    }
    es_vix = sid == "^VIX"
    es_tipo = sid == "^TNX"
    umbral = 20.0 if es_vix else UMBRAL.get(s.get("grupo"), -2.0)
    if es_tipo:
        return res  # en el bono se mira el nivel, no caídas en %
    for i in range(1, len(vals)):
        d = pct(vals[i - 1], vals[i])
        if d is None:
            continue
        if (es_vix and d >= umbral) or (not es_vix and d <= umbral):
            ep = {"fecha": datos[i][0], "var": d, "despues7": None, "despues30": None}
            if i + 7 < len(vals):
                ep["despues7"] = pct(vals[i], vals[i + 7])
            if i + 30 < len(vals):
                ep["despues30"] = pct(vals[i], vals[i + 30])
            res["episodios"].append(ep)
    res["umbral"] = umbral
    return res


def f(x, dec=1):
    return "—" if x is None else f"{x:+.{dec}f} %".replace(".", ",")


def main():
    h = json.loads(FUENTE.read_text(encoding="utf-8"))
    out = [analizar(sid, h["series"][sid]) for sid in SERIES if sid in h["series"]]
    out = [o for o in out if o]
    print(f"# Estudio de caídas diarias · datos leídos {h.get('leido')} · fuente: {h.get('fuente')} [S]\n")
    print("| Serie | Último cierre | 1 sesión | 7 sesiones | 30 sesiones | Desde el máximo de la serie |")
    print("|---|---|---|---|---|---|")
    for o in out:
        print(f"| {o['nombre']} | {o['cierre']:,} {o['unidad']} ({o['fecha']}) | {f(o['v1'])} | {f(o['v7'])} | {f(o['v30'])} | {f(o['desde_max'])} (máx. {o['max']:,} el {o['max_fecha']}) |")
    print("\n## Episodios anteriores (umbral por sesión: cripto −8 %, bolsa/materias primas −2 %, VIX +20 %)\n")
    print("| Serie | Nº | Mediana +7 ses. | Mediana +30 ses. | Episodios (fecha · variación · +7 · +30) |")
    print("|---|---|---|---|---|")
    for o in out:
        eps = o["episodios"]
        if not eps:
            continue
        def med(k):
            xs = sorted(e[k] for e in eps if e[k] is not None)
            return xs[len(xs) // 2] if xs else None
        lista = "; ".join(f"{e['fecha']} {f(e['var'])} → {f(e['despues7'])} / {f(e['despues30'])}" for e in eps[-8:])
        print(f"| {o['nombre']} | {len(eps)} | {f(med('despues7'))} | {f(med('despues30'))} | {lista} |")
    print("\nLectura: dato [D] calculado sobre cierres de Yahoo [S]. Una mediana de pocos episodios no predice nada [ESPECULACIÓN si se usa como pronóstico].")
    if "--json" in sys.argv:
        destino = Path(sys.argv[sys.argv.index("--json") + 1])
        destino.write_text(json.dumps({"fuente": h.get("fuente"), "leido": h.get("leido"), "nivel": "D sobre S", "series": out}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
