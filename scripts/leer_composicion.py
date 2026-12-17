"""Pesos de cada empresa dentro de los ETF/índices de referencia: explorador/composicion.json. Sin IA y sin claves.

Fuentes (datos del propio gestor del fondo, nivel [P] para la composición; el índice real lo calcula S&P / Nasdaq):
  - SPY (State Street, réplica del S&P 500): holdings-daily-us-en-spy.xlsx
  - QQQ (Invesco, réplica del Nasdaq-100): dng-api.invesco.com
  - URTH (iShares, réplica del MSCI World): enlace latest-holdings.csv de la ficha del fondo (las URL .ajax devuelven HTML)
  - FEZ (State Street, réplica del Euro Stoxx 50) y los 11 SPDR sectoriales (XLK, XLF…): mismo xlsx que SPY.
Pendiente: Ibex 35 (sin fuente gratuita y legible hallada) y VWCE (ver tareas.csv).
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
PERT = RAIZ / "docs" / "orbita" / "velas" / "pertenencia.json"  # todas las posiciones (no solo las 25 mayores): en qué fondos está cada empresa
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
FONDOS = {
    "SPY": {"nombre": "S&P 500", "indice": "^GSPC", "gestor": "State Street (SPDR S&P 500 ETF)",
            "url": "https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-spy.xlsx"},
    "QQQ": {"nombre": "Nasdaq-100", "indice": "^NDX", "gestor": "Invesco (QQQ)",
            "url": "https://dng-api.invesco.com/cache/v1/accounts/en_US/shareclasses/QQQ/holdings/fund?idType=ticker&productType=ETF"},
    "URTH": {"nombre": "MSCI World", "indice": "^990100-USD-STRD", "gestor": "iShares (URTH)",
             "url": "https://www.ishares.com/us/products/239696/ishares-msci-world-etf/latest-holdings.csv"},
}
SSGA = "https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-%s.xlsx"
SECTORES = {"XLK": "Tecnología", "XLF": "Financiero", "XLE": "Energía", "XLV": "Salud", "XLY": "Consumo discrecional",
            "XLP": "Consumo básico", "XLI": "Industria", "XLU": "Servicios públicos", "XLB": "Materiales",
            "XLRE": "Inmobiliario", "XLC": "Comunicaciones"}
for _t, _n in SECTORES.items():
    FONDOS[_t] = {"nombre": "S&P 500 · " + _n, "indice": _t, "gestor": "State Street (Select Sector SPDR " + _t + ")",
                  "url": SSGA % _t.lower(), "n_atrib": 10}
FONDOS["FEZ"] = {"nombre": "Euro Stoxx 50", "indice": "^STOXX50E", "gestor": "State Street (SPDR Euro Stoxx 50 ETF)",
                 "url": SSGA % "fez", "n_atrib": 20}
# ETF de iShares (CSV latest-holdings.csv de la ficha; el id es el de la ficha en ishares.com/us). Cuando el ETF no replica
# exactamente el índice del tablero se dice en «nota» (p. ej. MSCI Japan en vez de Nikkei 225).
ISH = "https://www.ishares.com/us/products/%d/x/latest-holdings.csv"
SUFIJO = {"Tokyo Stock Exchange": ".T", "Korea Exchange (Stock Market)": ".KS", "Korea Exchange (Kosdaq)": ".KQ",
          "Taiwan Stock Exchange": ".TW", "Xetra": ".DE", "Nyse Euronext - Euronext Paris": ".PA",
          "London Stock Exchange": ".L", "Bolsa De Madrid": ".MC", "Hong Kong Exchanges And Clearing Ltd": ".HK",
          "National Stock Exchange Of India": ".NS", "XBSP": ".SA", "Asx - All Markets": ".AX", "SIX Swiss Exchange": ".SW", "Euronext Amsterdam": ".AS",
          "Borsa Italiana": ".MI", "Deutsche Boerse Xetra": ".DE", "Nyse Euronext - Euronext Brussels": ".BR",
          "Nyse Euronext - Euronext Lisbon": ".LS", "Nasdaq Omx Helsinki Ltd.": ".HE", "Omx Nordic Exchange Copenhagen A/S": ".CO",
          "Nasdaq Omx Nordic": ".ST", "Oslo Bors Asa": ".OL", "Wiener Boerse Ag": ".VI", "Irish Stock Exchange - All Market": ".IR"}
for _t, (_id, _n, _i, _nota) in {
    "EWJ": (239665, "Japón (MSCI Japan)", "^N225", "Pesos del ETF iShares MSCI Japan; el Nikkei 225 pondera distinto (por precio), así que es una aproximación."),
    "EWY": (239681, "Corea del Sur (MSCI Korea)", "^KS11", "Pesos del ETF iShares MSCI South Korea; el Kospi se pondera distinto, es una aproximación."),
    "EWT": (239686, "Taiwán (MSCI Taiwan)", "^TWII", "Pesos del ETF iShares MSCI Taiwan; el TAIEX se pondera distinto, es una aproximación."),
    "EWG": (239650, "Alemania (MSCI Germany)", "^GDAXI", "Pesos del ETF iShares MSCI Germany (no el DAX 40): aproximación."),
    "EWQ": (239648, "Francia (MSCI France)", "^FCHI", "Pesos del ETF iShares MSCI France (no el CAC 40): aproximación."),
    "EWU": (239690, "Reino Unido (MSCI UK)", "^FTSE", "Pesos del ETF iShares MSCI United Kingdom (no el FTSE 100): aproximación."),
    "EWP": (239683, "España (MSCI Spain)", "^IBEX", "Pesos del ETF iShares MSCI Spain (22 valores; no el Ibex 35 de 35): aproximación. Referencia oficial (ficha de BME, datos a 19-dic-2025, un año antiguos): Santander 17,0 %, Iberdrola 13,9 %, BBVA 13,1 %, Inditex 11,9 %, CaixaBank 6,7 %, Ferrovial 4,7 %."),
    "EWH": (239657, "Hong Kong (MSCI Hong Kong)", "^HSI", "Pesos del ETF iShares MSCI Hong Kong (no el Hang Seng): aproximación."),
    "INDY": (239758, "India (Nifty 50)", "^NSEI", "ETF iShares India 50, que replica el Nifty 50."),
    "EWZ": (239612, "Brasil (MSCI Brazil)", "^BVSP", "Pesos del ETF iShares MSCI Brazil (no el Bovespa): aproximación."),
    "EWA": (239607, "Australia (MSCI Australia)", "^AXJO", "Pesos del ETF iShares MSCI Australia (no el S&P/ASX 200): aproximación."),
    "IWM": (239710, "Russell 2000", "^RUT", "ETF iShares Russell 2000: ~2.000 empresas, ninguna pesa casi nada; las 10 mayores explican muy poco."),
    "IJH": (239763, "S&P 400 (medianas)", "^MID", "ETF iShares Core S&P Mid-Cap, que replica el S&P 400."),
    "SOXX": (239705, "Semiconductores (SOXX)", "SOXX", "ETF iShares Semiconductor (índice NYSE Semiconductor, no el PHLX SOX): aproximación."),
    "EEM": (239637, "Emergentes (MSCI EM)", "EEM", "ETF iShares MSCI Emerging Markets."),
    "IEUR": (264617, "Europa (MSCI Europe)", "^STOXX", "Pesos del ETF iShares Core MSCI Europe (~420 valores; no el STOXX Europe 600): aproximación."),
    "ACWI": (239600, "MSCI ACWI (todo el mundo)", "^892400-USD-STRD", "ETF iShares MSCI ACWI."),
}.items():
    FONDOS[_t] = {"nombre": _n, "indice": _i, "gestor": "iShares (" + _t + ")", "url": ISH % _id, "n_atrib": 10, "nota": _nota, "ish": True}
FONDOS["DIA"] = {"nombre": "Dow Jones Industrial", "indice": "^DJI", "gestor": "State Street (SPDR Dow Jones ETF)",
                 "url": SSGA % "dia", "n_atrib": 10, "nota": "Índice ponderado por precio de la acción, no por tamaño: el peso es el del ETF."}
# El xlsx de FEZ trae el ticker local sin bolsa (hay dos «SAN»): se traduce a Yahoo por el nombre.
YAHOO_FEZ = {"ASML HOLDING NV": "ASML.AS", "SIEMENS AG REG": "SIE.DE", "SAP SE": "SAP.DE", "ALLIANZ SE REG": "ALV.DE",
             "TOTALENERGIES SE": "TTE.PA", "BANCO SANTANDER SA": "SAN.MC", "IBERDROLA SA": "IBE.MC",
             "SCHNEIDER ELECTRIC SE": "SU.PA", "AIR LIQUIDE SA": "AI.PA", "AIRBUS SE": "AIR.PA", "UNICREDIT SPA": "UCG.MI",
             "BANCO BILBAO VIZCAYA ARGENTA": "BBVA.MC", "SAFRAN SA": "SAF.PA", "SANOFI": "SAN.PA", "L OREAL": "OR.PA",
             "SIEMENS ENERGY AG": "ENR.DE", "DEUTSCHE TELEKOM AG REG": "DTE.DE", "BNP PARIBAS": "BNP.PA",
             "LVMH MOET HENNESSY LOUIS VUI": "MC.PA", "INTESA SANPAOLO": "ISP.MI", "AXA SA": "CS.PA", "ENEL SPA": "ENEL.MI",
             "ING GROEP NV": "INGA.AS", "ANHEUSER BUSCH INBEV SA/NV": "ABI.BR", "MUENCHENER RUECKVER AG REG": "MUV2.DE",
             "INDUSTRIA DE DISENO TEXTIL": "ITX.MC"}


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


def ssga(clave):
    filas = filas_xlsx(descarga(FONDOS[clave]["url"]))
    fecha = next((f[1].replace("As of", "").strip() for f in filas if f and f[0].startswith("Holdings")), "")
    cab = next(i for i, f in enumerate(filas) if f and f[0] == "Name")
    out = []
    for f in filas[cab + 1:]:
        if len(f) < 5 or not f[1] or f[1] in ("-", "USD") or not f[4]:
            continue
        try:
            fila = {"t": f[1], "n": f[0], "w": float(f[4])}
            if clave == "FEZ":
                fila["y"] = YAHOO_FEZ.get(f[0])
            out.append(fila)
        except ValueError:
            continue
    try:
        fecha = datetime.strptime(fecha, "%d-%b-%Y").date().isoformat()
    except Exception:
        pass
    return fecha, out


def spy():
    return ssga("SPY")


def qqq():
    d = json.loads(descarga(FONDOS["QQQ"]["url"]).decode("utf-8", errors="replace"))
    out = [{"t": h["ticker"], "n": h.get("issuerName", h["ticker"]), "w": float(h["percentageOfTotalNetAssets"])}
           for h in d.get("holdings", []) if h.get("ticker") and h.get("percentageOfTotalNetAssets")]
    return d.get("effectiveBusinessDate") or d.get("effectiveDate"), out


def ish(clave):
    return urth(clave)


def urth(clave="URTH"):
    texto = descarga(FONDOS[clave]["url"]).decode("utf-8-sig", errors="replace")
    lineas = texto.splitlines()
    fecha = ""
    for ln in lineas[:6]:
        if ln.startswith("Fund Holdings as of"):
            fecha = ln.split(",", 1)[1].strip().strip('"')
    cab = next(i for i, ln in enumerate(lineas) if ln.startswith("Ticker,"))
    out = []
    filas_csv = list(csv.DictReader(lineas[cab:]))
    if filas_csv and "Weight (%)" not in filas_csv[0]:  # algunos CSV (IJH) solo traen valor de mercado: peso = valor / total de acciones
        vm = lambda f: float((f.get("Market Value") or "0").replace(",", "") or 0)
        total = sum(vm(f) for f in filas_csv if (f.get("Asset Class") or "") == "Equity") or 1
        for f in filas_csv:
            f["Weight (%)"] = str(100 * vm(f) / total)
    for f in filas_csv:
        if (f.get("Asset Class") or "") != "Equity" or not f.get("Ticker") or f["Ticker"] == "-":
            continue
        try:
            fila = {"t": f["Ticker"], "n": f.get("Name") or f["Ticker"], "w": float(f["Weight (%)"].replace(",", "")),
                    "us": (f.get("Location") or "") == "United States"}
            suf = SUFIJO.get(f.get("Exchange") or "")
            if FONDOS[clave].get("ish") and suf:
                t = {"ROP": "RO"}.get(f["Ticker"], f["Ticker"]).rstrip(".").replace(" ", "-")
                fila["y"] = (t.zfill(4) if suf == ".HK" else t) + suf
            out.append(fila)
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
    pert = {"fondos": {}, "pesos": {}}
    for clave, fn in [("SPY", spy), ("QQQ", qqq), ("URTH", urth), ("FEZ", lambda: ssga("FEZ"))] + [(t, (lambda t=t: ssga(t))) for t in list(SECTORES) + ["DIA"]] + [(t, (lambda t=t: urth(t))) for t, v in FONDOS.items() if v.get("ish")]:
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
            pert["fondos"][clave] = {"nombre": info["nombre"], "indice": info["indice"], "nota": info.get("nota", ""), "fecha": fecha, "n": len(filas)}
            for f in filas:
                y = f.get("y") or (None if clave == "FEZ" or f.get("us") is False else yahoo(f["t"]))
                if y and f["w"] >= 0.01:
                    pert["pesos"].setdefault(y, {})[clave] = round(f["w"], 3)
            fondos[clave] = {"nombre": info["nombre"], "indice": info["indice"], "gestor": info["gestor"], "url": info["url"], "fecha": fecha,
                             "n": len(filas), "suma_pesos": round(tot, 2),
                             "concentracion": {"top5": tope(5), "top10": tope(10), "top25": tope(25), "empresas_para_la_mitad": para50},
                             "n_atrib": info.get("n_atrib", 20), "nota": info.get("nota", ""),
                             "top": [{"t": f["t"], "y": f.get("y") or yahoo(f["t"]), "n": f["n"], "w": round(f["w"], 4)} for f in filas[:25]]}
        except Exception as e:
            fallos.append(f"{clave}: {type(e).__name__} {str(e)[:80]}")
    RUTA.write_text(json.dumps({
        "version": 1, "leido": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "aviso": "Pesos actuales del fondo que replica cada índice (no del índice oficial) y solo las 25 mayores posiciones. La contribución a una caída pasada se estima con esos pesos ajustados por lo que subió o bajó cada empresa desde entonces; no incluye entradas/salidas del índice ni recompras.",
        "fondos": fondos, "fallos": fallos}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    PERT.parent.mkdir(parents=True, exist_ok=True)
    PERT.write_text(json.dumps({"version": 1, "leido": datetime.now(timezone.utc).strftime("%Y-%m-%d"), **pert}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
    print(f"composición: {len(fondos)} fondos, {len(fallos)} fallos")
    for f in fallos:
        print("  fallo", f)
    return 1 if fallos and not fondos else 0


if __name__ == "__main__":
    sys.exit(main())
