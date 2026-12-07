#!/usr/bin/env python3
"""Reservas por moneda (FMI COFER), Brent (FRED, serie de la EIA) y tipo del rublo (Banco de Rusia).

Sin IA y sin claves; solo biblioteca estándar y verificación de certificados por defecto. Escribe
explorador/reservas-oficiales.json. Si una de las tres fuentes falla, conserva su bloque anterior y sale con 1.
Estos datos se pintan dentro de vistas que ya existen (Swift, Ormuz y Banco de Rusia).
"""
import csv, io, json, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import date, datetime
from pathlib import Path

SALIDA = Path(__file__).resolve().parent.parent / "explorador" / "reservas-oficiales.json"
UA = "cartera-github/1.0 (lectura de datos publicos; sin IA)"
COFER = "https://api.imf.org/external/sdmx/2.1/data/IMF.STA,COFER/G001.AFXRA..SHRO_PT.Q?lastNObservations=8"
BRENT = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU"
CBR = "https://www.cbr.ru/scripts/XML_daily.asp"
MONEDAS = {"CI_USD": "Dólar", "CI_EUR": "Euro", "CI_JPY": "Yen", "CI_GBP": "Libra", "CI_CNY": "Yuan",
           "CI_CAD": "Dólar canadiense", "CI_AUD": "Dólar australiano", "CI_CHF": "Franco suizo"}


def bajar(url, acepta="*/*"):
    pet = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": acepta})
    with urllib.request.urlopen(pet, timeout=40) as r:
        return r.read(5_000_000)


def cofer():
    filas = csv.DictReader(io.StringIO(bajar(COFER, "application/vnd.sdmx.data+csv").decode("utf-8-sig")))
    datos = {}
    for f in filas:
        m = MONEDAS.get(f.get("FXR_CURRENCY"))
        if m and f.get("OBS_VALUE"):
            datos.setdefault(f["TIME_PERIOD"], {})[m] = round(float(f["OBS_VALUE"]), 2)
    periodos = sorted(datos)[-8:]
    assert periodos and 30 < datos[periodos[-1]]["Dólar"] < 80, "COFER sin datos razonables"
    return {"nombre": "Reservas oficiales de divisas por moneda (% de las reservas), FMI COFER", "nivel": "P",
            "fuente": "https://data.imf.org/en/datasets/IMF.STA:COFER",
            "series": [{"trimestre": p, **datos[p]} for p in periodos]}


def brent():
    filas = list(csv.reader(io.StringIO(bajar(BRENT).decode("utf-8"))))[1:]
    obs = [(f[0], float(f[1])) for f in filas if len(f) > 1 and f[1] not in ("", ".")]
    assert obs and 5 < obs[-1][1] < 400, "Brent sin datos razonables"
    return {"nombre": "Brent al contado, $ por barril (EIA vía FRED)", "nivel": "P",
            "fuente": "https://fred.stlouisfed.org/series/DCOILBRENTEU",
            "series": [{"fecha": f, "usd_barril": v} for f, v in obs[-60:]]}


def rublo():
    raiz = ET.fromstring(bajar(CBR))
    fecha = datetime.strptime(raiz.get("Date"), "%d.%m.%Y").date().isoformat()
    tipos = {}
    for v in raiz.findall("Valute"):
        c = v.findtext("CharCode")
        if c in ("USD", "EUR", "CNY"):
            tipos[c] = round(float(v.findtext("Value").replace(",", ".")) / int(v.findtext("Nominal")), 4)
    assert len(tipos) == 3, "faltan monedas en el XML del Banco de Rusia"
    return {"nombre": "Tipo oficial del Banco de Rusia (rublos por unidad)", "nivel": "P",
            "fuente": "https://www.cbr.ru/eng/currency_base/daily/", "fecha": fecha, "rublos_por": tipos}


def main():
    try:
        previo = json.loads(SALIDA.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        previo = {}
    nuevo, fallos = dict(previo), []
    for clave, funcion in (("cofer", cofer), ("brent", brent), ("rublo", rublo)):
        try:
            nuevo[clave] = funcion()
        except Exception as e:  # una fuente caída no borra lo anterior
            fallos.append(f"{clave}: {type(e).__name__}")
    if {k: v for k, v in nuevo.items() if k != "leido"} != {k: v for k, v in previo.items() if k != "leido"}:
        nuevo["leido"] = date.today().isoformat()
        SALIDA.write_text(json.dumps(nuevo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("reservas oficiales:", "ok" if not fallos else "fallos " + ", ".join(fallos))
    sys.exit(1 if fallos else 0)


if __name__ == "__main__":
    main()
