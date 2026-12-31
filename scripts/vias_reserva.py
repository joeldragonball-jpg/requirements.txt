"""Fuentes de reserva sin dependencias; los ZIP se descargan una vez por pasada."""
import csv
import io
import re
import tempfile
import urllib.request
import zipfile

_CACHE = {}
MAX_ZIP = 60 * 1024 * 1024


def reiniciar():
    for archivo in _CACHE.values():
        if archivo is not None:
            archivo.close()
    _CACHE.clear()


def filas_bis(nombre):
    if nombre not in _CACHE:
        archivo = tempfile.TemporaryFile()
        _CACHE[nombre] = None  # tampoco repetir descargas fallidas en la misma pasada
        try:
            url = f"https://data.bis.org/static/bulk/{nombre}_csv_flat.zip"
            req = urllib.request.Request(url, headers={"User-Agent": "cartera-joel/1.0 (uso personal)"})
            with urllib.request.urlopen(req, timeout=60) as respuesta:
                total = 0
                while True:
                    bloque = respuesta.read(1024 * 1024)
                    if not bloque:
                        break
                    total += len(bloque)
                    if total > MAX_ZIP:
                        raise ValueError("ZIP BIS supera 60 MB")
                    archivo.write(bloque)
            archivo.seek(0)
            _CACHE[nombre] = archivo
        except Exception:
            archivo.close()
            raise
    archivo = _CACHE[nombre]
    if archivo is None:
        raise ValueError("descarga BIS ya falló en esta pasada")
    archivo.seek(0)
    with zipfile.ZipFile(archivo) as z:
        nombre_csv = next(n for n in z.namelist() if n.lower().endswith('.csv'))
        with z.open(nombre_csv) as bruto, io.TextIOWrapper(bruto, encoding='utf-8-sig', newline='') as texto:
            lector = csv.DictReader(texto)
            for fila in lector:
                yield {k.split(':', 1)[0]: (v.split(':', 1)[0].strip() if v else '') for k, v in fila.items() if k}


def elegir(dato, primaria, reserva, nombre, vigente):
    try:
        return primaria(), False
    except Exception as error:
        try:
            resultado = reserva()
            if not vigente(resultado):
                raise ValueError('reserva más antigua que el dato anterior')
        except Exception:
            raise error
        mensaje = re.sub(r'https?://\S+', '[dirección omitida]', str(error)).replace('\n', ' ')
        mensaje = mensaje[:120]
        print(f"RESERVA: {dato}: primaria no disponible ({type(error).__name__}: {mensaje}); usando {nombre}")
        return resultado, True
