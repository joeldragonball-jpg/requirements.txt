"""Datos del apartado «Seguimiento» (PC y móvil): qué se ha hecho, qué falta y qué caduca primero.
Solo lee archivos PÚBLICOS del repo (nada de privado/) y, si se pide, el estado de los workflows en la API pública de GitHub.
Sin IA, sin claves, sin coste. Escribe docs/movil/seguimiento.json.

Uso:  python scripts/construir_seguimiento.py
Desde Python:  construir_seguimiento.construir(bots_estado=False)  → dict (lo usa seguimiento.py en el ordenador)."""
import json
import os
import re
import sys
import tomllib
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
SALIDA = RAIZ / "docs" / "movil" / "seguimiento.json"
REPO = "joeldragonball-jpg/requirements.txt"
WORKFLOWS = [("alertas.yml", "Alertas de precio", 2.5), ("noticias.yml", "Noticias con IA", 7.0), ("votos.yml", "Votos de noticias", 30),
             ("onchain.yml", "Vigilancia on-chain", 2.5), ("escrow.yml", "Escrow de Ripple", 30), ("eventos.yml", "Aviso de eventos", 30),
             ("despertador.yml", "Despertador de la app", 12), ("revision.yml", "Revisión semanal del cerebro", 24 * 8),
             ("paneles.yml", "Paneles de datos", 72)]
IGNORA_CANCELADA_MANUAL = {"verificar.yml"}
# Palabras del calendario que enlazan una tarea pendiente con su próximo plazo
CLAVES = {"T06": ["Japón", "FIEA", "BoJ"], "T07": ["Corea"], "T08": ["Singapur", "MAS"], "T09": ["Hong Kong", "HKMA"], "T10": ["India", "RBI"],
          "T11": ["Brasil", "Copom"], "T12": ["Rusia"], "T13": ["Emiratos", "VARA"], "T14": ["China", "LPR"], "T15": ["BRICS"],
          "T16": ["BIS", "FMI", "FSB", "GAFI"], "T23": ["Ripple", "Stellar"], "T17": ["FOMC", "BCE", "BoJ"]}


def leer(ruta):
    try:
        return ruta.read_text(encoding="utf-8")
    except Exception:
        return ""


def limpiar(t):
    return re.sub(r"\s+", " ", re.sub(r"[*_`]+", "", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t))).strip()


def estado(texto):
    t = texto.strip().lower()
    if t.startswith(("hecho", "hecha")):
        return "hecha"
    if "cubierto por" in t or "cubierta por" in t:
        return "cubierta"
    if t.startswith("recurrente"):
        return "recurrente"
    if t.startswith(("pendiente", "programada")):
        return "pendiente"        # «programada AAAA-MM-DD» = pendiente con día fijo (campo cuando)
    if t.startswith("parcial"):
        return "parcial"          # hecha en parte: lo que falta sigue siendo trabajo pendiente y se ve en el Seguimiento
    return "otro"


def _cola_r_md():
    """Tareas R/G de research/COLA.md con su estado y el coste real anotado."""
    out = []
    for linea in leer(RAIZ / "research" / "COLA.md").splitlines():
        if not re.match(r"\|\s*[RGWC]\d+[A-Za-z]*\s*\|", linea):
            continue
        c = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(c) < 9:
            continue
        ruta = re.search(r"research/prompts/[^\s;)]+", " | ".join(c[8:]))
        txt = " | ".join(c[8:])
        # Convenciones de la cola: «programada AAAA-MM-DD» (día fijo) y, en las «parcial», «FALTA: … BLOQUEO: …»
        cuando = re.search(r"programada\s+(\d{4}-\d{2}-\d{2})", txt, re.I)
        falta = re.search(r"FALTA:\s*(.+?)(?=\s*BLOQUEO:|$)", txt)
        bloqueo = re.search(r"BLOQUEO:\s*(.+)", txt)
        out.append({"id": c[0], "tema": limpiar(c[1]), "estado": estado(txt), "detalle": limpiar(txt)[:140],
                    "tam": c[5], "modelo": c[3], "est": c[6], "real": limpiar(c[7]), "prompt": ruta.group(0) if ruta else "", "origen": "R",
                    "cuando": cuando.group(1) if cuando else "", "falta": limpiar(falta.group(1))[:260] if falta else "",
                    "bloqueo": limpiar(bloqueo.group(1))[:200] if bloqueo else ""})
    return out


def expandir(ids):
    """«T06, T08-T10, T23» → ['T06','T08','T09','T10','T23']."""
    out = []
    for parte in re.split(r"[,\s]+", ids):
        m = re.match(r"T(\d+)-T?(\d+)$", parte)
        if m:
            out += [f"T{n:02d}" for n in range(int(m.group(1)), int(m.group(2)) + 1)]
        elif re.match(r"T\d+$", parte):
            out.append(f"T{int(parte[1:]):02d}")
    return out


def _cola_t_md():
    """Temas T01-T25 (nombre de la lista y estado de la tabla «Estado»)."""
    texto = leer(RAIZ / "research" / "COLA-TEMAS-GEMINI.md")
    nombres = {f"T{int(m.group(1)):02d}": limpiar(m.group(2)) for m in re.finditer(r"^- \*\*T(\d+)\s*([^*:]*?):?\*\*", texto, re.M)}
    estados = {}
    for linea in texto.splitlines():
        if not re.match(r"\|\s*T\d", linea):
            continue
        c = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(c) < 3:
            continue
        hecho = "hecho" in c[-1].lower() and "pendiente" not in c[-1].lower()
        for i in expandir(c[0]):
            estados[i] = "hecha" if hecho else "pendiente"
    return [{"id": i, "tema": nombres.get(i, i), "estado": estados.get(i, "pendiente"), "origen": "T"} for i in sorted(set(nombres) | set(estados))]


def _cola_d_md():
    out = []
    for linea in leer(RAIZ / "research" / "COLA-DEUDA-BONOS.md").splitlines():
        if not re.match(r"\|\s*D\d+\s*\|", linea):
            continue
        c = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(c) < 2:
            continue
        hecho = c[1].upper().startswith("HECHO")
        tema = re.sub(r"^HECHO el [^.(]*(\([^)]*\))?\.?\s*", "", c[1], flags=re.I) if hecho else c[1]
        parcial = not hecho and ("HECHO" in c[1].upper() or "parcial" in linea.lower())
        if parcial:
            tema = "(parcial) " + re.sub(r"\(a\)\s*HECHO el [^:]*:\s*", "", c[1], flags=re.I)
        out.append({"id": c[0], "tema": limpiar(tema)[:110], "estado": "hecha" if hecho else ("parcial" if parcial else "pendiente"), "origen": "D"})
    return out


def _desde_csv(origen, respaldo):
    """Fuente única: research/tareas.csv (Sheet publicada); si no existe, las COLA*.md antiguas."""
    import tareas_csv
    filas = tareas_csv.cargar()
    if not filas:
        return respaldo()
    cola = lambda f: f["origen"] if f["origen"] in ("T", "D") else "R"   # «Joel 30-oct», «C»… van a la cola general; antes se perdían
    return [{**f, "origen": cola(f)} for f in filas if cola(f) == origen]


def cola_r():
    return _desde_csv("R", _cola_r_md)


def cola_t():
    return _desde_csv("T", _cola_t_md)


def cola_d():
    return _desde_csv("D", _cola_d_md)


def eventos_futuros():
    try:
        with open(RAIZ / "eventos" / "calendario.toml", "rb") as f:
            evs = tomllib.load(f)["eventos"]
    except Exception:
        return []
    hoy = date.today()
    out = []
    for e in evs:
        try:
            d = date.fromisoformat(e["fecha"])
        except Exception:
            continue
        if d >= hoy:
            out.append({"fecha": e["fecha"], "titulo": e["titulo"], "impacto": e.get("impacto", "bajo"), "aprox": bool(e.get("aproximado")), "dias": (d - hoy).days})
    return sorted(out, key=lambda e: e["fecha"])


def r00():
    """¿Están hoy los R00 de apertura y cierre? Racha de días seguidos con al menos un R00."""
    carpeta = RAIZ / "informes"
    fechas = {"apertura": set(), "cierre": set()}
    for f in carpeta.glob("2*-*.md"):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(apertura|cierre)", f.name)
        if m:
            fechas[m.group(2)].add(m.group(1))
            # Recuperación retroactiva: «cubre: AAAA-MM-DD-apertura, AAAA-MM-DD-cierre» en la cabecera
            try:
                cabecera = "\n".join(f.read_text(encoding="utf-8").splitlines()[:15])
            except Exception:
                continue
            for fe, tipo in re.findall(r"(\d{4}-\d{2}-\d{2})-(apertura|cierre)", "\n".join(l for l in cabecera.splitlines() if l.lower().startswith("cubre:"))):
                fechas[tipo].add(fe)
    hoy = date.today()
    todos = fechas["apertura"] | fechas["cierre"]
    racha, d = 0, hoy if hoy.isoformat() in todos else hoy - timedelta(days=1)
    while d.isoformat() in todos:
        racha += 1
        d -= timedelta(days=1)
    ult = lambda s: max(s) if s else None
    return {"fecha": hoy.isoformat(), "apertura": hoy.isoformat() in fechas["apertura"], "cierre": hoy.isoformat() in fechas["cierre"],
            "racha": racha, "ultima_apertura": ult(fechas["apertura"]), "ultimo_cierre": ult(fechas["cierre"]), "total": len(todos)}


def predicciones():
    abiertas, resueltas = [], []
    hoy = date.today()
    vistos = set()
    for linea in leer(RAIZ / "informes" / "predicciones.md").splitlines():
        if linea.startswith("## Criterios"):
            break  # la tabla de criterios repite los números de la principal
        if not re.match(r"\|\s*\d+\s*\|", linea):
            continue
        c = [limpiar(x) for x in linea.strip().strip("|").split("|")]
        if len(c) < 7 or c[0] in vistos:
            continue
        vistos.add(c[0])
        limite = c[4] if re.match(r"\d{4}-\d{2}-\d{2}$", c[4]) else None
        res = c[6]
        item = {"n": c[0], "fecha": c[1][:10], "quien": c[2], "que": c[3][:160], "limite": limite, "como": c[5][:110], "resultado": res[:120],
                "dias": (date.fromisoformat(limite) - hoy).days if limite else None}
        (abiertas if res.lower().startswith("sin resolver") or not res else resueltas).append(item)
    abiertas.sort(key=lambda x: (x["dias"] is None, x["dias"] if x["dias"] is not None else 0))
    return {"abiertas": abiertas, "resueltas": resueltas}


def auditorias():
    """Hallazgos de la última auditoría de coherencia y su estado (research/auditorias-estado.json, anotado a mano)."""
    archivos = sorted((RAIZ / "informes" / "research").glob("*auditoria-coherencia*.md"), reverse=True)
    if not archivos:
        return None
    ruta = archivos[0]
    estado_json = {}
    try:
        estado_json = json.loads((RAIZ / "research" / "auditorias-estado.json").read_text(encoding="utf-8"))
    except Exception:
        pass
    cerrados = set(estado_json.get(ruta.name, {}).get("cerrados", []))
    hallazgos = []
    for linea in leer(ruta).splitlines():
        m = re.match(r"\|\s*([A-Z]\d+)\s*\|\s*(Alta|\*\*Alta\*\*|Media|Baja)\s*\|\s*([^|]*)\|\s*([^|]*)\|", linea)
        if m:
            hallazgos.append({"id": m.group(1), "sev": m.group(2).strip("*"), "donde": limpiar(m.group(3))[:90], "que": limpiar(m.group(4))[:170],
                              "estado": "cerrado" if m.group(1) in cerrados else "abierto"})
    return {"archivo": ruta.name, "hallazgos": hallazgos, "abiertos": sum(1 for h in hallazgos if h["estado"] == "abierto"),
            "cerrados": sum(1 for h in hallazgos if h["estado"] == "cerrado")}


def bots():
    ahora = datetime.now(timezone.utc)
    cab = {"User-Agent": "seguimiento", "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        cab["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    out = []
    try:    # si GitHub no responde (p. ej. límite de consultas sin token), se conserva el último valor bueno
        previo = {b["nombre"]: b for b in json.loads(leer(SALIDA) or "{}").get("bots", []) if b.get("ok") is not None}
    except Exception:
        previo = {}
    for archivo, nombre, tol in WORKFLOWS:
        # 25-dic: un bot sin horario (pausado a propósito) no es «un bot con problema» por no haber corrido
        wf = leer(RAIZ / ".github" / "workflows" / archivo) or ""
        if wf and not re.search(r"^\s*-\s*cron:", wf, re.M):
            continue
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(
                f"https://api.github.com/repos/{REPO}/actions/workflows/{archivo}/runs?per_page=5", headers=cab), timeout=20))["workflow_runs"]
            # Una pasada a medias no es un fallo: se mira la última terminada (paneles.yml ejecuta este script mientras él mismo corre)
            r = [x for x in r if x["status"] == "completed"]
            # Verificación mensual gasta API: una cancelación manual (botón «Run workflow» cortado) no cuenta como fallo del bot
            if archivo in IGNORA_CANCELADA_MANUAL:
                r = next((x for x in r if not (x["conclusion"] == "cancelled" and x["event"] == "workflow_dispatch")), r[0])
            else:
                r = r[0]
            horas = (ahora - datetime.fromisoformat(r["created_at"].replace("Z", "+00:00"))).total_seconds() / 3600
            ok = r["conclusion"] == "success" and horas <= tol
            out.append({"nombre": nombre, "ok": ok, "conclusion": r["conclusion"] or r["status"], "horas": round(horas, 1), "tolerancia": tol})
        except Exception:
            out.append(previo.get(nombre) or {"nombre": nombre, "ok": None, "conclusion": "sin dato", "horas": None, "tolerancia": tol})
    return out


PLAN = {"W01": ("Tipos de interés", "2 %"), "W02": ("Deuda y subastas", "2 %"), "W03": ("Países (huecos del radar)", "4 %"), "W04": ("ETF y flujos", "3 %"),
        "W05": ("Verificación por lotes", "3 %"), "W06": ("Voces y predicciones", "3 %"), "W07": ("Research de fuentes", "3 %"), "W08": ("Auditoría mensual", "4 %"),
        "W09": ("Resumen semanal", "1,5 %"), "W10": ("Energía y geopolítica", "2 %")}
DIAS = {0: ["W01"], 1: ["W02"], 2: ["W03"], 3: ["W05"], 4: ["W06", "W09"], 5: ["W10"], 6: []}   # lunes = 0


TIPOS = {"W01": "actualizar", "W02": "actualizar", "W04": "actualizar", "W10": "actualizar", "W03": "nuevo", "W05": "verificar", "W06": "verificar",
         "W07": "fuentes", "W08": "revisar", "W09": "revisar"}
CADA = {"W01": (7, "cada lunes"), "W02": (7, "cada martes"), "W03": (7, "cada miércoles"), "W04": (14, "cada 2 jueves"), "W05": (7, "cada jueves"),
        "W06": (7, "cada viernes"), "W07": (31, "1.ª semana del mes"), "W08": (31, "última semana del mes"), "W09": (7, "cada viernes"), "W10": (7, "fin de semana")}


EQUIV = {"W01": ["*-T17-*.md"], "W02": ["*-D0*.md"], "W03": ["*-T0[6-9]-*.md", "*-T1[0-6]-*.md"], "W04": ["*-T19-*.md"], "W05": ["*verificaciones-pendientes*.md"],
         "W08": ["*auditoria-coherencia*.md"], "W10": ["*-T18-*.md"]}


def ultimo_w(ident):
    """Fecha del último informe de la rutina (archivos informes/research/AAAA-MM-DD-Wxx-*.md)."""
    patrones = [f"*-{ident}-*.md"] + EQUIV.get(ident, [])        # también cuenta lo hecho antes de que existiera la rutina
    fechas = [f.name[:10] for pat in patrones for f in (RAIZ / "informes" / "research").glob(pat) if re.match(r"\d{4}-\d{2}-\d{2}", f.name)]
    if ident == "W05":      # desde el 8-dic la verificación por lotes se anota como apartado del consolidado
        consolidado = RAIZ / "informes" / "research" / "verificaciones-consolidado.md"
        if consolidado.exists():
            fechas += re.findall(r"^## .*W05.*?(\d{4}-\d{2}-\d{2})", consolidado.read_text(encoding="utf-8"), re.M)
    f_git = _fechas_commit_rutina().get(ident)      # 6-dic: la rutina pudo acabar bien y subir con otro nombre de informe
    if f_git:
        fechas.append(f_git)
    return max(fechas) if fechas else None


_FECHAS_COMMIT = None


def _fechas_commit_rutina():
    """Última fecha de commit cuyo asunto empieza por «Rutina Wxx» (o «Wxx ·»): evita marcar ATRASADA una rutina que sí terminó."""
    global _FECHAS_COMMIT
    if _FECHAS_COMMIT is None:
        _FECHAS_COMMIT = {}
        try:
            import subprocess
            sal = subprocess.run(["git", "log", "-400", "--format=%cs|%s"], cwd=str(RAIZ), capture_output=True, text=True, encoding="utf-8", timeout=30).stdout
            for ln in sal.splitlines():
                fch, _, asunto = ln.partition("|")
                if not re.match(r"\s*Rutina\s", asunto):
                    continue
                for w in re.findall(r"W\d\d", asunto.split("(")[0]):
                    _FECHAS_COMMIT.setdefault(w, fch)
        except Exception:
            pass
    return _FECHAS_COMMIT


def evento_leido(ident, desde, titulo, fecha):
    """C256: True solo si un informe de la rutina (fecha >= desde) lleva una línea «Eventos leídos: ...» que nombra el evento
    (por su fecha ISO o por el comienzo del título). Ejecutar la rutina no basta: el dato debe haberse leído."""
    patrones = [f"*-{ident}-*.md"] + EQUIV.get(ident, [])
    clave = titulo.lower()[:25]
    for pat in patrones:
        for f in (RAIZ / "informes" / "research").glob(pat):
            if not re.match(r"\d{4}-\d{2}-\d{2}", f.name) or f.name[:10] < desde:
                continue
            try:
                for ln in f.read_text(encoding="utf-8").splitlines():
                    m = re.match(r"\W*eventos? le[íi]dos?\s*:(.*)", ln, re.I)
                    if m and (fecha in m.group(1) or clave in m.group(1).lower()):
                        return True
            except Exception:
                continue
    return False


def plazos_voces():
    """6-dic (auditoría): dicho -> hecho. Cuenta los plazos de voces.json por estado y calcula el retraso medio (días) solo con
    plazos que traen fecha completa (prometido AAAA-MM-DD) y plazo.fecha_hecho. Con pocos casos es solo orientativo [D]."""
    try:
        V = json.loads((RAIZ / "explorador" / "voces.json").read_text(encoding="utf-8"))["voces"]
    except Exception:
        return None
    P = [v["plazo"] for v in V if v.get("plazo")]
    cnt = {}
    for p in P:
        cnt[p.get("estado")] = cnt.get(p.get("estado"), 0) + 1
    ret = []
    for p in P:
        pr, fh = p.get("prometido") or "", p.get("fecha_hecho") or ""
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", pr) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", fh):
            ret.append((date.fromisoformat(fh) - date.fromisoformat(pr)).days)
    return {"total": len(P), "por_estado": cnt, "con_fecha_hecho": len(ret), "retraso_medio_dias": (round(sum(ret) / len(ret), 1) if ret else None),
            "nota": "Orientativo: pocos casos cerrados [D]."}


def rutinas():
    hoy = date.today()
    out = []
    for i, (nombre, coste) in PLAN.items():
        u = ultimo_w(i)
        dias = (hoy - date.fromisoformat(u)).days if u else None
        limite, cada = CADA[i]
        out.append({"id": i, "nombre": nombre, "coste": coste, "tipo": TIPOS[i], "cada": cada, "ultimo": u, "dias": dias,
                    "atrasada": dias is None or dias > limite + 1})
    return out


def toca(hoy):
    ids = list(DIAS[hoy.weekday()])
    if hoy.weekday() == 3 and hoy.isocalendar()[1] % 2 == 0:
        ids.append("W04")                                   # ETF: cada dos semanas
    if hoy.weekday() == 5 and hoy.day <= 7:
        ids.append("W07")                                   # fuentes: primer sábado del mes
    if hoy.weekday() == 2 and hoy.day >= 22:
        ids = ["W08"] + [i for i in ids if i != "W03"]      # auditoría: último miércoles del mes
    return [{"id": i, "nombre": PLAN[i][0], "coste": PLAN[i][1], "prompt": f"research/prompts/{i}-*.md"} for i in ids]


def semana():
    hoy = date.today()
    lunes = hoy - timedelta(days=hoy.weekday())
    nombres = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
    return {"hoy": toca(hoy), "dias": [{"dia": nombres[i], "fecha": (lunes + timedelta(days=i)).isoformat(), "tareas": [t["id"] for t in toca(lunes + timedelta(days=i))],
                                      "es_hoy": (lunes + timedelta(days=i)) == hoy} for i in range(7)]}


def porcentaje(texto):
    m = re.search(r"(<|~|≈)?\s*(\d+(?:[.,]\d+)?)\s*%", texto or "")
    if not m:
        return None
    v = float(m.group(2).replace(",", "."))
    return 0.5 if m.group(1) == "<" and v <= 1 else v


def informes_recientes(n=12):
    out = []
    for carpeta, tipo in (("informes/research", "research"), ("informes/videos", "vídeo")):
        for f in (RAIZ / carpeta).glob("*.md"):
            m = re.match(r"(\d{4}-\d{2}-\d{2})-", f.name)
            if m:
                primera = next((l[2:].strip() for l in leer(f).splitlines() if l.startswith("# ")), f.stem)
                out.append({"fecha": m.group(1), "tipo": tipo, "titulo": primera[:110], "ruta": f.relative_to(RAIZ).as_posix()})
    return sorted(out, key=lambda x: (x["fecha"], x["ruta"]), reverse=True)[:n]


def frescura():
    """Qué datos del Explorador, del cerebro y de los paneles manuales se están quedando viejos y qué rutina los pone al día (sin IA)."""
    hoy = date.today()
    items = []

    def anadir(area, titulo, n, detalle, rutina, nivel):
        items.append({"area": area, "titulo": titulo, "n": n, "detalle": detalle, "rutina": rutina, "nivel": nivel})
    try:
        reg = json.loads(leer(RAIZ / "explorador" / "regulacion.json"))
        celdas = reg.get("celdas", [])
        sin_dato = [c for c in celdas if c.get("etapa") is None and c.get("tema") != "politica"]
        por_jur = {}
        for c in sin_dato:
            por_jur[c["jur"]] = por_jur.get(c["jur"], 0) + 1
        top = ", ".join(f"{j.upper()} {n}" for j, n in sorted(por_jur.items(), key=lambda x: -x[1])[:5])
        anadir("Radar regulatorio", "Celdas sin dato", len(sin_dato), f"Más huecos: {top}" if top else "", "W03", "aviso" if sin_dato else "ok")
        viejas = [c for c in celdas if c.get("revisado") and (hoy - date.fromisoformat(c["revisado"][:10])).days > 30]
        anadir("Radar regulatorio", "Celdas sin revisar en más de 30 días", len(viejas), "Se revisan con la rutina de países", "W03", "alerta" if len(viejas) > 10 else "aviso" if viejas else "ok")
        pasadas = [c for c in celdas if isinstance(c.get("proxima"), dict) and (c["proxima"].get("fecha", "9999")[:10] if len(c["proxima"].get("fecha", "9999")) > 7 else c["proxima"].get("fecha", "9999")[:7] + "-31") < hoy.isoformat()]
        anadir("Radar regulatorio", "Fechas previstas ya pasadas sin actualizar", len(pasadas),
               "; ".join(f"{c['jur'].upper()}/{c['tema']}" for c in pasadas[:4]), "W03", "alerta" if pasadas else "ok")
    except Exception as e:
        anadir("Radar regulatorio", f"No se pudo leer ({type(e).__name__})", 0, "", "W03", "aviso")
    try:
        # ETF de XRP: la serie diaria de flujos debe tener dato de menos de 7 días (Joel, 2-dic-2026: «actualizar por semana como mínimo»)
        filas = [l for l in leer(RAIZ / "explorador" / "etf-flujos-diarios.csv").splitlines() if l and not l.startswith("#")]
        ult = max(l.split(",")[0] for l in filas if l[:2] == "20")
        edad = (hoy - date.fromisoformat(ult)).days
        anadir("ETF de XRP", "Serie diaria de flujos (último día)", edad, f"Último dato {ult}; fuente SoSoValue (se lee con Chrome; si Cloudflare bloquea, otra fuente [S])", "W21", "alerta" if edad > 7 else "aviso" if edad > 4 else "ok")
    except Exception as e:
        anadir("ETF de XRP", f"No se pudo leer la serie ({type(e).__name__})", 0, "", "W21", "aviso")
    try:
        fp = json.loads(leer(RAIZ / "explorador" / "paises.json")).get("paises", [])

        def _dias(f):
            f = str(f or "")
            f = f + "-01-01" if len(f) == 4 else f + "-01" if len(f) == 7 else f
            return (hoy - date.fromisoformat(f[:10])).days
        viejos = []
        for x in fp:
            try:
                if _dias(x.get("fecha_dato")) > 90:
                    viejos.append(x["pais"])
            except ValueError:
                viejos.append(x["pais"])
        anadir("Países (política)", "Fichas con datos de más de 90 días o sin fecha", len(viejos), ", ".join(viejos[:6]), "W11", "aviso" if viejos else "ok")
    except Exception as e:
        anadir("Países (política)", f"No se pudo leer ({type(e).__name__})", 0, "", "W11", "aviso")
    try:
        vs = json.loads(leer(RAIZ / "explorador" / "voces.json")).get("voces", [])
        sin = [v for v in vs if v.get("conf") == "sin_confirmar"]
        viejas = [v for v in sin if v.get("cuando") and (hoy - date.fromisoformat((v["cuando"] + "-01")[:10] if len(v["cuando"]) == 7 else v["cuando"][:10])).days > 14]
        anadir("Voces", "Voces sin confirmar", len(sin), f"{len(viejas)} llevan más de 14 días" if viejas else "", "W06", "alerta" if len(viejas) > 3 else "aviso" if sin else "ok")
    except Exception as e:
        anadir("Voces", f"No se pudo leer ({type(e).__name__})", 0, "", "W06", "aviso")
    try:
        pr = predicciones()
        vencidas = [x for x in pr["abiertas"] if x.get("limite") and x["limite"] < hoy.isoformat()]
        anadir("Predicciones", "Vencidas sin resultado", len(vencidas), ", ".join(f"#{x['n']}" for x in vencidas[:6]) if vencidas else "", "W06", "alerta" if vencidas else "ok")
    except Exception as e:
        anadir("Predicciones", f"No se pudo leer ({type(e).__name__})", 0, "", "W06", "aviso")
    try:
        man = json.loads(leer(RAIZ / "explorador" / "liquidez-manual.json"))
        retraso = []
        for clave in ("jp", "cn"):
            f = man.get(clave, {}).get("fecha")
            if f:
                dias = (hoy - date.fromisoformat(f[:7] + "-01")).days
                if dias > 75:
                    retraso.append(f"{clave.upper()} ({f})")
        anadir("Datos a mano", "Liquidez de Japón y China", len(retraso), ", ".join(retraso) if retraso else "al día (dato del último mes publicado)", "W01", "alerta" if retraso else "ok")
    except Exception as e:
        anadir("Datos a mano", f"No se pudo leer ({type(e).__name__})", 0, "", "W01", "aviso")
    try:
        pan = json.loads(leer(RAIZ / "explorador" / "paneles.json"))
        leido = datetime.strptime(pan["leido"][:16], "%Y-%m-%d %H:%M").date() if pan.get("leido") else None
        dias = (hoy - leido).days if leido else None
        anadir("Paneles automáticos", "Última lectura de datos", dias if dias is not None else 0, f"leído el {pan.get('leido', '?')[:16]} UTC", "paneles.yml (L-V 21:30 UTC)",
               "ok" if dias is not None and dias <= 3 else "alerta")
    except Exception as e:
        anadir("Paneles automáticos", f"No se pudo leer ({type(e).__name__})", 0, "", "paneles.yml", "aviso")
    semanales = sorted((RAIZ / "cerebro" / "actualidad").glob("*.md"))
    if semanales:
        ultima = semanales[-1]
        m = re.match(r"(\d{4})-W(\d{2})", ultima.name)
        if m:
            lunes = date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
            dias = (hoy - lunes).days
            anadir("Cerebro", "Último resumen semanal del bot", dias, f"{ultima.stem}", "cerebro.yml", "ok" if dias <= 14 else "alerta")
    revs = sorted(f for f in (RAIZ / "informes").glob("*-revision.md"))
    if revs:
        dias = (hoy - date.fromisoformat(revs[-1].name[:10])).days
        anadir("Cerebro", "Última revisión semanal del cerebro", dias, revs[-1].name, "revision.yml", "ok" if dias <= 10 else "alerta")
    try:   # C287: frescura de cada JSON de explorador/ por la fecha del dato (verdes/amarillos/rojos/grises)
        import frescura_explorador
        fx = frescura_explorador.escribir_json()
        r = fx["resumen"]
        mal = [i for i in fx["items"] if i["semaforo"] in ("rojo", "error")]
        grises = [i["archivo"][:-5] for i in fx["items"] if i["semaforo"] == "gris"]
        amar = [i["archivo"][:-5] for i in fx["items"] if i["semaforo"] == "amarillo"]
        det = (f"verdes {r['verde']}, amarillos {r['amarillo']}, rojos {r['rojo']}, grises {r['gris']}. "
               + (f"Rojos: {', '.join(i['archivo'][:-5] for i in mal[:6])}. " if mal else "")
               + (f"Amarillos: {', '.join(amar[:6])}{'…' if len(amar) > 6 else ''}. " if amar else "")
               + (f"Sin fecha: {', '.join(grises[:6])}{'…' if len(grises) > 6 else ''}." if grises else ""))
        anadir("Explorador", "JSON con dato viejo o sin fecha (más de 7 días)", r["amarillo"] + r["rojo"] + r["gris"] + r["error"], det.strip(), "rutina de cada tema (ver explorador/frescura.json)",
               "alerta" if mal else "aviso" if (r["amarillo"] or r["gris"]) else "ok")
    except Exception as e:
        print(f"Frescura del explorador no disponible: {type(e).__name__}", file=sys.stderr)
    orden = {"alerta": 0, "aviso": 1, "ok": 2}
    items.sort(key=lambda x: orden[x["nivel"]])
    return {"items": items, "resumen": {k: sum(1 for x in items if x["nivel"] == k) for k in ("alerta", "aviso", "ok")}}


# Rutina G (C20): un solo prompt (research/gemini/NOTICIAS-DIA.md) con el tema del día; la rotación elige el tema por día de la semana.
GEMINI_DIAS = {0: "xrp-xlm", 1: "macro-tipos", 2: "cripto-regulacion", 3: "etf-flujos", 4: "bulos", 5: "energia-geopolitica", 6: "xrp-xlm"}


def temas_gemini(uso, hoy, ev):
    """Temas del prompt único: lee la lista de research/gemini/NOTICIAS-DIA.md y deja el texto final de cada uno (fecha y evento rellenos)
    con su estado de prueba (research/gemini-uso.json → «prompts»: {id_tema: {estado: sin probar|bueno|mejorar, nota}})."""
    txt = leer(RAIZ / "research" / "gemini" / "NOTICIAS-DIA.md")
    m = re.search(r"```\n(.*?)\n```", txt, re.S)
    if not m:
        return []
    plantilla = m.group(1)
    evento = ev["titulo"][:90] if ev else "<EVENTO: escribe fecha y título>"
    out = []
    for linea in txt.splitlines():
        t = re.match(r"- `([\w-]+)` \| (.*?) \| (.*?) \| (\d+) \|\s*(.*)$", linea)
        if not t:
            continue
        tid, nombre, tarea, mx, extra = t.groups()
        nombre, tarea = nombre.replace("<EVENTO>", evento), tarea.replace("<EVENTO>", evento)
        texto = (plantilla.replace("<NOMBRE>", nombre).replace("<TAREA>", tarea).replace("<MAX>", mx)
                 .replace("<EXTRA>", " " + extra.strip() if extra.strip() else ""))
        est = (uso.get("prompts") or {}).get(tid, {})
        out.append({"id": tid, "nombre": nombre, "texto": texto, "estado": est.get("estado", "sin probar"), "nota": est.get("nota", "")})
    return out


def manuales_estado():
    """Detección de noticias manuales (C18): cuántos JSON hay en noticias/manuales/ y el último (sin los «_ejemplo»)."""
    arch = sorted(p.name for p in (RAIZ / "noticias" / "manuales").glob("*.json") if not p.name.startswith("_"))
    return {"archivos": len(arch), "ultimo": arch[-1] if arch else ""}


def gemini():
    """Tarea de Gemini del día (gratis, 1 consulta ligera; flujo manual: Claude da el prompt, Joel lo pega en la app) y su registro de uso."""
    hoy = date.today()
    try:
        uso = json.loads(leer(RAIZ / "research" / "gemini-uso.json") or "{}")
    except Exception:
        uso = {}
    ev = next((e for e in eventos_futuros() if e["impacto"] == "alto" and e["dias"] <= 1 and not e["aprox"]), None)
    tid = "evento" if ev else GEMINI_DIAS[hoy.weekday()]
    temas = temas_gemini(uso, hoy, ev)
    nombre = next((t["nombre"] for t in temas if t["id"] == tid), tid)
    sesiones = uso.get("sesiones", [])
    return {"hoy": {"prompt": "NOTICIAS-DIA", "tema_id": tid, "tema": nombre, "archivo": "research/gemini/NOTICIAS-DIA.md", "evento": bool(ev)},
            "temas": temas, "manuales": manuales_estado(),
            "hecho": any(x.get("fecha") == hoy.isoformat() and tid in str(x.get("prompt", "")) for x in sesiones),
            "parada": (uso.get("parada") or {}).get("nota", "") if (uso.get("parada") or {}).get("fecha") == hoy.isoformat() else "",
            "norma": uso.get("norma", ""),
            "avisos": uso.get("avisos", [])[-3:], "sesiones": sesiones[-5:]}


def _norm(t):
    return re.sub(r"[̀-ͯ]", "", __import__("unicodedata").normalize("NFD", t or "")).lower()


def verificaciones():
    """Lo que está sin contrastar o dudoso, con antigüedad y orden por importancia (alta > media > baja, y dentro, lo más viejo primero).
    Fuentes: noticias de prensa del Explorador sin entrada en eventos/verificados.json, entradas dudosas/desmentidas de ese registro y los [VERIFICAR] del resumen vigente."""
    hoy = date.today()
    orden = {"alta": 0, "media": 1, "baja": 2}
    try:
        reg = json.loads(leer(RAIZ / "eventos" / "verificados.json")).get("eventos", [])
    except Exception:
        reg = []
    for _p in sorted((RAIZ / "research" / "verificaciones").glob("*.json")):   # se suman las verificaciones de research/verificaciones/*.json (ausentes o inválidas se ignoran)
        try:
            reg += [e for e in json.loads(leer(_p)).get("eventos", []) if isinstance(e, dict)]
        except Exception:
            pass
    ultimo = {}   # si un dato se revisó varias veces, manda la revisión más reciente
    for e in sorted(reg, key=lambda x: x.get("verificado") or ""):
        ultimo[(e.get("fecha"), e.get("contiene"))] = e
    reg = list(ultimo.values())
    out = []
    for v in reg:
        if v.get("estado") == "dudoso":   # 22-dic: "desmentido" ya es un veredicto, no una verificacion pendiente
            try:
                dias = (hoy - date.fromisoformat(v.get("fecha", ""))).days
            except Exception:
                dias = None
            out.append({"tipo": "registro", "texto": v.get("contiene", "")[:140], "fecha": v.get("fecha", ""), "dias": dias, "imp": "media", "estado": v["estado"], "con": v.get("con", "")})
    try:
        movs = json.loads(leer(RAIZ / "explorador" / "datos.json")).get("movimientos", [])
    except Exception:
        movs = []
    for m in movs:
        if m.get("nivel") != "S":
            continue
        try:
            dias = (hoy - date.fromisoformat(m["fecha"])).days
        except Exception:
            continue
        if dias > 30:
            continue
        if any((not v.get("fecha") or v["fecha"] == m["fecha"]) and v.get("contiene") and _norm(v["contiene"]) in _norm(m["texto"]) for v in reg):
            continue
        nota = m.get("nota_bot")
        imp = "media" if nota is None else ("alta" if nota >= 8 else "media" if nota >= 7 else "baja")
        out.append({"tipo": "prensa", "texto": m["texto"][:140], "fecha": m["fecha"], "dias": dias, "imp": imp, "estado": "sin_contrastar", "con": m.get("actor", "")[:60]})
    try:
        resueltos = [_norm(x) for x in json.loads(leer(RAIZ / "eventos" / "verificados.json")).get("resueltos_resumen", [])]
    except Exception:
        resueltos = []
    try:
        ruta = RAIZ / "cerebro" / "documentos" / "resumen-vigente-xrp.md"
        lineas = leer(ruta).splitlines()
        ini = next(i for i, l in enumerate(lineas) if l.startswith("## Dudas y datos a verificar"))
        fechas = {}
        try:
            import subprocess
            b = subprocess.run(["git", "blame", "--date=short", "-e", "--", str(ruta)], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20).stdout.splitlines()
            for i, l in enumerate(b):
                f = re.search(r"(\d{4}-\d{2}-\d{2})", l)
                if f:
                    fechas[i] = f.group(1)
        except Exception:
            pass
        for i in range(ini + 1, len(lineas)):
            l = lineas[i].strip()
            if l.startswith("## "):
                break
            if l.startswith("- [VERIFICAR]") and not any(r in _norm(l) for r in resueltos):
                f = fechas.get(i, "")
                out.append({"tipo": "verificar", "texto": l[2:].strip()[:160], "fecha": f, "dias": (hoy - date.fromisoformat(f)).days if f else None, "imp": "media", "estado": "sin_contrastar", "con": ""})
    except Exception:
        pass
    out.sort(key=lambda x: (orden[x["imp"]], -(x["dias"] if x["dias"] is not None else -1)))
    return out


def grupos(colas, h, rut, gem):
    """C131: vista de UNA pantalla en 5 grupos fijos: Hoy (máx. 3), Periódicas (con próxima fecha), Bloqueadas (con motivo),
    Parciales (qué falta) y Hechas recientes (7 días). Sale de las mismas filas que el resto del Seguimiento."""
    hoy = date.today()
    corto = lambda t, n=90: (t or "").strip()[:n]
    # Hoy: lo casi obligatorio, tope 3
    hoy_l = []
    if not h["apertura"]:
        hoy_l.append({"id": "R00", "txt": "Apertura del día"})
    if not h["cierre"] and datetime.now().hour >= 22:
        hoy_l.append({"id": "R00", "txt": "Cierre del día (desde las 22:00)"})
    hechas_hoy = {r["id"] for r in rut if r.get("ultimo") == hoy.isoformat()}
    for t in toca(hoy):
        if t["id"] not in hechas_hoy:
            hoy_l.append({"id": t["id"], "txt": t["nombre"]})
    if gem and not gem.get("hecho") and not gem.get("parada"):
        hoy_l.append({"id": "Gemini", "txt": corto(gem["hoy"]["tema"], 70)})
    hoy_l = hoy_l[:3]
    # Periódicas: cada rutina con su próxima fecha según el calendario fijo
    per = []
    for r in rut:
        prox = next((hoy + timedelta(days=i) for i in range(0, 35) if any(x["id"] == r["id"] for x in toca(hoy + timedelta(days=i)))), None)
        per.append({"id": r["id"], "txt": r["nombre"], "cada": r["cada"], "ultimo": r["ultimo"], "proxima": prox.isoformat() if prox else None, "atrasada": r["atrasada"]})
    per.sort(key=lambda x: (x["proxima"] is None, x["proxima"] or ""))
    abiertas = [t for t in colas if t["estado"] in ("pendiente", "parcial")]
    # «Bloqueada» = espera de verdad a Joel (OK, decisión, pegar algo) o a Chrome/VPN. Una nota («propuesta de la auditoría», «manual») NO bloquea.
    bloq = []
    for t in abiertas:
        bl = (t.get("bloqueo") or "").strip()
        if not bl or bl.lower() in ("ninguno", "-"):
            continue
        quien = "Joel" if re.search(r"Joel|OK de descarga|decidir|pega", bl, re.I) else ("Chrome o VPN" if re.search(r"Chrome|VPN|403|bloquead", bl, re.I) else None)
        if quien:
            bloq.append({"id": t["id"], "txt": corto(t["tema"], 80), "motivo": corto(bl, 120), "quien": quien})
    idb = {x["id"] for x in bloq}
    SEG = re.compile(r"Endurecer|XSS|candado|secretos|Worker|Copias|público/privado|workflows|producción para la familia|regulatoria de monetización", re.I)
    listas = {"Seguridad y puesta en producción": [], "Research por hacer": [], "Mejoras del tablero y del móvil": [], "Otras": []}
    for t in abiertas:
        if t["id"] in idb or t.get("origen") == "recurrente" or t.get("tipo") == "recurrente":
            continue
        fila = {"id": t["id"], "txt": corto(t["tema"], 90), "modelo": t.get("modelo", ""), "cuando": t.get("cuando", "")}
        k = ("Seguridad y puesta en producción" if SEG.search(t["tema"] or "") else
             "Mejoras del tablero y del móvil" if t.get("tipo") in ("mejora", "diseño", "build") else
             "Research por hacer" if t.get("tipo") in ("research", "decisión") or (t["id"][:1] in "CRT") else "Otras")
        listas[k].append(fila)
    cuentas = {"abiertas": len(abiertas), "sin_empezar": sum(1 for t in abiertas if t["estado"] == "pendiente"), "parciales": sum(1 for t in abiertas if t["estado"] == "parcial"),
               "bloqueadas": len(bloq), "listas": sum(len(v) for v in listas.values())}
    parc = [{"id": t["id"], "txt": corto(t["tema"], 80), "falta": corto(t.get("falta") or t.get("detalle"), 140)} for t in colas if t["estado"] == "parcial"]
    vig = [{"id": t["id"], "txt": corto(t["tema"], 80), "proxima": t.get("cuando", ""), "motivo": corto(t.get("detalle") or t.get("falta"), 160)} for t in colas if t["estado"] == "vigilada"]
    vig.sort(key=lambda x: (x["proxima"] or "9999", x["id"]))
    rec = []
    for t in colas:
        m = re.search(r"[Hh]echo? (\d{4}-\d{2}-\d{2})", t.get("detalle", "") or "")
        if t["estado"] == "hecha" and m and (hoy - date.fromisoformat(m.group(1))).days <= 7:
            rec.append({"id": t["id"], "txt": corto(t["tema"], 80), "fecha": m.group(1)})
    rec.sort(key=lambda x: x["fecha"], reverse=True)
    # Actividad real de los últimos 7 días (auditoría 15-dic): commits, movimientos y voces; las filas «Hecho AAAA-MM-DD» no ven los lotes de actualidad
    act = {"commits": None, "movimientos": 0, "voces": 0}
    try:
        import subprocess
        o = subprocess.run(["git", "log", "--since=7.days", "--oneline"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30).stdout
        act["commits"] = len([l for l in o.splitlines() if l.strip()])
    except Exception:
        pass
    try:
        lim = (hoy - timedelta(days=7)).isoformat()
        # movimientos nuevos o reescritos: líneas "t" añadidas a datos.json en 7 días (aproximado)
        base = subprocess.run(["git", "rev-list", "-1", "--before=7.days.ago", "HEAD"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30).stdout.strip()
        o2 = subprocess.run(["git", "diff", base, "--", "explorador/datos.json"], cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60).stdout if base else ""
        act["movimientos"] = sum(1 for l in o2.splitlines() if re.match(r'\+\s+"actor": ', l))
        vj = json.loads((RAIZ / "explorador" / "voces.json").read_text(encoding="utf-8"))
        act["voces"] = sum(1 for v_ in vj.get("voces", []) if lim <= str(v_.get("anadido", ""))[:10] <= hoy.isoformat())
    except Exception:
        pass
    # Orden recomendado (research/orden.csv: id, orden, fase, fase_nombre): datos y research antes que diseño; sin fechas
    fases = {}
    try:
        import csv as _csv
        por_id = {t["id"]: t for t in colas}
        with open(RAIZ / "research" / "orden.csv", encoding="utf-8", newline="") as fh:
            for r in _csv.DictReader(fh):
                t = por_id.get(r["id"])
                if not t or t["estado"] not in ("pendiente", "parcial"):
                    continue
                fases.setdefault(int(r["fase"]), {"nombre": r["fase_nombre"], "items": []})["items"].append(
                    {"id": r["id"], "orden": int(r["orden"]), "txt": corto(t["tema"], 90), "modelo": t.get("modelo", "")})
    except OSError:
        pass
    orden = [fases[k] for k in sorted(fases)]
    k_ = 0
    for f_ in orden:
        f_["items"].sort(key=lambda x: x["orden"])
        for it_ in f_["items"]:
            k_ += 1
            it_["orden"] = k_
    return {"hoy": hoy_l, "periodicas": per, "bloqueadas": bloq, "listas": listas, "cuentas": cuentas, "orden": orden, "parciales": parc, "vigiladas": vig, "hechas": rec, "actividad": act}


def construir(bots_estado=False):
    colas = cola_r() + cola_t() + cola_d()
    eventos = eventos_futuros()
    pendientes = []
    for t in colas:
        if t["estado"] not in ("pendiente", "parcial"):
            continue
        claves = CLAVES.get(t["id"], [])
        plazo = next((e for e in eventos if any(k.lower() in e["titulo"].lower() for k in claves) and not e["aprox"]), None) \
            or next((e for e in eventos if any(k.lower() in e["titulo"].lower() for k in claves)), None) if claves else None
        if plazo and plazo["dias"] > 45:
            plazo = None
        pendientes.append({**t, "tipo": "nuevo", "plazo": ({"fecha": plazo["fecha"], "dias": plazo["dias"], "evento": plazo["titulo"][:90]} if plazo else None)})
    pendientes.sort(key=lambda t: (t["plazo"] is None, t["plazo"]["dias"] if t["plazo"] else 0, t["id"]))
    cuota = []
    for t in colas:
        v = porcentaje(t.get("real", ""))
        if v is not None:
            cuota.append({"id": t["id"], "tema": t["tema"][:60], "pct": v})
    contables = [t for t in colas if t["estado"] in ("hecha", "pendiente", "parcial")]
    pend = lambda t: t["estado"] in ("pendiente", "parcial")
    # Todo el plan, sin recortes: cada fila de las colas (R, G, W, C, T, D) con su estado, para el «centro de control» del móvil
    todo = [{"id": t["id"], "tema": t["tema"][:120], "estado": t["estado"], "origen": t["origen"], "detalle": t.get("detalle", "")[:200],
             "est": t.get("est", ""), "real": t.get("real", ""), "prompt": t.get("prompt", ""),
             "cuando": t.get("cuando", ""), "falta": t.get("falta", ""), "bloqueo": t.get("bloqueo", "")} for t in colas]
    out = {
        "generado": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "hoy": r00(), "semana": semana(), "plan": {k: {"nombre": v[0], "coste": v[1]} for k, v in PLAN.items()}, "rutinas": rutinas(),
        "resumen": {"hechas": sum(1 for t in contables if t["estado"] == "hecha"), "pendientes": sum(1 for t in contables if pend(t)), "parciales": sum(1 for t in contables if t["estado"] == "parcial"),
                    "por_cola": {o: {"hechas": sum(1 for t in contables if t["origen"] == o and t["estado"] == "hecha"),
                                     "pendientes": sum(1 for t in contables if t["origen"] == o and pend(t))} for o in ("R", "T", "D")}},
        "pendientes": pendientes, "todo": todo,
        "plazos": [e for e in eventos if e["impacto"] in ("alto", "medio") and not e["aprox"]][:8],
        "predicciones": predicciones(), "plazos_voces": plazos_voces(), "auditorias": auditorias(),
        "bots": bots() if bots_estado else [],
        "cuota": {"total": round(sum(c["pct"] for c in cuota), 1), "tareas": sorted(cuota, key=lambda c: -c["pct"])[:8], "n": len(cuota)},
        "informes": informes_recientes(), "frescura": frescura(), "eventos": eventos_calendario(), "gemini": gemini(),
        "verificaciones": verificaciones(),
    }
    out["grupos"] = grupos(colas, out["hoy"], out["rutinas"], out["gemini"])
    return out


def eventos_calendario():
    """Eventos de los últimos 10 días que importan (alto impacto o con rutina asociada) y de los próximos 14, con qué rutina los cubre y si ya está cubierto."""
    try:
        with open(RAIZ / "eventos" / "calendario.toml", "rb") as f:
            evs = tomllib.load(f)["eventos"]
        reglas = json.loads(leer(RAIZ / "eventos" / "vinculos.json"))["reglas"]
        revisados = json.loads(leer(RAIZ / "eventos" / "revisados.json")).get("revisados", {})
    except Exception:
        return {"pasados": [], "proximos": []}
    hoy = date.today()

    def regla(titulo):
        minus = titulo.lower()
        return next((r for r in reglas if any(w in minus for w in r["palabras"])), None)
    pasados, proximos = [], []
    for e in sorted(evs, key=lambda e: e["fecha"]):
        try:
            ini = date.fromisoformat(e["fecha"])
            fin = date.fromisoformat(e["hasta"]) if e.get("hasta") else ini
        except Exception:
            continue
        imp = e.get("impacto", "bajo")
        r = regla(e["titulo"])
        base = {"fecha": e["fecha"], "hasta": e.get("hasta"), "titulo": e["titulo"], "impacto": imp, "rutina": r["rutina"] if r else None, "que": r["que"] if r else None}
        if hoy - timedelta(days=10) <= fin < hoy and (imp == "alto" or (imp == "medio" and r)):
            clave = f"{e['fecha']}|{e['titulo'][:30]}"
            por_id = next((v for v in revisados.values() if e.get("id") and v.get("id") == e["id"]), None)
            leido = False
            if por_id or clave in revisados:
                estado, detalle = "revisado", (por_id or revisados[clave]).get("estado", "hecho")
            elif r and (ultimo_w(r["rutina"]) or "") >= fin.isoformat():
                estado, detalle = "cubierto", f"{r['rutina']} del {ultimo_w(r['rutina'])}"
                leido = evento_leido(r["rutina"], fin.isoformat(), e["titulo"], e["fecha"])
            else:
                estado, detalle = "por_revisar", ""
            pasados.append({**base, "estado": estado, "detalle": detalle, "leido": estado == "cubierto" and leido})
        elif fin >= hoy and ini <= hoy + timedelta(days=14) and (imp in ("alto", "medio")):
            proximos.append({**base, "en_curso": ini < hoy})
    return {"pasados": pasados, "proximos": proximos}


def planning_md(d):
    """Resumen corto y autogenerado de TODO lo que hay por hacer (research/PLANNING.md): lo lee /research en vez de COLA.md y los informes."""
    hoy = date.today()
    dias = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
    L = [f"# PLANNING (autogenerado, no editar a mano) · {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}", "",
         "Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. "
         "`/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.", ""]
    h = d["hoy"]
    lunes = hoy - timedelta(days=hoy.weekday())
    G = d.get("grupos")
    if G:
        L += ["## Vista en 5 grupos (C131)", "**Hoy (máx. 3):** " + (" · ".join(f"{x['id']} {x['txt']}" for x in G["hoy"]) or "nada obligatorio"),
              "**Periódicas (próxima):** " + " · ".join(f"{x['id']} {x['proxima'][5:] if x['proxima'] else '?'}{'⚠' if x['atrasada'] else ''}" for x in G["periodicas"]),
              f"**Bloqueadas ({len(G['bloqueadas'])}):** " + (" · ".join(f"{x['id']} ({x['motivo'][:50]})" for x in G["bloqueadas"][:6]) or "ninguna") + (" · …" if len(G["bloqueadas"]) > 6 else ""),
              f"**Parciales ({len(G['parciales'])}):** " + (" · ".join(f"{x['id']} falta: {x['falta'][:50]}" for x in G["parciales"][:6]) or "ninguna") + (" · …" if len(G["parciales"]) > 6 else ""),
              f"**Vigiladas ({len(G.get('vigiladas', []))}, sin cerrar; las revisa W05 o W08):** " + (" · ".join(f"{x['id']} ({x['proxima'][5:] or '?'})" for x in G.get("vigiladas", [])[:8]) or "ninguna"),
              f"**Hechas en 7 días ({len(G['hechas'])}):** " + (", ".join(x["id"] for x in G["hechas"][:15]) or "ninguna"),
              (lambda A: f"**Actividad real en 7 días:** {A.get('commits', '?')} commits · {A.get('movimientos', 0)} movimientos nuevos o reescritos · {A.get('voces', 0)} voces añadidas (los lotes de actualidad no tienen fila en el plan)")(G.get("actividad", {})), ""]
    L += [f"## Hoy ({dias[hoy.weekday()]} {hoy.isoformat()}): solo lo casi obligatorio",
          f"- R00 apertura {'✓' if h['apertura'] else '⏳ pendiente'} · cierre {'✓' if h['cierre'] else '⏳ pendiente (desde las 22:00, cierre de EE. UU.)'} · racha {h['racha']} días"]
    rut = {r["id"]: r for r in d["rutinas"]}
    fijas = []
    if hoy.weekday() == 0:
        fijas.append(("W01", "lunes: semana de bancos centrales"))
    if hoy.weekday() == 4:
        fijas.append(("W09", "viernes: resumen semanal"))
    if hoy.weekday() == 2 and hoy.day >= 22:
        fijas.append(("W08", "último miércoles del mes: auditoría mensual"))
    for i, motivo in fijas:
        r = rut.get(i, {})
        L.append(f"- Fija de hoy ({motivo}): **{i} {r.get('nombre', '')}** (~{r.get('coste', '?')}) · último {r.get('ultimo') or 'nunca'} · `research/prompts/{i}-*.md`")
    if not fijas:
        L.append("- Sin rutina fija hoy: elige por prioridad en las secciones de abajo.")

    g = d.get("gemini")
    if g:
        L += ["", "## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)",
              f"- Gemini del día: toca **{g['hoy']['tema']}** · prompt `{g['hoy']['archivo']}` · "
              + ("⏸ parada por límite: " + g["parada"] if g.get("parada") else ('✓ hecha' if g['hecho'] else '⏳ pendiente')),
              f"- Norma: {g['norma']}"]
        for av in g["avisos"]:
            L.append(f"- Aviso de límite ({av.get('fecha', '?')}): {av.get('nota', '')}")

    L += ["", "## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)"]

    def hecha(r):
        u = r["ultimo"]
        if not u:
            return False
        f = date.fromisoformat(u)
        limite = CADA[r["id"]][0]
        if limite <= 7:
            return f >= lunes
        if limite <= 14:
            return (hoy - f).days < 14
        return (f.year, f.month) == (hoy.year, hoy.month)
    faltan = sorted((r for r in d["rutinas"] if not hecha(r)), key=lambda r: -(r["dias"] if r["dias"] is not None else 999))
    for r in faltan:
        L.append(f"- {r['id']} · {r['nombre']} · ~{r['coste']} · {r['cada']} · último {r['ultimo'] or 'nunca'}{' · ATRASADA' if r['atrasada'] else ''} · `research/prompts/{r['id']}-*.md`")
    hechas = [r["id"] for r in d["rutinas"] if hecha(r)]
    L.append("Hechas en este periodo: " + (", ".join(hechas) if hechas else "ninguna"))

    L += ["", "## Research nuevo pendiente (por sección)"]
    pend = d["pendientes"]
    c_ = [t for t in pend if t["id"].startswith("C")]
    if c_:
        L.append("**Centro y revisión del cerebro (C)**")
        for t in c_:
            L.append(f"- {t['id']}{' ◐ en parte' if t['estado'] == 'parcial' else ''} · {t['tema'].replace('Hueco del Centro: ', '')[:80]} · {t.get('modelo', '')} {t.get('tam', '')} · ~{t.get('est', '?')} · `{t.get('prompt', '')}`")
    for pref, nombre, fichero in (("T", "Países y temas (T)", "research/COLA-TEMAS-GEMINI.md"), ("D", "Deuda y bonos (D)", "research/COLA-DEUDA-BONOS.md"),
                                  ("R", "Otros research (R)", "research/COLA.md"), ("W", "Pasadas puntuales de rutinas (W)", "research/COLA.md")):
        xs = [t for t in pend if t["id"].startswith(pref)]
        if xs:
            L.append(f"**{nombre}** · detalle en `{fichero}`")
            for t in xs:
                plazo = f" · vence/ocurre {t['plazo']['fecha']} ({t['plazo']['evento'][:40]})" if t.get("plazo") else ""
                if t.get("cuando"):
                    plazo += f" · 📅 programada {t['cuando']}"
                if t.get("bloqueo"):
                    plazo += f" · bloqueo: {t['bloqueo'][:60]}"
                L.append(f"- {t['id']}{' ◐ en parte' if t['estado'] == 'parcial' else ''} · {t['tema'][:70]}{plazo}")
    L += ["", "## Auditorías abiertas"]
    a = d.get("auditorias") or {}
    ab = [x for x in a.get("hallazgos", []) if x["estado"] == "abierto"]
    L += [f"- {x['id']} ({x['sev']}): {x['que'][:110]}" for x in ab] or ["- ninguna"]
    L.append("- Auditoría mensual W08: última semana del mes (miércoles)")

    L += ["", "## Verificaciones abiertas ([VERIFICAR]; las cierra W05 o W08)"]
    try:
        txt = leer(RAIZ / "cerebro" / "documentos" / "resumen-vigente-xrp.md")
        bloque = txt.split("## Dudas y datos a verificar", 1)[1]
        try:
            cerrados = [_norm(x) for x in json.loads(leer(RAIZ / "eventos" / "verificados.json")).get("resueltos_resumen", [])]
        except Exception:
            cerrados = []
        abiertas = [x.strip()[2:].strip() for x in bloque.splitlines() if x.strip().startswith("- [VERIFICAR]") and not any(r in _norm(x) for r in cerrados)]
        L += [f"- {x[:150]}" for x in abiertas[:10]] or ["- ninguna anotada"]
        if len(abiertas) > 10:
            L.append(f"- … y {len(abiertas) - 10} más en `cerebro/documentos/resumen-vigente-xrp.md`")
    except Exception:
        L.append("- (no se pudo leer `cerebro/documentos/resumen-vigente-xrp.md`)")

    ver = d.get("verificaciones") or []
    L += ["", "## Verificaciones pendientes con antigüedad (noticias de prensa sin contrastar y [VERIFICAR]; se anotan en eventos/verificados.json)"]
    L += [f"- [{x['imp']}] {x['fecha'] or 's/f'} ({str(x['dias']) + ' d' if x['dias'] is not None else 'edad desconocida'}) · {x['texto'][:110]}" for x in ver[:8]] or ["- ninguna"]
    if len(ver) > 8:
        L.append(f"- … y {len(ver) - 8} más en el Seguimiento")
    L += ["", "## Qué se está quedando viejo (frescura)"]
    fr = [f for f in (d.get("frescura") or {}).get("items", []) if f["nivel"] != "ok"]
    L += [f"- {'🔴' if f['nivel'] == 'alerta' else '🟡'} {f['area']}: {f['titulo']} ({f['n']}) → {f['rutina']}" + (f" · {f['detalle'][:80]}" if f["detalle"] else "") for f in fr] or ["- todo al día"]
    mal = [b["nombre"] for b in d.get("bots", []) if b.get("ok") is False]
    L += ["", "## Bots con problema", "- " + (", ".join(mal) if mal else "ninguno")]

    ev = d.get("eventos") or {"pasados": [], "proximos": []}
    L += ["", "## Calendario: ya pasaron (10 días) y qué falta decidir"]
    for e in ev["pasados"]:
        marca = {"cubierto": (f"✓ cubierto por {e['detalle']} (dato leído)" if e.get("leido") else f"◐ rutina ejecutada ({e['detalle']}); dato sin marcar como leído"), "revisado": f"✓ revisado ({e['detalle']})", "por_revisar": "⏳ SIN research: decidir (EV)"}[e["estado"]]
        L.append(f"- {e['fecha']} · {e['titulo'][:70]} ({e['impacto']}) → {marca}")
    if not ev["pasados"]:
        L.append("- ninguno")
    L.append("«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).")
    L.append("Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.")
    L += ["", "## Calendario: próximos 14 días de impacto y qué los cubre"]
    for e in ev["proximos"][:12]:
        cub = f"cubre {e['rutina']} ({e['que']})" if e["rutina"] else "sin rutina: valorar research EV"
        L.append(f"- {e['fecha']}{('→' + e['hasta'][5:]) if e.get('hasta') else ''} · {e['titulo'][:60]} ({e['impacto']}){' · EN CURSO' if e.get('en_curso') else ''} → {cub}")
    if not ev["proximos"]:
        L.append("- ninguno")
    L += ["", "## Predicciones que vencen en 14 días"]
    pr = [x for x in d["predicciones"]["abiertas"] if x.get("limite") and x["limite"] <= (hoy + timedelta(days=14)).isoformat()]
    L += [f"- #{x.get('n', '?')} · {x['limite']} · {str(x.get('texto') or x.get('quien') or '')[:80]}" for x in pr[:8]] or ["- ninguna"]
    L += ["", "## Próximas fechas clave"] + [f"- {e['fecha']} · {e['titulo'][:90]}" for e in d["plazos"][:7]]
    return "\n".join(L) + "\n"


def main():
    datos = construir(bots_estado=True)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    (RAIZ / "research" / "PLANNING.md").write_text(planning_md(datos), encoding="utf-8")
    r = datos["resumen"]
    print(f"seguimiento.json: {r['hechas']} hechas, {r['pendientes']} pendientes ({r['por_cola']}), R00 hoy: apertura={datos['hoy']['apertura']} cierre={datos['hoy']['cierre']} "
          f"racha={datos['hoy']['racha']}, predicciones abiertas={len(datos['predicciones']['abiertas'])}, auditoría abiertos={(datos['auditorias'] or {}).get('abiertos')}, "
          f"bots con problema={sum(1 for b in datos['bots'] if b['ok'] is False)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
