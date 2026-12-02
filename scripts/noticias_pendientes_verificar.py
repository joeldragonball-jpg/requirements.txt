"""Noticias vigentes del bot (Órbita) sin registro en eventos/verificados.json. Sin red, sin IA, solo lectura.
Uso: python scripts/noticias_pendientes_verificar.py [-n N] [--json]
Fuente: movimientos con origen «noticia» de explorador/datos.json (los que pinta la Órbita). Casa con la misma regla que las
vistas (contiene >= 25 caracteres normalizados + ±3 días). Orden: capa y, dentro, nota del bot y fecha descendentes."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from noticias_a_orbita import DATOS, leer_verificados, registro_de  # noqa: E402


def pendientes():
    d = json.loads(DATOS.read_text(encoding="utf-8"))
    regs = leer_verificados()
    capas = {c.get("id"): c.get("nombre", c.get("id")) for c in d.get("capas", []) if isinstance(c, dict)}
    out = []
    for m in d.get("movimientos", []):
        if m.get("origen") != "noticia" or registro_de(m.get("texto"), m.get("fecha"), regs):
            continue
        out.append({"capa": m.get("capa"), "capa_nombre": capas.get(m.get("capa"), m.get("capa")), "nota": m.get("nota_bot", 0),
                    "titulo": m.get("texto"), "fecha": m.get("fecha"), "fuente": m.get("actor"), "url": m.get("url")})
    out.sort(key=lambda x: (str(x["capa"]), -int(x["nota"] or 0), "".join(chr(255 - ord(c)) for c in str(x["fecha"]))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=0, help="máximo de noticias (0 = todas)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    lista = pendientes()
    if a.n:
        lista = lista[:a.n]
    if a.json:
        print(json.dumps(lista, ensure_ascii=False, indent=2))
        return
    print(f"Noticias vigentes sin contrastar: {len(lista)}")
    for x in lista:
        print(f"- [{x['capa_nombre']}] nota {x['nota']} · {x['fecha']} · {x['fuente']}\n  {x['titulo']}\n  {x['url']}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
