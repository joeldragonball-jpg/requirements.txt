"""Pestaña «Sistema»: comprueba de un vistazo que los bots corren, cuánto llevas gastado y que las fuentes de datos responden.
Todo con datos públicos y comprobables (API pública de GitHub, rama «datos» y las APIs de precios); no usa IA."""
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import pandas as pd
import requests
import streamlit as st

REPO = "joeldragonball-jpg/requirements.txt"
# archivo del workflow, nombre, horas máximas razonables sin ejecutarse (GitHub retrasa o salta algunas ejecuciones)
WORKFLOWS = [
    ("alertas.yml", "Alertas de precio", 2.5),
    ("noticias.yml", "Noticias con IA", 7.0),     # GitHub retrasa los programados: huecos de 3-6 h son normales
    ("votos.yml", "Votos de noticias", 30),      # el cron de GitHub lo salta mucho (huecos de hasta 27 h); el bot de noticias también recoge votos
    ("onchain.yml", "Vigilancia on-chain", 2.5),
    ("escrow.yml", "Escrow de Ripple", 30),
    ("eventos.yml", "Aviso de eventos", 30),
    ("despertador.yml", "Despertador de la app", 8),
    ("revision.yml", "Revisión semanal del cerebro", 24 * 8),
    ("verificar.yml", "Verificación mensual", 24 * 35),
    ("paneles.yml", "Paneles de datos", 72),     # solo corre de lunes a viernes: el fin de semana no cuenta como retraso
    # añadidos el 20-dic-2026 (antes no se vigilaban): tolerancias según el ritmo real medido en 7 días
    ("precios.yml", "Precios", 14),            # cron horario, pero GitHub solo ejecuta ~3-4 al día
    ("titulares-oficiales.yml", "Titulares oficiales (RSS)", 16),
    ("boe.yml", "Vigilante del BOE", 30),
    ("vigilante-paginas.yml", "Vigilante de páginas oficiales", 30),
    ("federal-register.yml", "Federal Register", 72),   # solo L-V
    ("edgar.yml", "SEC EDGAR", 72),                     # solo L-V
    ("congreso-eeuu.yml", "Congreso de EE. UU.", 72),   # solo L-V
]


def _cabeceras():
    cab = {"Accept": "application/vnd.github+json", "User-Agent": "cartera-app"}
    try:
        token = st.secrets.get("GITHUB_TOKEN")
        if token:
            cab["Authorization"] = f"Bearer {token}"
    except Exception:
        pass
    return cab


_CACHE_WF = {}   # archivo -> (momento, datos). Solo se guardan respuestas buenas: un error (p. ej. límite de GitHub) no se queda 15 min
_TTL_WF = 900


def estado_workflows():
    """Último resultado de cada workflow. Una sola consulta por workflow cada 15 min (el límite sin token es de 60 por hora)."""
    def uno(w):
        archivo = w[0]
        hit = _CACHE_WF.get(archivo)
        if hit and time.time() - hit[0] < _TTL_WF:
            return archivo, hit[1]
        try:
            r = requests.get(f"https://api.github.com/repos/{REPO}/actions/workflows/{archivo}/runs",
                             params={"per_page": 10, "status": "completed"}, headers=_cabeceras(), timeout=12)
            if r.status_code in (403, 429):
                return archivo, {"error": "límite de consultas de GitHub (se reintenta en unos minutos)"}
            r.raise_for_status()
            # las ejecuciones canceladas (por «concurrency», porque llegó otra más nueva) o saltadas no son un fallo
            runs = [x for x in r.json().get("workflow_runs", [])
                    if x.get("status") == "completed" and x.get("conclusion") not in ("cancelled", "skipped")]
            if not runs:
                return archivo, {"error": "sin ejecuciones todavía"}
            ultimo = runs[0]
            ok = next((x for x in runs if x.get("conclusion") == "success"), None)
            datos = {"conclusion": ultimo.get("conclusion"), "cuando": ultimo.get("updated_at"), "url": ultimo.get("html_url"),
                     "ok_cuando": ok.get("updated_at") if ok else None}
            _CACHE_WF[archivo] = (time.time(), datos)
            return archivo, datos
        except Exception as e:
            return archivo, {"error": str(e)[:80]}
    with ThreadPoolExecutor(max_workers=5) as ex:
        return dict(ex.map(uno, WORKFLOWS))


def _hace(iso):
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    s = (datetime.now(timezone.utc) - dt).total_seconds()
    if s < 3600:
        return f"hace {max(int(s // 60), 1)} min", s / 3600
    if s < 86400:
        return f"hace {s / 3600:.1f} h", s / 3600
    return f"hace {s / 86400:.1f} días", s / 3600


def resumen_bots():
    """(bots_con_problema, bots_sin_dato) para la línea de estado de la cabecera. Usa la misma caché de 15 min que la pestaña Sistema."""
    problemas, sin_dato = [], 0
    estados = estado_workflows()
    for archivo, nombre, tolerancia in WORKFLOWS:
        e = estados.get(archivo, {})
        if e.get("error"):
            sin_dato += 1
        elif e["conclusion"] != "success" or _hace(e["cuando"])[1] > tolerancia:
            problemas.append(nombre)
    return problemas, sin_dato


@st.cache_data(ttl=300, show_spinner=False)
def fuentes_en_vivo():
    """Comprueba que responden las fuentes de las que depende la app y mide cuánto tardan."""
    pruebas = {
        "Kraken (precios cripto)": ("GET", "https://api.kraken.com/0/public/Ticker?pair=XRPEUR", None),
        "Yahoo Finance (watchlist)": ("GET", "https://query1.finance.yahoo.com/v8/finance/chart/VUSA.AS?range=5d&interval=1d", None),
        "XRP Ledger (nodo público)": ("POST", "https://xrplcluster.com/", {"method": "server_info", "params": [{}]}),
        "Stellar (Horizon)": ("GET", "https://horizon.stellar.org/ledgers?order=desc&limit=1", None),
        "GitHub (datos del bot)": ("GET", f"https://raw.githubusercontent.com/{REPO}/datos/noticias/noticias.json", None),
    }

    def uno(item):
        nombre, (metodo, url, cuerpo) = item
        t0 = time.time()
        try:
            r = requests.request(metodo, url, json=cuerpo, headers={"User-Agent": "Mozilla/5.0"}, timeout=12)
            return nombre, (r.ok, time.time() - t0, None if r.ok else f"HTTP {r.status_code}")
        except Exception as e:
            return nombre, (False, time.time() - t0, str(e)[:60])
    with ThreadPoolExecutor(max_workers=5) as ex:
        return dict(ex.map(uno, pruebas.items()))


def _gasto_mes():
    import cerebro   # reutiliza el cálculo de coste que ya usa la pestaña Consumo IA
    regs = cerebro.cargar_uso()
    if not regs:
        return None
    df = pd.DataFrame(regs)
    df["fecha"] = pd.to_datetime(df["fecha"], utc=True).dt.tz_convert("Europe/Madrid")
    df["coste"] = df.apply(cerebro.coste, axis=1)
    ahora = pd.Timestamp.now(tz="Europe/Madrid")
    mes = df[df["fecha"] >= ahora.normalize().replace(day=1)]
    return float(mes["coste"].sum()), float(df[df["fecha"] >= ahora.normalize()]["coste"].sum()), cerebro.euros_por_dolar()


def mostrar(tope_usd=12.0):
    st.caption("Comprobaciones automáticas con datos públicos: sirven para saber de un vistazo si los bots y las fuentes funcionan. "
               "Si algo falla, aquí lo verás antes de que te falte un aviso.")
    estados = estado_workflows()
    filas, problemas = [], []
    for archivo, nombre, tolerancia in WORKFLOWS:
        e = estados.get(archivo, {})
        if e.get("error"):
            filas.append((nombre, "❔", e["error"], ""))
            continue
        cuando, horas = _hace(e["cuando"])
        if e["conclusion"] != "success":
            icono, nota = "❌", f"el último resultado fue «{e['conclusion']}»"
            problemas.append(nombre)
        elif horas > tolerancia:
            icono, nota = "⚠️", "lleva más tiempo del esperado sin ejecutarse"
            problemas.append(nombre)
        else:
            icono, nota = "✅", "en orden"
        filas.append((nombre, icono, f"{cuando} · {nota}", e.get("url", "")))

    if problemas:
        st.warning("Revisa: " + ", ".join(problemas) + ". Un fallo suelto suele ser pasajero (GitHub a veces retrasa o salta ejecuciones); "
                   "si se repite, avísame.")
    elif all(f[1] != "❔" for f in filas):
        st.success("Todos los bots han corrido dentro de lo esperado.")
    st.markdown("**Bots (GitHub Actions)**")
    for nombre, icono, texto, url in filas:
        enlace = f" · [ver]({url})" if url else ""
        st.markdown(f"{icono} **{nombre}** — {texto}{enlace}")

    st.markdown("**Fuentes de datos (en vivo)**")
    for nombre, (ok, seg, err) in fuentes_en_vivo().items():
        st.markdown(f"{'✅' if ok else '❌'} {nombre} — " + (f"responde en {seg:.1f} s" if ok else f"no responde ({err})"))

    st.markdown("**Gasto de IA este mes**")
    try:
        g = _gasto_mes()
    except Exception:
        g = None
    if g is None:
        st.info("Todavía no hay consumo registrado o no se pudo leer.")
    else:
        mes, hoy, eur = g
        c = st.columns(3)
        c[0].metric("Este mes", f"{mes:,.2f} $".replace(".", ","), help=f"≈ {mes * eur:,.2f} €".replace(".", ","))
        c[1].metric("Hoy", f"{hoy:,.2f} $".replace(".", ","))
        c[2].metric("Tope mensual del bot", f"{tope_usd:,.0f} $")
        st.progress(min(mes / tope_usd, 1.0), text=f"{mes / tope_usd:.0%} del tope")
    st.caption("Las ejecuciones se consultan cada 15 minutos y las fuentes cada 5. No incluye lo que gastas en tu suscripción de Claude: "
               "solo la API que usan los bots.")

    sala_control()


# ---------- Sala de control (privada): workflows, tokens, capas de datos y cola ----------
@st.cache_data(ttl=900, show_spinner="Midiendo workflows y sesiones…")
def _medir_sala(con_sesiones):
    import os
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts"))
    import sala_control as sc
    return sc.construir(con_sesiones=con_sesiones)


def _fmt(n):
    return f"{n/1e6:,.2f} M".replace(".", ",") if n >= 1e6 else f"{n/1e3:,.0f} k".replace(".", ",") if n >= 1e3 else str(int(n))


def sala_control():
    st.divider()
    st.subheader("🎛️ Sala de control")
    st.caption("Solo para ti. Mide los 21 workflows del repo, los tokens de los bots con IA y de tus sesiones de Claude, la frescura de las capas "
               "y la cola de research. Sin IA y sin precios: tokens. Los de sesiones se leen de tus transcripciones locales (solo funciona en tu ordenador).")
    con_ses = st.toggle("Incluir sesiones de Claude (tarda ~1 min)", value=False)
    if st.button("Volver a medir"):
        _medir_sala.clear()
    d = _medir_sala(con_ses)
    st.caption(f"Medido: {d['generado']} UTC")
    import os
    import sys
    import streamlit.components.v1 as comp
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts"))
    import sala_control_html
    comp.html(sala_control_html.render(d), height=1450, scrolling=True)
    st.markdown("**Detalle en tablas**")
    t1, t2, t3, t4, t5 = st.tabs(["Workflows", "Tokens bots IA", "Sesiones Claude", "Capas de datos", "Cola de research"])

    with t1:
        ws = d["workflows"]
        c = st.columns(4)
        for col, (sem, ico) in zip(c, (("verde", "🟢"), ("amarillo", "🟡"), ("rojo", "🔴"), ("gris", "⚪"))):
            col.metric(f"{ico} {sem}", sum(1 for w in ws if w["semaforo"] == sem))
        filas = []
        for w in sorted(ws, key=lambda w: ("rojo", "amarillo", "verde", "gris").index(w["semaforo"])):
            h = w["hist"]
            filas.append({"": {"verde": "🟢", "amarillo": "🟡", "rojo": "🔴", "gris": "⚪"}[w["semaforo"]], "Workflow": w["nombre"],
                          "Archivo": w["archivo"], "Modo": w["modo"], "Cron (UTC)": " · ".join(w["cron"]) or "—",
                          "IA": "sí" if w["ia"] else "", "Esperadas/7 d": w["esperadas_semana"], "Reales/7 d": h.get("total_7d", "?"),
                          "Fallos": h.get("fallos", "?"), "Min medios": h.get("min_medios"),
                          "Último": (f"{h['ultimo']['conclusion']} hace {h['ultimo']['hace_h']} h" if h.get("ultimo") else h.get("error", "—"))})
        st.dataframe(pd.DataFrame(filas), hide_index=True, use_container_width=True)
        st.caption("Reales muy por debajo de las esperadas = GitHub salta ejecuciones programadas (normal en votos y precios); no es fallo del bot. "
                   "Rojo = el último intento falló o no hubo ninguno en 7 días. Gris = a mano o pausado a propósito.")
        if d["choques_cron"]:
            st.markdown("**Se pisan (mismo minuto UTC):**")
            por = {}
            for hora, lista in d["choques_cron"]:
                por.setdefault(" + ".join(lista), []).append(hora[:5])
            for par, horas in por.items():
                st.markdown(f"- {par}: {len(horas)} coincidencias al día (p. ej. {', '.join(horas[:4])})")

    with t2:
        b = d["bots_ia"]
        if not b:
            st.info("Sin registros de uso en la rama «datos».")
        else:
            filas = [{"Origen": k, "Llamadas 7 d": v.get("llamadas_7d", 0), "Entrada 7 d": _fmt(v.get("entrada_7d", 0)),
                      "Salida 7 d": _fmt(v.get("salida_7d", 0)), "Llamadas 30 d": v.get("llamadas_30d", 0),
                      "Entrada 30 d": _fmt(v.get("entrada_30d", 0)), "Salida 30 d": _fmt(v.get("salida_30d", 0)),
                      "Caché leída 30 d": _fmt(v.get("cache_lec_30d", 0))} for k, v in b.items()]
            st.dataframe(pd.DataFrame(filas), hide_index=True, use_container_width=True)
            st.caption("Entrada = lo que se le manda (noticias, apuntes); salida = lo que escribe. Caché leída a 0 = ese bot paga la entrada completa cada vez "
                       "(sería la primera mejora a estudiar: reutilizar el bloque fijo de instrucciones).")

    with t3:
        ses = d.get("sesiones")
        if ses is None:
            st.info("Activa «Incluir sesiones de Claude» arriba y pulsa «Volver a medir».")
        else:
            prog = [s_ for s_ in ses if s_["tarea"].startswith("tarea programada")]
            por = {}
            for s_ in prog:
                a = por.setdefault(s_["tarea"][17:], {"ejecuciones": 0, "llamadas": 0, "salida": 0, "entrada": 0, "cache_esc": 0, "cache_lec": 0})
                a["ejecuciones"] += 1
                for k in ("llamadas", "salida", "entrada", "cache_esc", "cache_lec"):
                    a[k] += s_[k]
            st.markdown("**Tareas programadas (últimos 14 días, por tarea)**")
            if por:
                filas = [{"Tarea": k, "Ejecuciones": v["ejecuciones"], "Llamadas": v["llamadas"], "Salida": _fmt(v["salida"]),
                          "Contexto escrito en caché": _fmt(v["cache_esc"]), "Contexto leído de caché": _fmt(v["cache_lec"]),
                          "Salida por ejecución": _fmt(v["salida"] / v["ejecuciones"])} for k, v in sorted(por.items(), key=lambda kv: -kv[1]["salida"])]
                st.dataframe(pd.DataFrame(filas), hide_index=True, use_container_width=True)
            else:
                st.info("No se encontraron sesiones de tareas programadas.")
            st.markdown("**Sesiones más pesadas (todas)**")
            filas = [{"Sesión": s_["id"], "Tarea": s_["tarea"], "Inicio": s_["inicio"], "Llamadas": s_["llamadas"], "Salida": _fmt(s_["salida"]),
                      "Caché escrita": _fmt(s_["cache_esc"]), "Caché leída": _fmt(s_["cache_lec"]), "% leído de caché": s_["aciertos_cache_pct"],
                      "Modelo": s_["modelo"]} for s_ in ses[:25]]
            st.dataframe(pd.DataFrame(filas), hide_index=True, use_container_width=True)
            st.caption("Entrada no cacheada es casi 0: lo que cuenta es el contexto. «Caché escrita» = contexto que hubo que volver a meter "
                       "(se paga entero); «caché leída» = contexto reutilizado (mucho más barato). Un % alto es bueno; baja si pasa mucho tiempo "
                       "entre mensajes o si cambia el arranque. Una sesión continuada puede repetir parte del historial de la anterior.")

    with t4:
        f = d["frescura"]
        if f:
            r = f.get("resumen", {})
            st.markdown(f"🟢 {r.get('verde', 0)} · 🟡 {r.get('amarillo', 0)} · 🔴 {r.get('rojo', 0)} · ⚪ {r.get('gris', 0)} — dato del {f.get('generado')}")
            st.dataframe(pd.DataFrame(f["mas_viejas"]), hide_index=True, use_container_width=True)
        else:
            st.info("No se pudo leer explorador/frescura.json.")

    with t5:
        c = d["cola"]
        if c.get("bots_con_problema"):
            st.warning("Bots con problema: " + "; ".join(c["bots_con_problema"]))
        st.dataframe(pd.DataFrame(c.get("pendientes", [])), hide_index=True, use_container_width=True)

