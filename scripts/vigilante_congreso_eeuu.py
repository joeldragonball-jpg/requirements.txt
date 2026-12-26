"""Vigilante del Congreso de EE. UU. (sin IA): avisa por Telegram de proyectos de ley con novedad sobre cripto, stablecoins y tokenización.

Fuente: API oficial de congress.gov (primaria, [P]); clave gratuita en CONGRESS_API_KEY (nunca se imprime).
La API no filtra por palabra: se piden los proyectos actualizados en los últimos días y se filtran por título.
Memoria en alertas/estado_congreso_eeuu.json (proyecto + fecha de última acción). Primera vez: solo apunta, sin avisar.
Sin TELEGRAM_TOKEN y TELEGRAM_CHAT_ID solo imprime (modo prueba). Salida de datos: alertas/congreso_eeuu.json (últimos 60 proyectos).
"""
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import urllib.error
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ESTADO = RAIZ / "alertas" / "estado_congreso_eeuu.json"
SALIDA = RAIZ / "alertas" / "congreso_eeuu.json"
API = "https://api.congress.gov/v3/bill"
PATRON = re.compile(r"stablecoin|digital asset|crypto|blockchain|tokeniz|digital commodit|digital currenc|central bank digital|CBDC|"
                    r"GENIUS Act|Digital Asset Market Clarity|market structure|virtual currenc|distributed ledger|payment stablecoin|"
                    r"anti-CBDC|bitcoin|strategic reserve", re.I)
TIPOS = {"HR": "Cámara (H.R.)", "S": "Senado (S.)", "HRES": "H.Res.", "SRES": "S.Res.", "HJRES": "H.J.Res.", "SJRES": "S.J.Res."}
SLUG = {"HR": "house-bill", "S": "senate-bill", "HRES": "house-resolution", "SRES": "senate-resolution",
        "HJRES": "house-joint-resolution", "SJRES": "senate-joint-resolution"}


def pedir(url, intentos=3):
    """congress.gov se queda colgado a ratos (26-dic: TimeoutError): se reintenta antes de dar el bot por roto."""
    for n in range(1, intentos + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "cartera-joel/1.0 (uso personal)"}), timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except (TimeoutError, urllib.error.URLError, ConnectionError) as e:
            codigo = getattr(e, "code", None)
            if n == intentos or (codigo and codigo < 500 and codigo != 429):   # un 4xx (clave mala, límite) no mejora solo
                raise
            time.sleep(15 * n)


def traer(clave, desde, paginas=40):
    out = []
    for p in range(paginas):
        q = urllib.parse.urlencode({"format": "json", "limit": 250, "offset": p * 250, "sort": "updateDate+desc",
                                    "fromDateTime": desde, "api_key": clave}, safe="+")
        lote = pedir(API + "?" + q).get("bills", [])
        out += lote
        print(f"  página {p + 1}: {len(lote)} proyectos", flush=True)
        if len(lote) < 250:
            break
    return out


def enlace(b):
    t = (b.get("type") or "").upper()
    return f"https://www.congress.gov/bill/{b.get('congress')}th-congress/{SLUG.get(t, 'bill')}/{b.get('number')}"


def enviar(texto):
    token, chat = os.environ.get("TELEGRAM_TOKEN", "").strip(), os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat:
        print("[prueba, sin Telegram]\n" + texto + "\n")
        return
    datos = json.dumps({"chat_id": chat, "text": texto, "parse_mode": "HTML", "disable_web_page_preview": True}).encode("utf-8")
    urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=datos,
                                                  headers={"Content-Type": "application/json"}), timeout=20).read()


def mensaje(b):
    t = (b.get("type") or "").upper()
    la = b.get("latestAction") or {}
    return "\n".join([f"🏛️ <b>Congreso EE. UU.</b> · {html.escape(TIPOS.get(t, t))} {html.escape(str(b.get('number')))} · {la.get('actionDate', '')}",
                      f"<b>{html.escape((b.get('title') or '')[:300])}</b>",
                      f"Última acción: {html.escape((la.get('text') or '')[:250])}",
                      f'<a href="{html.escape(enlace(b))}">Leer en congress.gov</a> [P]'])


def main():
    clave = os.environ.get("CONGRESS_API_KEY", "").strip()
    if not clave:
        print("Congreso EE. UU.: sin CONGRESS_API_KEY, no se hace nada.")
        return
    primera = not ESTADO.exists()
    vistos = json.loads(ESTADO.read_text(encoding="utf-8")).get("vistos", {}) if not primera else {}
    # con memoria de lo ya visto bastan 7 días (pasa dos veces al día); 30 días eran ~5.300 proyectos y con la API lenta no cabían en el tiempo del bot
    desde = (datetime.now(timezone.utc) - timedelta(days=30 if primera else 7)).strftime("%Y-%m-%dT00:00:00Z")
    todos = traer(clave, desde)
    rel = [b for b in todos if PATRON.search(b.get("title") or "")]
    if todos:
        fechas = sorted(b.get("updateDate", "") for b in todos)
        print(f"Rango de actualización recibido: {fechas[0]} a {fechas[-1]}")
    nuevos = []
    for b in rel:
        k = f"{b.get('congress')}-{b.get('type')}-{b.get('number')}"
        marca = (b.get("latestAction") or {}).get("actionDate", "") + "|" + ((b.get("latestAction") or {}).get("text") or "")[:60]
        if vistos.get(k) != marca:
            nuevos.append(b)
        vistos[k] = marca
    if not primera:
        for b in reversed(nuevos):
            enviar(mensaje(b))
    prev = json.loads(SALIDA.read_text(encoding="utf-8")).get("proyectos", []) if SALIDA.exists() else []
    por_k = {p["id"]: p for p in prev}
    for b in rel:
        la = b.get("latestAction") or {}
        por_k[f"{b.get('congress')}-{b.get('type')}-{b.get('number')}"] = {
            "id": f"{b.get('congress')}-{b.get('type')}-{b.get('number')}", "tipo": b.get("type"), "numero": b.get("number"),
            "titulo": b.get("title"), "ultima_accion": la.get("text"), "fecha_accion": la.get("actionDate"), "url": enlace(b)}
    lista = sorted(por_k.values(), key=lambda p: p.get("fecha_accion") or "", reverse=True)[:60]
    SALIDA.write_text(json.dumps({"actualizado": datetime.now(timezone.utc).isoformat(timespec="minutes"), "fuente": "api.congress.gov [P]",
                                  "proyectos": lista}, ensure_ascii=False, indent=1), encoding="utf-8")
    ESTADO.write_text(json.dumps({"vistos": vistos}, indent=1), encoding="utf-8")
    print(f"Congreso EE. UU.: {len(todos)} proyectos actualizados, {len(rel)} sobre cripto, {0 if primera else len(nuevos)} avisos"
          f"{' (primera vez: solo se apuntó)' if primera else ''}.")
    for b in rel[:8]:
        print("  -", (b.get("latestAction") or {}).get("actionDate"), b.get("type"), b.get("number"), (b.get("title") or "")[:90])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Congreso EE. UU.: error {type(e).__name__}", file=sys.stderr)
        sys.exit(1)
