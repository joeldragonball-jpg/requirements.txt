#!/usr/bin/env python3
"""ETF cripto comparados (BTC, ETH, XRP, SOL): flujo diario, flujo relativo al patrimonio y qué hicieron en los días de caída.

Sin IA. Entradas:
  - explorador/etf-flujos-comparativa.csv  (SoSoValue, nivel S; lo actualiza la rutina semanal leyendo la web en Chrome:
    la web carga con JavaScript y no se puede leer con un script sin saltarse bloqueos).
  - explorador/precios_historico.json      (cierres diarios de Yahoo, nivel S).
  - xrp-insights.com/data/*.csv            (segunda fuente SOLO para XRP: tenencias en monedas y flujo por emisor, desde las webs
    de los emisores; descarga pública con cliente identificado; si falla, se anota y sigue).
Salida: explorador/etf-comparativa.json (lo lee la pestaña Fondos y bolsa › «ETF: flujos comparados»).
Regla: dato y lectura separados; «dinero inteligente» es una hipótesis [ESPECULACIÓN], no un dato.
"""
import csv, io, json, sys, urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXP = RAIZ / "explorador"
ACT = [("btc", "Bitcoin", "BTC-USD"), ("eth", "Ethereum", "ETH-USD"), ("xrp", "XRP", "XRP-USD"), ("sol", "Solana", "SOL-USD")]
UMBRAL_CAIDA = -3.0   # % de caída del precio de BTC entre dos sesiones para llamarla «día de caída»
UA = "cartera-github/1.0 (lectura de datos publicos; sin IA)"


def num(x):
    x = (x or "").strip()
    return float(x) if x else None


def leer_csv():
    meta, filas = {}, []
    txt = (EXP / "etf-flujos-comparativa.csv").read_text(encoding="utf-8")
    cuerpo = []
    for l in txt.splitlines():
        if l.startswith("#"):
            k, _, v = l[1:].partition("=")
            meta[k] = v
        elif l.strip():
            cuerpo.append(l)
    for r in csv.DictReader(io.StringIO("\n".join(cuerpo))):
        filas.append(r)
    filas.sort(key=lambda r: r["fecha"])
    return meta, filas


def precios():
    try:
        p = json.loads((EXP / "precios_historico.json").read_text(encoding="utf-8"))
    except Exception:
        return {}
    out = {}
    for _, _, tk in ACT:
        s = (p.get("series") or {}).get(tk) or {}
        out[tk] = {f: v for f, v in s.get("datos", []) if v}
    return out


def bajar(url):
    rq = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(rq, timeout=25) as r:
        return r.read().decode("utf-8")


def segunda_fuente_xrp(filas_xrp):
    """XRP según xrp-insights.com (webs de los emisores). Devuelve dict o {'fallo': ...}."""
    try:
        tot = list(csv.DictReader(io.StringIO(bajar("https://xrp-insights.com/data/xrp-etf-totals.csv"))))
        fl = list(csv.DictReader(io.StringIO(bajar("https://xrp-insights.com/data/xrp-etf-flows.csv"))))
    except Exception as e:  # noqa: BLE001 - se anota y se sigue
        return {"fallo": "No se pudo leer xrp-insights.com: %s" % type(e).__name__}
    tot = [t for t in tot if t.get("row_status") == "settled"][-12:]
    dias = {}
    for t in tot:
        dias[t["date"]] = {"fecha": t["date"], "monedas_M": round(float(t["total_xrp_holdings"]) / 1e6, 2) if t["total_xrp_holdings"] else None,
                           "flujo_M$": round(float(t["net_flow_usd"]) / 1e6, 2) if t.get("net_flow_usd") else None,
                           "fondos": int(t["funds_reporting"]) if t.get("funds_reporting") else None}
    soso = {r["fecha"]: num(r["xrp_flujo"]) for r in filas_xrp}
    for f, d in dias.items():
        d["soso_flujo_M$"] = soso.get(f)
        d["dif_M$"] = round(d["flujo_M$"] - soso[f], 2) if d["flujo_M$"] is not None and soso.get(f) is not None else None
    ult = sorted(dias)[-1] if dias else None
    por_emisor = []
    if ult:
        for r in fl:
            if r["date"] == ult:
                por_emisor.append({"ticker": r["ticker"], "emisor": r["issuer"], "flujo_M$": round(float(r["flow_usd"]) / 1e6, 2) if r.get("flow_usd") else None,
                                   "estado": r.get("flow_status") or "", "monedas_M": round(float(r["xrp_holdings"]) / 1e6, 1) if r.get("xrp_holdings") else None})
    return {"fuente": "xrp-insights.com/data (tenencias de las webs de los emisores; flujo = cambio diario de tenencia × precio)", "nivel": "S",
            "ultimo_dia": ult, "dias": [dias[k] for k in sorted(dias)], "por_emisor_ultimo_dia": por_emisor,
            "aviso": "Es otro agregador, no una fuente oficial; sus cifras difieren de SoSoValue porque calcula el flujo desde las tenencias (GXRP aparece «excluded»). Una diferencia pequeña entre las dos es normal; una grande, motivo para mirar al emisor."}


def main():
    meta, filas = leer_csv()
    P = precios()
    fechas = [r["fecha"] for r in filas]
    activos = {}
    for k, nombre, tk in ACT:
        serie = []
        prev_pr = None
        prev_ac = None
        for r in filas:
            fl, ac = num(r.get(k + "_flujo")), num(r.get(k + "_activos"))
            if fl is None and ac is None:
                continue
            f = r["fecha"]
            pr = P.get(tk, {}).get(f)
            var = round((pr / prev_pr - 1) * 100, 2) if pr and prev_pr else None
            pct = round(fl / prev_ac * 100, 2) if fl is not None and prev_ac else None   # flujo del día ÷ patrimonio de la sesión anterior
            serie.append({"f": f, "flujo": fl, "activos": ac, "precio": pr, "var_precio": var, "pct_activos": pct})
            if pr:
                prev_pr = pr
            if ac:
                prev_ac = ac
        activos[k] = {"nombre": nombre, "ticker_precio": tk, "serie": serie}

    resumen = {}
    for k, a in activos.items():
        s = a["serie"]
        if not s:
            continue
        def suma(n):
            v = [x["flujo"] for x in s[-n:] if x["flujo"] is not None]
            return round(sum(v), 2) if v else None
        ac_30 = next((x["activos"] for x in s[-31:-30] if x["activos"]), None) if len(s) > 30 else s[0]["activos"]
        resumen[k] = {"nombre": a["nombre"], "ultimo_dia": s[-1]["f"], "flujo_1d": s[-1]["flujo"], "flujo_2d": suma(2), "flujo_5s": suma(5), "flujo_20s": suma(20), "flujo_total_serie": suma(len(s)),
                      "activos": s[-1]["activos"], "pct_activos_5s": round(suma(5) / s[-6]["activos"] * 100, 2) if len(s) > 5 and s[-6]["activos"] and suma(5) is not None else None,
                      "pct_activos_serie": round(suma(len(s)) / s[0]["activos"] * 100, 2) if s[0]["activos"] and suma(len(s)) is not None else None,
                      "dias_con_entrada_5s": sum(1 for x in s[-5:] if (x["flujo"] or 0) > 0), "dias_con_salida_5s": sum(1 for x in s[-5:] if (x["flujo"] or 0) < 0)}

    # Días de caída: variación del precio de BTC entre dos cierres consecutivos con dato
    caidas = []
    btc = {x["f"]: x for x in activos["btc"]["serie"]}
    for f in fechas:
        b = btc.get(f)
        if not b or b["var_precio"] is None or b["var_precio"] > UMBRAL_CAIDA:
            continue
        fila = {"f": f, "btc_var": b["var_precio"]}
        for k in activos:
            x = next((y for y in activos[k]["serie"] if y["f"] == f), None)
            fila[k] = x["flujo"] if x else None
            fila[k + "_pct"] = x["pct_activos"] if x else None
        caidas.append(fila)
    stats = {}
    for k in activos:
        v = [c[k] for c in caidas if c.get(k) is not None]
        stats[k] = {"dias": len(v), "dias_con_entrada": sum(1 for x in v if x > 0), "dias_sin_flujo": sum(1 for x in v if x == 0), "dias_con_salida": sum(1 for x in v if x < 0), "suma_M$": round(sum(v), 2) if v else None}

    # El gráfico «flujo diario de los ETF de XRP frente al precio» lee explorador/etf-flujos-diarios.csv: se le AÑADEN las sesiones nuevas
    # (solo fechas posteriores a la última; no se reescribe nada de lo anterior).
    try:
        fp = EXP / "etf-flujos-diarios.csv"
        txt = fp.read_text(encoding="utf-8")
        ult = max(l.split(",")[0] for l in txt.splitlines() if l and not l.startswith("#"))
        nuevas = ["%s,%s,%s" % (x["f"], ("%g" % x["flujo"]), ("%g" % x["activos"])) for x in activos["xrp"]["serie"]
                  if x["f"] > ult and x["flujo"] is not None and x["activos"] is not None]
        if nuevas:
            sep = "" if txt.endswith(chr(10)) else chr(10)
            fp.write_text(txt + sep + chr(10).join(nuevas) + chr(10), encoding="utf-8", newline="")
            print("etf-flujos-diarios.csv: +%d sesiones (%s)" % (len(nuevas), ", ".join(n.split(",")[0] for n in nuevas)))
    except Exception as e:  # noqa: BLE001
        print("aviso: no se pudo sincronizar etf-flujos-diarios.csv:", type(e).__name__)
    d0 = sorted(f for f in fechas)[-1] if fechas else None
    out = {
        "leido": meta.get("leido"), "ultimo_dia": d0, "fuente": meta.get("fuente"), "nivel": meta.get("nivel"),
        "unidad": "Millones de dólares (M$) por sesión de EE. UU.; «% del patrimonio» = flujo del día ÷ patrimonio neto de la sesión anterior.",
        "umbral_caida_pct": UMBRAL_CAIDA,
        "activos": activos, "resumen": resumen, "caidas": caidas, "caidas_stats": stats,
        "segunda_fuente_xrp": segunda_fuente_xrp([{"fecha": s["f"], "xrp_flujo": "" if s["flujo"] is None else str(s["flujo"])} for s in activos["xrp"]["serie"]]),
        "avisos": [
            "Dato: SoSoValue es un agregador [S]; recoge lo que publican los emisores y puede corregirse días después. SOL del 4-dic figuraba «pendiente».",
            "El flujo de un día de EE. UU. cierra a las 22:00 en España (16:00 de Nueva York); el precio de Yahoo es el cierre de las 00:00 UTC del mismo día: no son la misma hora.",
            "Yahoo no trae algunos días (p. ej. el 4-dic de cripto): sin precio ese día no se calcula su variación.",
            "«Dinero inteligente» NO es un dato: el flujo de un ETF no dice quién compra o vende (asesores, minoristas, arbitraje de base de fondos). Es una hipótesis [ESPECULACIÓN] que sirve para mirar, no para concluir.",
        ],
    }
    (EXP / "etf-comparativa.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    r = resumen
    print("etf-comparativa.json: %d sesiones (%s → %s), caídas BTC ≤ %s %%: %d, 2.ª fuente XRP: %s" % (
        len(fechas), fechas[0] if fechas else "-", d0, UMBRAL_CAIDA, len(caidas), "fallo" if "fallo" in out["segunda_fuente_xrp"] else "ok"))
    for k in r:
        print("  %s: 1d %s · 5s %s M$ · %s %% patrimonio" % (k, r[k]["flujo_1d"], r[k]["flujo_5s"], r[k]["pct_activos_5s"]))


if __name__ == "__main__":
    sys.exit(main())
