"""Lector de la lista SDN de OFAC (sin IA, solo stdlib, una descarga, timeout 30 s).

Descarga SDN.CSV oficial del Tesoro de EE. UU., lo compara con el estado guardado
(explorador/ofac-estado.json: solo conteos, hash de IDs e ID máximo; NO la lista) y escribe
un resumen pequeño en explorador/regulacion.json > ofac_sdn (filtrado: Irán, Rusia, cripto).

Uso:  python scripts/leer_ofac.py            -> descarga y escribe
      python scripts/leer_ofac.py --seco     -> descarga y muestra, sin escribir nada
Si la descarga o el formato fallan: sale con código 1 y NO toca ningún archivo.
No se añade a ningún workflow."""
import csv
import hashlib
import io
import json
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

URL = "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN.CSV"
RAIZ = Path(__file__).resolve().parent.parent
ESTADO = RAIZ / "explorador" / "ofac-estado.json"
DESTINO = RAIZ / "explorador" / "regulacion.json"
MAX_NUEVOS = 12          # entradas nuevas que se listan por categoría
RE_CRIPTO = re.compile(r"Digital Currency Address - (XBT|ETH|XRP|USDT)\b")


def descargar():
    peticion = urllib.request.Request(URL)
    with urllib.request.urlopen(peticion, timeout=30) as r:
        datos = r.read()
        final = r.geturl()
    m = re.search(r"/(\d{4}-\d{2}-\d{2})/", final.split("?")[0])
    return datos.decode("latin-1"), (m.group(1) if m else None)


def programas(campo):
    return [p.strip() for p in campo.replace("] [", "|").strip("[] ").split("|") if p.strip()]


def categorias(filas):
    """Devuelve {categoria: {ent_num: (nombre, programas)}}. Un mismo registro puede estar en varias."""
    cats = {"iran": {}, "rusia": {}, "cripto": {}}
    cripto_monedas = {"XBT": 0, "ETH": 0, "XRP": 0, "USDT": 0}
    for f in filas:
        if len(f) < 12 or not f[0].strip().isdigit():
            continue
        ent, nombre, prog, nota = int(f[0]), f[1].strip(), programas(f[3]), f[11]
        if any(p.startswith("IRAN") or p in ("IRGC", "IFSR") for p in prog):
            cats["iran"][ent] = (nombre, prog)
        if any(p.startswith("RUSSIA") or p.startswith("UKRAINE") or "RUSSIA" in p for p in prog):
            cats["rusia"][ent] = (nombre, prog)
        monedas = set(RE_CRIPTO.findall(nota))
        if monedas:
            cats["cripto"][ent] = (nombre, prog)
            for mo in monedas:
                cripto_monedas[mo] += 1
    return cats, cripto_monedas


def huella(ids):
    return hashlib.sha256(",".join(str(i) for i in sorted(ids)).encode()).hexdigest()[:16]


def main():
    seco = "--seco" in sys.argv
    try:
        texto, publicada = descargar()
        filas = list(csv.reader(io.StringIO(texto)))
    except Exception as e:  # red, HTTP, decodificación
        print(f"ERROR descarga/lectura: {type(e).__name__}: {e}. No se escribe nada.")
        return 1
    ids = {int(f[0]) for f in filas if len(f) >= 12 and f[0].strip().isdigit()}
    if len(ids) < 10000:
        print(f"ERROR: solo {len(ids)} registros (formato inesperado). No se escribe nada.")
        return 1
    cats, monedas = categorias(filas)
    if not all(cats[k] for k in ("iran", "rusia", "cripto")):
        print("ERROR: una categoría salió vacía (formato inesperado). No se escribe nada.")
        return 1

    previo = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else None
    hoy = date.today().isoformat()
    nuevo = {
        "fecha_lectura": hoy,
        "publicada": publicada,
        "total": len(ids),
        "id_max": max(ids),
        "huella_ids": huella(ids),
        "categorias": {k: {"n": len(v), "id_max": max(v), "huella": huella(v)} for k, v in cats.items()},
        "cripto_por_moneda": monedas,
    }

    resumen = {
        "fuente": "OFAC (Tesoro de EE. UU.), lista SDN, SDN.CSV oficial [P]",
        "url": URL,
        "fecha_lectura": hoy,
        "publicada": publicada,
        "total_registros": len(ids),
        "por_categoria": {k: len(v) for k, v in cats.items()},
        "cripto_por_moneda": monedas,
    }
    if previo is None:
        resumen["cambios"] = "Línea base: primera lectura, sin comparación posible."
    else:
        cambios = {"desde": previo.get("fecha_lectura"), "total": len(ids) - previo["total"]}
        # Entradas nuevas: se identifican por ID mayor que el máximo anterior (aproximación: OFAC asigna
        # IDs crecientes, pero un ID antiguo reutilizado o reintroducido no se detecta; ver informe).
        for k, v in cats.items():
            ant = previo["categorias"][k]
            nuevas = sorted(i for i in v if i > ant["id_max"])
            cambios[k] = {
                "delta_n": len(v) - ant["n"],
                "huella_cambia": huella(v) != ant["huella"],
                "nuevas_por_id": [{"ent_num": i, "nombre": v[i][0], "programas": v[i][1]}
                                  for i in nuevas[:MAX_NUEVOS]],
                "nuevas_total": len(nuevas),
            }
        cambios["huella_total_cambia"] = nuevo["huella_ids"] != previo["huella_ids"]
        resumen["cambios"] = cambios
    resumen["limitaciones"] = ("Solo conteos y huella de IDs (no se guarda la lista). Las bajas y los cambios "
                               "de programa de entradas antiguas se ven como delta de conteo o huella, sin nombre. "
                               "Filtro cripto: direcciones XBT/ETH/XRP/USDT en el campo de observaciones.")

    if seco:
        print(json.dumps(resumen, indent=2, ensure_ascii=False))
        return 0

    texto_reg = DESTINO.read_bytes().decode("utf-8")
    d = json.loads(texto_reg)
    esperado = json.dumps(d, indent=2, ensure_ascii=False).replace("\n", "\r\n") + "\r\n"
    if esperado != texto_reg:
        print("ERROR: regulacion.json no es reserializable idéntico; no se toca.")
        return 1
    d["ofac_sdn"] = resumen
    DESTINO.write_bytes((json.dumps(d, indent=2, ensure_ascii=False).replace("\n", "\r\n") + "\r\n").encode("utf-8"))
    ESTADO.write_bytes((json.dumps(nuevo, indent=2, ensure_ascii=False).replace("\n", "\r\n") + "\r\n").encode("utf-8"))
    print(f"OK: {len(ids)} registros; {resumen['por_categoria']}; cripto {monedas}; publicada {publicada}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
