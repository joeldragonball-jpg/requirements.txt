#!/usr/bin/env python3
"""Refresca en explorador/espana-macro.json las cifras que el INE publica por API (IPC, EPA, PIB, coste laboral, salarios). Sin IA ni claves.
Solo toca los registros con `serie_ine`; afiliación, paro registrado, SMI y tipos tienen otra fuente y no se tocan.
Uso: python scripts/actualizar_espana_ine.py [--probar]"""
import datetime as dt, json, sys, time, urllib.request
from pathlib import Path

RUTA = Path(__file__).resolve().parent.parent / "explorador" / "espana-macro.json"
API = "https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{}?nult=14&tip=A"
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()
BLOQUES = ("ipc", "epa", "pib", "salarios_smi")


def periodo(d):
    """Etiqueta del periodo de un dato del INE: «nov-2026», «3T-2026» o «2024»."""
    t = str(d.get("T3_Periodo") or "")
    if t.startswith("M") and t[1:].isdigit():
        return f"{MESES[int(t[1:]) - 1]}-{d['Anyo']}"
    if t.startswith("T") and t[1:].isdigit():
        return f"{t[1:]}T-{d['Anyo']}"
    return str(d["Anyo"])


def leer(codigo):
    """[(periodo, valor)] de más antiguo a más reciente, sin huecos."""
    for intento in (1, 2, 3):
        try:
            with urllib.request.urlopen(API.format(codigo), timeout=40) as r:
                datos = json.load(r)["Data"]
            return [(periodo(x), x["Valor"]) for x in datos if x.get("Valor") is not None]
        except Exception:
            if intento == 3:
                raise
            time.sleep(3 * intento)


def decimales(v):
    s = repr(v)
    return len(s.split(".")[1]) if isinstance(v, float) and "." in s else 0


def mismo_un_anio(serie):
    """El dato del mismo mes o trimestre del año anterior, o None."""
    p = serie[-1][0]
    if "-" not in p:
        return None
    pre, anio = p.split("-")
    buscado = f"{pre}-{int(anio) - 1}"
    return next(((a, b) for a, b in serie if a == buscado), None)


def actualiza_registro(n, serie):
    dec = max(decimales(n.get("valor")), 1)
    red = lambda v: round(v, dec)
    p, v = serie[-1]
    n["valor"] = red(v)
    if "periodo" in n:
        n["periodo"] = p
    if len(serie) > 1:
        for vieja in ("anterior_sep", "anterior_2T"):
            n.pop(vieja, None)
        n["anterior"] = {"periodo": serie[-2][0], "valor": red(serie[-2][1])}
    n.pop("hace_un_anio_3T2025", None)
    h = mismo_un_anio(serie)
    if h:
        n["hace_un_anio"] = {"periodo": h[0], "valor": red(h[1])}


def registros(o):
    if isinstance(o, dict):
        if "serie_ine" in o:
            yield o
        else:
            for v in o.values():
                yield from registros(v)
    elif isinstance(o, list):
        for v in o:
            yield from registros(v)


def num(v):
    return f"{v:.1f}".replace(".", ",")


def notas(d, series):
    """Las notas que citan cifras del mes se regeneran para que no se queden con el dato anterior."""
    ipc = d["ipc"]
    general = series["IPC290750"][-1][1]
    mes = series["IPC290750"][-1][0]
    for n in registros(ipc):
        if n["serie_ine"] == "IPC292578":
            n["nota"] = f"Quita el efecto de cambios de impuestos: la diferencia con el {num(general)} % publicado es {num(n['valor'] - general)} pp."
        elif n["serie_ine"] == "IPC293490" and n in ipc.get("impuestos_constantes", []):
            n["nota"] = "Subyacente calculada a impuestos constantes."
    ge = ipc.get("grupos_especiales")
    if ge and "IPC292510" in series:
        sub = series["IPC292510"][-1][1]
        ge["nota"] = (f"Subyacente {num(sub)} % frente a general {num(general)} % ({mes}); la diferencia es {num(general - sub)} pp. "
                      "La subyacente excluye energía y alimentos sin elaborar.")
        ge["periodo"] = mes
    for n in d.get("salarios_smi", {}).get("smi", []):
        if "Con IPC al" in str(n.get("nota")):
            base = n["nota"].split(" Con IPC al")[0]
            resta = general - 3.1
            n["nota"] = f"{base} Con IPC al {num(general)} % en {mes}, la subida queda {num(abs(resta))} pp por {'debajo' if resta > 0 else 'encima'} (cálculo propio)."
    for n in d.get("salarios_smi", {}).get("coste_laboral_etcl", []):
        s = series.get(n["serie_ine"])
        h = s and mismo_un_anio(s)
        if h:
            base = "Coste para la empresa (incluye cotizaciones), no sueldo del trabajador." if n["serie_ine"] == "ETCL68" else "Industria, construcción y servicios."
            n["nota"] = f"{base} Variación sobre {h[0]}: {num((s[-1][1] / h[1] - 1) * 100)} % (cálculo propio)."


def temporalidad(d, series):
    t = d["epa"].get("temporalidad")
    if not t or "EPA417633" not in series or "EPA422775" not in series:
        return
    temp, asal = dict(series["EPA417633"]), dict(series["EPA422775"])
    comunes = [p for p, _ in series["EPA417633"] if p in asal]
    if not comunes:
        return
    tasas = [(p, temp[p] / asal[p] * 100) for p in comunes]
    c = t.setdefault("tasa_temporalidad_calculada", {})
    c.setdefault("valor", 0.1)
    c["valor"] = float(c["valor"])
    actualiza_registro(c, tasas)
    t["periodo"] = comunes[-1]


def main():
    probar = "--probar" in sys.argv
    original = RUTA.read_bytes()
    d = json.loads(original)
    antes = json.dumps(d, ensure_ascii=False, sort_keys=True)
    series, fallos = {}, []
    for b in BLOQUES:
        for n in registros(d.get(b)):
            c = n["serie_ine"]
            if c not in series:
                try:
                    series[c] = leer(c)
                except Exception as e:
                    fallos.append(f"{c}: {type(e).__name__}")
    if len(fallos) > len(series):
        print("El INE no responde; no se toca nada.", fallos[:5])
        return 1

    cambios = []
    for b in BLOQUES:
        bloque = d.get(b)
        nuevos = set()
        for n in registros(bloque):
            s = series.get(n["serie_ine"])
            if not s:
                continue
            viejo = n.get("valor")
            p, v = s[-1]
            guardado = n.get("periodo") or (bloque.get("periodo") if isinstance(bloque, dict) else None)
            # Mismo periodo y mismo valor redondeado: no se reescribe nada (sin cambios de formato gratuitos)
            if viejo is not None and round(v, max(decimales(viejo), 1)) == viejo and guardado in (p, None):
                continue
            actualiza_registro(n, s)
            nuevos.add(p)
            cambios.append(f"{b} {n['serie_ine']}: {viejo} -> {n['valor']} ({p})")
        if nuevos and isinstance(bloque, dict) and "periodo" in bloque:
            bloque["periodo"] = max(nuevos, key=lambda x: (x.split("-")[-1], MESES.index(x[:3]) if x[:3] in MESES else int(x[0]) * 3))
            bloque.pop("publicado", None)
            bloque["leido"] = dt.date.today().isoformat()
    if cambios:
        notas(d, series)
        temporalidad(d, series)
    if json.dumps(d, ensure_ascii=False, sort_keys=True) == antes:
        print("Sin cambios en el INE.", f"Series leídas: {len(series)}; fallos: {len(fallos)}")
        return 0
    d["leido"] = dt.date.today().isoformat()
    print("\n".join(cambios))
    print(f"{len(cambios)} cifras cambiadas; series leídas {len(series)}; fallos {fallos}")
    if not probar:
        texto = json.dumps(d, ensure_ascii=False, indent=1)
        if b"\r\n" in original:
            texto = texto.replace("\n", "\r\n")
        RUTA.write_bytes(texto.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
