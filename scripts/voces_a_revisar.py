#!/usr/bin/env python3
"""Cola diaria de seguimiento de voces (local, sin IA, sin red).

Lee explorador/voces.json y puntúa qué voces conviene volver a mirar hoy:
  - plazo prometido vencido o a punto de vencer
  - proxima_cita (fecha) ya pasada o dentro de 3 días
  - revisar_en con fecha ya pasada (las de texto libre puntúan menos)
  - sin_confirmar / contradicha sin comprobar hace tiempo
  - capas lentas con mucho peso (reg, stable, cbdc, deposit)
  - nunca comprobadas (sin comprobado_el)
Uso: python scripts/voces_a_revisar.py [-n 10] [--json]
Escribe nada; solo imprime. La rutina W20 lee esta salida y decide.
"""
import argparse, json, re, sys
from datetime import date, datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PESO_CAPA = {"reg": 2, "stable": 2, "cbdc": 2, "deposit": 1, "token": 1, "fondos": 1, "custodia": 1, "puente": 1, "deuda": 1}


def fecha(s):
    if not s:
        return None
    s = str(s).strip()
    try:
        return datetime.strptime(s[:10], "%Y-%m-%d").date()
    except ValueError:
        pass
    try:   # 3-dic: «AAAA-MM» = durante ese mes; vence el último día (antes «2026-12» salía vencido el 1-dic)
        d = datetime.strptime(s[:7], "%Y-%m").date()
        return (d.replace(day=28) + timedelta(days=4)).replace(day=1) - timedelta(days=1)
    except ValueError:
        return None


def puntuar(v, hoy):
    p, razones = 0, []
    pl = v.get("plazo") or {}
    pr = fecha(pl.get("prometido"))
    if pr and pl.get("estado") not in ("cumplido", "incumplido"):
        d = (pr - hoy).days
        if d < 0:
            p += 5; razones.append(f"plazo prometido {pl.get('prometido')} vencido sin cerrar")
        elif d <= 14:
            p += 3; razones.append(f"plazo prometido {pl.get('prometido')} en {d} días")
    pc = fecha(v.get("proxima_cita"))
    if pc:
        d = (pc - hoy).days
        if d <= 3:
            p += 4; razones.append(f"próxima cita {v['proxima_cita']}" + (" ya pasada" if d < 0 else f" en {d} días"))
    re_ = v.get("revisar_en")
    if re_:
        f = fecha(re_)
        if f and f <= hoy:
            p += 4; razones.append(f"revisar_en {re_} cumplido")
        elif not f:
            p += 1; razones.append(f"revisar_en: «{str(re_)[:50]}»")
    cf = v.get("conf")
    ult = fecha(v.get("comprobado_el"))
    edad = (hoy - ult).days if ult else None
    if ult is None:
        p += 2; razones.append("nunca comprobada")
    elif edad >= 14:
        p += 1; razones.append(f"comprobada hace {edad} días")
    if cf in ("sin_confirmar", "contradicha"):
        p += 2; razones.append(f"conf {cf}")
        if edad is not None and edad >= 5:
            p += 1
    p += max((PESO_CAPA.get(c, 0) for c in v.get("capas", [])), default=0) * 0.5
    return p, razones


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=10)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    d = json.loads((RAIZ / "explorador" / "voces.json").read_text(encoding="utf8"))
    voces = d["voces"] if isinstance(d, dict) else d
    hoy = date.today()
    cola = []
    for v in voces:
        p, r = puntuar(v, hoy)
        if p >= 3:
            cola.append((p, v, r))
    cola.sort(key=lambda x: (-x[0], x[1]["id"]))
    top = cola[: a.n]
    if a.json:
        print(json.dumps([{"id": v["id"], "puntos": p, "quien": v["quien"], "razones": r, "url": (v.get("fuente") or {}).get("url")} for p, v, r in top], ensure_ascii=False, indent=1))
        return
    print(f"{hoy}: {len(cola)} voces a revisar de {len(voces)}; se muestran {len(top)}")
    for p, v, r in top:
        print(f"- {v['id']} [{v.get('tipo')}/{v.get('nivel')}/{v.get('conf')}] {v['quien'][:55]} ({v.get('cuando')}) · {p:g} pts")
        for x in r:
            print(f"    · {x}")
        print(f"    fuente: {(v.get('fuente') or {}).get('url', '—')}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
