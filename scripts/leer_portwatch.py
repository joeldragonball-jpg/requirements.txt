"""Lee el tráfico diario del estrecho de Ormuz en IMF PortWatch (API ArcGIS pública) y escribe explorador/ormuz-portwatch.json.
Sin IA y sin claves. Un fallo temporal admite una copia reciente.
Uso: python scripts/leer_portwatch.py"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from reintentos_http import ReintentosHTTP, es_temporal

SALIDA = Path(__file__).resolve().parent.parent / "explorador" / "ormuz-portwatch.json"
URL = "https://services9.arcgis.com/weJ1QsnbMYJlCHdG/arcgis/rest/services/Daily_Chokepoints_Data/FeatureServer/0/query"
PORTAL = "https://portwatch.imf.org"
# Un ciclo semanal de retraso de publicación y hasta otro de margen.
MAX_EDAD_DIAS = 14


def validar_serie(serie):
    if not isinstance(serie, list) or len(serie) < 7:
        raise ValueError("PortWatch devolvió menos de siete días")
    fechas = []
    for fila in serie:
        fechas.append(date.fromisoformat(fila["fecha"]))
        if any(type(fila[k]) is not int or fila[k] < 0 for k in ("total", "petroleros")):
            raise ValueError("PortWatch devolvió conteos inválidos")
    if fechas != sorted(set(fechas)):
        raise ValueError("PortWatch devolvió fechas duplicadas o desordenadas")
    return fechas[-1]


def comprobar_vigencia(ultima, hoy):
    if not 0 <= (hoy - ultima).days <= MAX_EDAD_DIAS:
        raise ValueError(f"fecha de PortWatch fuera de margen: {ultima} (máximo {MAX_EDAD_DIAS} días)")


def leer_archivo():
    datos = json.loads(SALIDA.read_text(encoding="utf-8"))
    ultima = validar_serie(datos["serie"])
    return datos, ultima


def interpretar(respuesta):
    datos = json.load(respuesta)
    if "error" in datos:
        error = datos["error"]
        raise urllib.error.HTTPError(URL, int(error["code"]), error["message"], respuesta.headers, None)
    if datos.get("exceededTransferLimit"):
        raise ValueError("PortWatch devolvió una serie truncada")
    serie = []
    for fila in datos["features"]:
        a = fila["attributes"]
        fecha = a["date"]
        if isinstance(fecha, (int, float)):
            fecha = datetime.fromtimestamp(fecha / 1000, timezone.utc).date().isoformat()
        else:
            fecha = fecha[:10]
        petroleros = a["n_tanker"]
        serie.append({"fecha": fecha, "total": a["n_total"], "petroleros": 0 if petroleros is None else petroleros})
    return serie


def main():
    ahora = datetime.now(timezone.utc)
    hoy = ahora.date()
    desde = (hoy - timedelta(days=365)).isoformat()
    q = urllib.parse.urlencode({
        "where": "portname = 'Strait of Hormuz' AND date >= DATE '%s'" % desde,
        "outFields": "date,n_total,n_tanker", "orderByFields": "date ASC",
        "resultRecordCount": 366, "returnGeometry": "false", "f": "json"})
    try:
        req = urllib.request.Request(URL + "?" + q, headers={"User-Agent": "cartera-explorador/1.0"})
        serie = ReintentosHTTP(22).leer(req, 10, intentos=3, procesar=interpretar)
        ultima = validar_serie(serie)
        comprobar_vigencia(ultima, hoy)
        if SALIDA.exists():
            anterior, fecha_anterior = leer_archivo()
            if ultima < fecha_anterior or len(serie) < 0.8 * len(anterior["serie"]):
                raise ValueError("PortWatch devolvió una serie anterior o incompleta")
    except Exception as e:
        if es_temporal(e):
            try:
                _, ultima = leer_archivo()
                comprobar_vigencia(ultima, hoy)
            except (OSError, ValueError, KeyError, TypeError) as previo:
                print(f"ERROR: PortWatch ({e}). Copia inutilizable: {previo}")
                return 1
            print(f"::warning::PortWatch ({e}). Se conserva el dato del {ultima}.")
            return 0
        print(f"ERROR: PortWatch ({type(e).__name__}: {e})")
        return 1
    out = {
        "leido": ahora.strftime("%Y-%m-%d %H:%M UTC"),
        "fuente": "IMF PortWatch, Daily_Chokepoints_Data, Strait of Hormuz (" + PORTAL + ")",
        "nivel": "P",
        "aviso": "Tránsitos diarios de buques detectados por AIS (unidades: buques/día). Publicación con retraso semanal. Mide tráfico, no explica la causa; "
                 "el AIS puede estar apagado en parte de la flota. [VERIFICAR] la causa con UKMTO y agencias.",
        "serie": serie,
    }
    SALIDA.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ormuz-portwatch.json: %d días, último %s" % (len(serie), serie[-1]["fecha"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
