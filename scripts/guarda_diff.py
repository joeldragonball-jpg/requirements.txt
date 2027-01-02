#!/usr/bin/env python3
"""Guarda de diff para los lectores automaticos (sin IA, sin red, solo git y stdlib).

Compara cada archivo modificado de explorador/ con su version en HEAD (git show HEAD:ruta) y marca
como DEGRADADO el que:
  1. pierde mas del 30 % de tamano,
  2. pierde claves de primer nivel,
  3. tiene una lista de primer nivel con mas de un 20 % menos de elementos (o un .jsonl con menos lineas),
  4. tiene una fecha maxima en campos 'leido' / 'actualizado' / 'generado' anterior a la de HEAD.
Salida: codigo 0 si todo va bien, 1 si hay archivos degradados. Con --restaurar, los degradados se
devuelven a HEAD (git checkout HEAD -- archivo) y el resto se conserva; en ese caso sale con 0 tras avisar
(los avisos salen como ::warning:: para GitHub Actions).
Uso: python scripts/guarda_diff.py [--restaurar] [--dir explorador] [archivo ...]
"""
import json, os, re, subprocess, sys

# Series que rotan ventana o cambian de contenido legitimamente: no se vigilan.
EXCEPCIONES = [
    "edgar.json",              # ventana de 30 dias de filings
    "etf-historial.jsonl",     # historial que se reescribe
    "precios_vivos.json",      # precios horarios (workflow precios.yml)
    "precios_r00.json",
    "frescura.json",           # lo regenera el propio sistema de frescura
]
MAX_BAJADA_TAMANO = 0.30
MAX_BAJADA_LISTA = 0.20
CAMPOS_FECHA = ("leido", "actualizado", "generado")
# 2-ene-2027: que estas claves encojan o desaparezcan es una MEJORA (la fuente ya responde), no una pérdida.
SEÑALES_DE_FALLO = ("fallos", "errores", "conservado_sin_actualizar")
RE_FECHA = re.compile(r"^(\d{4}-\d{2}-\d{2})")

os.environ.setdefault("PYTHONIOENCODING", "utf-8")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def git(*args, binario=False):
    r = subprocess.run(["git", *args], capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout if binario else r.stdout.decode("utf-8", "replace")


def fechas_max(obj, acc=None):
    """Fecha maxima (AAAA-MM-DD) por campo vigilado, a cualquier profundidad."""
    if acc is None:
        acc = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in CAMPOS_FECHA and isinstance(v, str):
                m = RE_FECHA.match(v)
                if m and m.group(1) > acc.get(k, ""):
                    acc[k] = m.group(1)
            else:
                fechas_max(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            fechas_max(v, acc)
    return acc


IDENTIDAD = ("id", "nombre", "ccaa", "clave", "periodo", "anio", "fecha", "mes")


def perdidas(a, b, ruta="", acc=None):
    """Pérdidas a CUALQUIER nivel (22-dic): claves que desaparecen, registros identificables que ya no están y marcas «revisado».
    Devuelve dos listas: graves (se pierde una revisión a mano) y avisos (el resto; puede ser una rotación legítima)."""
    if acc is None:
        acc = ([], [])
    graves, avisos = acc
    if isinstance(a, dict) and isinstance(b, dict):
        for k, v in a.items():
            if k in SEÑALES_DE_FALLO:
                continue
            if k not in b:
                (graves if k == "revisado" else avisos).append(f"{ruta}.{k}")
            else:
                perdidas(v, b[k], f"{ruta}.{k}", acc)
    elif isinstance(a, list) and isinstance(b, list):
        campo = next((c for c in IDENTIDAD if a and all(isinstance(x, dict) and isinstance(x.get(c), (str, int)) for x in a)), None)
        if campo:
            nuevos = {x.get(campo): x for x in b if isinstance(x, dict)}
            for x in a:
                y = nuevos.get(x[campo])
                if y is None:
                    (graves if "revisado" in x else avisos).append(f"{ruta}[{x[campo]}]")
                else:
                    perdidas(x, y, f"{ruta}[{x[campo]}]", acc)
        elif len(b) < len(a):
            avisos.append(f"{ruta} ({len(a)} -> {len(b)} elementos)")
    return acc


def revisar(ruta):
    """Devuelve lista de motivos (vacia = correcto)."""
    viejo = git("show", f"HEAD:{ruta}", binario=True)
    if viejo is None:
        return []  # archivo nuevo: nada que comparar
    try:
        nuevo = open(ruta, "rb").read()
    except FileNotFoundError:
        return ["el archivo ha desaparecido"]
    motivos = []
    if len(viejo) > 0 and len(nuevo) < len(viejo) * (1 - MAX_BAJADA_TAMANO):
        motivos.append(f"el tamano baja {100 - 100 * len(nuevo) // len(viejo)} % ({len(viejo)} -> {len(nuevo)} bytes)")
    if ruta.endswith(".jsonl"):
        lv, ln = viejo.count(b"\n"), nuevo.count(b"\n")
        if lv and ln < lv * (1 - MAX_BAJADA_LISTA):
            motivos.append(f"el .jsonl pierde lineas ({lv} -> {ln})")
        return motivos
    if not ruta.endswith(".json"):
        return motivos
    try:
        a = json.loads(viejo.decode("utf-8-sig"))
    except Exception:
        return motivos  # HEAD ya estaba roto: no se puede comparar
    try:
        b = json.loads(nuevo.decode("utf-8-sig"))
    except Exception as e:
        return motivos + [f"JSON invalido ({e})"]
    if isinstance(a, dict) and isinstance(b, dict):
        faltan = sorted(set(a) - set(b) - set(SEÑALES_DE_FALLO))
        if faltan:
            motivos.append("desaparecen claves de primer nivel: " + ", ".join(faltan[:8]) + (" ..." if len(faltan) > 8 else ""))
        for k, va in a.items():
            vb = b.get(k)
            if k not in SEÑALES_DE_FALLO and isinstance(va, list) and isinstance(vb, list) and va and len(vb) < len(va) * (1 - MAX_BAJADA_LISTA):
                motivos.append(f"la lista '{k}' pasa de {len(va)} a {len(vb)} elementos")
    elif isinstance(a, list) and isinstance(b, list):
        if a and len(b) < len(a) * (1 - MAX_BAJADA_LISTA):
            motivos.append(f"la lista raiz pasa de {len(a)} a {len(b)} elementos")
    graves, avisos = perdidas(a, b)
    if graves:
        motivos.append("se pierde algo revisado a mano: " + ", ".join(graves[:5]))
    if avisos:
        print(f"::warning::guarda_diff: {ruta}: {len(avisos)} pérdida(s) dentro del archivo (no se restaura, revisar): " + ", ".join(avisos[:5]))
    fa, fb = fechas_max(a), fechas_max(b)
    for k, va in fa.items():
        if fb.get(k, "") < va:
            motivos.append(f"la fecha maxima de '{k}' retrocede ({va} -> {fb.get(k, 'sin fecha')})")
    return motivos


def main(argv):
    restaurar = "--restaurar" in argv
    directorio = "explorador"
    if "--dir" in argv:
        directorio = argv[argv.index("--dir") + 1]
    explicitos = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] != "--dir")]
    if explicitos:
        archivos = [a.replace("\\", "/") for a in explicitos]
    else:
        salida = git("diff", "--name-only", "HEAD", "--", directorio) or ""
        archivos = [l.strip() for l in salida.splitlines() if l.strip()]
    degradados = {}
    for ruta in archivos:
        if os.path.basename(ruta) in EXCEPCIONES:
            continue
        m = revisar(ruta)
        if m:
            degradados[ruta] = m
    for ruta, m in degradados.items():
        print(f"::warning::guarda_diff: {ruta} DEGRADADO: " + "; ".join(m))
        if restaurar:
            r = subprocess.run(["git", "checkout", "HEAD", "--", ruta], capture_output=True)
            print(f"   -> {'restaurado a HEAD' if r.returncode == 0 else 'NO se pudo restaurar'}: {ruta}")
    if not degradados:
        print(f"guarda_diff: {len(archivos)} archivo(s) modificado(s) revisado(s), sin degradacion.")
        return 0
    return 0 if restaurar else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
