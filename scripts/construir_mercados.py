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
    serie("Índices", "^GSPC")
    for ix in (cargar("bolsas.json").get("indices") or []):
        if ix.get("grupo") != "Riesgo" and ix.get("simbolo") in ("^STOXX50E", "^IBEX", "^N225", "^GDAXI"):
            filas.append({"bloque": "Índices", "nombre": ix["nombre"], "valor": ix.get("valor"), "unidad": "puntos", "fecha": ix.get("fecha"),
                          "hora_utc": None, "hora_madrid": None, "tipo": "cierre", "momento": "cierre de la sesión local", "v1": ix.get("c1d"),
                          "v30": ix.get("c1m"), "desde_max": ix.get("desde_max"), "fuente": "Yahoo Finance (bolsas.json)", "nivel": "S",
                          "url": "https://finance.yahoo.com/", "segunda_fuente": None})
    serie("Volatilidad", "^VIX")
    serie("Bonos", "^TNX", "Bono a 10 años EE. UU. (rentabilidad)")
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
