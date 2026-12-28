"""Reintentos acotados de lecturas HTTP, con la verificación TLS normal de urllib."""
import errno
import http.client
import socket
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit


def es_temporal(error):
    if isinstance(error, urllib.error.HTTPError):
        return error.code in (408, 425, 429) or 500 <= error.code < 600
    if isinstance(error, urllib.error.URLError):
        return es_temporal(error.reason)
    if isinstance(error, socket.gaierror):
        return error.errno == socket.EAI_AGAIN
    return isinstance(error, (TimeoutError, ConnectionError, http.client.IncompleteRead)) or (
        isinstance(error, OSError) and error.errno in (errno.ENETUNREACH, errno.EHOSTUNREACH)
    )


def espera_servidor(error):
    valor = error.headers.get("Retry-After") if isinstance(error, urllib.error.HTTPError) and error.headers else None
    if not valor:
        return None
    try:
        if valor.strip().isascii() and valor.strip().isdigit():
            return float(valor)
        fecha = parsedate_to_datetime(valor)
        return max(0, (fecha - datetime.now(timezone.utc)).total_seconds())
    except (ValueError, TypeError, OverflowError):
        return None


def leer_bytes(respuesta):
    return respuesta.read()


class ReintentosHTTP:
    def __init__(self, presupuesto):
        self.restante = presupuesto
        self.aplazados = {}

    def leer(self, peticion, timeout, *, intentos=2, procesar=leer_bytes):
        origen = urlsplit(peticion.full_url).netloc
        reanudar, fallo = self.aplazados.get(origen, (0, None))
        if time.monotonic() < reanudar:
            raise fallo
        self.aplazados.pop(origen, None)
        espera = 0
        for intento in range(intentos):
            inicio = time.monotonic()
            try:
                if intento:
                    time.sleep(espera)
                tope = min(timeout, self.restante - (time.monotonic() - inicio)) if intento else timeout
                if tope <= 0:
                    raise fallo
                with urllib.request.urlopen(peticion, timeout=tope) as respuesta:
                    datos = procesar(respuesta)
                self.aplazados.pop(origen, None)
                return datos
            except Exception as error:
                if isinstance(error, urllib.error.HTTPError):
                    error.close()
                if not es_temporal(error):
                    raise
                fallo = error
                minimo = espera_servidor(error)
                if minimo:
                    self.aplazados[origen] = (time.monotonic() + minimo, error)
                if intento + 1 == intentos:
                    raise
            finally:
                if intento:
                    self.restante = max(0, self.restante - (time.monotonic() - inicio))
            espera = max(2 ** intento, minimo or 0)
            # Si Retry-After no cabe, se aplaza la lectura en vez de reintentar antes.
            if self.restante - espera < 1:
                # El último error conserva su tipo y su código HTTP.
                raise fallo
