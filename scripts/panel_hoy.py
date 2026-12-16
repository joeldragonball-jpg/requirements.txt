#!/usr/bin/env python3
"""Panel «Hoy» (sin IA, solo lectura de los JSON del repo) -> research/HOY.md.

Una sola página para abrir por la mañana: qué cita hay hoy y en 7 días (cumbres, bancos centrales), titulares oficiales de las últimas 48 h,
voces nuevas, movimientos nuevos y qué está caducado. No interpreta: enlaza o nombra el archivo de origen. Los hechos van con su nivel.
Uso: python scripts/panel_hoy.py
"""
import json, re
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
E = RAIZ / "explorador"
hoy = date.today()


def cargar(n):
    try:
        return json.loads((E / n).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def corto(t, n=170):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def fecha(s):
    try:
        return date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


L = [f"# Hoy · {hoy.isoformat()}", "", "> Autogenerado por `python scripts/panel_hoy.py` desde los JSON de `explorador/` (sin IA). Es un índice: el hecho se lee en el archivo o la fuente enlazada. Nada aquí es recomendación.", ""]

# 1. Citas de hoy y de los próximos 7 días
cum = cargar("cumbres.json")
prox = [p for p in cum.get("proximas", []) if (f := fecha(p.get("fecha"))) and hoy <= f <= hoy + timedelta(days=7)]
bc = []
for b in cargar("bancos-centrales.json").get("bancos", []):
    for c in b.get("calendario", []):
        f = fecha(c.get("fecha"))
        if f and hoy <= f <= hoy + timedelta(days=7):
            bc.append((f, b.get("nombre", b.get("id")), c.get("que", ""), c.get("nivel", "")))
L += ["## Citas de hoy y de los próximos 7 días", ""]
rows = [(fecha(p["fecha"]), "Cumbres", corto(p.get("que"), 150), "") for p in prox] + [(f, "Banco central · " + n, q, f"[{lv}]" if lv else "") for f, n, q, lv in bc]
for f, quien, que, lv in sorted(rows, key=lambda r: (r[0], r[1])):
    L.append(f"- **{f.isoformat()}** · {quien}: {que} {lv}".rstrip())
if not rows:
    L.append("- Nada en el calendario.")
L.append("")

# 2. Citas vencidas sin cerrar
venc = [p for p in cum.get("proximas", []) if (f := fecha(p.get("fecha"))) and f < hoy and not re.search(r"Ocurrida|Cumplid|Sin objeto|Cerrad|Resuelt|Aprobad|Celebrad|Adoptad|Concluid|Firmad|Pospuest|Aplazad", str(p.get("estado", "")))]
L += [f"## Citas pasadas sin cierre claro ({len(venc)})", ""]
for p in sorted(venc, key=lambda x: x["fecha"], reverse=True)[:12]:
    L.append(f"- {p['fecha']} · {corto(p.get('que'), 140)}")
L.append("")

# 3. Titulares oficiales (48 h)
tit = cargar("titulares-oficiales.json")
L += ["## Titulares oficiales de las últimas 48 h (RSS sin IA; lee la página enlazada antes de dar nada por hecho)", ""]
lim = datetime.now(timezone.utc) - timedelta(hours=48)
n = 0
for fid, f in (tit.get("feeds") or {}).items():
    for it in f.get("items", []):
        try:
            d = parsedate_to_datetime(it["fecha"]) if "," in it["fecha"] else datetime.fromisoformat(it["fecha"].replace("Z", "+00:00"))
            if d.tzinfo is None:
                d = d.replace(tzinfo=timezone.utc)
        except Exception:  # noqa: BLE001
            continue
        if d >= lim:
            L.append(f"- {f['nombre']}: [{corto(it['titulo'], 130)}]({it['enlace']}) ({d.strftime('%d-%m %H:%M')} UTC)")
            n += 1
if not n:
    L.append("- Sin titulares recientes (¿workflow sin ejecutar o feeds bloqueados? mira `explorador/titulares-oficiales.json`).")
L.append("")

# 4. Voces y movimientos nuevos
voces = cargar("voces.json").get("voces", [])
nv = [v for v in voces if str(v.get("anadido", ""))[:10] >= (hoy - timedelta(days=1)).isoformat()]
L += [f"## Voces añadidas ayer y hoy ({len(nv)})", ""]
for v in nv[-12:]:
    L.append(f"- {v['id']} · {corto(v.get('quien'), 40)} · {v.get('conf')} [{v.get('nivel')}] · {corto(v.get('texto'), 130)}")
L.append("")
mov = [m for m in cargar("datos.json").get("movimientos", []) if str(m.get("fecha", ""))[:10] >= (hoy - timedelta(days=1)).isoformat()]
L += [f"## Movimientos de ayer y hoy ({len(mov)})", ""]
for m in mov[-15:]:
    L.append(f"- {m.get('fecha')} · {m.get('capa')} · {corto(m.get('actor'), 40)}: {corto(m.get('texto'), 130)} [{m.get('nivel', '?')}]")
L.append("")

# 5. Caducado
fr = cargar("frescura.json")
rojos = [i for i in fr.get("items", []) if i.get("semaforo") == "rojo"]
L += [f"## Qué está caducado (frescura roja: {len(rojos)} de {len(fr.get('items', []))} archivos)", ""]
for i in sorted(rojos, key=lambda x: -(x.get("dias") or 0))[:10]:
    L.append(f"- {i['archivo']}: {i.get('dias')} días desde el dato ({i.get('fecha_dato')})")
L.append("")
(RAIZ / "research" / "HOY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("research/HOY.md:", len(L), "líneas")
