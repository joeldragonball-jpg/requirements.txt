"""Construye explorador/mercados.json (C222, 6-dic-2026). Sin IA, sin red, sin claves.

Junta lo que ya hay en explorador/ en una sola tabla por bloques (índices, volatilidad, bonos, dólar y divisas, materias primas,
cripto, sentimiento y estrés de liquidez). Cada fila lleva valor, fecha, hora UTC y de Madrid (si se conoce), si es «cierre» o
«intradía», la fuente, el nivel (P/S) y, cuando existe, una segunda fuente. Regla «titular con umbral»: un cierre no es un
intradía; una hora desconocida se dice, no se inventa. Lo que se lee del mercado es DATO; la lectura vive en Noticias y Voces.

Uso: python scripts/construir_mercados.py
"""
import json
import datetime as dt
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXP = RAIZ / "explorador"


def cargar(nombre):
    try:
        return json.loads((EXP / nombre).read_text(encoding="utf-8"))
    except Exception:
        return {}


def madrid(utc):
    """Hora de Madrid a partir de un datetime UTC (zoneinfo si existe; si no, regla CET/CEST)."""
    try:
        from zoneinfo import ZoneInfo
        return utc.astimezone(ZoneInfo("Europe/Madrid"))
    except Exception:
        def ultimo_dom(a, m):
            d = dt.date(a, m + 1, 1) - dt.timedelta(days=1) if m < 12 else dt.date(a, 12, 31)
            return d - dt.timedelta(days=(d.weekday() + 1) % 7)
        ini = dt.datetime.combine(ultimo_dom(utc.year, 3), dt.time(1), tzinfo=dt.timezone.utc)
        fin = dt.datetime.combine(ultimo_dom(utc.year, 10), dt.time(1), tzinfo=dt.timezone.utc)
        return utc + dt.timedelta(hours=2 if ini <= utc < fin else 1)


def horas(txt):
    """«2026-12-06 20:49 UTC» -> («20:49 UTC», «21:49 Madrid»)."""
    try:
        u = dt.datetime.strptime(txt.replace(" UTC", ""), "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc)
        return u.strftime("%H:%M UTC"), madrid(u).strftime("%H:%M Madrid")
    except Exception:
        return None, None


def pct(a, b):
    return round((b / a - 1) * 100, 2) if a else None


def desde_serie(s):
    datos = [(f, v) for f, v in s["datos"] if v is not None]
    if len(datos) < 2:
        return None
    vals = [v for _, v in datos]
    f, v = datos[-1]
    return {"fecha": f, "valor": v, "v1": pct(vals[-2], v), "v30": pct(vals[-31], v) if len(vals) > 30 else None,
            "desde_max": pct(max(vals), v), "max_fecha": datos[vals.index(max(vals))][0]}


def correlacion(a, b, n=30):
    """Correlación de Pearson de las variaciones diarias de dos series [(fecha, valor)], solo en fechas comunes y las últimas n."""
    A, B = dict(a), dict(b)
    fechas = sorted(set(A) & set(B))
    cambios = []
    for i in range(1, len(fechas)):
        x0, x1, y0, y1 = A[fechas[i - 1]], A[fechas[i]], B[fechas[i - 1]], B[fechas[i]]
        if x0 and y0:
            cambios.append((x1 / x0 - 1, y1 / y0 - 1))
    cambios = cambios[-n:]
    if len(cambios) < 15:
        return None, len(cambios)
    mx = sum(c[0] for c in cambios) / len(cambios)
    my = sum(c[1] for c in cambios) / len(cambios)
    sxy = sum((c[0] - mx) * (c[1] - my) for c in cambios)
    sxx = sum((c[0] - mx) ** 2 for c in cambios)
    syy = sum((c[1] - my) ** 2 for c in cambios)
    return (round(sxy / (sxx * syy) ** 0.5, 2) if sxx and syy else None), len(cambios)


def main():
    H = cargar("precios_historico.json")
    V = cargar("precios_vivos.json")
    P = cargar("paneles.json")
    S = H.get("series", {})
    filas = []

    def serie(bloque, sid, nombre=None, cierre="cierre de la sesión (hora exacta no guardada)", tipo="cierre", url="https://finance.yahoo.com/"):
        s = S.get(sid)
        if not s:
            return
        r = desde_serie(s)
        if not r:
            return
        filas.append({"bloque": bloque, "nombre": nombre or s["nombre"], "valor": r["valor"], "unidad": s.get("unidad", ""), "fecha": r["fecha"],
                      "hora_utc": None, "hora_madrid": None, "tipo": tipo, "momento": cierre, "v1": r["v1"], "v30": r["v30"],
                      "desde_max": r["desde_max"], "fuente": "Yahoo Finance (cierres diarios)", "nivel": "S", "url": url, "segunda_fuente": None,
                      "futuro_continuo": bool(s.get("futuro_continuo"))})

    serie("Índices", "^IXIC")
    # segunda fuente oficial del Nasdaq (scripts/leer_nasdaq_oficial.py)
    NQ = {x["simbolo"]: x for x in cargar("nasdaq-oficial.json").get("indices", [])}
    if filas and "COMP" in NQ:
        q = NQ["COMP"]
        filas[-1]["segunda_fuente"] = {"fuente": "Nasdaq (cierre oficial, nivel P)", "valor": q["valor"], "dif_pct": pct(q["valor"], filas[-1]["valor"]) if q["fecha"] == filas[-1]["fecha"] else None,
                                       "aviso": q["fecha"] != filas[-1]["fecha"] or abs(pct(q["valor"], filas[-1]["valor"]) or 0) > 0.1}
    if "NDX" in NQ:
        q = NQ["NDX"]
        filas.append({"bloque": "Índices", "nombre": "Nasdaq-100 (cierre oficial)", "valor": q["valor"], "unidad": "puntos", "fecha": q["fecha"], "hora_utc": None, "hora_madrid": None,
                      "tipo": "cierre", "momento": "cierre oficial de la sesión de EE. UU. (" + str(q.get("estado_mercado")) + ")", "v1": q["cambio_pct"], "v30": None, "desde_max": None,
                      "fuente": "Nasdaq (api.nasdaq.com)", "nivel": "P", "url": "https://www.nasdaq.com/market-activity/index/ndx", "segunda_fuente": None})
    serie("Índices", "^GSPC")
    for ix in (cargar("bolsas.json").get("indices") or []):
        if ix.get("grupo") != "Riesgo" and ix.get("simbolo") in ("^STOXX50E", "^IBEX", "^N225", "^GDAXI"):
            filas.append({"bloque": "Índices", "nombre": ix["nombre"], "valor": ix.get("valor"), "unidad": "puntos", "fecha": ix.get("fecha"),
                          "hora_utc": None, "hora_madrid": None, "tipo": "cierre", "momento": "cierre de la sesión local", "v1": ix.get("c1d"),
                          "v30": ix.get("c1m"), "desde_max": ix.get("desde_max"), "fuente": "Yahoo Finance (bolsas.json)", "nivel": "S",
                          "url": "https://finance.yahoo.com/", "segunda_fuente": None})
    for sid in ("^KS11", "^HSI", "000001.SS", "^TWII", "^NSEI"):   # bolsas asiáticas: las que más rápido reaccionan a energía, Ormuz y tipos
        serie("Índices", sid)
    serie("Volatilidad", "^VIX")
    serie("Bonos", "^TNX", "Bono a 10 años EE. UU. (rentabilidad)")
    us = next((x for x in (P.get("bonos") or {}).get("paises", []) if x.get("id") == "USA"), None)
    if us:
        pl, pv = us.get("plazos", {}), us.get("prev", {})
        for k, nom in (("3M", "3 meses"), ("2A", "2 años"), ("5A", "5 años"), ("10A", "10 años"), ("30A", "30 años")):
            if pl.get(k) is not None:
                filas.append({"bloque": "Bonos", "nombre": f"Curva del Tesoro de EE. UU. · {nom} (rentabilidad)", "valor": pl[k], "unidad": "%", "fecha": us.get("fecha"), "hora_utc": None, "hora_madrid": None,
                              "tipo": "cierre", "momento": "curva diaria a vencimiento constante (se publica tras el cierre)", "v1": round((pl[k] - pv[k]) * 100) if pv.get(k) is not None else None,
                              "v1_unidad": "pb", "v30": None, "desde_max": None, "fuente": "Tesoro de EE. UU. (curva diaria)", "nivel": "P", "url": us.get("url"), "segunda_fuente": None})
        if pl.get("10A") is not None and pl.get("2A") is not None:
            sp = round((pl["10A"] - pl["2A"]) * 100)
            filas.append({"bloque": "Bonos", "nombre": "Pendiente de la curva: 10 años menos 2 años", "valor": sp, "unidad": "puntos básicos", "fecha": us.get("fecha"), "hora_utc": None, "hora_madrid": None,
                          "tipo": "cierre", "momento": "calculado de la curva del Tesoro", "v1": None, "v30": None, "desde_max": None, "fuente": "Tesoro de EE. UU. (calculado)", "nivel": "P", "url": us.get("url"),
                          "segunda_fuente": None, "nota": "Positiva = curva con pendiente normal; negativa = invertida."})
    serie("Dólar y divisas", "DX-Y.NYB")
    for d in (P.get("divisas") or {}).get("divisas", []):
        filas.append({"bloque": "Dólar y divisas", "nombre": "1 € en " + d["nombre"].lower(), "valor": d["valor"], "unidad": d["codigo"], "fecha": d["fecha"],
                      "hora_utc": None, "hora_madrid": None, "tipo": "cierre", "momento": "tipo de referencia diario del BCE (~14:15 hora de Madrid)",
                      "v1": d.get("cambio_1d"), "v30": None, "desde_max": None, "fuente": "BCE (tipo de referencia)", "nivel": "P", "url": d.get("url"),
                      "segunda_fuente": None, "tipo_divisa": {"USD": "dólar", "GBP": "Europa fuera del euro", "CHF": "refugio", "JPY": "refugio", "CNY": "emergentes"}.get(d["codigo"], "otras")})
    for sid in ("GC=F", "BZ=F", "CL=F", "NG=F"):
        serie("Materias primas", sid)
    # cripto: intradía de precios_vivos (hora real y segunda fuente) + cierre 00:00 UTC del histórico
    for c in V.get("cripto", []):
        hu, hm = horas(c.get("valor_fecha_hora", ""))
        sf = c.get("segunda_fuente")
        s = S.get(c["simbolo"] + "-USD")
        r = desde_serie(s) if s else None
        filas.append({"bloque": "Cripto", "nombre": c["nombre"], "valor": c.get("precio"), "unidad": "$", "fecha": (c.get("valor_fecha_hora") or "")[:10],
                      "hora_utc": hu, "hora_madrid": hm, "tipo": "intradía", "momento": "precio en vivo (no es un cierre)", "v1": (round(c["cambio_24h"], 2) if c.get("cambio_24h") is not None else None),
                      "v30": r["v30"] if r else None, "desde_max": r["desde_max"] if r else None, "fuente": "CoinGecko", "nivel": "S",
                      "url": "https://www.coingecko.com/", "segunda_fuente": ({"fuente": sf["fuente"], "valor": sf["valor"], "dif_pct": sf["diferencia_pct"], "aviso": sf["aviso"]} if sf else None),
                      "cierre_0000_utc": ({"fecha": r["fecha"], "valor": r["valor"]} if r else None)})
    m = V.get("miedo_cripto")
    if m:
        filas.append({"bloque": "Sentimiento", "nombre": "Miedo y codicia (cripto)", "valor": m.get("valor"), "unidad": "0-100 · " + str(m.get("clasificacion", "")),
                      "fecha": m.get("fecha"), "hora_utc": None, "hora_madrid": None, "tipo": "diario", "momento": "lectura diaria", "v1": None, "v30": None, "desde_max": None,
                      "fuente": "alternative.me", "nivel": "S", "url": "https://alternative.me/crypto/fear-and-greed-index/", "segunda_fuente": None,
                      "nota": f"Anterior: {m.get('anterior')}. Índice de un proveedor privado: mide sentimiento, no valor."})
    st = V.get("stablecoins")
    if st:
        top = (st.get("top") or [])[:3]
        filas.append({"bloque": "Estrés de liquidez", "nombre": "Stablecoins en circulación (total)", "valor": round(st["total"] / 1e6), "unidad": "M$", "fecha": (V.get("leido") or "")[:10],
                      "hora_utc": horas(V.get("leido", ""))[0], "hora_madrid": horas(V.get("leido", ""))[1], "tipo": "intradía", "momento": "lectura del " + (V.get("leido") or ""),
                      "v1": None, "v30": None, "desde_max": None, "fuente": "DefiLlama", "nivel": "S", "url": "https://stablecoins.llama.fi/",
                      "segunda_fuente": None, "nota": "Mayores: " + ", ".join(f"{t['simbolo']} {t['precio']}" for t in top) + ". Desvío de la paridad en el JSON de origen."})
    sw = cargar("bancos-centrales.json")
    srf = next((x for b in sw.get("bancos", []) if b.get("id") == "lineas-swap" for x in b.get("leyes", []) if "SRF" in x.get("titulo", "")), None)
    if srf:
        filas.append({"bloque": "Estrés de liquidez", "nombre": "Repo permanente de la Fed (SRF), máximo reciente", "valor": 65000, "unidad": "M$ (dos días, 27 y 30-nov)",
                      "fecha": "2026-11-30", "hora_utc": None, "hora_madrid": None, "tipo": "dato puntual", "momento": "fin de mes", "v1": None, "v30": None, "desde_max": None,
                      "fuente": srf.get("fuente"), "nivel": srf.get("nivel", "S"), "url": srf.get("url"), "segunda_fuente": None,
                      "nota": "Ver Bancos centrales › Líneas swap y facilidades de liquidez."})
    # Correlaciones de 30 sesiones (dato calculado, no causa): cripto frente a bono a 10 años y dólar
    def pares(sid):
        s = S.get(sid)
        return [(f, v) for f, v in s["datos"] if v is not None] if s else []
    for ca, cb, nom in (("BTC-USD", "^TNX", "Bitcoin y rentabilidad del bono a 10 años EE. UU."), ("BTC-USD", "DX-Y.NYB", "Bitcoin y dólar (DXY)"), ("BTC-USD", "^IXIC", "Bitcoin y Nasdaq Composite"), ("XRP-USD", "BTC-USD", "XRP y Bitcoin")):
        r, n = correlacion(pares(ca), pares(cb))
        if r is not None:
            filas.append({"bloque": "Correlaciones (30 sesiones)", "nombre": nom, "valor": r, "unidad": "coeficiente (-1 a 1)", "fecha": (pares(ca) or [[""]])[-1][0], "hora_utc": None, "hora_madrid": None,
                          "tipo": "calculado", "momento": f"variaciones diarias de {n} fechas comunes", "v1": None, "v30": None, "desde_max": None, "fuente": "Calculado de Yahoo Finance", "nivel": "S", "url": "https://finance.yahoo.com/",
                          "segunda_fuente": None, "nota": "Correlación NO es causa; cambia mucho de un mes a otro y con 30 datos tiene margen de error grande [D]. No sirve para predecir."})
    bloques = []
    for f in filas:
        if f["bloque"] not in bloques:
            bloques.append(f["bloque"])
    salida = {
        "leido": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "nivel": "S",
        "aviso": "Solo DATOS de fuentes ya leídas (Yahoo, CoinGecko, BCE, DefiLlama, alternative.me): la columna «Momento» dice si es cierre o intradía. "
                 "Un cierre no es un precio en vivo, y un mínimo intradía no es el cierre. Cripto: precio en vivo y cierre de las 00:00 UTC aparte; bolsa: cierre de su sesión local. "
                 "Yahoo es un agregador [S]; los futuros continuos cambian de contrato y pueden dar saltos que no son mercado. La lectura (por qué se mueve) NO está aquí: enlaza a Noticias y Voces. Informativo, no es recomendación.",
        "bloques": bloques, "filas": filas,
    }
    (EXP / "mercados.json").write_text(json.dumps(salida, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"mercados.json: {len(filas)} filas en {len(bloques)} bloques ({', '.join(bloques)})")


if __name__ == "__main__":
    main()
