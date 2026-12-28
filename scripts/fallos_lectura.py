"""Clasifica los fallos de lectura de los paneles. Sin IA, sin red.

Cuatro casos:
- SinDato: la fuente responde y no tiene ese dato (p. ej. Cuba en el Banco Mundial). No es un fallo.
- Temporal (red, tiempo, 5xx): se conserva el dato anterior; solo es fallo si dura más de DIAS_MAX días seguidos.
- 403 (cortafuegos que a veces rechaza la IP de GitHub y a la pasada siguiente responde): igual que el temporal, pero con menos
  margen (DIAS_MAX_403). No se reintenta ni se evade.
- Cualquier otra cosa (formato, 404, 401...): el lector se ha roto; fallo inmediato.
"""
import re
from calendar import monthrange
from datetime import date, datetime, timedelta, timezone
from urllib.error import HTTPError

from reintentos_http import es_temporal

DIAS_MAX = 7
# 26-dic: el Banco Central de Brasil dio 403 en una pasada (9 series a la vez) y en la siguiente respondió. 4 días cubren un fin de semana.
DIAS_MAX_403 = 4
BLOQUEO = re.compile(r"HTTP Error 403")
# datos trimestrales: una caída de la fuente de unos días no cambia la cifra, así que se avisa más tarde
DIAS_MAX_BLOQUE = {"bis_deuda": 30}
FORMATO = "%Y-%m-%d %H:%M UTC"
TEMPORAL = re.compile(r"FalloTemporal|TimeoutError|timed out|HTTP Error (408|425|429|5\d\d)|Connection\w*Error|RemoteDisconnected|IncompleteRead|"
                      r"omitido por tiempo|no se pudo descargar|no llegó a tiempo|menos de \d+ cierres|pocos precios|SinDatoAhora")


class SinDato(ValueError):
    """La fuente responde, pero no tiene ese dato."""


class SinSeries(ValueError):
    """Ninguna serie de un bloque se pudo leer; guarda las causas para saber si todas son temporales."""

    def __init__(self, mensaje, causas):
        self.causas = list(causas)
        super().__init__(mensaje + (": " + " | ".join(self.causas) if self.causas else ""))


def fin_periodo(fecha):
    """Las series mensuales y trimestrales se miden desde el fin de su periodo."""
    m = re.fullmatch(r"(\d{4})-(?:(\d{2})|[QT]([1-4]))", fecha)
    if not m:
        return date.fromisoformat(fecha)
    anio = int(m[1])
    mes = int(m[2]) if m[2] else 3 * int(m[3])
    return date(anio, mes, monthrange(anio, mes)[1])


def vigentes(filas, hoy, dias, campo="fecha"):
    try:
        return bool(filas) and all(0 <= (hoy - fin_periodo(f[campo])).days <= dias for f in filas)
    except (ValueError, KeyError, TypeError):
        return False


def fallo_con_previo(etiqueta, error, filas, dias, campo="fecha"):
    """Clasifica una caída según la fecha de las observaciones que se conservan."""
    detalle = f"{type(error).__name__}: {error}"
    if es_temporal(error) or isinstance(error, HTTPError) and error.code == 403:
        hoy = datetime.now(timezone.utc).date()
        if vigentes(filas, hoy, dias, campo):
            return f"{etiqueta}: FalloTemporal: {detalle}"
        fechas = ", ".join(str(f.get(campo, "?")) for f in filas) or "sin copia"
        return f"{etiqueta}: DatoNoVigente: {fechas} (máximo {dias} días). {detalle}"
    return f"{etiqueta}: LectorRoto: {detalle}"


def clasificar(fallos, previo, leidos, ahora):
    """fallos = [(bloque, mensaje, causas)]; previo = paneles.json anterior; leidos = bloques leídos bien en esta pasada.
    Devuelve (graves, temporales, sin_dato, estado). «estado» guarda desde cuándo falla cada serie."""
    antes = previo.get("estado_lectura") or {}
    # las series de un bloque que hoy no se ha leído conservan su fecha de inicio
    estado = {k: v for k, v in antes.items() if v.get("bloque") not in leidos}
    graves, temporales, sin_dato = [], [], []
    for bloque, mensaje, causas in fallos:
        if ": SinDato: " in mensaje:
            sin_dato.append(mensaje)
            continue
        serie = re.sub(r"\s*\d{4}-\d\d-\d\d", "", mensaje.split(": ", 1)[0])
        clave = serie if serie == bloque else f"{bloque}/{serie}"
        desde = (antes.get(clave) or {}).get("desde")
        anterior = previo.get(bloque) or {}
        if not desde:   # primer fallo: un bloque entero ya sabe cuándo se leyó bien por última vez
            desde = (anterior.get("leido") if serie == bloque else None) or ahora.strftime(FORMATO)
        estado[clave] = {"desde": desde, "bloque": bloque}
        margen = DIAS_MAX_BLOQUE.get(bloque, DIAS_MAX)
        causas = causas or [mensaje]
        if any(BLOQUEO.search(c) for c in causas):
            margen = min(margen, DIAS_MAX_403)
        if any(": DatoNoVigente: " in c or ": LectorRoto: " in c for c in causas):
            graves.append(mensaje)
        elif not all(TEMPORAL.search(c) or BLOQUEO.search(c) for c in causas):
            graves.append(f"{clave} (lector roto o dato viejo): {mensaje}")
        elif serie == bloque and not anterior.get("leido"):
            graves.append(f"{clave} (sin dato anterior): {mensaje}")
        elif ahora - datetime.strptime(desde, FORMATO).replace(tzinfo=timezone.utc) > timedelta(days=margen):
            graves.append(f"{clave} (sin actualizarse desde {desde}, más de {margen} días): {mensaje}")
        else:
            temporales.append(mensaje)
    return graves, temporales, sin_dato, estado
