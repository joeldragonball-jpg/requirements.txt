"""Regla única de la liquidez para el móvil y la Órbita (2-ene-2027). Sin red ni IA.

- El bloque manual se lee SIEMPRE de explorador/liquidez-manual.json (fuente viva); la copia de paneles.json puede estar atrasada.
- Cada serie lleva «viejo_desde»: el primer día en que ya debería haber salido un dato más nuevo. Las pantallas solo comparan
  con la fecha de hoy. Semanales: Fed, fecha + 14 días; Eurosistema, lunes de la semana + 18. Mensuales: día 1 del mes del dato + 80.
"""
import json
from datetime import date, timedelta
from pathlib import Path

RUTA_MANUAL = Path(__file__).resolve().parent.parent / "explorador" / "liquidez-manual.json"


def viejo_desde(clave, bloque):
    try:
        if clave == "fed":
            return (date.fromisoformat(bloque["fecha"]) + timedelta(days=14)).isoformat()
        if clave == "eurosistema":
            return (date.fromisoformat(bloque["semana_empieza"]) + timedelta(days=18)).isoformat()
        return (date.fromisoformat(str(bloque["fecha"])[:7] + "-01") + timedelta(days=80)).isoformat()
    except (KeyError, TypeError, ValueError):
        return None


def leer_manual():
    try:
        return json.loads(RUTA_MANUAL.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def marcar(liq, manual=None):
    """Devuelve una copia del bloque de liquidez de paneles.json con el manual vivo y «viejo_desde» en cada serie."""
    liq = dict(liq or {})
    manual = leer_manual() if manual is None else manual
    base = dict(manual or liq.get("manual") or {})
    for clave in ("fed", "eurosistema", "jp", "cn"):
        if isinstance(base.get(clave), dict):
            base[clave] = {**base[clave], "viejo_desde": viejo_desde(clave, base[clave])}
    if base:
        liq["manual"] = base
    for clave in ("us", "ea"):
        if isinstance(liq.get(clave), dict):
            liq[clave] = {**liq[clave], "viejo_desde": viejo_desde(clave, liq[clave])}
    return liq
