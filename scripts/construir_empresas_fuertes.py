"""Fichas de «Empresas fuertes» (mismo formato que fichas-activos.json; ids emp-*). Sin IA.
Datos que se regeneran solos: valoración (SEC [P] + Yahoo [S]), bolsa y peso en cada índice/ETF (docs/orbita/velas/pertenencia.json).
Texto de contexto (resumen, casos, sesgos): explorador/empresas-fuertes-manual.json. Información general; no es recomendación."""
import json
from pathlib import Path
R = Path(__file__).resolve().parent.parent
J = lambda p: json.loads((R / p).read_text(encoding="utf-8"))
man = J("explorador/empresas-fuertes-manual.json")
val = {r["ticker"]: r for r in J("explorador/valoracion.json")["filas"]}
per = J("docs/orbita/velas/pertenencia.json")
idx = J("docs/orbita/velas/index.json")
simb = idx.get("simbolos", idx)
fichas = []
for e in man["empresas"]:
    t = e.get("ticker"); h = []
    v = val.get(t)
    if v and v.get("precio") is not None:
        f = v.get("fecha_precio"); src_p = "Yahoo Finance (chart API; agregador)"
        h.append({"dato": "Precio", "valor": str(v["precio"]).replace(".", ","), "unidad": "USD", "fecha": f, "nivel": "S", "fuente": src_p})
        b = (simb.get(e.get("velas", t)) or {}).get("x")
        if b: h.append({"dato": "Bolsa donde cotiza", "valor": b, "unidad": "", "fecha": f, "nivel": "S", "fuente": "Yahoo Finance (fullExchangeName)"})
        fs = "SEC companyfacts (" + v.get("periodo", "") + ") + precio Yahoo; cálculo propio"
        for d, k, u in (("Capitalización", "cap_mm", "miles de millones USD"), ("PER (precio / beneficio neto)", "per", "veces"), ("EV/EBITDA", "ev_ebitda", "veces"), ("Rentabilidad por flujo de caja libre (FCF yield)", "fcf_yield_pct", "%")):
            if v.get(k) is not None:
                h.append({"dato": d, "valor": str(v[k]).replace(".", ","), "unidad": u, "fecha": f, "nivel": "S", "fuente": fs})
            else:
                h.append({"dato": d, "valor": None, "unidad": u, "fecha": f, "nivel": "V", "fuente": "[VERIFICAR] no calculable: " + "; ".join(v.get("notas", []))})
        b2 = v.get("base")
        if b2:
            g = lambda x: f"{x/1e9:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
            h.append({"dato": "Beneficio neto", "valor": g(b2["ni"]), "unidad": "miles de millones USD", "fecha": v["periodo"][-10:], "nivel": "P", "fuente": "SEC companyfacts (" + v["periodo"] + ")"})
            h.append({"dato": "Flujo de caja operativo / inversión en activos (capex)", "valor": g(b2["ocf"]) + " / " + g(b2["capex"]), "unidad": "miles de millones USD", "fecha": v["periodo"][-10:], "nivel": "P", "fuente": "SEC companyfacts (" + v["periodo"] + ")"})
    pw = (per.get("pesos") or {}).get(e.get("velas", t), {}) if t else {}
    if pw:
        top = sorted(pw.items(), key=lambda x: -x[1])[:8]
        nom = lambda c: per["fondos"].get(c, {}).get("nombre", c)
        h.append({"dato": f"Peso en {len(pw)} índices/ETF leídos (mayores)", "valor": "; ".join(f"{nom(c)} {w:.2f}".replace(".", ",") + " %" for c, w in top), "unidad": "% de cada fondo", "fecha": per.get("leido", "")[:10], "nivel": "P", "fuente": "Carteras diarias publicadas por SSGA, Invesco e iShares; ver la ficha de velas para todos"})
    h += e.get("hechos", [])
    k = {x: e.get(x, []) for x in ("alcista", "bajista", "sesgos", "verificar", "especulacion", "fuentes")}
    fichas.append({"id": "emp-" + e["id"], "nombre": e["nombre"], "tipo": e["tipo"], "resumen": e["resumen"], "hechos": h, **k})
p = R / "explorador/fichas-activos.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["fichas"] = [x for x in d["fichas"] if not x["id"].startswith("emp-")] + fichas
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(fichas), "fichas de empresas fuertes")
