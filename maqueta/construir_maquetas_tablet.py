"""Maquetas de tablet (26-dic-2026) de la sección «Mercados y ETF». Genera dos páginas sueltas con datos reales del repo:
  maqueta/tablet-a-mesa.html   lista a la izquierda, gráfico siempre a la vista a la derecha
  maqueta/tablet-b-pulso.html  todos los valores en una pantalla; el gráfico sube desde abajo al tocar
No toca docs/orbita ni explorador/. Sin IA y sin red. Uso: python maqueta/construir_maquetas_tablet.py"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
VELAS = RAIZ / "docs" / "orbita" / "velas"

GRUPOS = [
    ("América", ["^GSPC", "^IXIC", "^DJI", "^BVSP", "^VIX"]),
    ("Europa", ["^STOXX50E", "^GDAXI", "^FCHI", "^FTSE", "^IBEX"]),
    ("Asia y Pacífico", ["^N225", "^KS11", "000001.SS", "^HSI", "^NSEI", "^AXJO"]),
    ("Materias primas", ["GC=F", "SI=F", "HG=F", "BZ=F", "NG=F", "ZW=F", "ZC=F", "KC=F"]),
    ("Cripto y divisas", ["BTC-USD", "ETH-USD", "XRP-USD", "XLM-USD", "EURUSD=X", "USDJPY=X"]),
]
CORTO = {"^VIX": "VIX (volatilidad)", "NG=F": "Gas natural EE. UU.", "BZ=F": "Petróleo Brent", "^DJI": "Dow Jones",
         "000001.SS": "Shanghái Comp.", "XLM-USD": "Stellar (XLM)", "ETH-USD": "Ether"}
UNIDAD = {"BTC-USD": "USD", "ETH-USD": "USD", "XRP-USD": "USD", "XLM-USD": "USD", "EURUSD=X": "USD por euro", "USDJPY=X": "yenes por dólar"}


def datos():
    p = json.loads((RAIZ / "explorador" / "paneles.json").read_text(encoding="utf-8"))
    ix = json.loads((VELAS / "index.json").read_text(encoding="utf-8"))
    fila = {r["simbolo"]: r for r in p["indices"]["indices"] + p["materias"]["materias"]}
    salida = []
    for grupo, simbolos in GRUPOS:
        for s in simbolos:
            r, v = fila.get(s, {}), ix["simbolos"].get(s)
            serie = []
            if v:
                serie = [[x[0], x[4]] for x in json.loads((VELAS / v["f"]).read_text(encoding="utf-8"))["d"] if x[4] is not None][-261:]
            if serie:
                valor, fecha, d1 = serie[-1][1], serie[-1][0], (serie[-1][1] / serie[-2][1] - 1) * 100
            else:   # sin velas en el repo: solo el dato del panel, y se dice en pantalla
                valor, fecha, d1 = r["valor"], r["fecha"], r["cambio_1d"]
            salida.append({"s": s, "g": grupo, "n": CORTO.get(s) or r.get("nombre") or v["n"],
                           "u": UNIDAD.get(s) or r.get("unidad") or "puntos", "v": valor, "f": fecha, "d1": round(d1, 2), "d": serie})
    return {"leido": ix["leido"], "filas": salida}


COMUN = (AQUI / "tablet-comun.js").read_text(encoding="utf-8")
D = json.dumps(datos(), ensure_ascii=False, separators=(",", ":"))
for nombre in ("tablet-a-mesa", "tablet-b-pulso"):
    html = (AQUI / f"{nombre}.plantilla.html").read_text(encoding="utf-8").replace("/*COMUN*/", COMUN).replace("__DATOS__", D)
    (AQUI / f"{nombre}.html").write_text(html, encoding="utf-8")
    print(f"maqueta/{nombre}.html: {len(html) // 1024} KB")
