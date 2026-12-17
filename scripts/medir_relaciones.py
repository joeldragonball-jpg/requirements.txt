"""Mide, con las velas diarias de docs/orbita/velas/, cuánto se mueven juntos los pares de explorador/relaciones.json.
Sin IA y sin claves. Escribe el bloque «medida» de cada relación y la fecha de medición; el resto del archivo (mecanismo, fuente, nivel) es a mano.

Qué mide por par (de -> a), con rentabilidades logarítmicas diarias de los últimos ~2 años:
  - corr0: correlación el mismo día; corr1: correlación de «de» hoy con «a» en su siguiente sesión (Asia abre después de EE. UU.).
  - beta: cuánto se mueve «a» por cada 1 % de «de» (mismo día).
  - extremos: los días en que «de» cae 2 o más desviaciones típicas suyas: cuántos son, cuánto se movió «a» ese día y al siguiente,
    y en qué porcentaje de esos días «a» también cayó.
Una correlación NO prueba causa ni dice el sentido; el sentido sale del mecanismo escrito a mano.

Uso:  python scripts/medir_relaciones.py
"""
import bisect
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VELAS = RAIZ / "docs" / "orbita" / "velas"
RUTA = RAIZ / "explorador" / "relaciones.json"


def cierres(indice, simbolo):
    info = indice["simbolos"].get(simbolo)
    if not info:
        return {}
    d = json.loads((VELAS / info["f"]).read_text(encoding="utf-8")).get("d", [])
    return {f[0]: f[4] for f in d if f[4] and f[4] > 0}


def rentab(c):
    fechas = sorted(c)
    return {fechas[i]: math.log(c[fechas[i]] / c[fechas[i - 1]]) for i in range(1, len(fechas))}


def corr(xs, ys):
    n = len(xs)
    if n < 30:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    if sxx <= 0 or syy <= 0:
        return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sxx * syy)


def medir(rx, ry):
    comunes = sorted(set(rx) & set(ry))
    if len(comunes) < 60:
        return None
    xs, ys = [rx[f] for f in comunes], [ry[f] for f in comunes]
    c0 = corr(xs, ys)
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    varx = sum((x - mx) ** 2 for x in xs) / n
    beta = (sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / n / varx) if varx > 0 else None
    # día siguiente de «a» tras cada día de «de»
    fy = sorted(ry)
    px, py = [], []
    for f in sorted(rx):
        k = bisect.bisect_right(fy, f)
        if k < len(fy):
            px.append(rx[f])
            py.append(ry[fy[k]])
    c1 = corr(px, py)
    sd = math.sqrt(varx)
    ext = [f for f in comunes if rx[f] <= -2 * sd]
    sig = {}
    if ext:
        mis = [ry[f] for f in ext]
        sig_dia = []
        for f in ext:
            k = bisect.bisect_right(fy, f)
            if k < len(fy):
                sig_dia.append(ry[fy[k]])
        pc = lambda v: round(100 * (math.exp(v) - 1), 2)
        sig = {"n": len(ext), "a_mismo_dia_pct": pc(sum(mis) / len(mis)),
               "a_dia_siguiente_pct": pc(sum(sig_dia) / len(sig_dia)) if sig_dia else None,
               "a_cae_mismo_dia_pct": round(100 * sum(1 for v in mis if v < 0) / len(mis)),
               "de_cae_de_media_pct": pc(sum(rx[f] for f in ext) / len(ext))}
    r2 = lambda v: None if v is None else round(v, 3)
    return {"dias": n, "desde": comunes[0], "hasta": comunes[-1], "corr0": r2(c0), "corr1": r2(c1), "beta": r2(beta),
            "umbral_ruido": round(2 / math.sqrt(n), 3), "extremos": sig}


def main():
    indice = json.loads((VELAS / "index.json").read_text(encoding="utf-8"))
    datos = json.loads(RUTA.read_text(encoding="utf-8"))
    cache = {}

    def ret(s):
        if s not in cache:
            cache[s] = rentab(cierres(indice, s))
        return cache[s]

    hechas = 0
    for r in datos["relaciones"]:
        m = medir(ret(r["de"]), ret(r["a"]))
        r["medida"] = m
        hechas += 1 if m else 0
    datos["medido"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    RUTA.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"relaciones medidas: {hechas} de {len(datos['relaciones'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
