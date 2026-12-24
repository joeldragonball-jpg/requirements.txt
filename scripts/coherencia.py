"""Coherencia entre capas (sin IA): la misma cifra no puede ir distinta en dos pantallas.

Compara parejas declaradas de explorador/*.json y lista las que no cuadran o van atrasadas.
Uso: python scripts/coherencia.py  (sale con 1 si hay avisos)
"""
import json
import re
import sys
from pathlib import Path

EXP = Path(__file__).resolve().parent.parent / "explorador"


def lee(nombre):
    return json.loads((EXP / nombre).read_text(encoding="utf-8"))


def primer_numero(v):
    if isinstance(v, (int, float)):
        return float(v)
    m = re.search(r"-?\d+(?:[.,]\d+)?", str(v or ""))
    return float(m.group(0).replace(",", ".")) if m else None


def tipo_bce():
    a = lee("indicadores-manual.json")["_bloques"]["zona_euro"]["indicadores"]["tipo_bce"]
    b = next(x for x in lee("bancos-centrales.json")["bancos"] if x.get("id") == "bce-eurosistema")["datos_vivos"][0]
    yield "Tipo de depósito del BCE", ("indicadores-manual", a["valor"]), ("bancos-centrales", primer_numero(b["valor"]))


def swift_rmb():
    a = lee("indicadores-manual.json")["_bloques"]["monedas"]["swift_rmb_pct"]
    s = [x for x in lee("swift-liquidacion.json")["cuota_monedas"]["series"] if "SIN" not in x["detalle"]]
    b = max(s, key=lambda x: x["mes"])
    yield "Cuota del yuan en Swift", ("indicadores-manual " + a["fecha"], a["valor"]), ("swift-liquidacion " + b["mes"], b["rmb_cuota_pct"])


def cofer():
    m = lee("indicadores-manual.json")["_bloques"]["monedas"]
    u = max(lee("reservas-oficiales.json")["cofer"]["series"], key=lambda x: x["trimestre"])
    for clave, col in (("cofer_usd_pct", "Dólar"), ("cofer_rmb_pct", "Yuan")):
        yield "Reservas en " + col.lower(), ("indicadores-manual " + m[clave]["fecha"], m[clave]["valor"]), ("reservas-oficiales " + u["trimestre"], u[col])


def fmi_duplicado():
    b = lee("indicadores-manual.json")["_bloques"]
    for pais, datos in b["potencias_fmi"].items():
        otro = b["brics_fmi"].get(pais)
        if not isinstance(datos, dict) or not isinstance(otro, dict):
            continue
        for k, v in datos.items():
            if isinstance(v, dict) and "valor" in v and k in otro:
                yield "FMI %s %s" % (pais, k), ("potencias", v["valor"]), ("brics", otro[k]["valor"])


def main():
    avisos, total = [], 0
    for grupo in (tipo_bce, swift_rmb, cofer, fmi_duplicado):
        try:
            for nombre, (de_a, a), (de_b, b) in grupo():
                total += 1
                if a is None or b is None or abs(float(a) - float(b)) > 0.005:
                    avisos.append("%s: %s dice %s y %s dice %s" % (nombre, de_a, a, de_b, b))
        except (KeyError, StopIteration, ValueError, TypeError) as e:
            avisos.append("comparación %s no se pudo hacer: %r" % (grupo.__name__, e))
    for a in avisos:
        print(" -", a)
    print("coherencia: %d cifras comparadas, %d avisos" % (total, len(avisos)))
    return 1 if avisos else 0


if __name__ == "__main__":
    sys.exit(main())
