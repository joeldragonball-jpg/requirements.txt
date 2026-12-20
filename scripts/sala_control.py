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


def meta_workflows():
    salida = []
    for f in sorted(glob.glob(os.path.join(RAIZ, ".github", "workflows", "*.yml"))):
        t = open(f, encoding="utf8").read()
        nombre = re.search(r"^name:\s*(.+)$", t, re.M)
        crons = re.findall(r"^\s*-\s*cron:\s*\"([^\"]+)\"", t, re.M)
        comentados = re.findall(r"^\s*#\s*-\s*cron:\s*\"([^\"]+)\"", t, re.M)
        ia = "ANTHROPIC_API_KEY" in t
        porsem = []
        for c in crons:
            m, h, _, _, d = c.split()
            dias = _campo(d.replace("7", "0"), 0, 6)
            porsem.append((len(_campo(m, 0, 59)) * len(_campo(h, 0, 23)), len(dias)))
        # ejecuciones esperadas por semana (suma de todos los cron)
        sem = sum(n * dd for n, dd in porsem)
        salida.append({
            "archivo": os.path.basename(f),
            "nombre": nombre.group(1).strip() if nombre else os.path.basename(f),
            "cron": crons,
            "cron_pausado": comentados,
            "ia": ia,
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
            "ultimo": ult}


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
    if tot == 0:
        return "rojo"
    if h.get("fallos", 0) / max(tot, 1) > 0.2:
        return "amarillo"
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


def construir(con_sesiones=True):
    ws = meta_workflows()
    try:   # si GitHub limita la API (60/h sin token), se conserva la última medición buena de cada workflow
        previo = {w["archivo"]: w["hist"] for w in json.load(open(SALIDA, encoding="utf8"))["workflows"]}
    except Exception:
        previo = {}
    for w in ws:
        w["hist"] = historial(w["archivo"])
        if "error" in w["hist"] and "error" not in previo.get(w["archivo"], {"error": 1}):
            w["hist"] = dict(previo[w["archivo"]], antigua=True)
        w["semaforo"] = semaforo(w)
    out = {"generado": AHORA.isoformat()[:16] + "Z", "workflows": ws, "choques_cron": choques(ws),
           "bots_ia": bots_ia(), "frescura": frescura(), "cola": cola()}
    if con_sesiones:
        out["sesiones"] = sesiones()
    os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
    json.dump(out, open(SALIDA, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    o = construir(con_sesiones="--sin-sesiones" not in sys.argv)
    print(f"{len(o['workflows'])} workflows · {sum(1 for w in o['workflows'] if w['semaforo']=='verde')} verdes, "
          f"{sum(1 for w in o['workflows'] if w['semaforo']=='amarillo')} amarillos, "
          f"{sum(1 for w in o['workflows'] if w['semaforo']=='rojo')} rojos, "
          f"{sum(1 for w in o['workflows'] if w['semaforo']=='gris')} grises")
    for w in o["workflows"]:
        h = w["hist"]
        print(f"  {w['semaforo']:9} {w['archivo']:26} {w['modo'][:12]:12} esp/sem {w['esperadas_semana']:4} real {h.get('total_7d','?')} fallos {h.get('fallos','?')} min {h.get('min_medios')} {h.get('error','')}")
    print("choques:", o["choques_cron"][:6])
    print("bots IA:", json.dumps(o["bots_ia"], ensure_ascii=False)[:600])
    if "sesiones" in o:
        print("sesiones:", len(o["sesiones"]))
        for s in o["sesiones"][:8]:
            print("  ", s["id"], s["tarea"][:50], s["llamadas"], "sal", s["salida"], "cacheEsc", s["cache_esc"], "acierto%", s["aciertos_cache_pct"])
