"""«Qué ha cambiado» (sin IA): compara las capas de hoy con las de días atrás usando el historial de git.

Salida: explorador/cambios.json (lo pinta la Órbita) y, con --parte, research/partes/AAAA-Sss.md (parte semanal).
Uso: python scripts/construir_cambios.py [--parte]
Necesita el historial completo (en GitHub Actions: fetch-depth: 0).
"""
import datetime as dt
import json
import subprocess
import sys
import tomllib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DIAS = 14
HOY = dt.date.today()


def git(*args):
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else ""


def actual(ruta):
    return json.loads((RAIZ / ruta).read_text(encoding="utf-8"))


def antiguo(ruta, limite):
    """Contenido del archivo en el último commit anterior a las 00:00 del día límite."""
    sha = git("rev-list", "-1", "--before=%s 00:00" % limite.isoformat(), "HEAD", "--", ruta).strip()
    if not sha:
        return None
    try:
        return json.loads(git("show", "%s:%s" % (sha, ruta)))
    except ValueError:
        return None


def clave_mov(m):
    return (m.get("actor"), m.get("fecha"), (m.get("texto") or "")[:40])


def clave_voz(v):
    return v.get("id") or (v.get("quien"), v.get("cuando"), (v.get("texto") or "")[:40])


def nuevos(ruta, lista, clave):
    """Elementos presentes hoy que no estaban hace N días, con el día en que aparecieron."""
    hoy = actual(ruta)[lista]
    alta = {}
    for atras in range(DIAS, -1, -1):          # de lo más antiguo a hoy
        dia = HOY - dt.timedelta(days=atras)
        foto = actual(ruta) if atras == 0 else antiguo(ruta, dia + dt.timedelta(days=1))
        if foto is None:
            continue
        for x in foto.get(lista, []):
            alta.setdefault(clave(x), (atras, dia))
    return [(alta[clave(x)][1].isoformat(), x) for x in hoy if clave(x) in alta and alta[clave(x)][0] < DIAS]


def cifras_de(d):
    out = {}

    def baja(o, ruta):
        if isinstance(o, dict):
            if "valor" in o and "fecha" in o:
                out[ruta] = (o["valor"], o["fecha"])
                return
            for k, v in o.items():
                baja(v, ruta + (k,))

    baja(d or {}, ())
    return out


def cifras_cambiadas():
    ruta = "explorador/indicadores-manual.json"
    hoy = cifras_de(actual(ruta))
    res, visto = [], set()
    previo = cifras_de(antiguo(ruta, HOY - dt.timedelta(days=DIAS - 1)))
    for atras in range(DIAS - 1, -1, -1):
        dia = HOY - dt.timedelta(days=atras)
        foto = hoy if atras == 0 else cifras_de(antiguo(ruta, dia + dt.timedelta(days=1)))
        for k, (val, per) in foto.items():
            a = previo.get(k)
            if a and a != (val, per) and a[0] != val and (k, val) not in visto:
                visto.add((k, val))
                que = " · ".join(x for x in k if x not in ("_bloques", "indicadores"))
                res.append({"alta": dia.isoformat(), "que": que, "antes": a[0], "despues": val, "periodo": per})
        previo = foto or previo
    return res


def proximos(dias=8):
    with open(RAIZ / "eventos" / "calendario.toml", "rb") as f:
        ev = tomllib.load(f).get("eventos", [])
    fin = (HOY + dt.timedelta(days=dias)).isoformat()
    sel = [e for e in ev if HOY.isoformat() <= str(e.get("fecha", "")) <= fin]
    return [{"fecha": str(e["fecha"]), "titulo": e.get("titulo"), "impacto": e.get("impacto"), "url": e.get("fuente")}
            for e in sorted(sel, key=lambda e: str(e["fecha"]))]


def desmentidos(dias=DIAS):
    lim = (HOY - dt.timedelta(days=dias)).isoformat()
    return [{"alta": e.get("verificado"), "estado": e.get("estado"), "titulo": e.get("contiene"), "con": e.get("con"), "url": e.get("url")}
            for e in actual("eventos/verificados.json").get("eventos", [])
            if str(e.get("verificado", "")) >= lim and e.get("estado") in ("desmentido", "matizado", "dudoso")]


def construir():
    mov = [{"alta": a, "fecha": m.get("fecha"), "actor": m.get("actor"), "texto": m.get("texto"), "nivel": m.get("nivel"),
            "capa": m.get("capa"), "url": m.get("url")} for a, m in nuevos("explorador/datos.json", "movimientos", clave_mov)]
    voz = [{"alta": a, "fecha": v.get("cuando"), "quien": v.get("quien"), "texto": v.get("texto"), "nivel": v.get("nivel"),
            "id": v.get("id")} for a, v in nuevos("explorador/voces.json", "voces", clave_voz)]
    orden = lambda x: (x["alta"], str(x.get("fecha") or ""))
    return {"generado": HOY.isoformat(), "dias": DIAS, "movimientos": sorted(mov, key=orden, reverse=True)[:200],
            "voces": sorted(voz, key=orden, reverse=True)[:100], "cifras": sorted(cifras_cambiadas(), key=lambda x: x["alta"], reverse=True),
            "proximos": proximos(), "dudas": desmentidos()}


def parte(c):
    """Parte semanal de una página en Markdown."""
    lim = (HOY - dt.timedelta(days=7)).isoformat()
    rec = lambda l: [x for x in l if str(x.get("alta") or "") > lim]
    peso = {"P": 0, "S": 1}
    mov = sorted([m for m in rec(c["movimientos"]) if str(m["fecha"]) > lim], key=lambda m: str(m["fecha"]), reverse=True)
    vistos, variado = set(), []
    for m in sorted(mov, key=lambda m: peso.get(m["nivel"], 2)):
        if m["capa"] not in vistos:
            vistos.add(m["capa"])
            variado.append(m)
    mov = variado
    iso = HOY.isocalendar()
    L = ["# Parte semanal %d-S%02d (generado el %s, sin IA)" % (iso[0], iso[1], HOY.isoformat()), "",
         "Informativo; no es recomendación. P = fuente primaria, S = secundaria.", "", "## Cambios de la semana"]
    L += ["- %s · %s [%s]: %s" % (m["fecha"], m["actor"], m["nivel"] or "?", m["texto"]) for m in mov[:5]] or ["- Sin movimientos nuevos."]
    L += ["", "## Cifras que se movieron"]
    L += ["- %s: %s → %s (%s)" % (x["que"], x["antes"], x["despues"], x["periodo"]) for x in rec(c["cifras"])[:10]] or ["- Ninguna."]
    L += ["", "## Próximas citas"]
    L += ["- %s · %s (impacto %s)" % (e["fecha"], e["titulo"], e["impacto"]) for e in c["proximos"][:8]] or ["- Sin citas en el calendario."]
    L += ["", "## Matizado, dudoso o desmentido"]
    L += ["- %s: %s. %s" % (d["estado"], d["titulo"], d["con"]) for d in rec(c["dudas"])[:8]] or ["- Nada anotado esta semana."]
    destino = RAIZ / "research" / "partes"
    destino.mkdir(exist_ok=True)
    ruta = destino / ("%d-S%02d.md" % (iso[0], iso[1]))
    ruta.write_text("\n".join(L) + "\n", encoding="utf-8")
    return ruta


def main():
    c = construir()
    (RAIZ / "explorador" / "cambios.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("cambios.json: %d movimientos, %d voces, %d cifras, %d citas, %d dudas" % tuple(len(c[k]) for k in ("movimientos", "voces", "cifras", "proximos", "dudas")))
    if "--parte" in sys.argv:
        print("parte:", parte(c).relative_to(RAIZ))


if __name__ == "__main__":
    main()
