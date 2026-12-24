"""Historial de las redes (sin IA): se saca del propio historial de git.

Salida: explorador/cadenas-historial.json con (1) cambios de grado del semáforo poscuántico y (2) una foto por día
de TVL y stablecoins por red (DefiLlama, nivel S). Necesita el historial completo (en Actions: fetch-depth: 0).
Uso: python scripts/historial_cadenas.py
"""
import json
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "explorador" / "cadenas-historial.json"


def git(*args):
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else ""


def versiones(ruta):
    """(fecha, contenido) de cada commit del archivo, de viejo a nuevo, más la copia de trabajo."""
    for linea in git("log", "--reverse", "--format=%H %ad", "--date=short", "--", ruta).split("\n"):
        if not linea:
            continue
        sha, fecha = linea.split()
        try:
            yield fecha, json.loads(git("show", "%s:%s" % (sha, ruta)))
        except ValueError:
            pass
    d = json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
    yield (d.get("cuantica", {}).get("_actualizado") or d.get("_actualizado", ""))[:10], d


def main():
    previo = json.loads(SALIDA.read_text(encoding="utf-8")) if SALIDA.exists() else {}
    grados, ultimo = [], {}
    for fecha, d in versiones("explorador/cadenas.json"):
        for r in d.get("cuantica", {}).get("redes", []):
            antes = ultimo.get(r["red"])
            if antes != r["grado"]:
                grados.append({"fecha": fecha, "red": r["red"], "antes": antes, "ahora": r["grado"]})
                ultimo[r["red"]] = r["grado"]
    uso = {f["fecha"]: f["redes"] for f in previo.get("uso", [])}   # una foto al día; no se pierde si git es parcial
    for _, d in versiones("explorador/cadenas-onchain.json"):
        dia = d.get("_actualizado", "")[:10]
        foto = {}
        for red, v in d.get("redes", {}).items():
            t, s = v.get("tvl_usd"), v.get("stablecoins_usd")
            if t is not None or s is not None:
                foto[red] = [None if t is None else round(t / 1e6, 1), None if s is None else round(s / 1e6, 1)]
        if dia and foto:
            uso[dia] = foto
    SALIDA.write_text(json.dumps({"nota": "uso: [TVL, stablecoins] en M$ (DefiLlama, nivel S). grados: cambios del semáforo poscuántico.",
                                  "grados": grados, "uso": [{"fecha": f, "redes": uso[f]} for f in sorted(uso)]},
                                 ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print("cadenas-historial: %d cambios de grado, %d días de uso" % (len(grados), len(uso)))


if __name__ == "__main__":
    main()
