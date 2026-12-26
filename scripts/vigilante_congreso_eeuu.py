"""Vigilante del Congreso de EE. UU. (sin IA): avisa por Telegram de proyectos de ley con novedad sobre cripto, stablecoins y tokenización,
y de audiencias y reuniones de comité sobre esos temas y sobre banca (testigos y documentos).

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
REUNIONES = RAIZ / "explorador" / "congreso-reuniones.json"   # se sube al repo y la Órbita lo muestra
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


# ---------- Audiencias y reuniones de comité (26-dic-2026): endpoint committee-meeting ----------
API_REUNIONES = "https://api.congress.gov/v3/committee-meeting"
COMITES_BANCA = re.compile(r"Banking|Financial Services|Agriculture", re.I)   # los que llevan banca y mercado cripto
PATRON_BANCA = re.compile(r"\bbank|payment|Federal Reserve|deposit|monetary|FDIC|Comptroller|SEC\b|CFTC|capital market", re.I)
CAMARAS = {"house": "Cámara", "senate": "Senado"}
MAX_DETALLES = 80        # la lista no trae título: hay que pedir cada reunión; lo que no quepa queda para la pasada siguiente
MAX_SEGUNDOS = 240


def es_relevante(m):
    titulo = m.get("title") or ""
    if PATRON.search(titulo):
        return True
    comites = " ".join(c.get("name") or "" for c in m.get("committees") or [])
    return bool(COMITES_BANCA.search(comites) and PATRON_BANCA.search(titulo))


def ficha(m, camara):
    cong = m.get("congress")
    docs = [d.get("url") for d in (m.get("witnessDocuments") or []) + (m.get("meetingDocuments") or []) if d.get("url")]
    return {"id": str(m.get("eventId")), "camara": camara, "tipo": m.get("type"), "estado": m.get("meetingStatus"),
            "fecha": (m.get("date") or "")[:16], "titulo": m.get("title"),
            "comites": [c.get("name") for c in m.get("committees") or []],
            "testigos": [", ".join(x for x in (w.get("name"), w.get("organization")) if x) for w in m.get("witnesses") or []],
            "documentos": docs[:8],
            "url": f"https://www.congress.gov/event/{cong}th-congress/{camara}-event/{m.get('eventId')}"}


def mensaje_reunion(f):
    lineas = [f"🎙️ <b>Congreso EE. UU.</b> · {CAMARAS[f['camara']]} · {html.escape(f['tipo'] or 'Reunión')} · {f['fecha'].replace('T', ' ')} UTC",
              f"<b>{html.escape((f['titulo'] or '')[:300])}</b>",
              html.escape("; ".join(c for c in f["comites"] if c)[:200])]
    if f["estado"] and f["estado"] != "Scheduled":
        lineas.append(f"Estado: {html.escape(f['estado'])}")
    if f["testigos"]:
        lineas.append("Testigos: " + html.escape("; ".join(f["testigos"][:6])[:400]))
    lineas.append(f'<a href="{html.escape(f["url"])}">Ver en congress.gov</a> [P]' + (f" · {len(f['documentos'])} documentos" if f["documentos"] else ""))
    return "\n".join(lineas)


def congreso_vigente(hoy):
    """Número y día de inicio del Congreso en curso. Cada Congreso empieza el 3 de enero de año impar, no el 1."""
    impar = hoy.year if hoy.year % 2 else hoy.year - 1
    if (hoy.year, hoy.month) == (impar, 1) and hoy.day < 3:
        impar -= 2
    return (impar - 1789) // 2 + 1, datetime(impar, 1, 3, tzinfo=timezone.utc)


def guardar_reuniones(nuevas):
    """Une con lo ya guardado y escribe solo si cambia algo (así no hay un commit por pasada)."""
    previas = json.loads(REUNIONES.read_text(encoding="utf-8")).get("reuniones", []) if REUNIONES.exists() else []
    por_id = {f["id"]: f for f in previas}
    por_id.update({f["id"]: f for f in nuevas})
    lista = sorted(por_id.values(), key=lambda f: f.get("fecha") or "", reverse=True)[:40]
    if lista == previas:
        return False
    REUNIONES.write_text(json.dumps({"_actualizado": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "fuente": "api.congress.gov [P]",
                                     "aviso": "Audiencias y reuniones de comité sobre cripto, stablecoins y banca. Los títulos van en inglés, como en la fuente.",
                                     "reuniones": lista}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return True


def reuniones(clave, vistas, max_detalles=MAX_DETALLES, hoy=None):
    """Devuelve (relevantes, avisos). `vistas`: eventId -> [updateDate, marca avisada]; se actualiza aquí."""
    inicio, hoy = time.monotonic(), hoy or datetime.now(timezone.utc)
    congreso, empezo = congreso_vigente(hoy)
    recien = (hoy - empezo).days < 60      # un Congreso recién estrenado puede no tener reuniones: eso no es un fallo
    desde = (hoy - timedelta(days=14)).strftime("%Y-%m-%dT00:00:00Z")
    pendientes = []
    for camara in CAMARAS:
        for pagina in range(8):
            q = urllib.parse.urlencode({"format": "json", "limit": 250, "offset": pagina * 250, "fromDateTime": desde, "api_key": clave})
            try:
                d = pedir(f"{API_REUNIONES}/{congreso}/{camara}?{q}")
            except urllib.error.HTTPError as e:
                if e.code == 404 and recien:
                    print(f"Reuniones de comité: el Congreso {congreso} aún no tiene lista en {CAMARAS[camara]}.")
                    break
                raise
            items = d.get("committeeMeetings") or []
            pendientes += [(x.get("updateDate") or "", camara, x) for x in items
                           if (vistas.get(str(x.get("eventId"))) or [""])[0] != x.get("updateDate")]
            if len(items) < 250:
                break
    pendientes.sort(key=lambda t: t[0], reverse=True)
    relevantes, avisos, hechos, rotas, seguidas = [], [], 0, 0, 0
    for upd, camara, x in pendientes[:max_detalles]:
        if time.monotonic() - inicio > MAX_SEGUNDOS:
            break
        try:
            d = pedir(f"{API_REUNIONES}/{congreso}/{camara}/{x.get('eventId')}?" + urllib.parse.urlencode({"format": "json", "api_key": clave}))
        except Exception as e:     # una ficha rota se salta (se reintenta en la pasada siguiente); el límite de la API o 3 fallos seguidos paran
            rotas, seguidas = rotas + 1, seguidas + 1
            print(f"Reuniones de comité: no se pudo leer {x.get('eventId')} ({type(e).__name__} {getattr(e, 'code', '')}).")
            if getattr(e, "code", None) == 429 or seguidas >= 3:
                if not hechos:
                    raise
                break
            continue
        seguidas = 0
        m = d.get("committeeMeeting") or {}
        hechos += 1
        ident, previa = str(x.get("eventId")), vistas.get(str(x.get("eventId"))) or ["", ""]
        marca = previa[1]
        if m and es_relevante(m):
            f = ficha(m, camara)
            relevantes.append(f)
            marca = f"{f['fecha']}|{f['estado']}"
            # solo se avisa de lo que viene o acaba de pasar, y otra vez si cambia la fecha o el estado
            if marca != previa[1] and f["fecha"][:10] >= (hoy - timedelta(days=3)).strftime("%Y-%m-%d"):
                avisos.append(f)
        vistas[ident] = [upd, marca]
    if rotas and not hechos:
        raise RuntimeError(f"ninguna ficha de reunión se pudo leer ({rotas} fallos)")
    print(f"Reuniones de comité: {len(pendientes)} con novedad, {hechos} leídas, {len(relevantes)} sobre cripto o banca, {len(avisos)} avisos.")
    return relevantes, avisos


def main():
    clave = os.environ.get("CONGRESS_API_KEY", "").strip()
    if not clave:
        print("Congreso EE. UU.: sin CONGRESS_API_KEY, no se hace nada.")
        return
    primera = not ESTADO.exists()
    memoria = json.loads(ESTADO.read_text(encoding="utf-8")) if not primera else {}
    vistos, vistas_reu = memoria.get("vistos", {}), memoria.get("reuniones", {})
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
    # las reuniones van aparte: si fallan, los proyectos ya leídos se guardan igual y el bot sale en rojo al final
    error_reu = None
    try:
        rel_reu, avisos_reu = reuniones(clave, vistas_reu)
        guardar_reuniones(rel_reu)
        for f in reversed(avisos_reu):
            enviar(mensaje_reunion(f))
    except Exception as e:
        error_reu = type(e).__name__
    SALIDA.write_text(json.dumps({"actualizado": datetime.now(timezone.utc).isoformat(timespec="minutes"), "fuente": "api.congress.gov [P]",
                                  "proyectos": lista}, ensure_ascii=False, indent=1), encoding="utf-8")
    ESTADO.write_text(json.dumps({"vistos": vistos, "reuniones": vistas_reu}, indent=1), encoding="utf-8")
    print(f"Congreso EE. UU.: {len(todos)} proyectos actualizados, {len(rel)} sobre cripto, {0 if primera else len(nuevos)} avisos"
          f"{' (primera vez: solo se apuntó)' if primera else ''}.")
    for b in rel[:8]:
        print("  -", (b.get("latestAction") or {}).get("actionDate"), b.get("type"), b.get("number"), (b.get("title") or "")[:90])
    if error_reu:
        raise RuntimeError(f"reuniones de comité: {error_reu}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Congreso EE. UU.: error {type(e).__name__}", file=sys.stderr)
        sys.exit(1)
