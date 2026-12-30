"""Sala de control (privada): mide los workflows, los tokens de los bots con IA y de las sesiones de Claude.
Sin IA y sin claves: solo lee .github/workflows, la API pública de GitHub, la rama «datos», explorador/frescura.json,
research/PLANNING.md y las transcripciones locales de Claude Code (~/.claude/projects, solo contadores de tokens).
Uso:  python scripts/sala_control.py            -> escribe privado/sala_control.json y resume en pantalla
      python scripts/sala_control.py --sin-sesiones   (más rápido: omite las transcripciones locales)
Si existe la variable GITHUB_TOKEN se usa solo como cabecera (nunca se escribe ni se muestra)."""
import glob
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import urllib.parse
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "joeldragonball-jpg/requirements.txt"
RAW = f"https://raw.githubusercontent.com/{REPO}/datos"
SALIDA = os.path.join(RAIZ, "privado", "sala_control.json")
AHORA = datetime.now(timezone.utc)


class _R:
    def __init__(self, code, data):
        self.status_code, self._d = code, data
        self.ok = code == 200

    def json(self):
        return json.loads(self._d)


def _get(url, params=None, headers=None, timeout=20):
    """GET con urllib (sin dependencias). Devuelve un objeto con status_code, ok y json()."""
    if params:
        url += "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=timeout) as r:
            return _R(r.status, r.read())
    except urllib.error.HTTPError as e:
        return _R(e.code, b"")


def _cabeceras():
    h = {"Accept": "application/vnd.github+json"}
    t = os.environ.get("GITHUB_TOKEN")
    if t:
        h["Authorization"] = f"Bearer {t}"
    return h


# ---------- 1. Workflows: cadencia (del propio .yml) + historial (API pública) ----------
def _campo(c, lo, hi):
    """Expande un campo cron (5,7 · */2 · 1-5 · *) a un conjunto de enteros."""
    s = set()
    for p in c.split(","):
        paso = 1
        if "/" in p:
            p, paso = p.split("/")
            paso = int(paso)
        if p == "*":
            a, b = lo, hi
        elif "-" in p:
            a, b = map(int, p.split("-"))
        else:
            a = b = int(p)
        s.update(range(a, b + 1, paso))
    return s


def higiene(t):
    """Cuatro comprobaciones de orden y seguridad que se leen en el propio .yml."""
    usos = [u for u in re.findall(r"^\s*(?:-\s*)?uses:\s*(\S+)", t, re.M) if not u.startswith("./")]
    return {"permisos": bool(re.search(r"^\s*permissions:", t, re.M)), "limite_tiempo": "timeout-minutes" in t,
            "sin_solape": bool(re.search(r"^\s*concurrency:", t, re.M)),
            "acciones_fijadas": all(re.search(r"@[0-9a-f]{40}$", u) for u in usos)}


def meta_workflows():
    salida = []
    for f in sorted(glob.glob(os.path.join(RAIZ, ".github", "workflows", "*.yml"))):
        t = open(f, encoding="utf8").read()
        nombre = re.search(r"^name:\s*(.+)$", t, re.M)
        crons = re.findall(r"^\s*-\s*cron:\s*\"([^\"]+)\"", t, re.M)
        comentados = re.findall(r"^\s*#\s*-\s*cron:\s*\"([^\"]+)\"", t, re.M)
        ia = "ANTHROPIC_API_KEY" in t
        silencia = "|| true" in t or "continue-on-error" in t
        porsem = []
        for c in crons:
            m, h, dm, _, d = c.split()
            dias = _campo(d.replace("7", "0"), 0, 6)
            # «día 3 de cada mes» no es diario: con día del mes fijo se cuentan esos días repartidos en la semana (7 de cada 30)
            n_dias = len(_campo(dm, 1, 31)) * 7 / 30 if dm != "*" else len(dias)
            porsem.append((len(_campo(m, 0, 59)) * len(_campo(h, 0, 23)), n_dias))
        # ejecuciones esperadas por semana (suma de todos los cron)
        sem = round(sum(n * dd for n, dd in porsem))
        salida.append({
            "archivo": os.path.basename(f),
            "nombre": nombre.group(1).strip() if nombre else os.path.basename(f),
            "cron": crons,
            "cron_pausado": comentados,
            "ia": ia,
            "silencia_errores": silencia,
            "higiene": higiene(t),
            "esperadas_semana": sem,
            "modo": "programado" if crons else ("pausado (solo a mano)" if comentados else "a mano / lo lanza otro"),
        })
    return salida


def historial(archivo):
    try:
        r = _get(f"https://api.github.com/repos/{REPO}/actions/workflows/{archivo}/runs",
                         params={"per_page": 100, "created": ">=" + (AHORA - timedelta(days=7)).strftime("%Y-%m-%d")},
                         headers=_cabeceras(), timeout=20)
        if r.status_code != 200:
            return {"error": f"HTTP {r.status_code}"}
        dj = r.json()
        runs = dj.get("workflow_runs", [])
        if not runs:   # GitHub a veces responde «0 ejecuciones» con las ejecuciones ahí: se contrasta sin filtro de fecha antes de dar rojo
            r3 = _get(f"https://api.github.com/repos/{REPO}/actions/workflows/{archivo}/runs", params={"per_page": 1}, headers=_cabeceras(), timeout=20)
            ult3 = r3.json().get("workflow_runs", []) if r3.ok else None
            if ult3 is None or (ult3 and ult3[0]["created_at"] >= (AHORA - timedelta(days=7)).strftime("%Y-%m-%d")):
                return {"error": "GitHub devolvió el historial vacío"}
        total_api = dj.get("total_count", len(runs))
        fallos_api = None
        if total_api > len(runs):   # la página llega a 100: pedir solo el contador de fallos
            r2 = _get(f"https://api.github.com/repos/{REPO}/actions/workflows/{archivo}/runs",
                      params={"per_page": 1, "status": "failure", "created": ">=" + (AHORA - timedelta(days=7)).strftime("%Y-%m-%d")},
                      headers=_cabeceras(), timeout=20)
            fallos_api = r2.json().get("total_count") if r2.ok else None
    except Exception as e:  # red caída, etc.
        return {"error": type(e).__name__}
    corte = AHORA - timedelta(days=7)
    cuenta = defaultdict(int)
    minutos = []
    ult = None
    for x in runs:
        ini = datetime.fromisoformat(x["created_at"].replace("Z", "+00:00"))
        if ini < corte:
            continue
        cuenta[x.get("conclusion") or x.get("status")] += 1
        if x.get("conclusion") in ("success", "failure"):
            fin = datetime.fromisoformat(x["updated_at"].replace("Z", "+00:00"))
            minutos.append((fin - ini).total_seconds() / 60)
        if ult is None and x.get("conclusion") in ("success", "failure"):
            ult = {"conclusion": x["conclusion"], "hace_h": round((AHORA - ini).total_seconds() / 3600, 1)}
    total = max(sum(cuenta.values()), total_api)
    return {"total_7d": total, "ok": cuenta.get("success", 0), "fallos": fallos_api if fallos_api is not None else cuenta.get("failure", 0),
            "cancelados": cuenta.get("cancelled", 0), "saltados": cuenta.get("skipped", 0),
            "min_medios": round(sum(minutos) / len(minutos), 1) if minutos else None,
            "ultimo": ult, "ultimas": [_pasada(x) for x in runs[:40]]}


def _pasada(x):
    """[inicio UTC al minuto, resultado, minutos, evento] de una ejecución."""
    res = x.get("conclusion") or x.get("status") or "?"
    try:
        ini = datetime.fromisoformat(x["created_at"].replace("Z", "+00:00"))
        fin = datetime.fromisoformat(x["updated_at"].replace("Z", "+00:00"))
        dur = round((fin - ini).total_seconds() / 60, 1)
    except Exception:
        dur = None
    return [x.get("created_at", "")[:16], res, dur, x.get("event", "")]


# Workflows cuyo cron GitHub se salta casi siempre (medido: precios ~3-4 al día). Se juzgan por frescura
# (horas máximas desde la última pasada buena), no por el recuento teórico; la web los lista en Recomendaciones.
MEJOR_ESFUERZO = {"precios.yml": 8}


def fechas_workflows():
    """Día en que GitHub dio de alta cada workflow (una sola petición)."""
    try:
        r = _get(f"https://api.github.com/repos/{REPO}/actions/workflows", params={"per_page": 100}, headers=_cabeceras(), timeout=20)
        return {os.path.basename(x["path"]): x["created_at"] for x in r.json()["workflows"]}
    except Exception:
        return {}


def fechas_tareas():
    """Día en que se creó cada tarea programada de la app (solo se puede saber en el PC, por su archivo SKILL.md)."""
    out = {}
    for p in glob.glob(os.path.join(os.path.expanduser("~"), ".claude", "scheduled-tasks", "*", "SKILL.md")):
        e = os.stat(p)
        ini = getattr(e, "st_birthtime", e.st_ctime)
        out[os.path.basename(os.path.dirname(p))] = datetime.fromtimestamp(ini, timezone.utc).date().isoformat()
    return out


def semaforo(w):
    h = w.get("hist", {})
    if "error" in h:
        return "gris"
    if w["modo"] != "programado":
        return "gris"
    esp, tot = w["esperadas_semana"], h.get("total_7d", 0)
    ult = h.get("ultimo")
    if ult and ult["conclusion"] == "failure":
        return "rojo"
    if esp and tot < 0.3 * esp:   # un workflow recién creado aún no ha podido hacer las pasadas de una semana entera
        edad = None
        if w.get("creado"):
            edad = (AHORA.date() - datetime.fromisoformat(w["creado"]).date()).days + 0.5
        if edad is not None and edad < 7:
            esp = esp * edad / 7
            if tot == 0 and (esp < 1 or edad < 2):   # alta de hoy o de ayer: puede no haber llegado aún su primera hora
                return "gris"
    if tot == 0:
        return "rojo"
    if h.get("fallos", 0) / max(tot, 1) > 0.2:
        return "amarillo"
    if w["archivo"] in MEJOR_ESFUERZO:
        w["mejor_esfuerzo_h"] = MEJOR_ESFUERZO[w["archivo"]]
        return "verde" if ult and ult["hace_h"] <= MEJOR_ESFUERZO[w["archivo"]] else "amarillo"
    if esp and tot < 0.3 * esp:   # GitHub salta muchos crons: por debajo del 30 % ya es anormal
        return "amarillo"
    return "verde"


def choques(ws):
    """Minutos en los que dos workflows distintos tienen un cron a la vez (se pisan en la cola y en los push a main)."""
    mapa = defaultdict(set)
    for w in ws:
        for c in w["cron"]:
            m, h, _, _, _ = c.split()
            for mm in _campo(m, 0, 59):
                for hh in _campo(h, 0, 23):
                    mapa[(hh, mm)].add(w["archivo"])
    return sorted([(f"{h:02d}:{m:02d} UTC", sorted(v)) for (h, m), v in mapa.items() if len(v) > 1])


# ---------- 2. Tokens de los bots con IA (rama «datos») ----------
BOTS_DIA = {}


def bots_ia():
    registros = []
    for url, ruta in ((f"{RAW}/noticias/noticias.json", "uso"), (f"{RAW}/uso/chat.json", None), (f"{RAW}/uso/documentos.json", None),
                      (f"{RAW}/uso/revision.json", None), (f"{RAW}/cerebro/verificaciones.json", "uso")):
        try:
            r = _get(url, timeout=20)
            if r.ok:
                d = r.json()
                registros += d.get(ruta, []) if ruta else d
        except Exception:
            pass
    por = defaultdict(lambda: defaultdict(int))
    for e in registros:
        f = e.get("fecha", "")[:10]
        dias = (AHORA.date() - datetime.fromisoformat(f).date()).days if f else 999
        for ventana, n in (("7d", 7), ("30d", 30)):
            if dias < n:
                p = por[e.get("origen", "?")]
                p[f"entrada_{ventana}"] += e.get("entrada", 0) or 0
                p[f"salida_{ventana}"] += e.get("salida", 0) or 0
                p[f"cache_lec_{ventana}"] += e.get("cache_lectura", 0) or 0
                p[f"cache_esc_{ventana}"] += e.get("cache_escritura", 0) or 0
                p[f"llamadas_{ventana}"] += 1
    dias_t = defaultdict(lambda: defaultdict(int))
    for e in registros:
        f = e.get("fecha", "")[:10]
        if f and (AHORA.date() - datetime.fromisoformat(f).date()).days < 30:
            dias_t[f][e.get("origen", "?")] += (e.get("entrada", 0) or 0) + (e.get("salida", 0) or 0)
    BOTS_DIA.clear()
    BOTS_DIA.update({k: dict(v) for k, v in sorted(dias_t.items())})
    return {k: dict(v) for k, v in sorted(por.items())}


# ---------- 3. Sesiones de Claude Code (transcripciones locales; solo contadores) ----------
def sesiones(dias=14):
    """Una fila por conversación. El transcript repite cada respuesta (un registro por bloque): se cuenta una vez por id de mensaje,
    quedándose con el último registro, que lleva los totales finales."""
    base = os.path.join(os.path.expanduser("~"), ".claude", "projects")
    corte = AHORA - timedelta(days=dias)
    res = []
    for f in glob.glob(os.path.join(base, "*", "*.jsonl")):
        if datetime.fromtimestamp(os.path.getmtime(f), timezone.utc) < corte:
            continue
        msgs = {}
        titulo = None
        vistas = 0
        with open(f, encoding="utf8", errors="replace") as fh:
            for linea in fh:
                if titulo is None and vistas < 40 and '"user"' in linea:
                    vistas += 1
                    try:
                        d = json.loads(linea)
                        if d.get("type") == "user":
                            c = d["message"]["content"]
                            if isinstance(c, list):
                                c = " ".join(b.get("text", "") for b in c if isinstance(b, dict))
                            m = re.search(r'<scheduled-task name="([^"]+)"', c)
                            if m:
                                titulo = "tarea programada: " + m.group(1)
                            elif not c.lstrip().startswith(("<system-reminder", "This session is being continued", "<command", "<local-command")):
                                titulo = re.sub(r"\s+", " ", c)[:70]
                    except Exception:
                        pass
                if '"usage"' not in linea:
                    continue
                try:
                    d = json.loads(linea)
                    if d.get("type") != "assistant":
                        continue
                    ts = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
                    if ts < corte:
                        continue
                    u = d["message"]["usage"]
                    x = (u.get("iterations") or [u])
                    msgs[d["message"].get("id") or d["uuid"]] = (ts, d["message"].get("model", "?"), x)
                except Exception:
                    continue
        if not msgs:
            continue
        t = defaultdict(int)
        modelos = defaultdict(int)
        llamadas = 0
        for ts, mod, its in msgs.values():
            for x in its:   # cada iteración es una llamada real a la API
                t["entrada"] += x.get("input_tokens", 0) or 0
                t["salida"] += x.get("output_tokens", 0) or 0
                t["cache_lec"] += x.get("cache_read_input_tokens", 0) or 0
                t["cache_esc"] += x.get("cache_creation_input_tokens", 0) or 0
                llamadas += 1
            modelos[mod] += 1
        primera = min(v[0] for v in msgs.values())
        total_in = t["entrada"] + t["cache_lec"] + t["cache_esc"]
        res.append({"id": os.path.basename(f)[:8], "tarea": titulo or "(sin título)", "inicio": primera.isoformat()[:16],
                    "llamadas": llamadas, **t, "modelo": max(modelos, key=modelos.get),
                    "aciertos_cache_pct": round(100 * t["cache_lec"] / total_in) if total_in else 0})
    res.sort(key=lambda r: -(r["salida"] + r["entrada"] + r["cache_esc"]))
    return res


# ---------- 4. Frescura y cola de research ----------
def frescura():
    try:
        d = json.load(open(os.path.join(RAIZ, "explorador", "frescura.json"), encoding="utf8"))
    except Exception:
        return {}
    its = sorted(d.get("items", []), key=lambda x: -(x.get("dias") or 0))
    return {"generado": d.get("generado"), "resumen": d.get("resumen"),
            "todas": [[i.get("archivo"), i.get("dias"), i.get("semaforo"), i.get("fecha_dato")] for i in its],
            "mas_viejas": [{k: i.get(k) for k in ("archivo", "dias", "semaforo", "fecha_dato")}
                           for i in its if i.get("semaforo") in ("rojo", "amarillo")][:12]}


def cola():
    try:
        t = open(os.path.join(RAIZ, "research", "PLANNING.md"), encoding="utf8").read()
    except Exception:
        return {}
    sec = re.search(r"## Research nuevo pendiente.*?\n(.*?)\n## ", t, re.S)
    filas = re.findall(r"^- (C\d+) (\S+ [^·]+?) · ([^·]+?) ·", sec.group(1), re.M) if sec else []
    prob = re.search(r"## Bots con problema\n(.*?)\n## ", t, re.S)
    return {"pendientes": [{"id": a, "estado": b.strip(), "titulo": c.strip()} for a, b, c in filas],
            "bots_con_problema": [l[2:].strip() for l in (prob.group(1).splitlines() if prob else []) if l.startswith("- ") and "ninguno" not in l]}


# ---------- 5. Datos que llegan, despliegue de Pages y tareas programadas ----------
FUENTES = [  # (nombre, ruta, rama, horas máximas razonables sin cambios)
    ("Noticias del bot", "noticias/noticias.json", "datos", 9),
    ("Precios casi en vivo", "precios/precios_vivos.json", "datos", 16),
    ("Velas de 1 hora (gráficos)", "precios/velas_hoy.json", "datos", 16),
    ("Paneles de datos", "explorador/paneles.json", "main", 96),
    ("Histórico de precios", "explorador/precios_historico.json", "main", 96),
    ("Mercados hoy", "explorador/mercados.json", "main", 96),
    ("Órbita publicada", "docs/orbita/index.html", "main", 30),
    ("Seguimiento móvil", "docs/movil/seguimiento.json", "main", 30),
    ("Truth Social", "explorador/truth-trump.json", "main", 48),
    ("Frescura de las capas", "explorador/frescura.json", "main", 48),
]


def fuentes():
    res = []
    for nombre, ruta, rama, umbral in FUENTES:
        r = _get(f"https://api.github.com/repos/{REPO}/commits", params={"path": ruta, "sha": rama, "per_page": 1}, headers=_cabeceras())
        if not r.ok:
            res.append({"nombre": nombre, "ruta": ruta, "estado": "gris", "texto": f"sin dato (HTTP {r.status_code})"})
            continue
        c = r.json()
        if not c:
            res.append({"nombre": nombre, "ruta": ruta, "estado": "gris", "texto": "archivo no encontrado"})
            continue
        t = datetime.fromisoformat(c[0]["commit"]["committer"]["date"].replace("Z", "+00:00"))
        h = (AHORA - t).total_seconds() / 3600
        est = "verde" if h <= umbral else "amarillo" if h <= umbral * 2.5 else "rojo"
        res.append({"nombre": nombre, "ruta": ruta, "estado": est, "horas": round(h, 1), "umbral_h": umbral})
    return res


def pages():
    """Estado del despliegue de GitHub Pages: rojo solo si los 3 últimos intentos fallaron (un fallo suelto se recupera con el siguiente)."""
    r = _get(f"https://api.github.com/repos/{REPO}/pages/builds", params={"per_page": 5}, headers=_cabeceras())
    if not r.ok or not r.json():
        return {"estado": "gris", "texto": f"sin dato (HTTP {r.status_code})"}
    bs = r.json()
    t = datetime.fromisoformat(bs[0]["updated_at"].replace("Z", "+00:00"))
    fallos = sum(1 for x in bs[:3] if x.get("status") == "errored")
    estado, horas = bs[0].get("status"), (AHORA - t).total_seconds() / 3600
    est = "rojo" if fallos >= 3 else "amarillo" if estado == "errored" else "verde"
    # con varias subidas seguidas un despliegue falla y el siguiente lo arregla: solo se avisa si sigue fallido pasados 15 min
    if est == "amarillo" and horas < 0.25 and any(x.get("status") == "built" for x in bs[1:]):
        est, estado = "verde", "publicando (un intento pisado por otro)"
    return {"estado": est, "status": estado, "horas": round(horas, 1)}


def cloudflare():
    """Worker de Cloudflare «lanzador-bots»: se mide por los disparos workflow_dispatch que hace en GitHub (sin token de Cloudflare)."""
    objetivos = [("alertas.yml", "Alertas de precio", 336, 2.0), ("onchain.yml", "Vigilancia on-chain", 336, 2.0), ("paneles.yml", "Paneles (L-V 3 al día)", 15, 60.0), ("sala.yml", "Sala de control (cada hora)", 168, 3.0)]
    desde = (AHORA - timedelta(days=7)).strftime("%Y-%m-%d")
    det, peor, hubo_error = [], 0, False
    for arch, nom, esp, max_h in objetivos:
        try:
            r = _get(f"https://api.github.com/repos/{REPO}/actions/workflows/{arch}/runs",
                     params={"per_page": 1, "event": "workflow_dispatch", "created": ">=" + desde}, headers=_cabeceras())
            if not r.ok:
                hubo_error = True
                continue
            dj = r.json()
            n = dj.get("total_count", 0)
            runs = dj.get("workflow_runs", [])
            h = None
            if runs:
                t = datetime.fromisoformat(runs[0]["created_at"].replace("Z", "+00:00"))
                h = round((AHORA - t).total_seconds() / 3600, 1)
            if h is None or h > max_h:   # el listado filtrado a veces llega atrasado: se contrasta con el listado sin filtros
                r3 = _get(f"https://api.github.com/repos/{REPO}/actions/workflows/{arch}/runs", params={"per_page": 20}, headers=_cabeceras())
                nuevas = [x["created_at"] for x in r3.json().get("workflow_runs", []) if x.get("event") == "workflow_dispatch"] if r3.ok else []
                h3 = round((AHORA - datetime.fromisoformat(max(nuevas).replace("Z", "+00:00"))).total_seconds() / 3600, 1) if nuevas else None
                if h3 is None or h3 <= max_h:   # sin dato fiable, no se da por caído
                    hubo_error = True
                    continue
        except Exception:
            hubo_error = True
            continue
        if arch == "sala.yml" and n < 24:   # hasta que el Worker nuevo esté desplegado solo hay lanzamientos a mano: no es un fallo
            continue
        nivel = 0 if (h is not None and h <= max_h) else 1 if (h is not None and h <= max_h * 4) else 2
        peor = max(peor, nivel)
        det.append({"nombre": nom, "pct": round(100 * n / esp), "texto": f"{n} lanzamientos en 7 d (esperados ~{esp}) · último hace {('%.1f h' % h) if h is not None else 'nunca'}", "n": n, "hace_h": h})
    if not det:
        return {"estado": "gris", "texto": "sin dato (límite de la API de GitHub)", "titulo": "Lanzamientos del Worker", "detalle": []}
    est = ["verde", "amarillo", "rojo"][peor]
    txt = {"verde": "El Worker lanza los bots a tiempo", "amarillo": "El Worker va con retraso", "rojo": "El Worker no está lanzando: revisar Cloudflare → lanzador-bots → Logs"}[est]
    return {"estado": est, "texto": txt, "titulo": "Lanzamientos del Worker (workflow_dispatch)", "detalle": det}


def periodo_h(cron):
    """Horas entre pasadas esperadas de un cron (aproximado: diario, semanal, mensual, trimestral, anual)."""
    m, h, dom, mes, dow = cron.split()
    nh = len(_campo(h, 0, 23))
    if mes != "*":
        return 24 * 365 / 12 * (12 / len(_campo(mes, 1, 12))) if dom != "*" else 24 * 30
    if dom != "*":
        return 24 * 30.5 / len(_campo(dom, 1, 31))
    if dow != "*":
        return 168 / len(_campo(dow.replace("7", "0"), 0, 6))
    return 24 / nh


def sesiones_publicadas():
    """Última foto de las sesiones subida por la tarea local (docs/sala/sesiones.json); en la nube es la única fuente."""
    try:
        return json.load(open(os.path.join(RAIZ, "docs", "sala", "sesiones.json"), encoding="utf8"))
    except Exception:
        return None


def tareas_programadas(ses):
    try:
        cfg = json.load(open(os.path.join(RAIZ, "docs", "sala", "tareas.json"), encoding="utf8"))["tareas"]
    except Exception:
        return []
    ultima = {}
    for x in ses or []:
        if x["tarea"].startswith("tarea programada: "):
            k = x["tarea"][18:]
            ultima[k] = max(ultima.get(k, ""), x["inicio"])
    out = []
    for t in cfg:
        per = periodo_h(t["cron"])
        u = ultima.get(t["id"])
        if not t.get("activa", True):
            est, hace = "gris", None
        elif not u:
            est, hace = "gris", None
        else:
            hace = (AHORA - datetime.fromisoformat(u + ":00+00:00")).total_seconds() / 3600
            est = "verde" if hace <= per * 1.5 + 3 else "amarillo" if hace <= per * 3 + 3 else "rojo"
        out.append({**t, "periodo_h": round(per, 1), "ultima": u, "hace_h": round(hace, 1) if hace is not None else None, "estado": est})
    return out


PESADOS = ["docs/orbita/index.html", "docs/movil/data.json", "docs/movil/seguimiento.json", "explorador/datos.json",
           "explorador/voces.json", "explorador/paneles.json", "explorador/precios_historico.json", "docs/sala/datos.json"]


def pesos():
    res = []
    for r in PESADOS:
        try:
            res.append([r, os.path.getsize(os.path.join(RAIZ, *r.split("/")))])
        except OSError:
            pass
    return sorted(res, key=lambda x: -x[1])


def serie_estados(o, previa):
    """Una letra por medición (v, a, r, g) para cada cosa vigilada; se guardan las últimas 96 (unos dos días)."""
    L = {"verde": "v", "amarillo": "a", "rojo": "r"}
    ahora = {f"w:{w['archivo']}": w["semaforo"] for w in o["workflows"] if w["modo"] == "programado"}
    ahora.update({f"t:{t['id']}": t["estado"] for t in o["tareas"]})
    ahora.update({f"f:{f['ruta']}": f["estado"] for f in o["fuentes"]})
    ahora["pages"] = o["pages"].get("estado")
    ahora["worker"] = o["cloudflare"].get("estado")
    return {k: (previa.get(k, "") + L.get(v, "g"))[-96:] for k, v in ahora.items()}


# ---------- 6. Contenido del tablero y cambios del proyecto (solo recuentos, sin IA) ----------
COLECCIONES = [  # (nombre, archivo en explorador/, clave, campo de fecha o None)
    ("Noticias y movimientos", "datos.json", "movimientos", "fecha"),
    ("Voces", "voces.json", "voces", "cuando"),
    ("Cumbres celebradas", "cumbres.json", "cumbres", "fecha"),
    ("Citas por venir", "cumbres.json", "proximas", None),
    ("Calendario oficial", "calendario-oficial.json", "eventos", None),
    ("Archivo de noticias del bot", "noticias-archivo.json", "archivadas", "fecha"),
    ("Mensajes de Truth Social", "truth-trump.json", "posts", "fecha"),
    ("Pruebas de bancos", "pruebas-bancos.json", "hechos", "fecha"),
    ("Leyes de España", "espana-leyes.json", "leyes", None),
    ("Casos judiciales", "espana-judicial.json", "casos", None),
    ("Celdas de regulación", "regulacion.json", "celdas", None),
    ("Bancos de la EBA", "bancos-eba.json", "bancos", None),
    ("Bancos centrales", "bancos-centrales.json", "bancos", None),
    ("Fichas de activos", "fichas-activos.json", "fichas", None),
    ("Gestoras (13F)", "gestoras-13f.json", "gestoras", None),
    ("Pistas sobre cadenas", "cadenas-pistas.json", "pistas", None),
    ("Qué ha cambiado", "cambios.json", "movimientos", None),
    ("Series históricas", "historia.json", "series", None),
]


def contenido(previa):
    hoy = AHORA.date()
    hasta = hoy.isoformat()
    lista, por_dia = [], {}
    for nombre, archivo, clave, campo in COLECCIONES:
        try:
            items = json.load(open(os.path.join(RAIZ, "explorador", archivo), encoding="utf8"))[clave]
        except Exception:
            continue
        c = {"n": nombre, "archivo": archivo, "total": len(items), "n7": None, "n30": None, "ultima": None}
        if campo:
            f = [str(x.get(campo) or "")[:10] for x in items if isinstance(x, dict)]
            f = [x for x in f if re.match(r"\d{4}-\d{2}-\d{2}$", x) and x <= hasta]
            if f:
                d7, d30 = (hoy - timedelta(days=6)).isoformat(), (hoy - timedelta(days=29)).isoformat()
                c.update({"n7": sum(x >= d7 for x in f), "n30": sum(x >= d30 for x in f), "ultima": max(f)})
                for x in f:
                    if x >= d30:
                        dia = por_dia.setdefault(x, {})
                        dia[nombre] = dia.get(nombre, 0) + 1
        lista.append(c)
    flujos = {}
    carpeta = os.path.join(RAIZ, ".github", "workflows")
    for y in sorted(os.listdir(carpeta)):
        if y.endswith(".yml"):
            flujos[y[:-4]] = open(os.path.join(carpeta, y), encoding="utf8").read()
    for c in lista:
        quien = [n for n, t in flujos.items() if "explorador/" + c["archivo"] in t]
        c["quien"] = "bot: " + ", ".join(quien) if quien else "sesiones y rutinas de Claude (a mano)"
    hist = dict(previa)
    if not hist:
        try:
            hist = json.load(open(os.path.join(RAIZ, "docs", "sala", "contenido_inicial.json"), encoding="utf8"))
        except Exception:
            hist = {}
    hist[hasta] = {c["n"]: c["total"] for c in lista}
    return {"lista": lista, "por_dia": por_dia}, {k: hist[k] for k in sorted(hist)[-90:]}


def pendientes_mundo():
    """Lo que falta por comprobar, lo que se queda viejo y las próximas fechas, leído de PLANNING.md."""
    try:
        t = open(os.path.join(RAIZ, "research", "PLANNING.md"), encoding="utf8").read()
    except Exception:
        return {}

    def sec(titulo):
        m = re.search("## " + titulo + r"[^\n]*\n(.*?)(?=\n## |\Z)", t, re.S)
        return [l[2:].strip() for l in (m.group(1).splitlines() if m else []) if l.startswith("- ")]

    ver = sec("Verificaciones pendientes con antig")
    mas = next((int(m.group(1)) for l in ver for m in [re.match(r"… y (\d+) más", l)] if m), 0)
    ver = [l + "…" if len(l.split(" · ", 1)[-1]) >= 110 else l for l in ver if not l.startswith("…") and l != "ninguna"]
    return {"verificar": ver, "verificar_total": len(ver) + mas, "viejo": sec("Qué se está quedando viejo"),
            "fechas": sec("Próximas fechas clave")}


def cambios():
    r = _get(f"https://api.github.com/repos/{REPO}/commits", params={"sha": "main", "per_page": 100}, headers=_cabeceras())
    if not r.ok:
        return []
    res = []
    for c in r.json():
        msg = c["commit"]["message"].split("\n")[0][:180]
        autor = c["commit"]["author"]["name"]
        quien = "bot" if "[bot]" in autor or "automátic" in msg.lower() else "rutina" if re.match(r"(Rutina|Noticias por sesión|Imágenes de la Órbita|W\d\d\b|R00\b)", msg) else "sesion"
        res.append([c["commit"]["committer"]["date"][:16], quien, msg])
    return res


def construir(con_sesiones=True, nube=False):
    ws = meta_workflows()
    ruta_salida = os.path.join(RAIZ, "docs", "sala", "datos.json") if nube else SALIDA
    try:   # si GitHub limita la API (60/h sin token), se conserva la última medición buena de cada workflow
        previo = {w["archivo"]: w["hist"] for w in json.load(open(ruta_salida, encoding="utf8"))["workflows"]}
    except Exception:
        previo = {}
    try:   # la fecha de alta no cambia: se guarda la última conocida si GitHub no responde
        antes = {w["archivo"]: w.get("creado") for w in json.load(open(ruta_salida, encoding="utf8"))["workflows"]}
    except Exception:
        antes = {}
    altas = fechas_workflows()
    for w in ws:
        w["creado"] = altas.get(w["archivo"], "")[:10] or antes.get(w["archivo"])
        w["hist"] = historial(w["archivo"])
        if "error" in w["hist"] and previo.get(w["archivo"], {}).get("total_7d"):   # un anterior vacío no se reutiliza
            w["hist"] = dict(previo[w["archivo"]], antigua=True)
        w["semaforo"] = semaforo(w)
    out = {"generado": AHORA.isoformat()[:16] + "Z", "workflows": ws, "choques_cron": choques(ws),
           "bots_ia": bots_ia(), "frescura": frescura(), "cola": cola(), "fuentes": fuentes(), "pages": pages(), "cloudflare": cloudflare(), "silenciosos": pasos_silenciosos(ws)}
    # «Bot con problema» viene de PLANNING.md, que puede ir atrasado: manda lo que dice GitHub ahora
    bien = {w["nombre"] for w in ws if w.get("semaforo") in ("verde", "gris")}
    if out["cola"].get("bots_con_problema"):
        out["cola"]["bots_con_problema"] = [b for b in out["cola"]["bots_con_problema"] if not any(n.startswith(b) for n in bien)]
    if con_sesiones and not nube:
        out["sesiones"] = sesiones()
        out["sesiones_origen"] = "local (ahora)"
    else:
        pub = sesiones_publicadas()
        if pub:
            out["sesiones"] = pub["sesiones"]
            out["sesiones_origen"] = "foto local del " + pub["generado"]
    creadas = fechas_tareas() if not nube else (sesiones_publicadas() or {}).get("tareas_creadas", {})
    out["tareas"] = [{**t, "creada": creadas.get(t["id"])} for t in tareas_programadas(out.get("sesiones"))]
    out["bots_dia"] = dict(BOTS_DIA)
    out["pesos"] = pesos()
    try:
        hc = json.load(open(ruta_salida, encoding="utf8")).get("contenido_hist", {})
    except Exception:
        hc = {}
    out["contenido"], out["contenido_hist"] = contenido(hc)
    out["mundo"] = pendientes_mundo()
    out["cambios"] = cambios()
    try:
        previa = json.load(open(ruta_salida, encoding="utf8")).get("serie", {})
    except Exception:
        previa = {}
    out["serie"] = serie_estados(out, previa)
    try:   # serie corta para las mini-gráficas: un punto por medición (máx. 500)
        hist = json.load(open(ruta_salida, encoding="utf8")).get("historial", [])
    except Exception:
        hist = []
    hist.append({"t": out["generado"], "v": sum(1 for w in ws if w["modo"] == "programado" and w["semaforo"] == "verde"),
                 "ta": sum(1 for t in out["tareas"] if t["estado"] == "verde")})
    out["historial"] = hist[-500:]
    # Primera vez que se vio cada paso roto en silencio: pasadas 24 h cuenta como rojo (y avisa por Telegram).
    try:
        vistos_ant = json.load(open(ruta_salida, encoding="utf8")).get("silenciosos_desde", {})
    except Exception:
        vistos_ant = {}
    out["silenciosos_desde"] = {}
    for x in out["silenciosos"]:
        k = f"{x['archivo']}|{x['script']}"
        out["silenciosos_desde"][k] = vistos_ant.get(k, out["generado"])
    out["rojos"] = lista_rojos(out)
    try:
        out["_rojos_previos"] = json.load(open(ruta_salida, encoding="utf8")).get("rojos")
    except Exception:
        out["_rojos_previos"] = None
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    previos = out.pop("_rojos_previos", None)
    json.dump(out, open(ruta_salida, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    out["_rojos_previos"] = previos
    return out


def pasos_silenciosos(ws):
    """Workflows que ocultan errores (|| true / continue-on-error): lee el log de su última pasada y busca tracebacks.
    Un traceback con el workflow en verde = un paso roto que nadie ve (ej. votaciones del Congreso, 403). Necesita permiso actions:read."""
    import zipfile, io
    res = []

    class _SinRedireccion(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    for w in ws:
        if not w.get("silencia_errores"):
            continue
        try:
            r = _get(f"https://api.github.com/repos/{REPO}/actions/workflows/{w['archivo']}/runs", params={"per_page": 1, "status": "completed"}, headers=_cabeceras())
            runs = r.json().get("workflow_runs", []) if r.ok else []
            if not runs:
                continue
            run = runs[0]
            # El log viene por redirección a un almacén externo: se sigue SIN mandar el token a ese otro sitio.
            req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/actions/runs/{run['id']}/logs", headers=_cabeceras())
            try:
                urllib.request.build_opener(_SinRedireccion).open(req, timeout=30)
                continue
            except urllib.error.HTTPError as e:
                if e.code not in (301, 302, 303, 307) or not e.headers.get("Location"):
                    res.append({"archivo": w["archivo"], "script": "(no se pudo leer el log)", "error": f"HTTP {e.code} · falta permiso actions:read"})
                    continue
                destino = e.headers["Location"]
            datos = urllib.request.urlopen(destino, timeout=60).read()
            vistos = set()
            with zipfile.ZipFile(io.BytesIO(datos)) as z:
                for n in z.namelist():
                    lineas = z.read(n).decode("utf8", "ignore").splitlines()
                    for i, ln in enumerate(lineas):
                        m = re.search(r"##\[warning\]Paso fallido: ([\w.\-]+)", ln)   # aviso propio del workflow (paneles.yml)
                        if m and (m.group(1), "paso fallido") not in vistos:
                            vistos.add((m.group(1), "paso fallido"))
                            res.append({"archivo": w["archivo"], "script": m.group(1), "error": "el paso falló y el resto siguió", "run": run["id"], "hace_h": round((AHORA - datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))).total_seconds() / 3600, 1)})
                        if "Traceback (most recent call last)" not in ln:
                            continue
                        bloque = lineas[i + 1:i + 40]
                        sc = next((re.search(r"/(scripts|noticias|alertas|verificacion|cerebro_bot)/([\w\-]+\.py)", b) for b in bloque if "/scripts/" in b or "/noticias/" in b or "/alertas/" in b), None)
                        nombre = sc.group(2) if sc else "?"
                        fin = next((b for b in bloque if re.match(r"^\S*\d{4}-\d\d-\d\dT[\d:.]+Z\s+\w+(\.\w+)*(Error|Exception)\b", b) or re.search(r"\b\w*(Error|Exception):", b)), "")
                        fin = re.sub(r"^\S+Z\s+", "", fin).strip()[:160]
                        if (nombre, fin) not in vistos:
                            vistos.add((nombre, fin))
                            res.append({"archivo": w["archivo"], "script": nombre, "error": fin or "traceback sin mensaje", "run": run["id"], "hace_h": round((AHORA - datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))).total_seconds() / 3600, 1)})
        except Exception as e:
            res.append({"archivo": w["archivo"], "script": "(medición)", "error": type(e).__name__})
    return res


def lista_rojos(o):
    """Claves legibles de todo lo que está en rojo ahora mismo."""
    r = [f"Workflow {w['nombre']}" for w in o["workflows"] if w["modo"] == "programado" and w["semaforo"] == "rojo"]
    r += [f"Tarea {t['titulo']}" for t in o.get("tareas", []) if t["estado"] == "rojo"]
    r += [f"Datos: {f['nombre']}" for f in o.get("fuentes", []) if f["estado"] == "rojo"]
    for k, desde in (o.get("silenciosos_desde") or {}).items():   # paso roto en silencio más de 24 h
        try:
            if (AHORA - datetime.fromisoformat(desde.replace("Z", "+00:00"))).total_seconds() >= 24 * 3600:
                arch, sc = k.split("|", 1)
                r.append(f"Paso roto en silencio >24 h: {sc} ({arch})")
        except Exception:
            pass
    if o.get("pages", {}).get("estado") == "rojo":
        r.append("Despliegue de Pages")
    if o.get("cloudflare", {}).get("estado") == "rojo":
        r.append("Cloudflare Worker lanzador-bots")
    return sorted(r)


def avisar_telegram(o):
    """Aviso por Telegram solo de lo que se ha puesto en rojo desde la medición anterior (y de lo que se recupera). Sin IA."""
    tok, chat = os.environ.get("TELEGRAM_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    prev = o.get("_rojos_previos")
    if not tok or not chat or prev is None:
        return "sin aviso (falta secreto o primera medición)"
    nuevos = [x for x in o["rojos"] if x not in prev]
    vueltos = [x for x in prev if x not in o["rojos"]]
    if not nuevos and not vueltos:
        return "sin cambios en rojos"
    txt = "🎛️ Sala de control\n"
    if nuevos:
        txt += "🔴 Nuevo en rojo:\n" + "\n".join("• " + x for x in nuevos) + "\n"
    if vueltos:
        txt += "✅ Recuperado:\n" + "\n".join("• " + x for x in vueltos) + "\n"
    txt += "https://joeldragonball-jpg.github.io/requirements.txt/sala/"
    import urllib.request, urllib.parse
    try:
        data = urllib.parse.urlencode({"chat_id": chat, "text": txt}).encode()
        urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage", data=data), timeout=20).read()
        return f"aviso enviado ({len(nuevos)} nuevos, {len(vueltos)} recuperados)"
    except Exception as e:
        return "aviso fallido: " + type(e).__name__   # sin detalles: la URL lleva el token


def sesiones_para_publicar():
    """Lista de sesiones sin ningún texto de las conversaciones: tareas programadas por nombre, el resto como «sesión interactiva»."""
    res = []
    for x in sesiones():
        x = dict(x)
        if not x["tarea"].startswith("tarea programada: "):
            x["tarea"] = "sesión interactiva"
        res.append(x)
    return {"generado": AHORA.isoformat()[:16] + "Z", "sesiones": res, "tareas_creadas": fechas_tareas()}


if __name__ == "__main__":
    nube = "--nube" in sys.argv
    o = construir(con_sesiones="--sin-sesiones" not in sys.argv, nube=nube)
    if nube:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import sala_control_html
        open(os.path.join(RAIZ, "docs", "sala", "index.html"), "w", encoding="utf8").write(sala_control_html.pagina(o, auto_refresco=300))
        print("telegram:", avisar_telegram(o))
    print(f"{len(o['workflows'])} workflows · {sum(1 for w in o['workflows'] if w['semaforo']=='verde')} verdes, "
          f"{sum(1 for w in o['workflows'] if w['semaforo']=='amarillo')} amarillos, "
          f"{sum(1 for w in o['workflows'] if w['semaforo']=='rojo')} rojos, "
          f"{sum(1 for w in o['workflows'] if w['semaforo']=='gris')} grises")
    print("tareas:", {e: sum(1 for t in o["tareas"] if t["estado"] == e) for e in ("verde", "amarillo", "rojo", "gris")})
    print("fuentes:", [(f["nombre"], f["estado"], f.get("horas")) for f in o["fuentes"]], "pages:", o["pages"])
