"""Aviso de novedades en expedientes legislativos de la UE (sin IA y sin claves): API de datos abiertos del Parlamento Europeo [P].

Uso (desde la carpeta del repo):
    python scripts/vigilante_expedientes_ue.py

Expedientes en scripts/expedientes_ue.json. Memoria en alertas/estado_expedientes_ue.json: la primera vez solo apunta, sin avisar.
Avisa si cambia la fase o aparece una votación, un informe o un trílogo (celebrado o previsto). Las enmiendas y demás actos se
apuntan sin avisar. Sin TELEGRAM_TOKEN y TELEGRAM_CHAT_ID imprime los avisos en pantalla.
"""
import html
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LISTA = RAIZ / "scripts" / "expedientes_ue.json"
ESTADO = RAIZ / "alertas" / "estado_expedientes_ue.json"
API = "https://data.europarl.europa.eu/api/v2/procedures/{}?format=application%2Fld%2Bjson"
WEB = "https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference={}"
MAX_SIN_LEER = 48 * 3600     # segundos
FASES = {"RDG1": "primera lectura", "RDG2": "segunda lectura", "RDG3": "conciliación (tercera lectura)"}


class CierreAnunciado(Exception):
    """La Eurocámara avisa de que el servicio está cerrado (vacaciones): no es un fallo del bot."""


def bajar(expediente, intentos=3):
    req = urllib.request.Request(API.format(expediente), headers={"User-Agent": "cartera-github/1.0", "Accept": "application/ld+json"})
    for n in range(1, intentos + 1):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read(8_000_000))
        except urllib.error.HTTPError as e:
            if e.code == 503 and b"Planned holiday closure" in e.read(20_000):
                raise CierreAnunciado from e
            if n == intentos or e.code < 500:      # un 4xx no mejora reintentando (y un 429 no se insiste)
                raise
        except Exception:
            if n == intentos:
                raise
        time.sleep(10 * n)


def corto(uri):
    return str(uri or "").rsplit("/", 1)[-1]


def leer(datos, expediente):
    """(fase, referencia, actos). Lanza ValueError si la respuesta no es la ficha pedida (formato cambiado)."""
    d = (datos.get("data") or [{}])[0]
    if d.get("process_id") != expediente or not d.get("consists_of"):
        raise ValueError("respuesta sin la ficha esperada")
    actos = []
    for clave, prevista in (("consists_of", False), ("was_scheduled_in", True)):
        for a in d.get(clave) or []:
            ident = a.get("activity_id") or corto(a.get("id"))
            if ident:
                actos.append({"id": ("prevista:" if prevista else "") + ident, "tipo": corto(a.get("had_activity_type")),
                              "fecha": (a.get("activity_date") or "")[:10], "prevista": prevista})
    return corto(d.get("current_stage")), d.get("label") or expediente, actos


def clase(tipo):
    """Qué es el acto, o None si no hay que avisar (enmiendas, repartos, remisiones...)."""
    if "AMENDMENT" in tipo:
        return None
    if "INTERINSTITUTIONAL" in tipo:
        return "Trílogo"
    if "VOTE" in tipo or "ADOPT" in tipo:
        return "Votación"
    if "REPORT" in tipo or tipo in ("TABLING_PLENARY", "COMMITTEE_TABLING_OPINION"):
        return "Informe"
    return None


def novedades(previo, fase, actos, hoy):
    """Líneas del aviso comparando con lo apuntado. `previo` None = expediente nuevo: no se avisa."""
    if previo is None:
        return []
    lineas = []
    if fase and previo.get("fase") and fase != previo["fase"]:
        lineas.append(f"Cambia la fase: {FASES.get(previo['fase'], previo['fase'])} → {FASES.get(fase, fase)}")
    vistos = set(previo.get("vistos") or [])
    agrupadas = {}
    for a in actos:
        c = clase(a["tipo"])
        if not c or a["id"] in vistos or (a["prevista"] and a["fecha"] < hoy):
            continue
        agrupadas.setdefault((a["fecha"], c, a["prevista"]), a["tipo"])
    for (fecha, c, prevista), tipo in sorted(agrupadas.items()):
        lineas.append(f"{c}{' (prevista)' if prevista else ''} · {fecha or 'sin fecha'} · {tipo.replace('_', ' ').lower()}")
    return lineas


def enviar(texto):
    token, chat = os.environ.get("TELEGRAM_TOKEN", "").strip(), os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat:
        print("[prueba, sin Telegram]\n" + texto + "\n")
        return
    datos = json.dumps({"chat_id": chat, "text": texto, "parse_mode": "HTML", "disable_web_page_preview": True}).encode("utf-8")
    urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=datos,
                                                  headers={"Content-Type": "application/json"}), timeout=20).read()


def guardar(estado):
    ESTADO.parent.mkdir(exist_ok=True)
    ESTADO.write_text(json.dumps(estado, indent=1), encoding="utf-8")


def main():
    expedientes = json.loads(LISTA.read_text(encoding="utf-8"))["expedientes"]
    estado = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else {}
    hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    fallos, cerrados = [], 0
    for n, x in enumerate(expedientes):
        ident = x["id"]
        if n:
            time.sleep(2)
        try:
            fase, ref, actos = leer(bajar(ident), ident)
        except CierreAnunciado:
            cerrados += 1
            continue
        except Exception as e:  # noqa: BLE001
            fallos.append(f"{ident} ({type(e).__name__} {getattr(e, 'code', '')})".replace(" )", ")"))
            continue
        previo = estado.get(ident)
        lineas = novedades(previo, fase, actos, hoy)
        if lineas:
            resto = f"\n… y {len(lineas) - 12} más" if len(lineas) > 12 else ""
            enviar(f"🇪🇺 <b>{html.escape(x['nombre'])}</b> · {html.escape(ref)}\n" + "\n".join(html.escape(l) for l in lineas[:12]) + resto
                   + f'\n<a href="{html.escape(WEB.format(ref))}">Ver el expediente</a> [P]')
        vistos = set((previo or {}).get("vistos") or []) | {a["id"] for a in actos}
        estado[ident] = {"fase": fase or (previo or {}).get("fase", ""), "vistos": sorted(vistos)}
        guardar(estado)      # tras cada expediente: si falla un envío posterior, no se repiten los ya avisados
        print(f"{ident}: {len(lineas)} novedades{' (primera vez: solo se apuntó)' if previo is None else ''}. Fase {fase or '?'}, {len(actos)} actos.")
    rojo = False
    if cerrados:
        print(f"::notice::Servicio de la Eurocámara cerrado por vacaciones (aviso suyo): {cerrados} expedientes sin mirar.")
    if len(fallos) == len(expedientes):     # no se lee nada: solo es un error si dura más de 48 h
        rojo = time.time() - estado.setdefault("_todo_falla_desde", time.time()) > MAX_SIN_LEER
    else:
        estado.pop("_todo_falla_desde", None)
    guardar(estado)
    if fallos:
        print("::warning::No se pudo leer: " + "; ".join(fallos))
    if rojo:
        print("Ningún expediente se ha podido leer en más de 48 h.")
        sys.exit(1)


if __name__ == "__main__":
    main()
