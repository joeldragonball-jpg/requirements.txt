"""Sector de cada empresa de explorador/composicion.json, para explorador/empresas-descripciones.json. Sin IA y sin claves.

Sale de los mismos ficheros de posiciones que lee leer_composicion.py: la columna «Sector» de iShares (clasificación
GICS que publica el gestor) y, si una empresa no está en ningún fondo de iShares, el SPDR sectorial de State Street
que la contiene (XLK = Tecnología, XLF = Financiero…). Solo cambia el campo «sector» de las fichas; no toca el texto.

Uso:  python scripts/leer_sectores.py
"""
import csv
import json
import sys

from leer_composicion import FONDOS, RAIZ, RUTA, SECTORES, descarga

FICHAS = RAIZ / "explorador" / "empresas-descripciones.json"
GICS = {"Information Technology": "Tecnología", "Financials": "Financiero", "Energy": "Energía",
        "Health Care": "Salud", "Consumer Discretionary": "Consumo discrecional",
        "Consumer Staples": "Consumo básico", "Industrials": "Industria", "Utilities": "Servicios públicos",
        "Materials": "Materiales", "Real Estate": "Inmobiliario", "Communication": "Comunicaciones",
        "Communication Services": "Comunicaciones"}


def sectores_ishares(clave):
    """{ticker: sector} del CSV de un ETF de iShares."""
    lineas = descarga(FONDOS[clave]["url"]).decode("utf-8-sig", errors="replace").splitlines()
    cab = next(i for i, ln in enumerate(lineas) if ln.startswith("Ticker,"))
    return {f["Ticker"]: GICS[f["Sector"]] for f in csv.DictReader(lineas[cab:])
            if f.get("Ticker") and f.get("Sector") in GICS}


def sectores():
    """{símbolo de Yahoo: (sector, fondo del que sale)} para las 20 mayores de cada fondo."""
    fondos = json.loads(RUTA.read_text(encoding="utf-8"))["fondos"]
    tablas, fallos = {}, []
    for clave, info in FONDOS.items():
        if clave == "URTH" or info.get("ish"):
            try:
                tablas[clave] = sectores_ishares(clave)
            except Exception as e:
                fallos.append(f"{clave}: {type(e).__name__} {str(e)[:80]}")
    out = {}
    for clave, tabla in tablas.items():
        for x in fondos.get(clave, {}).get("top", [])[:20]:
            if x["t"] in tabla:
                out.setdefault(x["y"], (tabla[x["t"]], clave))
    for clave, nombre in SECTORES.items():
        for x in fondos.get(clave, {}).get("top", [])[:20]:
            out.setdefault(x["y"], (nombre, clave))
    # Empresas que solo salen en SPY / QQQ / DIA / FEZ: se buscan por ticker en los fondos amplios de iShares.
    for clave, info in fondos.items():
        for x in info.get("top", [])[:20]:
            if x["y"] in out:
                continue
            for amplio in ("URTH", "ACWI", "IJH", "IWM"):
                if "." not in x["y"] and x["t"].replace(".", "") in tablas.get(amplio, {}):
                    out[x["y"]] = (tablas[amplio][x["t"].replace(".", "")], amplio)
                    break
    return out, fallos


def main():
    datos = json.loads(FICHAS.read_text(encoding="utf-8"))
    halladas, fallos = sectores()
    sin = []
    for y, ficha in datos["empresas"].items():
        if y in halladas:
            ficha["sector"] = halladas[y][0]
        elif not ficha.get("sector"):
            sin.append(y)
    FICHAS.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"sectores: {len(halladas)} hallados, {len(sin)} fichas sin sector, {len(fallos)} fondos con fallo")
    for linea in fallos + sin:
        print("  ", linea)
    return 1 if fallos and not halladas else 0


if __name__ == "__main__":
    sys.exit(main())
