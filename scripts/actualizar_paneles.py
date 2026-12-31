"""Baja los datos de los paneles del Explorador a explorador/paneles.json. Sin IA y sin claves.

Fuentes abiertas:
- Tesoro de EE. UU. (TIC), Tabla 5: mayores tenedores extranjeros de bonos del Tesoro. Fuente primaria [P].
- DefiLlama (stablecoins.llama.fi): circulación de stablecoins por emisor y por cadena. Agregador [S].

Uso:  python scripts/actualizar_paneles.py
Si una fuente falla, se conserva lo que ya había de esa fuente en paneles.json y se avisa.
Solo sale con error si un lector se ha roto o una serie lleva demasiado sin actualizarse (ver fallos_lectura.py).
"""
import csv
import gzip
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yahoo_diario  # noqa: E402
import yahoo_futuros  # noqa: E402
import leer_portwatch  # noqa: E402
import vias_reserva  # noqa: E402
from fallos_lectura import SinDato, SinSeries, clasificar, fallo_con_previo  # noqa: E402
from reintentos_http import ReintentosHTTP, es_temporal  # noqa: E402

SALIDA = Path(__file__).resolve().parent.parent / "explorador" / "paneles.json"
URL_TIC = "https://ticdata.treasury.gov/resource-center/data-chart-center/tic/Documents/slt_table5.txt"
URL_LLAMA = "https://stablecoins.llama.fi/stablecoins?includePrices=true"
URL_UST = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv"
URL_JGB = "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv"
URL_JGB_HIST = "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv"


def filas_jgb(minimo=22):
    """Filas diarias de rendimientos de JGB (Ministerio de Finanzas). El archivo del mes en curso solo trae ese mes: a principios de mes
    tiene 1 o 2 filas y fallaba el «día anterior»; si hay menos de «minimo», se completa con el histórico y se quitan fechas repetidas."""
    lineas = [l for l in descargar(URL_JGB).splitlines() if l[:4].isdigit()]
    if len(lineas) < minimo:
        previas = [l for l in descargar(URL_JGB_HIST).splitlines() if l[:4].isdigit()]
        fechas = {l.split(",")[0] for l in lineas}
        lineas = [l for l in previas if l.split(",")[0] not in fechas] + lineas
    return lineas
URL_BCE = "https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_10Y?lastNObservations=3&format=jsondata"
URL_BOE = "https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom={d1}&Dateto={d2}&SeriesCodes=IUDMNZC&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N"
URL_BCE_YC = "https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_{p}?lastNObservations={n}&format=jsondata"
# Bundesbank (API abierta, sin clave): curva Svensson de bonos federales cotizados, por plazo residual. Hay que pedir CSV con la cabecera Accept (con ?format= da 406).
URL_BUNDESBANK = "https://api.statistiken.bundesbank.de/rest/data/BBSIS/D.I.ZST.ZI.EUR.S1311.B.A604.{p}.R.A.A._Z._Z.A?startPeriod={desde}"
BUNDESBANK_PLAZOS = {"2A": "R02XX", "5A": "R05XX", "10A": "R10XX", "20A": "R20XX", "30A": "R30XX"}
URL_BCE_IRS = "https://data-api.ecb.europa.eu/service/data/IRS/M.{c}.L.L40.CI.0000.EUR.N.Z?lastNObservations=3&format=jsondata"
URL_BDE = "https://app.bde.es/bierest/resources/srdatosapp/listaSeries?idioma=es&series={s}&rango=3M"
BDE_SERIES = {"D_DTES00B7": "3M", "D_DTES00U7": "1A", "D_G0B1F0ZN": "3A", "D_G0B1F0ZO": "5A", "D_G0B1F0ZP": "10A", "D_G0B1F0ZQ": "15A"}
BOE_PAR = {"IUDSNPY": "5A", "IUDMNPY": "10A", "IUDLNPY": "20A"}
BONOS_MANUAL = Path(__file__).resolve().parent.parent / "explorador" / "bonos-manual.json"
TIPOS_MANUAL = Path(__file__).resolve().parent.parent / "explorador" / "tipos-manual.json"


def tipos_manuales():
    """Tipos leídos a mano en la web del banco central (explorador/tipos-manual.json); sin el archivo, lista vacía."""
    try:
        return json.loads(TIPOS_MANUAL.read_text(encoding="utf-8")).get("tipos", [])
    except Exception:
        return []
FMI = Path(__file__).resolve().parent.parent / "explorador" / "deuda-fmi.json"
NOMBRES_TIC = {
    "Japan": "Japón", "United Kingdom": "Reino Unido", "China, Mainland": "China continental", "Belgium": "Bélgica",
    "Canada": "Canadá", "Cayman Islands": "Islas Caimán", "Luxembourg": "Luxemburgo", "France": "Francia",
    "Ireland": "Irlanda", "Taiwan": "Taiwán", "Switzerland": "Suiza", "Singapore": "Singapur", "Hong Kong": "Hong Kong",
    "India": "India", "Norway": "Noruega", "Brazil": "Brasil", "Saudi Arabia": "Arabia Saudí",
    "Korea, South": "Corea del Sur", "United Arab Emirates": "Emiratos Árabes Unidos", "Bermuda": "Bermudas",
    "Germany": "Alemania", "Italy": "Italia", "Netherlands": "Países Bajos", "Mexico": "México", "Israel": "Israel",
    "Spain": "España", "Australia": "Australia", "Thailand": "Tailandia", "Turkey": "Turquía", "Russia": "Rusia",
}


REINTENTOS = ReintentosHTTP(25)  # segundos extra compartidos por BCE, BIS y EIA en toda la pasada
DIAS_MENSUAL = 90
DIAS_TRIMESTRAL = 185


def _bajar(peticion, timeout):
    if urllib.parse.urlsplit(peticion.full_url).hostname in ("data-api.ecb.europa.eu", "stats.bis.org", "www.eia.gov"):
        return REINTENTOS.leer(peticion, min(timeout, 20))
    with urllib.request.urlopen(peticion, timeout=timeout) as r:
        return r.read()


def descargar(url, accept=None):
    cab = {"User-Agent": "Mozilla/5.0"}
    if accept:
        cab["Accept"] = accept
    peticion = urllib.request.Request(url, headers=cab)
    datos = _bajar(peticion, 40)
    if datos[:2] == b"\x1f\x8b":            # el Banco de España responde comprimido aunque no se le pida
        datos = gzip.decompress(datos)
    return datos.decode("utf-8", errors="replace")


def leer_tic():
    texto = descargar(URL_TIC).replace("\r", "")
    filas = [f.split("\t") for f in texto.split("\n")]
    cab = next(f for f in filas if f and f[0].strip() == "Country")
    meses = [m.strip() for m in cab[1:] if m.strip()]          # del más reciente al más antiguo
    paises, resumen = [], {}
    for f in filas[filas.index(cab) + 1:]:
        nombre = f[0].strip()
        if not nombre or nombre.startswith("Notes"):
            if nombre.startswith("Notes"):
                break
            continue
        try:
            serie = [float(x) for x in f[1:1 + len(meses)]]
        except ValueError:
            continue
        if nombre in ("Grand Total", "All Other") or nombre.startswith("Of Which"):
            resumen[nombre] = serie
        else:
            paises.append({"clave": nombre, "nombre": NOMBRES_TIC.get(nombre, nombre), "serie": serie})
    if len(meses) < 13 or len(paises) < 10 or "Grand Total" not in resumen:
        raise ValueError("la tabla TIC no tiene el formato esperado")
    return {
        "fuente": URL_TIC, "nivel": "P", "unidad": "mil M de $", "meses": meses,
        "paises": paises, "otros": resumen["All Other"], "total": resumen["Grand Total"],
        "oficial": resumen.get("Of Which: Foreign Official"),
        "nota": ("Los datos se recogen sobre todo de custodios y brókeres de EE. UU. Si los valores están en cuentas de custodia en el "
                 "extranjero, pueden no atribuirse a su propietario real (Tesoro, TIC FAQ n.º 7); por eso Bélgica, Luxemburgo o las "
                 "Islas Caimán suben tanto. Las tenencias incluyen cambios de valor de mercado: una bajada no es necesariamente una venta."),
    }


def valor(d, clave):
    v = (d or {}).get(clave)
    return float(v) if v is not None else None


def leer_stablecoins():
    datos = json.loads(descargar(URL_LLAMA))
    lista = []
    for a in datos["peggedAssets"]:
        peg = a.get("pegType", "")
        circ_clave = peg if peg in a.get("circulating", {}) else next(iter(a.get("circulating", {}) or {"": 0}), "")
        circ = valor(a.get("circulating"), circ_clave)
        if not circ:
            continue
        precio = a.get("price") or 1.0
        factor = 1.0 if peg == "peggedUSD" else float(precio)    # monedas ligadas al euro u otras: pasar a dólares con el precio de la propia moneda
        previo_mes = valor(a.get("circulatingPrevMonth"), circ_clave)
        previo_sem = valor(a.get("circulatingPrevWeek"), circ_clave)
        cadenas = a.get("chains") or []
        por_cadena = {}
        for nombre, c in (a.get("chainCirculating") or {}).items():
            v = valor(c.get("current"), circ_clave)
            if v:
                por_cadena[nombre] = v * factor
        lista.append({
            "simbolo": a.get("symbol"), "nombre": a.get("name"), "ligada": peg.replace("pegged", ""),
            "mecanismo": a.get("pegMechanism", ""), "usd": circ * factor,
            "precio": None if a.get("price") is None else round(float(a["price"]), 4),   # precio de mercado (DefiLlama): una ligada al dólar lejos de 1 $ = pérdida de paridad
            "cambio_7d": None if not previo_sem else (circ / previo_sem - 1) * 100,
            "cambio_30d": None if not previo_mes else (circ / previo_mes - 1) * 100,
            "n_cadenas": len(cadenas), "cadenas": cadenas[:6], "por_cadena": por_cadena,
        })
    lista.sort(key=lambda x: -x["usd"])
    total_usd = sum(x["usd"] for x in lista if x["ligada"] == "USD")
    total = sum(x["usd"] for x in lista)

    def top_cadena(nombre, n=6):
        filas = [{"simbolo": x["simbolo"], "nombre": x["nombre"], "usd": x["por_cadena"][nombre], "mecanismo": x["mecanismo"]}
                 for x in lista if nombre in x["por_cadena"]]
        filas.sort(key=lambda f: -f["usd"])
        return {"total": sum(f["usd"] for f in filas), "n": len(filas), "top": filas[:n]}

    return {
        "fuente": URL_LLAMA, "nivel": "S", "unidad": "dólares (USD)", "n_activos": len(lista), "total": total,
        "total_ligadas_usd": total_usd,
        "top": [{k: v for k, v in x.items() if k != "por_cadena"} for x in lista[:15]],
        "xrpl": top_cadena("XRPL"), "stellar": top_cadena("Stellar"),
        "nota": ("DefiLlama es un agregador: sus cifras de circulación son estimaciones y pueden diferir de las atestaciones de cada emisor. "
                 "Las monedas ligadas al euro se pasan a dólares con su propio precio. La lista de DefiLlama incluye también fondos tokenizados de letras (p. ej. BUIDL) y monedas sintéticas (p. ej. USDe): no todo lo que aparece es una stablecoin de pago, y el «respaldo» es la clasificación de DefiLlama."),
    }


URL_PROTOCOLOS = "https://api.llama.fi/protocols"
URL_PRECIOS = "https://api.coingecko.com/api/v3/simple/price?ids=ripple,stellar,bitcoin,ethereum&vs_currencies=usd&include_market_cap=true&include_24hr_change=true"
URL_YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{s}?range=5d&interval=1d"
INDICES = (("^GSPC", "S&P 500", "EE. UU."), ("ES=F", "Futuros S&P 500", "EE. UU. (futuros)"), ("^IXIC", "Nasdaq Composite", "EE. UU."), ("^DJI", "Dow Jones Industrial", "EE. UU."),
           ("^STOXX50E", "Euro Stoxx 50", "Zona euro"), ("^IBEX", "Ibex 35", "España"), ("^N225", "Nikkei 225", "Japón"),
           ("^KS11", "Kospi", "Corea del Sur"), ("000001.SS", "Shanghái Composite", "China"), ("^HSI", "Hang Seng", "Hong Kong"),
           ("^GDAXI", "DAX 40", "Alemania"), ("^FCHI", "CAC 40", "Francia"), ("^FTSE", "FTSE 100", "Reino Unido"), ("^NSEI", "Nifty 50", "India"),
           ("^BVSP", "Bovespa", "Brasil"), ("^AXJO", "S&P/ASX 200", "Australia"), ("^VIX", "VIX (volatilidad esperada del S&P 500)", "EE. UU."))
URL_NYFED = "https://markets.newyorkfed.org/api/rates/unsecured/effr/search.json?startDate={d1}&endDate={d2}"
URL_BCE_TIPO = "https://data-api.ecb.europa.eu/service/data/FM/B.U2.EUR.4F.KR.DFR.LEV?startPeriod={d1}&format=csvdata"
URL_BOE_TIPO = "https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom={d1}&Dateto={d2}&SeriesCodes=IUDBEDR&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N"
URL_BCB_TIPO = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados?formato=json&dataInicial={d1}&dataFinal={d2}"
URL_BOC_TIPO = "https://www.bankofcanada.ca/valet/observations/V39079/json?start_date={d1}"


URL_BCB_ULTIMOS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados/ultimos/400?formato=json"


def _json_reintentos(url, url_alt=None, intentos=4):
    """El SGS del Banco Central de Brasil a veces responde con HTML (bloqueo/límite) en vez de JSON: se reintenta con espera creciente y, si sigue, se prueba la URL alternativa (últimos N datos)."""
    ultimo = None
    for i in range(intentos):
        u = url if (i < intentos - 1 or not url_alt) else url_alt
        try:
            texto = descargar(u)
            datos = json.loads(texto)
            if isinstance(datos, list) and datos:
                return datos
            ultimo = ValueError(f"respuesta JSON sin lista de datos: {texto[:80]!r}")
        except Exception as e:
            ultimo = e
        time.sleep(3 * (i + 1))
    raise ultimo


def rwa_por_cadena(rwa, n=10):
    """TVL RWA de DefiLlama sumado por cadena (sin las claves «-borrowed», «-staking», «-pool2», que repiten valor).
    Devuelve las n mayores y, siempre, XRPL y Stellar con su puesto, aunque no entren en el top."""
    tot = {}
    for p in rwa:
        for k, v in (p.get("chainTvls") or {}).items():
            if "-" in k or k.lower() in ("staking", "borrowed", "pool2", "vesting", "offers"):
                continue
            tot[k] = tot.get(k, 0) + (v or 0)
    orden = sorted(tot.items(), key=lambda kv: -kv[1])
    total = sum(tot.values()) or 1
    fila = lambda i, k, v: {"cadena": k, "usd": v, "pct": v / total * 100, "puesto": i + 1,
                            "n_protocolos": sum(1 for p in rwa if (p.get("chainTvls") or {}).get(k))}
    filas = [fila(i, k, v) for i, (k, v) in enumerate(orden[:n])]
    for nombre in ("XRPL", "Stellar"):
        if nombre not in [f["cadena"] for f in filas]:
            for i, (k, v) in enumerate(orden):
                if k == nombre:
                    filas.append(fila(i, k, v))
    return {"n_cadenas": len(orden), "top": filas}


def leer_rwa():
    protocolos = json.loads(descargar(URL_PROTOCOLOS))
    rwa = [p for p in protocolos if (p.get("category") or "") == "RWA" and p.get("tvl")]
    rwa.sort(key=lambda p: -p["tvl"])
    if len(rwa) < 20:
        raise ValueError("la lista de protocolos RWA es demasiado corta")
    return {
        "fuente": URL_PROTOCOLOS, "nivel": "S", "unidad": "dólares (USD)", "n": len(rwa), "total": sum(p["tvl"] for p in rwa),
        "top": [{"nombre": p["name"], "usd": p["tvl"], "cambio_7d": p.get("change_7d"), "cadenas": (p.get("chains") or [])[:3]} for p in rwa[:8]],
        "stellar": sum((p.get("chainTvls") or {}).get("Stellar", 0) for p in rwa),
        "xrpl": sum((p.get("chainTvls") or {}).get("XRPL", 0) for p in rwa),
        "por_cadena": rwa_por_cadena(rwa),
        "nota": ("Es el valor bloqueado (TVL) en protocolos DeFi que DefiLlama clasifica como RWA: NO es el valor total de activos tokenizados. "
                 "Otras metodologías (p. ej. RWA.xyz) dan cifras mucho mayores porque cuentan fondos y bonos tokenizados fuera de DeFi."),
    }


def leer_mercado():
    d = json.loads(descargar(URL_PRECIOS))
    salida = {"fuente": URL_PRECIOS, "nivel": "S", "unidad": "dólares (USD)", "activos": []}
    for clave, simbolo, nombre in (("ripple", "XRP", "XRP"), ("stellar", "XLM", "Stellar Lumens"), ("bitcoin", "BTC", "Bitcoin"), ("ethereum", "ETH", "Ether")):
        x = d[clave]
        salida["activos"].append({"simbolo": simbolo, "nombre": nombre, "precio": x["usd"], "capitalizacion": x.get("usd_market_cap"),
                                  "cambio_24h": x.get("usd_24h_change")})
    return salida


def leer_indices():
    """Cierre diario de 9 índices bursátiles y los futuros del S&P 500 (el contrato cambia de vencimiento: ES=F salta cada trimestre) (Yahoo Finance, no oficial [S]). Si uno falla se avisa y se sigue con los demás."""
    salida = {"fuente": "https://finance.yahoo.com/", "nivel": "S", "indices": [], "fallos": []}
    for simbolo, nombre, zona in INDICES:
        try:
            d = json.loads(descargar(URL_YAHOO.format(s=urllib.request.quote(simbolo))))["chart"]["result"][0]
            pares = yahoo_diario.cierres(d)   # fecha de la sesión en hora de la bolsa (C132)
            if len(pares) < 2:
                raise ValueError("menos de 2 cierres")
            (f0, c0), (f1, c1) = pares[-2], pares[-1]
            moneda = d["meta"].get("currency") or {"^STOXX50E": "EUR", "^IBEX": "EUR", "^GDAXI": "EUR", "^N225": "JPY", "^HSI": "HKD", "000001.SS": "CNY", "^KS11": "KRW"}.get(simbolo)   # Yahoo a veces no da la moneda del Euro Stoxx: sin esto salía «NoneUSD=X» (404)
            fila = {"simbolo": simbolo, "nombre": nombre, "zona": zona, "valor": round(c1, 2), "fecha": f1,
                    "cambio_1d": round((c1 / c0 - 1) * 100, 2), "moneda": moneda}
            if moneda == "USD":
                fila["cambio_1d_usd"] = fila["cambio_1d"]
            else:   # el índice son puntos, no dinero: lo que sí se puede convertir es lo que habría ganado o perdido un inversor en dólares
                try:
                    fx = json.loads(descargar(URL_YAHOO.format(s=f"{moneda}USD=X")))["chart"]["result"][0]
                    cx = [c for c in fx["indicators"]["quote"][0]["close"] if c]
                    fila["cambio_1d_usd"] = round(((c1 / c0) * (cx[-1] / cx[-2]) - 1) * 100, 2)
                except Exception as e:
                    salida["fallos"].append(f"divisa {moneda}USD: {type(e).__name__}: {e}")
            salida["indices"].append(fila)
        except Exception as e:
            salida["fallos"].append(f"índice {simbolo}: {type(e).__name__}: {e}")
    if not salida["indices"]:
        raise SinSeries("ningún índice disponible", salida["fallos"])
    return salida


def leer_watchlist(lista=None):
    """Valores de watchlist.toml (los que SIGO, no posiciones) con precio y rentabilidades (Yahoo Finance, no oficial [S]).
    lista: otra lista de valores con el mismo formato (la usa scripts/precios_vivos.py para añadir cripto y ETF cripto)."""
    import tomllib
    if lista is None:
        with open(SALIDA.parent.parent / "watchlist.toml", "rb") as fh:
            lista = tomllib.load(fh).get("valores", [])
    hoy = datetime.now(timezone.utc).date()
    salida = {"fuente": "https://finance.yahoo.com/", "nivel": "S", "valores": [], "fallos": []}
    for v in lista:
        try:
            d = json.loads(descargar(URL_YAHOO.format(s=urllib.request.quote(v["yahoo"])) .replace("range=5d", "range=1y") + "&events=div"))["chart"]["result"][0]
            pares = [(datetime.strptime(f, "%Y-%m-%d").date(), c) for f, c in yahoo_diario.cierres(d)]   # fecha de sesión; el último par ya es el precio de mercado (C132)
            if len(pares) < 2:
                raise ValueError("menos de 2 cierres")
            ultimo = float(pares[-1][1])

            def desde(dias):
                previos = [c for f, c in pares if f <= hoy - timedelta(days=dias)]
                return round((ultimo / previos[-1] - 1) * 100, 2) if previos else None
            repartos = [x["amount"] for x in ((d.get("events") or {}).get("dividends") or {}).values()
                        if datetime.fromtimestamp(x["date"], timezone.utc).date() > hoy - timedelta(days=365)]
            div12 = round(sum(repartos) / ultimo * 100, 2) if repartos else None   # dividendos de los últimos 12 meses / precio actual
            anio = [c for f, c in pares if f.year < hoy.year]
            ytd = round((ultimo / (anio[-1] if anio else pares[0][1]) - 1) * 100, 2)
            salida["valores"].append({"ticker": v["ticker"], "nombre": v["nombre"], "categoria": v.get("categoria", "Otros"), "precio": round(ultimo, 2),
                                      "moneda": d["meta"].get("currency"), "fecha": pares[-1][0].isoformat(),
                                      "cambio_1d": round((pares[-1][1] / pares[-2][1] - 1) * 100, 2), "cambio_1s": desde(7), "cambio_3m": desde(91), "ytd": ytd, "div_12m": div12, "n_repartos": len(repartos),
                                      "serie": [round(float(c), 2 if ultimo >= 1 else 4) for f, c in pares[-60:]]})   # últimos ~60 cierres para el mini-gráfico
        except Exception as e:
            salida["fallos"].append(f"watchlist {v.get('ticker')}: {type(e).__name__}: {e}")
    if not salida["valores"]:
        raise SinSeries("ningún valor de la watchlist disponible", salida["fallos"])
    return salida


URL_BIS_TIPOS = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CBPOL/1.0/D.CH+CN+HK+ID+IN+JP+KR+MX+RU+ZA+AU+NZ+SE+NO+CO+CL+PE?lastNObservations=1"
# Fed, BCE, BoE, Canadá y Brasil NO van aquí: su fuente primaria manda (leer_tipos). Argentina no tiene tipo de política desde jul-2025.
PAISES_BIS = {"CH": "Suiza", "CN": "China", "HK": "Hong Kong", "ID": "Indonesia", "IN": "India", "JP": "Japón", "KR": "Corea del Sur",
              "MX": "México", "RU": "Rusia", "ZA": "Sudáfrica", "AU": "Australia", "NZ": "Nueva Zelanda", "SE": "Suecia", "NO": "Noruega",
              "CO": "Colombia", "CL": "Chile", "PE": "Perú"}


def leer_tipos_bis():
    """Último tipo oficial de 17 bancos centrales según el BIS (Data Portal, SDMX CSV) [P vía BIS]. El BIS puede ir días por detrás del banco central."""
    def primaria():
        peticion = urllib.request.Request(URL_BIS_TIPOS, headers={"Accept": "application/vnd.sdmx.data+csv;version=1.0.0", "User-Agent": "cartera-joel/1.0 (uso personal)"})
        texto = _bajar(peticion, 30).decode("utf-8")
        datos = list(csv.DictReader(io.StringIO(texto)))
        import math
        def valida(x):
            try:
                return bool(x["REF_AREA"] and x["TIME_PERIOD"]) and math.isfinite(float(x["OBS_VALUE"]))
            except (KeyError, ValueError, TypeError):
                return False
        if not any(valida(x) for x in datos):
            raise ValueError("BIS sin tipos utilizables")
        return datos

    def reserva():
        ultimos = {}
        for f in vias_reserva.filas_bis("WS_CBPOL"):
            cod = f.get("REF_AREA")
            if f.get("FREQ") == "D" and cod in PAISES_BIS and f.get("OBS_VALUE"):
                if cod not in ultimos or f["TIME_PERIOD"] > ultimos[cod]["TIME_PERIOD"]:
                    ultimos[cod] = f
        if not ultimos:
            raise ValueError("BIS sin tipos de reserva")
        return list(ultimos.values())

    anteriores = {x["id"]: x.get("dato_de", "") for x in (PREVIO.get("tipos_bis") or {}).get("paises", []) if not x.get("url")}
    def vigente(datos):
        fechas = {x["REF_AREA"]: x["TIME_PERIOD"] for x in datos}
        return all(fechas.get(k, "") >= fecha for k, fecha in anteriores.items())
    datos, usada = vias_reserva.elegir("tipos BIS", primaria, reserva, "BIS archivos completos", vigente)
    filas, fallos = [], []
    for f in datos:
        try:
            cod = f["REF_AREA"]
            valor = float(f["OBS_VALUE"])
            if valor != valor or valor in (float("inf"), float("-inf")):    # el BIS manda «NaN» cuando no hay dato: rompería el JSON de la Órbita
                raise ValueError("sin dato (NaN)")
            filas.append({"id": cod, "pais": PAISES_BIS.get(cod, cod), "banco": f.get("SOURCE_REF", ""), "num": valor,
                          "valor": f"{valor:.2f}".replace(".", ",") + " %", "dato_de": f["TIME_PERIOD"]})
        except Exception as e:
            fallos.append(f"BIS {f.get('REF_AREA')}: {type(e).__name__}: {e}")
    if not filas:
        raise SinSeries("el BIS no devolvió ningún tipo", fallos)
    for m in tipos_manuales():    # el banco central leído a mano gana al BIS si su fecha es igual o posterior (el BIS va por detrás)
        for i, f in enumerate(filas):
            if f["id"] == m.get("id") and m["dato_de"] >= f["dato_de"]:
                filas[i] = {**f, "num": m["num"], "valor": m["valor"], "dato_de": m["dato_de"], "banco": m["banco"], "fuente": m["fuente"], "url": m["url"]}
    filas.sort(key=lambda x: -x["num"])
    if usada:
        for f in filas:
            if not f.get("url"):
                f.update(via="reserva", fuente_usada="BIS archivos completos")
    return {"fuente": "https://data.bis.org/topics/CBPOL", "nivel": "P", "paises": filas, "fallos": fallos,
            "nota": "Argentina: sin tipo de política desde jul-2025 (el BCRA ya no fija uno); no comparable. Fed, BCE, BoE, Canadá y Brasil van por su fuente primaria en «tipos_vivos»."}


PAISES_DEFENSA = {"US": "EE. UU.", "CN": "China", "RU": "Rusia", "IN": "India", "DE": "Alemania", "FR": "Francia", "GB": "Reino Unido", "ES": "España",
                  "PL": "Polonia", "JP": "Japón", "KR": "Corea del Sur", "IL": "Israel", "SA": "Arabia Saudí", "TR": "Turquía", "UA": "Ucrania"}


def leer_defensa():
    """Gasto militar en % del PIB (Banco Mundial, indicador MS.MIL.XPND.GD.ZS, reutiliza datos de SIPRI) [P]. La API tarda: en paralelo, con reintento."""
    from concurrent.futures import ThreadPoolExecutor

    def uno(codigo):
        url = f"https://api.worldbank.org/v2/country/{codigo}/indicator/MS.MIL.XPND.GD.ZS?format=json&per_page=60&date=2014:2026"
        error = None
        for _ in range(2):
            try:
                peticion = urllib.request.Request(url, headers={"User-Agent": "cartera-joel/1.0 (uso personal)"})
                with urllib.request.urlopen(peticion, timeout=30) as r:
                    datos = json.loads(r.read().decode("utf-8"))[1]
                return codigo, sorted(((x["date"], x["value"]) for x in datos or [] if x["value"] is not None), reverse=True), None
            except Exception as e:
                error = e
        return codigo, None, error
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = {c: (s, e) for c, s, e in ex.map(uno, PAISES_DEFENSA)}
    filas, fallos = [], []
    for cod, nombre in PAISES_DEFENSA.items():
        serie, error = res[cod]
        if not serie:
            tenia = any(p["id"] == cod for p in (PREVIO.get("defensa") or {}).get("paises", []))
            if error is None:
                error = SinDato("el Banco Mundial no tiene dato")
            tipo = "SinDatoAhora" if tenia and isinstance(error, SinDato) else type(error).__name__
            fallos.append(f"defensa {cod}: {tipo}: {error}")
            continue
        anio, valor = serie[0]
        previo = next((v for a, v in serie if int(a) <= int(anio) - 10), None)
        filas.append({"id": cod, "pais": nombre, "valor": round(valor, 2), "anio": anio, "hace_10": None if previo is None else round(previo, 2)})
    if not filas:
        raise SinSeries("el Banco Mundial no devolvió ningún país", fallos)
    filas.sort(key=lambda x: -x["valor"])
    return {"fuente": "https://data.worldbank.org/indicator/MS.MIL.XPND.GD.ZS", "nivel": "P", "paises": filas, "fallos": fallos}


LIQUIDEZ_MANUAL = Path(__file__).resolve().parent.parent / "explorador" / "liquidez-manual.json"



# (id, nombre, país, clave de la serie en el BCE, unidad). Todas de la API abierta del BCE [P]; mensuales.
CREDITO = (("euribor12", "Euríbor a 12 meses (media del mes)", "Zona euro", "FM/M.U2.EUR.RT.MM.EURIBOR1YD_.HSTA", "%"),
           ("hip_es", "Hipotecas nuevas para vivienda: TAE", "España", "MIR/M.ES.B.A2C.A.C.A.2250.EUR.N", "%"),
           ("hip_ea", "Hipotecas nuevas para vivienda: TAE", "Zona euro", "MIR/M.U2.B.A2C.A.C.A.2250.EUR.N", "%"),
           ("hip_es_tipo", "Hipotecas nuevas para vivienda: tipo pactado (sin comisiones)", "España", "MIR/M.ES.B.A2C.A.R.A.2250.EUR.N", "%"),
           ("hog_es", "Crédito a hogares: variación a 12 meses", "España", "BSI/M.ES.N.A.A20.A.I.U2.2250.Z01.A", "%"),
           ("hog_ea", "Crédito a hogares: variación a 12 meses", "Zona euro", "BSI/M.U2.N.A.A20.A.I.U2.2250.Z01.A", "%"),
           ("emp_es", "Crédito a empresas no financieras: variación a 12 meses", "España", "BSI/M.ES.N.A.A20.A.I.U2.2240.Z01.A", "%"),
           ("emp_ea", "Crédito a empresas no financieras: variación a 12 meses", "Zona euro", "BSI/M.U2.N.A.A20.A.I.U2.2240.Z01.A", "%"))


def leer_credito():
    """Euríbor, hipotecas nuevas y crédito a hogares y empresas (BCE, API abierta) [P]: dato, mes anterior, hace 12 meses y los últimos 13 meses."""
    salida = {"fuente": "https://data.ecb.europa.eu/", "fuente_nombre": "BCE, Freddie Mac, Banco de Inglaterra, Reserva Federal (H.8) y Banco de Japón", "nivel": "P", "series": [], "fallos": []}
    previas = (PREVIO.get("credito") or {}).get("series", [])
    por_id = {s["id"]: [s] for s in previas}
    conservadas = []
    for sid, nombre, pais, clave, unidad in CREDITO:
        try:
            texto = _json_url(f"https://data-api.ecb.europa.eu/service/data/{clave}?lastNObservations=13&format=csvdata", cabeceras={"Accept": "text/csv"}, t=20)
            v = [(x["TIME_PERIOD"], round(float(x["OBS_VALUE"]), 3)) for x in csv.DictReader(io.StringIO(texto)) if x.get("OBS_VALUE")]
            if len(v) < 2:
                raise ValueError("menos de 2 observaciones")
            salida["series"].append({"id": sid, "nombre": nombre, "pais": pais, "unidad": unidad, "clave": clave, "valor": v[-1][1], "fecha": v[-1][0],
                                     "anterior": v[-2][1], "hace_12m": v[0][1] if len(v) == 13 else None, "serie": [x[1] for x in v]})
        except Exception as e:
            anterior = por_id.get(sid, [])
            salida["fallos"].append(fallo_con_previo(f"crédito {sid}", e, anterior, DIAS_MENSUAL))
            conservadas.extend(anterior)
    for leer in (_credito_freddie, _credito_boe, _credito_fed_h8, _credito_boj, _credito_bls):
        try:
            salida["series"] += leer()
        except Exception as e:
            etiqueta = f"crédito {leer.__name__}"
            if leer is _credito_bls:
                anterior = [s for s in previas if s["id"].startswith("bls_")]
                salida["fallos"].append(fallo_con_previo(etiqueta, e, anterior, DIAS_TRIMESTRAL))
                conservadas.extend(anterior)
            else:
                salida["fallos"].append(f"{etiqueta}: {type(e).__name__}: {e}")
    if not salida["series"]:
        raise SinSeries("ninguna serie de crédito disponible", salida["fallos"])
    salida["series"].extend(conservadas)
    return salida


def _credito_freddie():
    """Hipoteca a 30 años en EE. UU.: media semanal de Freddie Mac (PMMS, encuesta a prestamistas) [P]. Serie: un punto cada 4 semanas."""
    filas = [f for f in csv.reader(io.StringIO(descargar("https://www.freddiemac.com/pmms/docs/PMMS_history.csv")))][1:]
    v = [(f[0], float(f[1])) for f in filas if len(f) > 1 and f[1].strip()]
    if len(v) < 60:
        raise ValueError("PMMS devolvió pocas filas")
    m, d, a = v[-1][0].split("/")
    return [{"id": "hip_us30", "nombre": "Hipoteca a 30 años (media semanal, Freddie Mac)", "pais": "EE. UU.", "unidad": "%", "clave": "freddiemac.com/pmms", "valor": v[-1][1],
             "fecha": f"{a}-{int(m):02d}-{int(d):02d}", "anterior": v[-2][1], "hace_12m": v[-53][1], "serie": [v[-1 - 4 * i][1] for i in range(12, -1, -1)]}]


def _credito_boe():
    """Reino Unido (Banco de Inglaterra, base de datos abierta) [P]: hipoteca a 2 años fijos (75 % del valor) y aprobaciones de hipotecas para comprar vivienda."""
    d1 = (datetime.now(timezone.utc) - timedelta(days=500)).strftime("%d/%b/%Y")
    url = ("https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=" + d1 +
           "&Dateto=now&SeriesCodes=IUMBV34,LPMVTVX&CSVF=CN&UsingCodes=Y&VPD=Y&VFD=N")
    por = {}
    for f in csv.DictReader(io.StringIO(descargar(url))):
        por.setdefault(f["SERIES"], []).append((datetime.strptime(f["DATE"], "%d %b %Y").strftime("%Y-%m"), float(f["VALUE"])))
    salida = []
    for sid, nombre, unidad, clave in (("IUMBV34", "Hipoteca a 2 años fijos, 75 % del valor (tipo medio de los bancos)", "%", "IUMBV34"),
                                       ("LPMVTVX", "Hipotecas aprobadas para comprar vivienda (n.º al mes, desestacionalizado)", "aprobaciones", "LPMVTVX")):
        v = sorted(por.get(sid, []))
        if len(v) < 14:
            raise ValueError(f"{sid}: menos de 14 observaciones")
        v = v[-13:]
        salida.append({"id": "hip_uk" if sid == "IUMBV34" else "aprob_uk", "nombre": nombre, "pais": "Reino Unido", "unidad": unidad, "clave": "BoE " + clave,
                       "valor": v[-1][1], "fecha": v[-1][0], "anterior": por[sid][-2][1] if len(por[sid]) > 1 else None, "hace_12m": v[0][1], "serie": [x[1] for x in v]})
    return salida


def _credito_fed_h8():
    """EE. UU.: crédito de los bancos comerciales (Reserva Federal, estadística H.8, mensual, desestacionalizada). Se lee por FRED (copia de la Fed) porque la descarga directa de federalreserve.gov
    (datadownload) devuelve vacío y el XML oficial pesa 79 MB. Si FRED no responde (p. ej. desde los runners de GitHub), se avisa y se conserva el dato anterior. Últimos 13 meses."""
    if FRED_CAIDO:
        raise TimeoutError("FRED no responde desde este equipo (omitido)")
    desde = (datetime.now(timezone.utc) - timedelta(days=480)).strftime("%Y-%m-%d")
    salida = []
    for sid, ident, nombre in (("LOANS", "cred_us_total", "Crédito bancario total: préstamos y arrendamientos (Fed H.8)"),
                               ("REALLN", "cred_us_inmob", "Crédito bancario inmobiliario (Fed H.8)"),
                               ("CONSUMER", "cred_us_cons", "Crédito bancario al consumo (Fed H.8)"),
                               ("BUSLOANS", "cred_us_emp", "Crédito bancario a empresas: comercial e industrial (Fed H.8)")):
        try:
            texto = _json_url(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={desde}", t=15)
        except Exception:
            globals()["FRED_CAIDO"] = True
            raise
        v = [(f, float(x)) for f, x in list(csv.reader(io.StringIO(texto)))[1:] if x not in (".", "")]
        if len(v) < 13:
            raise ValueError(f"{sid}: menos de 13 meses")
        v = v[-13:]
        salida.append({"id": ident, "nombre": nombre, "pais": "EE. UU.", "unidad": "miles de millones de $", "clave": "Fed H.8 " + sid, "valor": round(v[-1][1], 1), "fecha": v[-1][0][:7],
                       "anterior": round(v[-2][1], 1), "hace_12m": round(v[0][1], 1), "serie": [round(x[1], 1) for x in v]})
    return salida


def _credito_boj():
    """Japón: préstamos y descuentos de los bancos con licencia nacional (Banco de Japón, API oficial de stat-search.boj.or.jp, sin clave) [P]. Mensual, fin de mes; en miles de millones de yenes."""
    ini = (datetime.now(timezone.utc) - timedelta(days=450)).strftime("%Y%m")
    texto = descargar(f"https://www.stat-search.boj.or.jp/api/v1/getDataCode?format=csv&lang=en&db=BS02&startDate={ini}&code=FAABK_FAAB2DBEA37")
    filas = [f for f in csv.DictReader(io.StringIO(texto[texto.index("SERIES_CODE,"):])) if f.get("VALUES")]
    v = sorted((f["SURVEY_DATES"], float(f["VALUES"]) / 10) for f in filas)  # 100 millones de yenes -> miles de millones
    if len(v) < 13:
        raise ValueError("BoJ: menos de 13 meses")
    v = v[-13:]
    return [{"id": "cred_jp", "nombre": "Préstamos y descuentos de los bancos con licencia en Japón (Banco de Japón)", "pais": "Japón", "unidad": "miles de millones de ¥", "clave": "BoJ BS02 FAABK_FAAB2DBEA37",
             "valor": round(v[-1][1]), "fecha": f"{v[-1][0][:4]}-{v[-1][0][4:]}", "anterior": round(v[-2][1]), "hace_12m": round(v[0][1]), "serie": [round(x[1]) for x in v]}]


def _credito_bls():
    """Encuesta de préstamos bancarios del BCE (Bank Lending Survey, trimestral; API SDMX abierta, sin clave) [P]. Valor = % neto de bancos que endurecen (positivo) menos los que relajan;
    en demanda, % neto de bancos que la ven subir (positivo) menos bajar. Zona euro: media ponderada (WFNET); España: % neto sin ponderar (FNET, pocos bancos, dato más ruidoso).
    Cada serie lleva la expectativa del banco para el trimestre siguiente (horizonte F3). Últimas 5 rondas (hace 12 meses = la primera)."""
    def trozo(area, agg, resto, n=5):
        texto = _json_url(f"https://data-api.ecb.europa.eu/service/data/BLS/Q.{area}.ALL.{resto}.{agg}?lastNObservations={n}&format=csvdata", cabeceras={"Accept": "text/csv"}, t=20)
        return [(x["TIME_PERIOD"], round(float(x["OBS_VALUE"]), 1)) for x in csv.DictReader(io.StringIO(texto)) if x.get("OBS_VALUE")]
    temas = (("emp_crit", "Criterios de concesión de crédito a empresas", "O.E.Z", "ST.S"), ("viv_crit", "Criterios de concesión de hipotecas a hogares (vivienda)", "Z.H.H", "ST.S"),
             ("con_crit", "Criterios de concesión de crédito al consumo", "Z.H.C", "ST.S"), ("emp_dem", "Demanda de crédito de empresas", "O.E.Z", "ZZ.D"),
             ("viv_dem", "Demanda de hipotecas de hogares (vivienda)", "Z.H.H", "ZZ.D"), ("con_dem", "Demanda de crédito al consumo de hogares", "Z.H.C", "ZZ.D"))
    salida = []
    for area, pais, agg in (("U2", "Zona euro", "WFNET"), ("ES", "España", "FNET")):
        for sid, nombre, cod, dom in temas:
            try:
                v = trozo(area, agg, f"{cod}.B3.{dom}")
                if len(v) < 2:
                    raise ValueError("menos de 2 rondas")
                try:
                    e = trozo(area, agg, f"{cod}.F3.{dom}", 1)
                except Exception:
                    e = []
                f = lambda t: t.replace("-Q", "-T")
                salida.append({"id": f"bls_{sid}_{'ea' if area == 'U2' else 'es'}", "nombre": f"BLS: {nombre} (% neto de bancos)", "pais": pais, "unidad": "% neto de bancos",
                               "clave": f"BCE BLS Q.{area}.ALL.{cod}.B3.{dom}.{agg}", "valor": v[-1][1], "fecha": f(v[-1][0]), "anterior": v[-2][1],
                               "hace_12m": v[0][1] if len(v) == 5 else None, "serie": [x[1] for x in v],
                               "expectativa": e[-1][1] if e and e[-1][0] == v[-1][0] else None})
            except Exception as ex:
                if not (area == "ES" and "404" in str(ex)):
                    raise
    if not salida:
        raise ValueError("BLS sin series")
    return salida


# (símbolo de Yahoo, nombre, unidad). Son futuros continuos: el contrato cambia de vencimiento y el cambio de un día puede incluir el salto.
MATERIAS = (("GC=F", "Oro", "$ por onza"), ("SI=F", "Plata", "$ por onza"), ("HG=F", "Cobre", "$ por libra"), ("NG=F", "Gas natural (Henry Hub, EE. UU.)", "$ por MMBtu"),
            ("ZW=F", "Trigo", "centavos por bushel"), ("ZC=F", "Maíz", "centavos por bushel"), ("KC=F", "Café", "centavos por libra"),
            ("BZ=F", "Petróleo Brent (futuro)", "$ por barril"))  # TTF=F probado el 4-nov-2026: Yahoo no devuelve cierres suficientes (pendiente de ENTSO-E/otra fuente, C111)


DIVISAS_BCE = (("USD", "Dólar estadounidense"), ("GBP", "Libra esterlina"), ("CHF", "Franco suizo"), ("JPY", "Yen japonés"), ("CNY", "Yuan chino"))


def leer_divisas():
    """C132: cuánto vale 1 euro en otras monedas (tipo de referencia del BCE, oficial [P], ~16:00 CET, días hábiles) e índice del dólar DXY (Yahoo [S])."""
    salida = {"fuente": "https://data.ecb.europa.eu/", "nivel": "P", "divisas": [], "fallos": []}
    claves = "+".join(c for c, _ in DIVISAS_BCE)
    texto = _json_url(f"https://data-api.ecb.europa.eu/service/data/EXR/D.{claves}.EUR.SP00.A?lastNObservations=2&format=csvdata", cabeceras={"Accept": "text/csv"}, t=20)
    filas = {}
    for f in csv.DictReader(io.StringIO(texto)):
        if f.get("OBS_VALUE"):
            filas.setdefault(f["CURRENCY"], []).append((f["TIME_PERIOD"], float(f["OBS_VALUE"])))
    for cod, nombre in DIVISAS_BCE:
        s = sorted(filas.get(cod, []))
        if not s:
            salida["fallos"].append(f"BCE {cod}: sin datos")
            continue
        f1, v1 = s[-1]
        fila = {"codigo": cod, "nombre": nombre, "valor": v1, "fecha": f1, "nivel": "P",
                "url": f"https://data.ecb.europa.eu/data/datasets/EXR/EXR.D.{cod}.EUR.SP00.A"}
        if len(s) > 1:
            fila["cambio_1d"] = round((v1 / s[-2][1] - 1) * 100, 2)
        salida["divisas"].append(fila)
    try:
        d = json.loads(descargar(URL_YAHOO.format(s=urllib.request.quote("DX-Y.NYB"))))["chart"]["result"][0]
        pares = yahoo_diario.cierres(d)
        (f0, c0), (f1, c1) = pares[-2], pares[-1]
        salida["dxy"] = {"nombre": "Índice del dólar (DXY)", "valor": round(c1, 2), "fecha": f1, "cambio_1d": round((c1 / c0 - 1) * 100, 2), "nivel": "S",
                         "url": "https://finance.yahoo.com/quote/DX-Y.NYB"}
    except Exception as e:
        salida["fallos"].append(f"DXY: {type(e).__name__}: {e}")
    if not salida["divisas"]:
        raise SinSeries("BCE sin tipos de cambio", salida["fallos"])
    return salida


def leer_materias():
    """Materias primas (futuros continuos, Yahoo Finance, no oficial [S]): último cierre, cambio de 1 día y de ~1 mes."""
    salida = {"fuente": "https://finance.yahoo.com/", "nivel": "S", "materias": [], "fallos": []}
    for simbolo, nombre, unidad in MATERIAS:
        try:
            d = json.loads(descargar(URL_YAHOO.format(s=urllib.request.quote(simbolo)).replace("range=5d", "range=1mo")))["chart"]["result"][0]
            # un solo vencimiento: la serie continua salta de contrato y daba cambios diarios falsos
            pares, contrato = yahoo_futuros.mismo_contrato(simbolo, d, descargar, URL_YAHOO.replace("range=5d", "range=1mo"))
            if len(pares) < 3:
                raise ValueError("menos de 3 cierres")
            (f0, c0), (f1, c1) = pares[-2], pares[-1]
            salida["materias"].append({"contrato": contrato,"simbolo": simbolo, "nombre": nombre, "unidad": unidad, "valor": round(c1, 3), "fecha": f1,
                                       "cambio_1d": round((c1 / c0 - 1) * 100, 2), "cambio_1m": round((c1 / pares[0][1] - 1) * 100, 1), "desde": pares[0][0]})
        except Exception as e:
            salida["fallos"].append(f"materia {simbolo}: {type(e).__name__}: {e}")
    try:
        previo = (PREVIO.get("materias") or {}).get("spot_eia") or {}
        anteriores = {x["id"]: x["fecha"] for x in previo.get("series", [])}
        def vigente(d):
            fechas = {x["id"]: x["fecha"] for x in d["series"]}
            return all(fechas.get(k, "") >= v for k, v in anteriores.items())
        salida["spot_eia"], _ = vias_reserva.elegir("spot EIA", _spot_eia, _spot_fred, "FRED (copia de la EIA)", vigente)
    except Exception as e:
        previo = (PREVIO.get("materias") or {}).get("spot_eia")
        anteriores = (previo or {}).get("series", [])
        salida["fallos"].append(fallo_con_previo("spot EIA", e, anteriores, 14))
        if previo:
            salida["spot_eia"] = previo
    if not salida["materias"]:
        raise SinSeries("ninguna materia prima disponible", salida["fallos"])
    return salida


URL_EIA_SPOT = (("brent", "Brent spot (Europa)", "$ por barril", "https://www.eia.gov/dnav/pet/hist/RBRTED.htm", "BZ=F"),
                ("wti", "WTI spot (Cushing, EE. UU.)", "$ por barril", "https://www.eia.gov/dnav/pet/hist/RWTCD.htm", "CL=F"),
                ("henry_hub", "Henry Hub spot (gas natural)", "$ por MMBtu", "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm", "NG=F"))


def _spot_eia():
    """Precios spot diarios de la EIA (oficial [P], sin clave): se lee la tabla HTML pública «histórico diario» (filas = semanas, 5 columnas lun-vie)."""
    salida = {"fuente": "https://www.eia.gov/dnav/pet/hist/RBRTED.htm", "nivel": "P", "series": []}
    for id_, nombre, unidad, url, yahoo in URL_EIA_SPOT:
        html_ = descargar(url)
        puntos = []
        for m in re.finditer(r"<td class='B6'>(?:&nbsp;)*\s*(\d{4}) (\w{3})-\s*(\d{1,2}) to [^<]*</td>((?:\s*<td class='B3'>[^<]*</td>){5})", html_):
            try:
                ini = datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%Y %b %d")
            except ValueError:
                continue
            celdas = re.findall(r"<td class='B3'>([^<]*)</td>", m.group(4))
            for i, c in enumerate(celdas):
                c = c.strip()
                if c and c not in ("NA", "--"):
                    try:
                        puntos.append(((ini + timedelta(days=i)).strftime("%Y-%m-%d"), float(c)))
                    except ValueError:
                        pass
        puntos.sort()
        if len(puntos) < 10:
            raise ValueError(f"{id_}: tabla EIA con menos de 10 datos (¿cambió el formato?)")
        (f0, v0), (f1, v1) = puntos[-2], puntos[-1]
        ref = [p for p in puntos if p[0] <= (datetime.strptime(f1, "%Y-%m-%d") - timedelta(days=28)).strftime("%Y-%m-%d")]
        salida["series"].append({"id": id_, "nombre": nombre, "unidad": unidad, "valor": v1, "fecha": f1, "cambio_1d": round((v1 / v0 - 1) * 100, 2) if v0 else None,
                                 "cambio_1m": round((v1 / ref[-1][1] - 1) * 100, 1) if ref and ref[-1][1] else None, "url": url, "futuro_yahoo": yahoo})
    return salida



def _spot_fred():
    ids = ("DCOILBRENTEU", "DCOILWTICO", "DHHNGSP")
    salida = {"fuente": "FRED (copia de la EIA)", "fuente_usada": "FRED (copia de la EIA)", "via": "reserva", "nivel": "P", "series": []}
    desde = (datetime.now(timezone.utc) - timedelta(days=100)).strftime("%Y-%m-%d")
    for (id_, nombre, unidad, _, yahoo), codigo in zip(URL_EIA_SPOT, ids):
        texto = descargar(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={codigo}&cosd={desde}")
        puntos = sorted((x["observation_date"], float(x[codigo])) for x in csv.DictReader(io.StringIO(texto)) if x.get(codigo) not in (None, "", "."))
        if len(puntos) < 10:
            raise ValueError(f"{codigo}: menos de 10 datos")
        (f0, v0), (f1, v1) = puntos[-2:]
        ref = [p for p in puntos if p[0] <= (datetime.strptime(f1, "%Y-%m-%d") - timedelta(days=28)).strftime("%Y-%m-%d")]
        salida["series"].append({"id": id_, "nombre": nombre, "unidad": unidad, "valor": v1, "fecha": f1, "cambio_1d": round((v1 / v0 - 1) * 100, 2) if v0 else None, "cambio_1m": round((v1 / ref[-1][1] - 1) * 100, 1) if ref and ref[-1][1] else None, "url": f"https://fred.stlouisfed.org/series/{codigo}", "futuro_yahoo": yahoo, "via": "reserva", "fuente_usada": "FRED (copia de la EIA)"})
    return salida


def leer_ormuz():
    """Resume el archivo de leer_portwatch.py, que se ejecuta antes en el workflow."""
    import collections
    datos, ultima = leer_portwatch.leer_archivo()
    leer_portwatch.comprobar_vigencia(ultima, datetime.now(timezone.utc).date())
    filas = [(f["fecha"], f["total"], f["petroleros"]) for f in datos["serie"]]
    meses = collections.defaultdict(list)
    for fecha, total, petro in filas:
        if fecha >= "2026-01-01":
            meses[fecha[:7]].append((total, petro))
    mensual = {m: {"mes": m, "dias": len(v), "total": round(sum(x[0] for x in v) / len(v), 1),
                   "petroleros": round(sum(x[1] for x in v) / len(v), 1)} for m, v in meses.items()}
    inicio = filas[0][0]
    for mes in (PREVIO.get("ormuz") or {}).get("mensual", []):
        if mes["mes"] + "-01" < inicio:
            mensual[mes["mes"]] = mes  # conserva los meses que ya no están completos en la ventana diaria
    ultimos = filas[-7:]
    return {"fuente": leer_portwatch.PORTAL + "/", "nivel": "P", "ultimo": {"fecha": filas[-1][0], "total": filas[-1][1], "petroleros": filas[-1][2]},
            "media_7d": round(sum(x[1] for x in ultimos) / len(ultimos), 1), "mensual": [mensual[m] for m in sorted(mensual)], "leido": datos["leido"]}


def leer_liquidez():
    """M2 de EE. UU. (FRED, variación interanual) y M3 de la zona euro (BCE, variación anual) [P]."""
    global FRED_CAIDO
    m2 = {}
    try:
        with urllib.request.urlopen(urllib.request.Request("https://fred.stlouisfed.org/graph/fredgraph.csv?id=M2SL&cosd=2024-01-01", headers={"Accept": "*/*", "User-Agent": "cartera-joel/1.0 (uso personal)"}), timeout=15) as r:
            filas = list(csv.reader(io.StringIO(r.read().decode("utf-8"))))[1:]
        m2 = {f: float(v) for f, v in filas if v not in (".", "")}
    except Exception:
        FRED_CAIDO = True  # FRED no responde: se conserva el M2 anterior y se sigue con el M3 del BCE (antes todo el panel se quedaba parado)
    ult = max(m2) if m2 else ""
    ant = f"{int(ult[:4]) - 1}{ult[4:]}" if ult else ""
    peticion = urllib.request.Request("https://data-api.ecb.europa.eu/service/data/BSI/M.U2.Y.V.M30.X.I.U2.2300.Z01.A?lastNObservations=13&format=csvdata",
                                      headers={"Accept": "text/csv", "User-Agent": "cartera-joel/1.0 (uso personal)"})
    m3 = [(f["TIME_PERIOD"], float(f["OBS_VALUE"])) for f in csv.DictReader(io.StringIO(_bajar(peticion, 40).decode("utf-8")))]
    manual = json.loads(LIQUIDEZ_MANUAL.read_text(encoding="utf-8")) if LIQUIDEZ_MANUAL.exists() else {}
    us_previo = (PREVIO.get("liquidez") or {}).get("us") if isinstance(PREVIO, dict) else None
    if m2:
        us = {"serie": "M2 EE. UU.", "fecha": ult[:7], "valor_mil_m": round(m2[ult] / 1000, 2), "interanual": round((m2[ult] / m2[ant] - 1) * 100, 2) if ant in m2 else None}
    elif us_previo:
        us = us_previo  # [VERIFICAR] FRED no respondió: M2 de la lectura anterior
    else:
        raise TimeoutError("FRED no responde y no hay M2 anterior")
    return {"fuente": "FRED (M2SL) y BCE (BSI, M3)", "nivel": "P", "manual": manual,
            "us": us,
            "ea": {"serie": "M3 zona euro", "fecha": m3[-1][0], "interanual": round(m3[-1][1], 2), "hace_12m": round(m3[0][1], 2)}}


def _json_url(url, datos=None, cabeceras=None, t=40):
    # «Accept» no es opcional: FRED deja colgada la petición que no lo lleva (visto el 26-dic-2026)
    c = {"User-Agent": "cartera-joel/1.0 (uso personal)", "Accept": "*/*", **(cabeceras or {})}
    return _bajar(urllib.request.Request(url, data=datos, headers=c), t).decode("utf-8", "replace")


def _yoy_de_indices(serie):
    """serie = [(AAAA-MM, índice)] ordenada; devuelve (interanual último mes, interanual mes anterior, último mes)."""
    d = dict(serie)
    meses = sorted(d)

    def yoy(m):
        a = f"{int(m[:4]) - 1}{m[4:]}"
        return round((d[m] / d[a] - 1) * 100, 1) if a in d else None
    return yoy(meses[-1]), yoy(meses[-2]), meses[-1]


def _fred_serie(sid, desde):
    global FRED_CAIDO
    if FRED_CAIDO:
        raise TimeoutError("FRED no responde desde este equipo (omitido)")
    try:
        texto = _json_url(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={desde}", t=15)
    except Exception:
        FRED_CAIDO = True
        raise
    return [(f[:7], float(v)) for f, v in list(csv.reader(io.StringIO(texto)))[1:] if v not in (".", "")]


def leer_inflacion():
    """IPC interanual por país, solo de fuentes abiertas y sin clave [P]; si una falla se conserva su dato anterior."""
    previo = {p["id"]: p for p in PREVIO.get("inflacion", {}).get("paises", [])}
    meses_ons = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}
    desde = f"{datetime.now(timezone.utc).year - 2}-01-01"

    def eeuu():
        r = json.loads(_json_url("https://api.bls.gov/publicAPI/v2/timeseries/data/CUUR0000SA0?startyear=%d&endyear=%d" % (datetime.now(timezone.utc).year - 1, datetime.now(timezone.utc).year)))
        serie = sorted((f"{x['year']}-{x['period'][1:]}", float(x["value"])) for x in r["Results"]["series"][0]["data"] if x["period"].startswith("M") and x["period"] != "M13" and x["value"] != "-")
        return _yoy_de_indices(serie)

    def eeuu_pce():
        return _yoy_de_indices(_fred_serie("PCEPI", desde))

    def bce(geo):
        # El IPCA antiguo (ICP del BCE y prc_hicp_manr) quedó congelado en dic-2025 al pasar a ECOICOP 2; prc_hicp_minr trae la serie viva.
        def f():
            from indicadores import _eurostat, _ANT
            v = _eurostat("prc_hicp_minr", geo={"U2": "EA"}.get(geo, geo), coicop18="TOTAL", unit="RCH_A")
            return v[0], _ANT[0][0], v[1]
        return f

    def reino_unido():
        filas = list(csv.reader(io.StringIO(_json_url("https://www.ons.gov.uk/generator?format=csv&uri=/economy/inflationandpriceindices/timeseries/d7g7/mm23"))))
        v = [(f"{a.split()[0]}-{meses_ons[a.split()[1]]:02d}", float(b)) for a, b in filas if re.fullmatch(r"\d{4} [A-Z]{3}", a)]
        return v[-1][1], v[-2][1], v[-1][0]

    def canada():
        r = json.loads(_json_url("https://www150.statcan.gc.ca/t1/wds/rest/getDataFromVectorsAndLatestNPeriods", datos=json.dumps([{"vectorId": 41690973, "latestN": 14}]).encode(), cabeceras={"Content-Type": "application/json"}))
        return _yoy_de_indices([(p["refPer"][:7], float(p["value"])) for p in r[0]["object"]["vectorDataPoint"]])

    def brasil():
        r = json.loads(_json_url("https://apisidra.ibge.gov.br/values/t/1737/n1/all/v/2265/p/last%202"))
        pt = {"janeiro": 1, "fevereiro": 2, "março": 3, "abril": 4, "maio": 5, "junho": 6, "julho": 7, "agosto": 8, "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12}
        v = [(f"{x['D3N'].split()[1]}-{pt[x['D3N'].split()[0]]:02d}", float(x["V"])) for x in r[1:]]
        return v[-1][1], v[-2][1], v[-1][0]

    reservas_cpi = set()
    def bis_cpi(geo):
        def f():
            def primaria():
                texto = _json_url(f"https://stats.bis.org/api/v2/data/dataflow/BIS/WS_LONG_CPI/1.0/M.{geo}.628?lastNObservations=15&format=csv", t=20)
                serie = [(x["TIME_PERIOD"], float(x["OBS_VALUE"])) for x in csv.DictReader(io.StringIO(texto))]
                return _yoy_de_indices(serie)
            def reserva():
                serie = [(x["TIME_PERIOD"], float(x["OBS_VALUE"])) for x in vias_reserva.filas_bis("WS_LONG_CPI") if x.get("FREQ") == "M" and x.get("REF_AREA") == geo and x.get("UNIT_MEASURE") == "628" and x.get("OBS_VALUE") not in ("", ".", None)]
                resultado = _yoy_de_indices(sorted(serie)[-15:])
                if resultado[0] is None or resultado[1] is None:
                    raise ValueError("BIS sin índices suficientes para calcular la inflación")
                return resultado
            anterior = previo.get(geo.lower(), {}).get("fecha", "")
            resultado, usada = vias_reserva.elegir(f"inflacion {geo.lower()}", primaria, reserva, "BIS archivos completos", lambda d: d[2] >= anterior)
            if usada:
                reservas_cpi.add(geo.lower())
            return resultado
        return f

    fuentes = [
        ("us", "EE. UU.", "IPC (BLS, sin desestacionalizar)", "https://www.bls.gov/cpi/", eeuu),
        ("us_pce", "EE. UU.", "PCE (BEA vía FRED, desestacionalizado)", "https://fred.stlouisfed.org/series/PCEPI", eeuu_pce),
        ("ea", "Zona euro", "IPCA (Eurostat, ECOICOP 2)", "https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr", bce("U2")),
        ("es", "España", "IPCA (Eurostat, ECOICOP 2; el IPC del INE puede diferir)", "https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr", bce("ES")),
        ("uk", "Reino Unido", "IPC (ONS)", "https://www.ons.gov.uk/economy/inflationandpriceindices", reino_unido),
        ("ca", "Canadá", "IPC (Statistics Canada, tabla 18-10-0004)", "https://www150.statcan.gc.ca/", canada),
        ("br", "Brasil", "IPCA 12 meses (IBGE)", "https://sidra.ibge.gov.br/tabela/1737", brasil),
        ("jp", "Japón", "IPC (índice del BIS, interanual calculado) [S]", "https://data.bis.org/topics/CPI", bis_cpi("JP")),
        ("cn", "China", "IPC (índice del BIS, interanual calculado) [S]", "https://data.bis.org/topics/CPI", bis_cpi("CN")),
    ]
    paises, fallos = [], []
    for pid, pais, serie, url, f in fuentes:
        try:
            ia, ant, fecha = f()
            retraso = (datetime.now(timezone.utc).year - int(fecha[:4])) * 12 + datetime.now(timezone.utc).month - int(fecha[5:7])
            paises.append({"id": pid, "pais": pais, "serie": serie, "interanual": ia, "anterior": ant, "fecha": fecha, "retraso_meses": retraso, "fuente": url, "nivel": "S" if "[S]" in serie else "P"})
            if pid in reservas_cpi:
                paises[-1].update(via="reserva", fuente_usada="BIS archivos completos")
            if retraso > 3:
                fallos.append(f"inflacion {pid}: el último dato es de {fecha} ({retraso} meses de retraso); revisar la fuente")
        except Exception as e:
            if pid in ("jp", "cn"):
                fallos.append(fallo_con_previo(f"inflacion {pid}", e, [previo[pid]] if pid in previo else [], DIAS_MENSUAL))
            else:
                fallos.append(f"inflacion {pid}: {type(e).__name__}: {e}")
            if pid in previo:
                paises.append(previo[pid])
    if not paises:
        raise SinSeries("ninguna fuente de inflación respondió", fallos)
    return {"fuente": "BLS, Eurostat (zona euro y España), ONS, Statistics Canada, IBGE, BIS y FRED (PCE)", "nivel": "P", "paises": paises, "fallos": fallos}


_MESES_ES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def _ine_serie(cod, n=2):
    """Últimos n datos de una serie viva del INE (API Tempus, sin clave) [P]: [(periodo legible, valor, tipo de dato)], el más reciente al final."""
    r = json.loads(_json_url(f"https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{cod}?nult={n}&det=2", t=30))
    out = []
    for d in r["Data"]:
        if d.get("Valor") is None:
            continue
        p = d.get("NombrePeriodo", "")
        m = re.fullmatch(r"(\d{4})M(\d{1,2})", p) or re.fullmatch(r"(\d{4})T(\d)", p)
        if not m:
            raise ValueError(f"{cod}: periodo desconocido {p!r}")
        etiqueta = f"{_MESES_ES[int(m.group(2)) - 1]}-{m.group(1)}" if "M" in p else f"{m.group(2)}T-{m.group(1)}"
        tipo = {"Definitivo": "definitivo", "Provisional": "provisional", "Avance": "avance"}.get((d.get("TipoDato") or {}).get("Nombre"), (d.get("TipoDato") or {}).get("Nombre", "").lower())
        out.append((etiqueta, float(d["Valor"]), tipo))
    if not out:
        raise ValueError(f"{cod}: sin datos")
    return out


def leer_espana_ine():
    """España (INE, API Tempus, series vivas): IPC, PIB, paro EPA, precios de la vivienda y coste laboral [P]. Si una serie falla se conserva su dato anterior."""
    previo = {f["id"]: f for f in PREVIO.get("espana_ine", {}).get("filas", [])}
    web = "https://www.ine.es/jaxiT3/Datos.htm?t="
    filas, fallos = [], []

    def simple(id_, nombre, cod, unidad, enlace, n=2):
        def f():
            s = _ine_serie(cod, n)
            return {"valor": s[-1][1], "anterior": s[-2][1] if len(s) > 1 else None, "periodo": s[-1][0], "periodo_anterior": s[-2][0] if len(s) > 1 else None, "tipo_dato": s[-1][2], "unidad": unidad}
        return (id_, nombre, cod, enlace, f)

    def paro():
        # La tasa de paro no tiene serie viva localizada: se calcula como parados / activos (EPA387800 / EPA387794), ambos de la misma encuesta.
        pa, ac = _ine_serie("EPA387800", 2), _ine_serie("EPA387794", 2)
        if pa[-1][0] != ac[-1][0]:
            raise ValueError("parados y activos de periodos distintos")
        return {"valor": round(pa[-1][1] / ac[-1][1] * 100, 2), "anterior": round(pa[-2][1] / ac[-2][1] * 100, 2), "periodo": pa[-1][0], "periodo_anterior": pa[-2][0],
                "tipo_dato": pa[-1][2], "unidad": "% de la población activa", "calculado": True}

    fuentes = [
        simple("ipc", "IPC general, variación anual", "IPC290750", "% anual", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736176802"),
        simple("pib_vol_aa", "PIB, volumen, variación anual (desest.)", "CNTR6654", "% anual", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736164439"),
        simple("pib_vol_tt", "PIB, volumen, variación trimestral (desest.)", "CNTR6653", "% trimestral", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736164439"),
        simple("pib_corr", "PIB a precios corrientes (desest.)", "CNTR6597", "M€", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736164439"),
        ("paro", "Tasa de paro (EPA), calculada", "EPA387800 / EPA387794", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736176918", paro),
        simple("ipv", "Precio de la vivienda (IPV), variación anual", "IPV1376", "% anual", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736152838"),
        simple("coste_laboral", "Coste laboral total por trabajador (ETCL), variación anual", "ETCL14461", "% anual", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736177061"),
    ]
    for id_, nombre, cod, url, f in fuentes:
        try:
            d = f()
            filas.append({"id": id_, "nombre": nombre, "serie": cod, "fuente": url, "nivel": "P", **d})
        except Exception as e:
            fallos.append(f"espana_ine {id_}: {type(e).__name__}: {e}")
            if id_ in previo:
                filas.append(previo[id_])
    if not filas:
        raise SinSeries("el INE no devolvió ninguna serie", fallos)
    return {"fuente": "INE, API Tempus (servicios.ine.es/wstempus)", "nivel": "P", "filas": filas, "fallos": fallos,
            "nota": "Series vivas comprobadas el 3-nov-2026. «avance» y «provisional» pueden revisarse. Pendiente [VERIFICAR]: IPCA del INE (el IPCA de España ya sale de Eurostat en «inflacion») y salarios por convenio."}


URL_BDE_CSV = "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/"
_MESES_BDE = {"MAR": "1T", "JUN": "2T", "SEP": "3T", "DIC": "4T"}


def _bde_csv(nombre):
    """CSV del Banco de España (cabeceras de 6 filas, una columna por serie, fechas «JUN 2026», cifras en miles de euros) [P]: (códigos, descripciones, {fecha: [valores]})."""
    peticion = urllib.request.Request(URL_BDE_CSV + nombre, headers={"User-Agent": "cartera-joel/1.0 (uso personal)"})
    with urllib.request.urlopen(peticion, timeout=40) as r:
        datos = r.read()
    if datos[:2] == b"\x1f\x8b":
        datos = gzip.decompress(datos)
    filas = list(csv.reader(io.StringIO(datos.decode("latin-1"))))
    series = {}
    for f in filas[6:]:
        if f and re.fullmatch(r"[A-Z]{3} \d{4}", f[0]):
            series[f[0]] = f[1:]
    return filas[0][1:], filas[3][1:], series


def _periodo_bde(fecha):
    mes, anio = fecha.split()
    return f"{_MESES_BDE[mes]}-{anio}"


def leer_espana_deuda():
    """España: deuda de las Administraciones Públicas (protocolo de déficit excesivo, PDE) y de cada comunidad autónoma, trimestral (Banco de España, be1101 y be1309) [P]."""
    cod, des, ser = _bde_csv("be1309.csv")
    fechas = list(ser)
    if len(fechas) < 5:
        raise ValueError("be1309: menos de 5 trimestres")
    ult, ant, anio = fechas[-1], fechas[-2], fechas[-5]

    def v(fecha, j):
        x = ser[fecha][j]
        return float(x) / 1000 if x not in ("", "_") else None

    ccaa = []
    for j in range(1, len(cod)):
        nombre = des[j].split("CCAA. ", 1)[1].rsplit(". Deuda PDE", 1)[0]
        ccaa.append({"nombre": nombre, "deuda": v(ult, j), "anterior": v(ant, j), "hace_un_anio": v(anio, j)})
    ccaa.sort(key=lambda x: -(x["deuda"] or 0))
    total = {"deuda": v(ult, 0), "anterior": v(ant, 0), "hace_un_anio": v(anio, 0)}
    cod1, des1, ser1 = _bde_csv("be1101.csv")
    j_pde, j_pib = cod1.index("DTNPDE2010_P00000_PS_APU"), cod1.index("DTNSEC2010_PIBPM")
    f1 = [f for f in ser1 if ser1[f][j_pde] not in ("", "_")]
    u1, a1 = f1[-1], f1[-5]
    aapp = {"periodo": _periodo_bde(u1), "deuda": float(ser1[u1][j_pde]) / 1000, "hace_un_anio": float(ser1[a1][j_pde]) / 1000, "pib_4t": float(ser1[u1][j_pib]) / 1000}
    aapp["pct_pib"] = round(aapp["deuda"] / aapp["pib_4t"] * 100, 1)
    return {"fuente": "Banco de España, estadísticas de deuda PDE (be1101 y be1309)", "nivel": "P", "unidad": "M€", "periodo": _periodo_bde(ult), "periodo_anterior": _periodo_bde(ant), "periodo_hace_un_anio": _periodo_bde(anio),
            "aapp": aapp, "ccaa_total": total, "ccaa": ccaa,
            "url": "https://www.bde.es/webbe/es/estadisticas/temas/deuda-publica.html",
            "nota": "Deuda PDE = deuda bruta consolidada de la definición europea de déficit excesivo. El % del PIB usa el PIB de la serie del propio Banco de España (base 2016, puede diferir del INE actual [VERIFICAR]). No incluye entidades locales ni el Estado por separado en este CSV."}


def leer_espana_hipotecas():
    """España: hipotecas constituidas sobre viviendas (INE, estadística de Hipotecas, API Tempus sin clave) [P]. Importe medio = importe / número (calculado)."""
    web = "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736176993"
    n, im, ti = _ine_serie("HPT34618", 14), _ine_serie("HPT34565", 14), _ine_serie("HPT64408", 14)
    if n[-1][0] != im[-1][0]:
        raise ValueError("número e importe de periodos distintos")
    mn, mi = dict((p, v) for p, v, _ in n), dict((p, v) for p, v, _ in im)

    def medio(p):
        return round(mi[p] / mn[p], 1) if p in mn and p in mi and mn[p] else None   # miles de euros por hipoteca
    ult, ant = n[-1][0], n[-2][0]
    hace12 = n[-13][0] if len(n) >= 13 else None
    yoy = lambda d: round((d[ult] / d[hace12] - 1) * 100, 1) if hace12 and hace12 in d else None
    return {"fuente": "INE, Hipotecas (API Tempus: HPT34618 número, HPT34565 importe en miles de €, HPT64408 tipo medio)", "nivel": "P", "url": web,
            "periodo": ult, "tipo_dato": n[-1][2], "periodo_anterior": ant, "periodo_hace_12m": hace12,
            "numero": {"valor": n[-1][1], "anterior": n[-2][1], "hace_12m": mn.get(hace12), "interanual_pct": yoy(mn)},
            "importe_miles_eur": {"valor": im[-1][1], "anterior": im[-2][1], "hace_12m": mi.get(hace12), "interanual_pct": yoy(mi)},
            "importe_medio_miles_eur": {"valor": medio(ult), "anterior": medio(ant), "hace_12m": medio(hace12) if hace12 else None, "calculado": True},
            "tipo_interes_medio": {"valor": ti[-1][1], "anterior": ti[-2][1], "periodo": ti[-1][0], "unidad": "%"},
            "nota": "Hipotecas constituidas sobre viviendas, total nacional, base nueva. Datos provisionales (se revisan). El INE publica con ~2,5 meses de retraso."}


def leer_vivienda_eurostat():
    """Precios de la vivienda (Eurostat prc_hpi_q, variación anual, todos los tipos de vivienda) para zona euro y países grandes [P]."""
    geos = ["EA", "ES", "DE", "FR", "IT", "PT", "NL"]
    q = urllib.parse.urlencode({"geo": geos, "purchase": "TOTAL", "unit": "RCH_A", "lastTimePeriod": 5, "format": "JSON"}, doseq=True)
    j = json.loads(_json_url(f"https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hpi_q?{q}", t=40))
    ids, size = j["id"], j["size"]
    tiempos = {v: k for k, v in j["dimension"]["time"]["category"]["index"].items()}
    geo_idx = {v: k for k, v in j["dimension"]["geo"]["category"]["index"].items()}
    nt, ng = size[ids.index("time")], size[ids.index("geo")]
    vals = {int(k): v for k, v in j["value"].items()}
    nombres = {"EA": "Zona euro", "ES": "España", "DE": "Alemania", "FR": "Francia", "IT": "Italia", "PT": "Portugal", "NL": "Países Bajos"}
    paises = []
    for g in range(ng):
        serie = [(tiempos[t], vals[g * nt + t]) for t in range(nt) if (g * nt + t) in vals]
        if serie:
            paises.append({"id": geo_idx[g], "pais": nombres.get(geo_idx[g], geo_idx[g]), "periodo": serie[-1][0], "interanual": round(serie[-1][1], 1),
                           "anterior": round(serie[-2][1], 1) if len(serie) > 1 else None, "periodo_anterior": serie[-2][0] if len(serie) > 1 else None})
    if not paises:
        raise ValueError("sin datos")
    return {"fuente": "Eurostat, prc_hpi_q (índice de precios de la vivienda, variación anual)", "nivel": "P", "actualizado": j.get("updated", "")[:10],
            "url": "https://ec.europa.eu/eurostat/databrowser/view/prc_hpi_q", "paises": paises}


def _sgs(cod, n=2):
    """Últimos n datos de una serie del BCB (SGS, API abierta sin clave) [P]: [(fecha ISO, valor)]."""
    r = json.loads(_json_url(f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{cod}/dados/ultimos/{n}?formato=json", t=30))
    out = [(f"{x['data'][6:]}-{x['data'][3:5]}-{x['data'][:2]}", float(x["valor"])) for x in r if x.get("valor") not in (None, "")]
    if not out:
        raise ValueError(f"SGS {cod}: sin datos")
    return out


def leer_brasil():
    """Brasil (BCB): Selic, tipo de financiación inmobiliaria (SGS 20774 y 25499) y expectativas Focus (Olinda) [P]. Si una serie falla se conserva la anterior."""
    previo = {f["id"]: f for f in PREVIO.get("brasil", {}).get("filas", [])}
    filas, fallos = [], []
    web = "https://www.bcb.gov.br/estatisticas/"

    def sgs(id_, nombre, cod, unidad):
        def f():
            s = _sgs(cod, 3)
            return {"valor": s[-1][1], "anterior": s[-2][1] if len(s) > 1 else None, "fecha": s[-1][0], "fecha_anterior": s[-2][0] if len(s) > 1 else None, "unidad": unidad}
        return (id_, nombre, f"SGS {cod}", f)

    def focus(id_, nombre, entidad, indicador):
        def f():
            filtro = urllib.parse.quote(f"Indicador eq '{indicador}'")
            url = f"https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/{entidad}?$top=40&$filter={filtro}&$orderby=Data%20desc&$format=json"
            v = json.loads(_json_url(url, t=40))["value"]
            if not v:
                raise ValueError("sin datos")
            fecha = v[0]["Data"]
            anios = sorted((x["DataReferencia"] for x in v if x["Data"] == fecha and x.get("baseCalculo", 0) == 0))[:2]
            return {"fecha": fecha, "unidad": "% (mediana de la encuesta Focus)", "por_anio": {x["DataReferencia"]: x["Mediana"] for x in v if x["Data"] == fecha and x["DataReferencia"] in anios and x.get("baseCalculo", 0) == 0}}
        return (id_, nombre, entidad, f)

    fuentes = [
        sgs("selic", "Selic (meta, % anual)", 432, "% anual"),
        sgs("fin_inmob", "Financiación inmobiliaria, serie SGS 20774 [VERIFICAR definición exacta]", 20774, "% (tipo medio anual)"),
        sgs("fin_inmob_2", "Financiación inmobiliaria, serie SGS 25499 [VERIFICAR: valores ~0,9 sugieren morosidad, no tipo]", 25499, "%"),
        focus("focus_ipca", "Focus: IPCA esperado", "ExpectativasMercadoAnuais", "IPCA"),
        focus("focus_pib", "Focus: PIB esperado", "ExpectativasMercadoAnuais", "PIB Total"),
        focus("focus_cambio", "Focus: tipo de cambio esperado (BRL/USD)", "ExpectativasMercadoAnuais", "Câmbio"),
    ]
    for id_, nombre, cod, f in fuentes:
        try:
            filas.append({"id": id_, "nombre": nombre, "serie": cod, "fuente": web, "nivel": "P", **f()})
        except Exception as e:
            fallos.append(f"brasil {id_}: {type(e).__name__}: {e}")
            if id_ in previo:
                filas.append(previo[id_])
    try:
        s = json.loads(_json_url("https://olinda.bcb.gov.br/olinda/servico/Expectativas/versao/v1/odata/ExpectativasMercadoSelic?$top=200&$filter=baseCalculo%20eq%200&$orderby=Data%20desc&$format=json", t=40))["value"]
        fecha = s[0]["Data"]
        ult_reunion = {}   # última reunión del Copom de cada año = Selic esperada a fin de año
        for x in s:
            if x["Data"] == fecha:
                n, anio = x["Reuniao"][1:].split("/")
                if anio not in ult_reunion or int(n) > ult_reunion[anio][0]:
                    ult_reunion[anio] = (int(n), x["Mediana"])
        anios = sorted(ult_reunion)[:2]
        filas.append({"id": "focus_selic", "nombre": "Focus: Selic esperada (última reunión del Copom de cada año)", "serie": "ExpectativasMercadoSelic", "fuente": web, "nivel": "P", "fecha": fecha, "unidad": "% (mediana)",
                      "por_anio": {a: ult_reunion[a][1] for a in anios}})
    except Exception as e:
        fallos.append(f"brasil focus_selic: {type(e).__name__}: {e}")
        if "focus_selic" in previo:
            filas.append(previo["focus_selic"])
    if not filas:
        raise SinSeries("el BCB no devolvió ninguna serie", fallos)
    return {"fuente": "Banco Central do Brasil: SGS (api.bcb.gov.br) y Olinda/Focus", "nivel": "P", "filas": filas, "fallos": fallos,
            "nota": "Focus = expectativas de mercado [ESPECULACIÓN] (previsión de analistas, no dato). Los códigos 20774 y 25499 vienen del plan de datos; su definición exacta queda [VERIFICAR] en el catálogo del BCB."}


def _ultimo_cambio(serie):
    """serie = [(fecha ISO, valor)] ordenada; devuelve (valor actual, fecha del último cambio, valor anterior)."""
    serie = [(f, v) for f, v in serie if v is not None]
    actual = serie[-1][1]
    for i in range(len(serie) - 1, 0, -1):
        if abs(serie[i][1] - serie[i - 1][1]) > 1e-9:
            return actual, serie[i][0], serie[i - 1][1]
    return actual, None, None


def _pct(v):
    return f"{v:.2f}".replace(".", ",") + " %"


def leer_tipos():
    """Tipos oficiales al día de 5 bancos centrales con fuente abierta [P]; el resto sigue a mano en el radar (regulacion.json)."""
    hoy = datetime.now(timezone.utc)
    hoy_iso = hoy.strftime("%Y-%m-%d")
    d1y = (hoy - timedelta(days=500)).strftime("%Y-%m-%d")
    filas, fallos = [], []

    def anadir(jur, pais, banco, valor_txt, num, fecha_cambio, previo, leido, fuente, url):
        filas.append({"jur": jur, "pais": pais, "banco": banco, "valor": valor_txt, "num": num, "ultimo_cambio": fecha_cambio,
                      "cambio_pb": None if previo is None else round((num - previo) * 100), "dato_de": leido, "fuente": fuente, "url": url})

    try:    # Reserva Federal: rango objetivo, en el archivo del Banco de la Reserva Federal de Nueva York (primaria)
        r = sorted(json.loads(descargar(URL_NYFED.format(d1=d1y, d2=hoy_iso)))["refRates"], key=lambda x: x["effectiveDate"])
        n, f, pv = _ultimo_cambio([(x["effectiveDate"], x.get("targetRateTo")) for x in r])
        ult = r[-1]
        rango = f"{ult['targetRateFrom']:.2f}".replace(".", ",") + "–" + _pct(ult["targetRateTo"])
        anadir("eeuu", "EE. UU.", "Reserva Federal (rango objetivo)", rango, n, f, pv, ult["effectiveDate"],
               "Banco de la Reserva Federal de Nueva York (EFFR y rango objetivo)", "https://www.newyorkfed.org/markets/reference-rates/effr")
    except Exception as e:
        fallos.append(f"tipo Fed: {type(e).__name__}: {e}")
    try:    # BCE: tipo de la facilidad de depósito (primaria). La serie solo trae los días de cambio: «dato_de» = hoy (tipo vigente leído hoy), no la fecha del último cambio (esa va en ultimo_cambio)
        serie = sorted((x["TIME_PERIOD"], _num(x["OBS_VALUE"])) for x in csv.DictReader(io.StringIO(descargar(URL_BCE_TIPO.format(d1=d1y)))))
        n, f, pv = _ultimo_cambio(serie)
        anadir("ue", "Zona euro", "BCE (facilidad de depósito)", _pct(n), n, f, pv, hoy_iso, "BCE, data-api.ecb.europa.eu (FM, DFR)",
               "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html")
    except Exception as e:
        anteriores = [p for p in (PREVIO.get("tipos_vivos") or {}).get("paises", []) if p["jur"] == "ue"]
        fallos.append(fallo_con_previo("tipo BCE", e, anteriores, 7, campo="dato_de"))
        filas.extend(anteriores)
    try:    # Banco de Inglaterra: Bank Rate (primaria)
        meses = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        fmt = lambda t: f"{t.day:02d}/{meses[t.month - 1]}/{t.year}"
        serie = []
        for linea in descargar(URL_BOE_TIPO.format(d1=fmt(hoy - timedelta(days=500)), d2=fmt(hoy))).splitlines():
            partes = [x.strip() for x in linea.split(",")]
            if len(partes) == 2 and _num(partes[1]) is not None:
                serie.append((datetime.strptime(partes[0], "%d %b %Y").strftime("%Y-%m-%d"), _num(partes[1])))
        serie.sort()
        n, f, pv = _ultimo_cambio(serie)
        anadir("uk", "Reino Unido", "Banco de Inglaterra (Bank Rate)", _pct(n), n, f, pv, serie[-1][0],
               "Banco de Inglaterra, base de datos estadística (IUDBEDR)", "https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp")
    except Exception as e:
        fallos.append(f"tipo BoE: {type(e).__name__}: {e}")
    try:    # Brasil: meta de la Selic del Copom (SGS 432; la serie trae fechas futuras y se ignoran)
        filas_j = _json_reintentos(URL_BCB_TIPO.format(d1=(hoy - timedelta(days=500)).strftime("%d/%m/%Y"), d2=hoy.strftime("%d/%m/%Y")), URL_BCB_ULTIMOS)
        serie = sorted((datetime.strptime(x["data"], "%d/%m/%Y").strftime("%Y-%m-%d"), _num(x["valor"])) for x in filas_j)
        serie = [x for x in serie if x[0] <= hoy_iso]
        n, f, pv = _ultimo_cambio(serie)
        anadir("br", "Brasil", "Banco Central de Brasil (meta Selic)", _pct(n), n, f, pv, serie[-1][0], "Banco Central de Brasil, SGS 432",
               "https://www.bcb.gov.br/controleinflacao/historicotaxasjuros")
    except Exception as e:
        fallos.append(f"tipo Brasil: {type(e).__name__}: {e}")
    try:    # Canadá: tipo objetivo a un día (Valet API del Banco de Canadá)
        serie = sorted((x["d"], _num(x["V39079"]["v"])) for x in json.loads(descargar(URL_BOC_TIPO.format(d1=d1y)))["observations"])
        n, f, pv = _ultimo_cambio(serie)
        anadir("ca", "Canadá", "Banco de Canadá (tipo a un día)", _pct(n), n, f, pv, serie[-1][0], "Banco de Canadá, Valet API (V39079)",
               "https://www.bankofcanada.ca/core-functions/monetary-policy/key-interest-rate/")
    except Exception as e:
        fallos.append(f"tipo Canadá: {type(e).__name__}: {e}")
    for m in tipos_manuales():    # bancos centrales sin API abierta, leídos a mano con su fuente primaria
        if not any(f["jur"] == m["jur"] for f in filas):
            filas.append({k: m[k] for k in ("jur", "pais", "banco", "valor", "num", "ultimo_cambio", "cambio_pb", "dato_de", "fuente", "url")} | {"manual": True})
    if not filas:
        raise SinSeries("ningún tipo disponible", fallos)
    try:    # comparación con el radar: números del texto «valor» de la celda de política monetaria
        radar = json.loads((SALIDA.parent / "regulacion.json").read_text(encoding="utf-8"))
        valores = {c["jur"]: c.get("valor") for c in radar["celdas"] if c.get("tema") == "politica"}
    except Exception:
        valores = {}
    for fila in filas:
        v = valores.get(fila["jur"])
        fila["radar"] = v
        if v is None:
            fila["coincide_radar"] = None
            continue
        numeros = [float(x.replace(",", ".")) for x in re.findall(r"\d+,\d+|\d+", v)]
        fila["coincide_radar"] = any(abs(fila["num"] - x) < 0.006 for x in numeros)
    return {"fuente": "Bancos centrales (ver cada fila)", "nivel": "P", "paises": filas, "fallos": fallos,
            "nota": "Valores leídos de la fuente oficial de cada banco. «Último cambio» es la fecha en que cambió el valor en la serie, no la de la reunión."}


def _num(x):
    try:
        return float(x)
    except Exception:
        return None


def leer_bonos():
    """Rendimientos de bonos y letras por plazo (3M a 30A) de fuentes oficiales abiertas. Sin IA."""
    out, fallos = [], []
    previo = PREVIO.get("bonos") or {}

    def anade(pais, nombre, nivel, fuente, plazos, prev, fecha, hist10=None, url=None):
        out.append({"id": pais, "nombre": nombre, "nivel": nivel, "fuente": fuente, "fecha": fecha, "plazos": plazos,
                    "prev": prev, "hist10": hist10 or [], "url": url})

    def probar(nombre, f):
        try:
            f()
        except Exception as e:
            if nombre == "Zona euro":
                anteriores = [p for p in previo.get("paises", []) if p["id"] == "EUR"]
                fallos.append(fallo_con_previo(nombre, e, anteriores, 7))
            else:
                fallos.append(f"{nombre}: {type(e).__name__}: {e}")

    def eeuu():
        filas = sorted(csv.DictReader(io.StringIO(descargar(URL_UST))), key=lambda r: datetime.strptime(r["Date"], "%m/%d/%Y"))
        col = {"3M": "3 Mo", "6M": "6 Mo", "1A": "1 Yr", "2A": "2 Yr", "5A": "5 Yr", "10A": "10 Yr", "30A": "30 Yr"}
        f1, f0 = filas[-1], filas[-2]
        anade("USA", "EE. UU.", "P", "Tesoro de EE. UU., curva diaria de rendimientos (bonos del Tesoro a vencimiento constante)",
              {k: _num(f1[v]) for k, v in col.items()}, {k: _num(f0[v]) for k, v in col.items()},
              datetime.strptime(f1["Date"], "%m/%d/%Y").strftime("%Y-%m-%d"),
              [[datetime.strptime(r["Date"], "%m/%d/%Y").strftime("%Y-%m-%d"), _num(r["10 Yr"])] for r in filas[-22:]],
              "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve")

    def japon():
        lineas = filas_jgb()
        cab = ["1A", "2A", "3A", "4A", "5A", "6A", "7A", "8A", "9A", "10A", "15A", "20A", "25A", "30A", "40A"]

        def fila(l):
            c = l.split(",")
            y, m, d = c[0].split("/")
            return f"{y}-{int(m):02d}-{int(d):02d}", {k: _num(v) for k, v in zip(cab, c[1:])}

        (f1, v1), (_, v0) = fila(lineas[-1]), fila(lineas[-2])
        keep = ("1A", "2A", "3A", "5A", "10A", "20A", "30A")
        anade("JPN", "Japón", "P", "Ministerio de Finanzas de Japón, rendimientos de JGB (bonos del Estado) por plazo",
              {k: v1[k] for k in keep}, {k: v0[k] for k in keep}, f1, [[fila(l)[0], fila(l)[1]["10A"]] for l in lineas[-22:]],
              "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm")

    def zona_euro():
        pl = {"3M": "3M", "1A": "1Y", "2A": "2Y", "5A": "5Y", "10A": "10Y", "30A": "30Y"}
        v1, v0, fecha, hist = {}, {}, None, []
        for k, p in pl.items():
            j = json.loads(descargar(URL_BCE_YC.format(p=p, n=22 if k == "10A" else 2)))
            obs = list(j["dataSets"][0]["series"].values())[0]["observations"]
            fechas = [x["id"] for x in j["structure"]["dimensions"]["observation"][0]["values"]]
            idx = sorted(obs, key=int)
            v1[k] = round(obs[idx[-1]][0], 3)
            v0[k] = round(obs[idx[-2]][0], 3)
            if k == "10A":
                fecha = fechas[int(idx[-1])]
                hist = [[fechas[int(i)], round(obs[i][0], 3)] for i in idx]
        anade("EUR", "Zona euro (AAA)", "P", "BCE, curva de rendimientos de la zona euro (emisores con calificación AAA; no es la de un país)",
              v1, v0, fecha, hist, "https://data.ecb.europa.eu/data/datasets/YC")

    def espana():
        j = json.loads(descargar(URL_BDE.format(s=",".join(BDE_SERIES))))
        v1, v0, hist, fecha = {}, {}, [], None
        for ser in j:
            k = BDE_SERIES[ser["serie"]]
            v1[k], v0[k] = ser["valores"][0], ser["valores"][1]
            if k == "10A":
                fecha = ser["fechas"][0][:10]
                hist = [[f[:10], v] for f, v in zip(ser["fechas"][:22], ser["valores"][:22])][::-1]
        fuente = "Banco de España, tipos de interés del mercado secundario de deuda del Estado (letras y bonos y obligaciones, operaciones simples al contado)"
        try:    # 30 años: el Banco de España no lo publica; se usa la última subasta del Tesoro (BOE), que NO es secundario
            m30 = json.loads(BONOS_MANUAL.read_text(encoding="utf-8"))["espana_30a"]
            v1["30A"] = m30["rendimiento"]
            fuente += ". 30A = subasta del Tesoro del %s (no secundario): %s" % (m30["fecha"], m30["fuente"])
        except Exception:
            pass
        anade("ESP", "España", "P", fuente, v1, v0, fecha, hist, "https://www.bde.es/webbe/es/estadisticas/temas/mercados-financieros.html")

    def reino_unido():
        v1, v0, fecha = {}, {}, None
        hoy = datetime.now(timezone.utc)
        for cod, k in BOE_PAR.items():
            url = ("https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=%s&Dateto=%s&SeriesCodes=%s&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N"
                   % ((hoy - timedelta(days=45)).strftime("%d/%b/%Y"), hoy.strftime("%d/%b/%Y"), cod))
            lineas = [l for l in descargar(url).splitlines()[1:] if l.strip()]
            if len(lineas) < 2:
                raise ValueError(f"Banco de Inglaterra {cod}: menos de 2 observaciones en 45 días")
            f, v = lineas[-1].split(",")
            v1[k] = round(float(v), 3)
            v0[k] = round(float(lineas[-2].split(",")[1]), 3)
            fecha = datetime.strptime(f, "%d %b %Y").strftime("%Y-%m-%d")
        anade("GBR", "Reino Unido", "P", "Banco de Inglaterra, rendimiento nominal «par» de los gilts (series IUDSNPY, IUDMNPY, IUDLNPY)",
              v1, v0, fecha, [], "https://www.bankofengland.co.uk/statistics/yield-curves")

    def francia():
        m = json.loads(BONOS_MANUAL.read_text(encoding="utf-8"))["francia"]
        serie = m["serie10"]
        plazos, fuente = {"10A": serie[-1][1]}, m["fuente"]
        sub = m.get("subastas")
        if sub:     # 3A, 5A y 30A: la AFT no da curva diaria; se usa la última subasta de la OAT más cercana (no secundario)
            for k in ("3A", "5A", "30A"):
                plazos[k] = sub["plazos"][k]["valor"]
            fuente += ". 3A, 5A y 30A = última subasta de la OAT más cercana (%s; no secundario): %s" % (
                ", ".join("%s %s" % (k, sub["plazos"][k]["fecha"]) for k in ("3A", "5A", "30A")), sub["fuente"])
        anade("FRA", m["nombre"], m["nivel"], fuente, plazos, {"10A": serie[-2][1]}, serie[-1][0], serie, m["url"])

    def alemania():    # D02: Bundesbank, curva Svensson (estimada, no un bono concreto); días sin dato vienen como "."
        desde = (datetime.now(timezone.utc) - timedelta(days=45)).strftime("%Y-%m-%d")
        v1, v0, hist, fecha = {}, {}, [], None
        for k, cod in BUNDESBANK_PLAZOS.items():
            filas = []
            for linea in descargar(URL_BUNDESBANK.format(p=cod, desde=desde), "text/csv").splitlines():
                c = linea.split(";")
                if len(c) > 17 and c[16][:2] == "20":
                    try:
                        filas.append((c[16], float(c[17])))
                    except ValueError:
                        pass
            filas.sort()
            v1[k], v0[k] = filas[-1][1], filas[-2][1]
            if k == "10A":
                fecha, hist = filas[-1][0], [[f, v] for f, v in filas[-22:]]
        anade("DEU", "Alemania", "P", "Bundesbank, curva de rendimientos (método Svensson) de bonos federales cotizados, plazo residual; es una curva estimada, no el rendimiento de un bono concreto", v1, v0, fecha, hist, "https://www.bundesbank.de/en/statistics/money-and-capital-markets/interest-rates-and-yields/term-structure-of-interest-rates")

    def china():       # ChinaBond no tiene API abierta: la curva se lee en el navegador y se pega en bonos-manual.json
        m = json.loads(BONOS_MANUAL.read_text(encoding="utf-8"))["china"]
        anade("CHN", m["nombre"], m["nivel"], m["fuente"], m["plazos"], {}, m["fecha"], [], m["url"])

    def italia():      # solo el 30 años (emisión sindicada del MEF); el resto de plazos de Italia no tiene fuente abierta diaria
        m = json.loads(BONOS_MANUAL.read_text(encoding="utf-8"))["italia_30a"]
        anade("ITA", "Italia", "P", "MEF (Tesoro). 30A = " + m["fuente"], {"30A": m["rendimiento"]}, {}, m["fecha"], [], m["url"])

    for nombre, f in (("EE. UU.", eeuu), ("Japón", japon), ("Zona euro", zona_euro), ("España", espana), ("Reino Unido", reino_unido), ("Francia", francia), ("Alemania", alemania), ("China", china), ("Italia", italia)):
        probar(nombre, f)
    mensual = {}
    for c, n in (("DE", "Alemania"), ("ES", "España"), ("FR", "Francia"), ("IT", "Italia")):
        try:
            j = json.loads(descargar(URL_BCE_IRS.format(c=c)))
            obs = list(j["dataSets"][0]["series"].values())[0]["observations"]
            fechas = [x["id"] for x in j["structure"]["dimensions"]["observation"][0]["values"]]
            idx = sorted(obs, key=int)
            mensual[c] = {"nombre": n, "mes": fechas[int(idx[-1])], "valor": round(obs[idx[-1]][0], 3),
                          "mes_ant": fechas[int(idx[-2])], "valor_ant": round(obs[idx[-2]][0], 3)}
        except Exception as e:
            anterior = (previo.get("mensual10") or {}).get(c)
            fallos.append(fallo_con_previo(f"BCE mensual {c}", e, [anterior] if anterior else [], DIAS_MENSUAL, campo="mes"))
            if anterior:
                mensual[c] = anterior
    paises = {p["id"]: p for p in out}
    for p in previo.get("paises", []):             # si una fuente falla, se conserva el dato anterior (con su fecha)
        if p["id"] not in paises:
            out.append(p)
    return {"paises": out, "mensual10": mensual, "fallos": fallos,
            "nota_mensual": "Rendimiento medio mensual del bono a 10 años que usa el BCE para los criterios de convergencia: sirve para comparar países euro entre sí (Alemania, España, Francia, Italia), con ~1 mes de retraso."}


def leer_deuda():
    """Deuda pública por país: FMI (archivo manual, la API da 403 a curl) + rendimiento a 10 años de fuentes oficiales abiertas."""
    base = json.loads(FMI.read_text(encoding="utf-8"))
    rend = {}
    fallos = []

    def probar(pais, funcion):
        try:
            rend[pais] = funcion()
        except Exception as e:
            if pais == "EUR":
                anterior = ((PREVIO.get("deuda") or {}).get("rendimientos") or {}).get(pais)
                fallos.append(fallo_con_previo(pais, e, [anterior] if anterior else [], 7))
                if anterior:
                    rend[pais] = anterior
            else:
                fallos.append(f"{pais}: {type(e).__name__}: {e}")

    def ust():
        filas = list(csv.DictReader(io.StringIO(descargar(URL_UST))))
        f = max(filas, key=lambda r: datetime.strptime(r["Date"], "%m/%d/%Y"))
        return {"valor": float(f["10 Yr"]), "fecha": datetime.strptime(f["Date"], "%m/%d/%Y").strftime("%Y-%m-%d"), "nivel": "P",
                "fuente": "Tesoro de EE. UU., curva diaria de rendimientos (bonos a 10 años)"}

    def jgb():
        lineas = filas_jgb(1)
        celdas = lineas[-1].split(",")
        y, m, d = celdas[0].split("/")
        return {"valor": float(celdas[10]), "fecha": f"{y}-{int(m):02d}-{int(d):02d}", "nivel": "P",
                "fuente": "Ministerio de Finanzas de Japón, rendimientos de JGB a 10 años"}

    def bce():
        j = json.loads(descargar(URL_BCE))
        obs = list(j["dataSets"][0]["series"].values())[0]["observations"]
        fechas = j["structure"]["dimensions"]["observation"][0]["values"]
        k = max(obs, key=int)
        return {"valor": round(obs[k][0], 2), "fecha": fechas[int(k)]["id"], "nivel": "P",
                "fuente": "BCE, curva de rendimientos de la zona euro (emisores AAA, 10 años); no es solo Alemania"}

    def boe():
        hoy = datetime.now(timezone.utc)
        f = lambda t: t.strftime("%d/%b/%Y")
        url = URL_BOE.format(d1=f(hoy - timedelta(days=14)), d2=f(hoy))
        lineas = [l for l in descargar(url).splitlines()[1:] if l.strip()]
        fecha, v = lineas[-1].split(",")
        return {"valor": round(float(v), 2), "fecha": datetime.strptime(fecha, "%d %b %Y").strftime("%Y-%m-%d"), "nivel": "P",
                "fuente": "Banco de Inglaterra, serie IUDMNZC («Yield from British Government Securities - 10 year Nominal Zero Coupon»): rendimiento cupón cero, no «par»; la versión par (IUDMNPY) da 5,37 % el 19-oct, así que no es comparable con otros bonos a 10 años"}

    probar("USA", ust)
    probar("JPN", jgb)
    probar("EUR", bce)
    probar("GBR", boe)
    base["rendimientos"] = rend
    base["fallos"] = fallos
    return base


PREVIO = {}


def leer_indicadores():
    """Indicadores económicos y sociales por país (C59): Eurostat, Banco Mundial y FMI; ver scripts/indicadores.py."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from indicadores import leer_indicadores as _leer
    return _leer(PREVIO.get("indicadores"))


def _nuevo(nombre, clave):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import paneles_nuevos
    return getattr(paneles_nuevos, nombre)(PREVIO.get(clave))


def leer_electricidad():
    """C110: electricidad (OMIE, REE PVPC, Eurostat); ver scripts/paneles_nuevos.py."""
    return _nuevo("leer_electricidad", "energia_precios")


def leer_alimentos():
    """C112: alimentos (FAO, FRED, Yahoo); ver scripts/paneles_nuevos.py."""
    return _nuevo("leer_alimentos", "alimentos")


def leer_chips():
    """C113: chips (FRED, Yahoo); ver scripts/paneles_nuevos.py."""
    return _nuevo("leer_chips", "chips")


def _fred_csv(sid, dias):
    """Serie diaria/semanal de FRED (fredgraph.csv, sin clave, certificados verificados) como [(AAAA-MM-DD, valor)]. Respeta FRED_CAIDO."""
    if FRED_CAIDO:
        raise TimeoutError("FRED no responde desde este equipo (omitido)")
    desde = (datetime.now(timezone.utc) - timedelta(days=dias)).strftime("%Y-%m-%d")
    try:
        texto = _json_url(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={desde}", t=15)
    except Exception:
        globals()["FRED_CAIDO"] = True
        raise
    v = []
    for f in list(csv.reader(io.StringIO(texto)))[1:]:
        if len(f) > 1 and f[1] not in (".", ""):
            v.append((f[0], float(f[1])))
    if len(v) < 5:
        raise ValueError(f"{sid}: pocas observaciones")
    return v


SPREADS = (("hy", "Alto rendimiento (high yield, bonos con nota baja)", "BAMLH0A0HYM2"), ("ig", "Grado de inversión (IG, empresas sólidas)", "BAMLC0A0CM"),
           ("bbb", "Grado de inversión, escalón BBB (el más bajo)", "BAMLC0A4CBBB"), ("ccc", "CCC o inferior (la cola más débil)", "BAMLH0A3HYC"))


def leer_spreads():
    """Spreads de crédito ICE BofA (OAS, en puntos porcentuales sobre el Tesoro) vía FRED [P]. Valor, fecha, hace 1 mes, máximo y mínimo de 12 meses. Solo valor y fecha: licencia ICE [VERIFICAR]."""
    salida = {"fuente": "https://fred.stlouisfed.org/", "fuente_nombre": "ICE BofA vía FRED (Reserva Federal de St. Louis)", "nivel": "P", "series": [], "fallos": [],
              "umbral_hy": 5.0, "licencia": "[VERIFICAR] redistribución de datos ICE: se muestran solo valor y fecha con enlace a FRED"}
    for sid, nombre, codigo in SPREADS:
        try:
            v = _fred_csv(codigo, 380)
            f, x = v[-1]
            lim = (datetime.strptime(f, "%Y-%m-%d") - timedelta(days=30)).strftime("%Y-%m-%d")
            ant = [p for p in v if p[0] <= lim]
            a12 = [p for p in v if p[0] >= (datetime.strptime(f, "%Y-%m-%d") - timedelta(days=365)).strftime("%Y-%m-%d")]
            mx = max(a12, key=lambda p: p[1])
            mn = min(a12, key=lambda p: p[1])
            salida["series"].append({"id": sid, "nombre": nombre, "pais": "EE. UU.", "unidad": "%", "clave": "FRED " + codigo, "enlace": f"https://fred.stlouisfed.org/series/{codigo}",
                                     "valor": x, "fecha": f, "hace_1m": ant[-1][1] if ant else None, "fecha_1m": ant[-1][0] if ant else None,
                                     "max_12m": mx[1], "fecha_max_12m": mx[0], "min_12m": mn[1], "serie": [round(p[1], 2) for p in v[-260:][::5]]})
        except Exception as e:
            salida["fallos"].append(f"spreads {sid}: {type(e).__name__}: {e}")
    if not salida["series"]:
        raise SinSeries("ningún spread disponible", salida["fallos"])
    return salida


def leer_estres():
    """Condiciones financieras de EE. UU.: NFCI (Fed de Chicago) y STLFSI4 (Fed de St. Louis), semanales, vía FRED [P]. Positivo = más estrés que la media."""
    salida = {"fuente": "https://fred.stlouisfed.org/", "fuente_nombre": "Reserva Federal de Chicago y de St. Louis vía FRED", "nivel": "P", "series": [], "fallos": []}
    for sid, nombre, codigo in (("nfci", "Índice de condiciones financieras (NFCI, Fed de Chicago)", "NFCI"), ("stlfsi", "Índice de estrés financiero (STLFSI4, Fed de St. Louis)", "STLFSI4")):
        try:
            v = _fred_csv(codigo, 400)
            f, x = v[-1]
            lim = (datetime.strptime(f, "%Y-%m-%d") - timedelta(days=30)).strftime("%Y-%m-%d")
            ant = [p for p in v if p[0] <= lim]
            salida["series"].append({"id": sid, "nombre": nombre, "pais": "EE. UU.", "unidad": "índice (0 = media)", "clave": "FRED " + codigo, "enlace": f"https://fred.stlouisfed.org/series/{codigo}",
                                     "valor": x, "fecha": f, "hace_1m": ant[-1][1] if ant else None, "fecha_1m": ant[-1][0] if ant else None,
                                     "aviso": x > 0, "max_12m": max(p[1] for p in v[-52:]), "serie": [p[1] for p in v[-52:][::4]]})
        except Exception as e:
            salida["fallos"].append(f"estrés {sid}: {type(e).__name__}: {e}")
    if not salida["series"]:
        raise SinSeries("ningún índice de estrés disponible", salida["fallos"])
    return salida


def leer_bis_deuda():
    """Crédito privado sobre PIB (BIS, WS_TC) y servicio de la deuda (BIS, WS_DSR) [P]; API SDMX abierta de stats.bis.org. Último trimestre y hace 4 trimestres."""
    salida = {"fuente": "https://data.bis.org/", "fuente_nombre": "Banco de Pagos Internacionales (BIS)", "nivel": "P", "series": [], "fallos": []}
    paises = {"ES": "España", "XM": "Zona euro", "US": "EE. UU.", "DE": "Alemania", "FR": "Francia", "CN": "China"}
    sect = {"P": "total sector privado", "H": "hogares", "N": "empresas no financieras"}
    previas = (PREVIO.get("bis_deuda") or {}).get("series", [])
    conservadas = []

    def pedir(ruta, pedazo):
        texto = _json_url(f"https://stats.bis.org/api/v2/data/dataflow/BIS/{ruta}/{pedazo}?lastNObservations=5&format=csv", t=40)
        por = {}
        for f in csv.DictReader(io.StringIO(texto)):
            if f.get("OBS_VALUE"):
                por.setdefault(f["BORROWERS_CTY"] + "|" + (f.get("TC_BORROWERS") or f.get("DSR_BORROWERS")), []).append((f["TIME_PERIOD"], float(f["OBS_VALUE"])))
        return por
    def pedir_reserva(tema):
        por = {}
        for f in vias_reserva.filas_bis("WS_TC" if tema == "tc" else "WS_DSR"):
            pais = f.get("BORROWERS_CTY")
            sector = f.get("TC_BORROWERS") if tema == "tc" else f.get("DSR_BORROWERS")
            if f.get("FREQ") != "Q" or not f.get("OBS_VALUE") or f.get("OBS_VALUE") == ".":
                continue
            if tema == "tc":
                if pais not in ("ES", "XM", "US") or sector not in ("P", "H", "N") or any(f.get(k) != v for k, v in (("TC_LENDERS", "A"), ("VALUATION", "M"), ("UNIT_TYPE", "770"), ("TC_ADJUST", "A"))):
                    continue
            elif pais not in ("ES", "XM", "US", "DE", "FR", "CN") or sector != "P":
                continue
            k = pais + "|" + sector
            por.setdefault(k, []).append((f["TIME_PERIOD"], float(f["OBS_VALUE"])))
        return {k: sorted(v)[-5:] for k, v in por.items() if len(v) >= 2}

    for ruta, clave, tema, unidad, nombre in (("WS_TC/2.0", "Q.ES+XM+US.P+H+N.A.M.770.A", "tc", "% del PIB", "Crédito al sector privado no financiero"),
                                               ("WS_DSR/1.0", "Q.ES+XM+US+DE+FR+CN.P", "dsr", "% de la renta", "Servicio de la deuda (intereses + amortización)")):
        try:
            def primaria():
                datos = pedir(ruta, clave)
                if not any(len(v) >= 2 for v in datos.values()):
                    raise ValueError("la respuesta no contiene series BIS utilizables")
                return datos
            def vigente(datos):
                fechas = {f"{tema}_{k.split('|')[0].lower()}_{k.split('|')[1].lower()}": max(v)[0].replace("-Q", "-T") for k, v in datos.items() if v}
                return bool(datos) and all(fechas.get(x["id"], "") >= x.get("fecha", "") for x in previas if x["tema"] == tema)
            por, usada = vias_reserva.elegir(f"BIS {tema}", primaria, lambda: pedir_reserva(tema), "BIS archivos completos", vigente)
            for k, v in sorted(por.items()):
                pa, se = k.split("|")
                v.sort()
                if len(v) < 2:
                    continue
                f = v[-1][0].replace("-Q", "-T")
                salida["series"].append({"id": f"{tema}_{pa.lower()}_{se.lower()}", "tema": tema, "nombre": f"{nombre}: {sect.get(se, se)}", "pais": paises.get(pa, pa), "sector": sect.get(se, se),
                                         "unidad": unidad, "clave": f"BIS {ruta} {pa}.{se}", "valor": v[-1][1], "fecha": f, "anterior": v[-2][1],
                                         "hace_4t": v[0][1] if len(v) == 5 else None, "serie": [p[1] for p in v]})
                if usada:
                    salida["series"][-1].update(via="reserva", fuente_usada="BIS archivos completos")
            if not any(s["tema"] == tema for s in salida["series"]):
                raise ValueError("la respuesta no contiene series BIS utilizables")
        except Exception as e:
            anteriores = [s for s in previas if s["tema"] == tema]
            salida["fallos"].append(fallo_con_previo(f"BIS {tema}", e, anteriores, DIAS_TRIMESTRAL))
            ids = {s["id"] for s in salida["series"]}
            conservadas.extend(s for s in anteriores if s["id"] not in ids)
    if not salida["series"]:
        raise SinSeries("BIS sin series", salida["fallos"])
    salida["series"].extend(conservadas)
    return salida


def leer_banca():
    """Solvencia y morosidad de los bancos españoles (BCE, dataset SUP, supervisión bancaria) [P]; trimestral, últimos 5 puntos. Códigos confirmados leyendo cada serie (título del BCE)."""
    salida = {"fuente": "https://data.ecb.europa.eu/", "fuente_nombre": "BCE, supervisión bancaria (SUP)", "nivel": "P", "series": [], "fallos": []}
    por_id = {s["id"]: [s] for s in (PREVIO.get("banca") or {}).get("series", [])}
    conservadas = []
    defs = (("npl", "I7000", "Morosidad (NPL): préstamos dudosos / préstamos", "%", False), ("cet1", "I4008", "Capital de máxima calidad (CET1)", "% de activos ponderados", True),
            ("lcr", "I3017", "Ratio de cobertura de liquidez (LCR, mínimo 100 %)", "%", True), ("nsfr", "I3214", "Ratio de financiación estable (NSFR, mínimo 100 %)", "%", True))
    for sid, cod, nombre, unidad, _ in defs:
        for grupo, etiqueta in (("ALL", "todas las entidades supervisadas"), ("SII", "entidades significativas")):
            clave = f"Q.ES.W0._Z.{cod}._T.{grupo}._Z._Z._Z.PCT.C"
            try:
                texto = _json_url(f"https://data-api.ecb.europa.eu/service/data/SUP/{clave}?lastNObservations=5&format=csvdata", cabeceras={"Accept": "text/csv"}, t=40)
                filas = [f for f in csv.DictReader(io.StringIO(texto)) if f.get("OBS_VALUE")]
                v = sorted((f["TIME_PERIOD"], float(f["OBS_VALUE"])) for f in filas)
                if len(v) < 2:
                    raise ValueError("pocas observaciones")
                titulo = filas[-1].get("TITLE", "")
                if cod == "I4008" and "CET1" not in titulo or cod == "I3017" and "Liquidity coverage" not in titulo or cod == "I3214" and "Net stable" not in titulo or cod == "I7000" and "Non-performing" not in titulo:
                    raise ValueError("el título de la serie no coincide: " + titulo[:60])
                salida["series"].append({"id": f"{sid}_{grupo.lower()}", "tema": sid, "nombre": nombre, "pais": "España", "grupo": etiqueta, "unidad": unidad, "clave": "BCE SUP " + clave,
                                         "enlace": f"https://data.ecb.europa.eu/data/datasets/SUP/SUP.{clave}", "valor": v[-1][1], "fecha": v[-1][0].replace("-Q", "-T"), "anterior": v[-2][1],
                                         "hace_4t": v[0][1] if len(v) == 5 else None, "serie": [p[1] for p in v]})
            except Exception as e:
                anterior = por_id.get(f"{sid}_{grupo.lower()}", [])
                salida["fallos"].append(fallo_con_previo(f"banca {sid} {grupo}", e, anterior, DIAS_TRIMESTRAL))
                conservadas.extend(anterior)
    if not salida["series"]:
        raise SinSeries("BCE SUP sin series", salida["fallos"])
    salida["series"].extend(conservadas)
    return salida


DEPEG = (("tether", "USDT", "Tether (USDT)", "https://tether.io/"), ("usd-coin", "USDC", "Circle (USDC)", "https://www.circle.com/transparency"),
         ("ripple-usd", "RLUSD", "Ripple (RLUSD)", "https://ripple.com/products/stablecoin/"), ("usds", "USDS", "Sky (USDS)", "https://sky.money/"),
         ("ethena-usde", "USDe", "Ethena (USDe)", "https://app.ethena.fi/dashboards/transparency"))


def leer_depeg():
    """Precio diario de stablecoins frente a 1 $ y desviación máxima de 30 días (DefiLlama /stablecoinprices, agregador, nivel S). Enlaces a las páginas del emisor: no se leen ni se afirma nada de ellas."""
    salida = {"fuente": "https://defillama.com/stablecoins", "fuente_nombre": "DefiLlama (agregador, sin clave)", "nivel": "S", "series": [], "fallos": [], "umbral_aviso": 0.5}
    datos = json.loads(_json_url("https://stablecoins.llama.fi/stablecoinprices", t=90))
    datos = [d for d in datos if d.get("date")]
    datos.sort(key=lambda d: d["date"])
    ult = datos[-1]["date"]
    ventana = [d for d in datos if d["date"] >= ult - 30 * 86400]
    for gid, simb, nombre, enlace in DEPEG:
        pts = [(d["date"], d["prices"][gid]) for d in ventana if d.get("prices", {}).get(gid) is not None]
        if len(pts) < 5:
            salida["fallos"].append(f"depeg {simb}: pocos precios en 30 días")
            continue
        dev = [(t, (p - 1) * 100) for t, p in pts]
        tm, mx = max(dev, key=lambda x: abs(x[1]))
        fecha = datetime.fromtimestamp(pts[-1][0], timezone.utc).strftime("%Y-%m-%d")
        salida["series"].append({"id": simb.lower(), "nombre": nombre, "simbolo": simb, "enlace_emisor": enlace, "clave": "DefiLlama " + gid, "enlace": "https://defillama.com/stablecoin/" + gid,
                                 "valor": round(pts[-1][1], 5), "fecha": fecha, "desv_pct": round(dev[-1][1], 3), "max_desv_30d": round(mx, 3),
                                 "fecha_max_desv": datetime.fromtimestamp(tm, timezone.utc).strftime("%Y-%m-%d"), "aviso": abs(mx) > salida["umbral_aviso"],
                                 "serie": [round(p, 4) for _, p in pts]})
    if not salida["series"]:
        raise SinSeries("depeg sin series", salida["fallos"])
    return salida


def leer_historia():
    """Historia de indicadores por país (C135): lanza scripts/indicadores_historia.py (Eurostat + Banco Mundial + FMI guardado) y deja
    en paneles.json solo un resumen; las series van a explorador/indicadores-historia.json. Solo se ejecuta si se pide por nombre
    (el workflow ya lo lanza aparte y tarda hasta 6 min): python scripts/actualizar_paneles.py historia"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import indicadores_historia as ih
    ih.main()
    d = json.loads(ih.SALIDA.read_text(encoding="utf-8"))
    fmi = json.loads(ih.FMI_MANUAL.read_text(encoding="utf-8")) if ih.FMI_MANUAL.exists() else {}
    return {"generado": d.get("generado"), "n_paises": len(d["paises"]), "n_series": sum(len(v) for v in d["paises"].values()),
            "n_fallos": len(d.get("fallos", [])), "fmi_edicion": fmi.get("_edicion", ""), "fmi_leido": fmi.get("_leido", ""),
            "fallos": d.get("fallos", [])[:10]}


FRED_CAIDO = False  # FRED no responde desde los runners de GitHub: tras el primer fallo se omite el resto
LIMITE_S = 600  # tope total de descarga (el paso del workflow corta a los 12 min); con 200 s los últimos paneles (spreads…depeg) quedaban «omitidos por tiempo» desde el 8-nov


def main():
    global PREVIO, REINTENTOS
    previo = {}
    SOLO = set(sys.argv[1:])  # opcional: «python scripts/actualizar_paneles.py spreads estres bis_deuda» lee solo esas claves y conserva el resto
    if SALIDA.exists():
        try:
            previo = json.loads(SALIDA.read_text(encoding="utf-8"))
        except Exception:
            previo = {}
    PREVIO = previo
    REINTENTOS = ReintentosHTTP(25)
    vias_reserva.reiniciar()
    salida = {"leido": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}
    fallos, leidos = [], set()   # fallos: (bloque, mensaje, causas)
    limite = time.monotonic() + LIMITE_S
    lectores = (("tic", leer_tic), ("stablecoins", leer_stablecoins), ("rwa", leer_rwa), ("mercado", leer_mercado), ("deuda", leer_deuda), ("bonos", leer_bonos), ("indices", leer_indices), ("watchlist", leer_watchlist), ("tipos_vivos", leer_tipos), ("tipos_bis", leer_tipos_bis), ("defensa", leer_defensa), ("liquidez", leer_liquidez), ("inflacion", leer_inflacion), ("espana_ine", leer_espana_ine), ("espana_deuda", leer_espana_deuda), ("espana_hipotecas", leer_espana_hipotecas), ("vivienda_eurostat", leer_vivienda_eurostat), ("brasil", leer_brasil), ("indicadores", leer_indicadores), ("ormuz", leer_ormuz), ("credito", leer_credito), ("materias", leer_materias), ("divisas", leer_divisas), ("energia_precios", leer_electricidad), ("alimentos", leer_alimentos), ("chips", leer_chips), ("spreads", leer_spreads), ("estres", leer_estres), ("bis_deuda", leer_bis_deuda), ("banca", leer_banca), ("depeg", leer_depeg), ("historia", leer_historia))
    # primero lo que lleva más tiempo sin leerse: si se acaba el tiempo, no se quedan fuera siempre los mismos
    for clave, funcion in sorted(lectores, key=lambda c: (previo.get(c[0]) or {}).get("leido") or ""):
        if (SOLO and clave not in SOLO) or (not SOLO and clave == "historia"):
            if clave in previo:
                salida[clave] = previo[clave]
            continue
        t0 = time.monotonic()
        if t0 > limite:
            fallos.append((clave, f"{clave}: omitido por tiempo (más de {LIMITE_S} s en total)", None))
            if clave in previo:
                salida[clave] = previo[clave]
            continue
        try:
            salida[clave] = funcion()
            salida[clave].setdefault("leido", salida["leido"])
            leidos.add(clave)     # solo cuentan los fallos de lo leído hoy, no los guardados en bloques antiguos
            fallos += [(clave, f, None) for f in salida[clave].get("fallos", [])]
        except Exception as e:
            anterior = previo.get(clave) or {}
            if clave == "divisas" and es_temporal(e):
                mensaje = fallo_con_previo(clave, e, anterior.get("divisas", []), 7)
            elif clave == "liquidez" and es_temporal(e):
                mensaje = fallo_con_previo(clave, e, [anterior["ea"]] if "ea" in anterior else [], DIAS_MENSUAL)
            elif clave == "tipos_bis" and es_temporal(e) and not anterior.get("paises"):
                mensaje = fallo_con_previo(clave, e, [], 7)
            else:
                tipo = "FalloTemporal" if es_temporal(e) else type(e).__name__
                mensaje = f"{clave}: {tipo}: {e}"
            fallos.append((clave, mensaje, getattr(e, "causas", None)))
            if clave in previo:
                salida[clave] = previo[clave]
        print(f"[tiempo] {clave}: {time.monotonic() - t0:.1f} s")
        SALIDA.write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    graves, temporales, sin_dato, salida["estado_lectura"] = clasificar(fallos, previo, leidos, datetime.now(timezone.utc))
    SALIDA.write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tic = salida.get("tic")
    if tic:
        print(f"TIC: {len(tic['paises'])} países, último mes {tic['meses'][0]}, total {tic['total'][0]:,.1f} MM$")
    st = salida.get("stablecoins")
    if st:
        print(f"Stablecoins: {st['n_activos']} activos, total {st['total'] / 1e9:,.1f} MM$; XRPL {st['xrpl']['total'] / 1e6:,.0f} M$; Stellar {st['stellar']['total'] / 1e6:,.0f} M$")
    bo = salida.get("bonos")
    if bo:
        print("Bonos: %s; mensual 10A: %s" % (", ".join(f"{p['id']} {p['plazos'].get('10A')} ({p['fecha']})" for p in bo["paises"]), ", ".join(f"{k} {v['valor']}" for k, v in bo["mensual10"].items())))
    de = salida.get("deuda")
    if de:
        print("Deuda: %d países FMI; rendimientos a 10 años: %s" % (len(de["paises"]), ", ".join(f"{k} {v['valor']} % ({v['fecha']})" for k, v in de["rendimientos"].items())))
    ix = salida.get("indices")
    if ix:
        print("Índices: " + ", ".join(f"{i['nombre']} {i['valor']:,.0f} ({i['cambio_1d']:+.2f} %, {i['fecha']})" for i in ix["indices"]))
    ti = salida.get("tipos_vivos")
    if ti:
        print("Tipos: " + ", ".join(f"{p['pais']} {p['valor']}" + ("" if p.get("coincide_radar") in (True, None) else " (¡no coincide con el radar: " + str(p["radar"]) + "!)") for p in ti["paises"]))
    inf = salida.get("inflacion")
    if inf:
        print("Inflación: " + ", ".join(f"{p['id']} {p['interanual']} % ({p['fecha']})" for p in inf["paises"]))
    ine = salida.get("espana_ine")
    if ine:
        print("España (INE): " + ", ".join(f"{f['id']} {f['valor']} ({f['periodo']}, {f['tipo_dato']})" for f in ine["filas"]))
    ed = salida.get("espana_deuda")
    if ed:
        print(f"España deuda PDE: AAPP {ed['aapp']['deuda']:,.0f} M€ ({ed['aapp']['pct_pib']} % PIB, {ed['aapp']['periodo']}); CCAA {ed['ccaa_total']['deuda']:,.0f} M€ ({ed['periodo']})")
    eh = salida.get("espana_hipotecas")
    if eh:
        print(f"España hipotecas viviendas ({eh['periodo']}): {eh['numero']['valor']:,.0f} (a/a {eh['numero']['interanual_pct']} %), importe medio {eh['importe_medio_miles_eur']['valor']} mil €, tipo {eh['tipo_interes_medio']['valor']} %")
    ve = salida.get("vivienda_eurostat")
    if ve:
        print("Vivienda Eurostat a/a: " + ", ".join(f"{p['id']} {p['interanual']} % ({p['periodo']})" for p in ve["paises"]))
    br = salida.get("brasil")
    if br:
        print("Brasil: " + ", ".join(f"{f['id']} {f.get('valor', f.get('por_anio'))}" for f in br["filas"]))
    cr = salida.get("credito")
    if cr:
        print("Crédito: " + ", ".join(f"{s['id']} {s['valor']} ({s['fecha']})" for s in cr["series"]))
    ma = salida.get("materias")
    if ma:
        print("Materias primas: " + ", ".join(f"{m['nombre']} {m['valor']} ({m['cambio_1d']:+.2f} %)" for m in ma["materias"]))
    el = salida.get("energia_precios")
    if el:
        print("Electricidad: OMIE " + ", ".join(f"{d['fecha'][5:]} {d['media']}" for d in el["omie_diario"][-3:]) + " €/MWh")
    al = salida.get("alimentos")
    if al:
        print(f"Alimentos: FAO {al['fao']['indices'][0]['valor']} ({al['fao']['mes']})" if al.get("fao") else "Alimentos: sin FAO")
    ch = salida.get("chips")
    if ch:
        print("Chips: " + ", ".join(f"{c['simbolo']} {c['valor']} ({c['cambio_1d']:+.2f} %)" for c in ch["cotizaciones"]))
    ii = salida.get("indicadores")
    if ii:
        print("Indicadores: %d países, %d con aviso" % (len(ii["paises"]), len(ii.get("fallos", []))))
    for f in sin_dato:
        print("SIN DATO en la fuente (no es un fallo):", f)
    for f in temporales:
        print("AVISO:", f)
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning::{f}")
    for f in graves:
        print("ERROR:", f)
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning::Serie rota o vieja: {f}")
    return 1 if graves else 0


if __name__ == "__main__":
    sys.exit(main())
