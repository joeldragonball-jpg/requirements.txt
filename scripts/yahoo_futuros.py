"""Cambios de un futuro comparando SIEMPRE el mismo contrato (26-dic-2026). Sin IA, sin claves.

Problema que arregla: la serie continua de Yahoo (NG=F, BZ=F…) salta de un vencimiento al siguiente sin avisar. El 24-dic el gas
natural salía a -11,8 % en un día porque comparaba el contrato de enero con el de febrero; el de febrero había bajado un -1,76 %.
Solución: buscar el contrato concreto cuyo último precio coincide con el de la serie continua y medir los cambios solo con él.
"""
import json
import re
import urllib.parse

import yahoo_diario

LETRAS = "FGHJKMNQUVXZ"   # códigos de mes de los futuros, de enero a diciembre
MESES = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
MERCADOS = {"NYM": "NYM", "CMX": "CMX", "CBT": "CBT", "NYB": "NYB", "CME": "CME"}
TOLERANCIA = 0.0005


def candidatos(simbolo, meta, fecha, cuantos=5):
    """Contratos posibles a partir del que anuncia la serie continua («Natural Gas Jan 27») y los siguientes.

    El Brent y los cereales no traen el mes en el nombre: entonces se prueba desde el mes del último cierre."""
    raiz = simbolo[:-2]
    m = re.search(r"\b(%s) (\d\d)\b" % "|".join(MESES), meta.get("shortName") or "")
    mercado = MERCADOS.get(meta.get("exchangeName") or "")
    if not simbolo.endswith("=F") or not mercado:
        return []
    if m:
        mes, anyo = MESES.index(m.group(1)), int(m.group(2))
    else:
        mes, anyo, cuantos = int(fecha[5:7]) - 1, int(fecha[2:4]), 9
    return [f"{raiz}{LETRAS[(mes + i) % 12]}{anyo + (mes + i) // 12:02d}.{mercado}" for i in range(cuantos)]


def mismo_contrato(simbolo, resultado, descargar, plantilla):
    """(pares [(fecha, cierre)], contrato) de un solo vencimiento; si no se identifica, la serie continua y None.

    descargar(url) devuelve el texto de la respuesta; plantilla es la URL del gráfico con «{s}» para el símbolo."""
    continua = yahoo_diario.cierres(resultado)
    if len(continua) < 3:
        return continua, None
    fecha, ultimo = continua[-1]
    for contrato in candidatos(simbolo, resultado.get("meta") or {}, fecha):
        try:
            d = json.loads(descargar(plantilla.format(s=urllib.parse.quote(contrato))))["chart"]["result"][0]
            pares = yahoo_diario.cierres(d)
        except Exception:
            continue
        if len(pares) >= 3 and pares[-1][0] == fecha and abs(pares[-1][1] / ultimo - 1) <= TOLERANCIA:
            return pares, contrato
    return continua, None
