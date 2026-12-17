"""Quién explica cada subida o caída de un índice: contribución = peso de la empresa × lo que se movió, con las velas de docs/orbita/velas/.
Sin IA y sin claves. Lee explorador/composicion.json (pesos de scripts/leer_composicion.py) y añade el bloque «atribucion» a cada fondo.

Método (aproximado, solo con las 20 mayores posiciones, que son el 45-60 % del índice):
  peso al inicio = peso actual × (1 + rentab. del índice desde entonces) / (1 + rentab. de la empresa desde entonces)
  contribución (puntos del índice) = peso al inicio × rentab. de la empresa en el periodo
No tiene en cuenta entradas y salidas del índice ni recompras; el «resto» agrupa todo lo que no son esas 20.

Uso:  python scripts/medir_composicion.py
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VELAS = RAIZ / "docs" / "orbita" / "velas"
RUTA = RAIZ / "explorador" / "composicion.json"
N_TOP = 20
PERIODOS = (("1 día", 1), ("5 días", 5), ("1 mes", 21), ("3 meses", 63), ("6 meses", 126), ("1 año", 252))


def cierres(indice, simbolo):
    info = indice["simbolos"].get(simbolo)
    if not info:
        return {}
    d = json.loads((VELAS / info["f"]).read_text(encoding="utf-8")).get("d", [])
    return {f[0]: f[4] for f in d if f[4] and f[4] > 0}


def en_o_antes(serie, fechas, f):
    """Cierre de la última fecha <= f."""
    ok = [x for x in fechas if x <= f]
    return serie[ok[-1]] if ok else None


def contribs(top, series, idx, f0, f1, pesos_actuales_en, pidx_ahora, pidx_f0, ref_f0=None):
    """Contribuciones entre f0 y f1. Los pesos se llevan de «ahora» a f0 con el movimiento posterior."""
    R_hasta_ahora = pidx_ahora / pidx_f0 - 1
    filas, suma = [], 0.0
    for t in top:
        s = series.get(t["y"])
        if not s:
            continue
        fe = sorted(s)
        p0, p1, pn = en_o_antes(s, fe, f0), en_o_antes(s, fe, f1), s[fe[-1]]
        if not p0 or not p1:
            continue
        r_hasta_ahora = pn / p0 - 1
        w0 = t["w"] * (1 + R_hasta_ahora) / (1 + r_hasta_ahora)
        r = p1 / p0 - 1
        c = w0 * r
        suma += c
        filas.append({"t": t["t"], "n": t["n"], "peso_inicio": round(w0, 2), "mov_pct": round(100 * r, 2), "contrib": round(c, 2)})
    filas.sort(key=lambda x: -abs(x["contrib"]))
    return filas, suma


def main():
    indice = json.loads((VELAS / "index.json").read_text(encoding="utf-8"))
    datos = json.loads(RUTA.read_text(encoding="utf-8"))
    for clave, fondo in datos["fondos"].items():
        idx = cierres(indice, fondo["indice"])
        if len(idx) < 100:
            fondo["atribucion"] = None
            continue
        fechas = sorted(idx)
        top = fondo["top"][:fondo.get("n_atrib", N_TOP)]
        series = {t["y"]: cierres(indice, t["y"]) for t in top}
        ult = fechas[-1]
        cubre = sum(t["w"] for t in top if series.get(t["y"]))
        per = {}
        for nombre, n in PERIODOS:
            if len(fechas) <= n:
                continue
            f0 = fechas[-1 - n]
            R = 100 * (idx[ult] / idx[f0] - 1)
            filas, suma = contribs(top, series, idx, f0, ult, None, idx[ult], idx[f0])
            per[nombre] = {"desde": f0, "hasta": ult, "indice_pct": round(R, 2), "suma_top": round(suma, 2), "resto": round(R - suma, 2), "filas": filas[:10]}
        # peores días del índice (2 años): quién los explicó
        dias = []
        for i in range(1, len(fechas)):
            dias.append((idx[fechas[i]] / idx[fechas[i - 1]] - 1, fechas[i - 1], fechas[i]))
        dias.sort()
        peores = []
        for r, f0, f1 in dias[:12]:
            filas, suma = contribs(top, series, idx, f0, f1, None, idx[ult], idx[f0])
            # contribuir solo con ese día: reescala movimiento al día f0->f1 (contribs usa f0->f1 y pesos llevados desde f0)
            peores.append({"fecha": f1, "indice_pct": round(100 * r, 2), "suma_top": round(suma, 2), "resto": round(100 * r - suma, 2), "filas": filas[:6]})
        fondo["atribucion"] = {"cubre_pct": round(cubre, 1), "periodos": per, "peores_dias": peores}
    RUTA.write_text(json.dumps(datos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("atribución calculada para:", ", ".join(k for k, f in datos["fondos"].items() if f.get("atribucion")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
