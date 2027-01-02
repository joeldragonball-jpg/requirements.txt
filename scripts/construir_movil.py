"""Genera docs/movil/data.json: los datos de la versión móvil del Cerebro (web instalable en docs/movil/).
Sin IA y sin claves. Solo recoge datos PÚBLICOS que ya están en el repo (nada de privado/) más el petróleo (Yahoo Finance)
y el cambio USD/EUR del BCE. Si una fuente falla se conserva el valor anterior de data.json.

Uso:  python scripts/construir_movil.py
En GitHub Actions lo ejecuta el workflow «Actualizar paneles de datos» tras scripts/actualizar_paneles.py."""
import ast
import csv
import io
import json
import re
import subprocess
import sys
import tomllib
import urllib.request
from datetime import date, datetime, timedelta, timezone, tzinfo
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yahoo_diario  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "docs" / "movil" / "data.json"
URL_YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{s}?range=1mo&interval=1d"
URL_BCE = "https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A?lastNObservations=1&format=csvdata"
PETROLEO = (("brent", "BZ=F", "Brent"), ("wti", "CL=F", "WTI (crudo de EE. UU.)"))


def liquidez_con_manual(liq):
    """El bloque manual de liquidez se lee SIEMPRE de explorador/liquidez-manual.json (fuente viva, la actualiza leer_liquidez.py);
    la copia que lleva paneles.json dentro puede estar desfasada (auditoria 15-nov, H5)."""
    liq = dict(liq or {})
    try:
        m = cargar("explorador/liquidez-manual.json")
        if m:
            liq["manual"] = m
    except Exception:
        pass
    return liq


def descargar(url):
    peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=40) as r:
        return r.read().decode("utf-8", errors="replace")


def cargar(ruta):
    return json.loads((RAIZ / ruta).read_text(encoding="utf-8"))


def limpiar(t):
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    return re.sub(r"\s+", " ", re.sub(r"[*_`>#]+", "", t)).strip()


def titulo_md(ruta):
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if linea.startswith("# "):
            return linea[2:].strip()
    return ruta.stem


def resumen_md(ruta, maximo=380):
    """Primeras líneas del apartado «Resumen» (o del primer párrafo con texto) del informe."""
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    inicio = next((i + 1 for i, l in enumerate(lineas) if re.match(r"^##\s+Resumen", l)), None)
    if inicio is None:
        inicio = next((i + 1 for i, l in enumerate(lineas) if l.startswith("# ")), 0)
    partes = []
    for l in lineas[inicio:]:
        if l.startswith("## ") and partes:
            break
        t = limpiar(l)
        if not t or t.startswith(("---", "|", "Modo:", "Marca de lectura")) or re.match(r"^(tema|etiquetas|actualizado):", t):
            continue
        partes.append(t)
        if sum(len(x) for x in partes) > maximo:
            break
    texto = " ".join(partes)
    return texto[:maximo].rsplit(" ", 1)[0] + "…" if len(texto) > maximo else texto


def valoracion():
    """Cuadro de valoración sectorial (explorador/valoracion.json, lo escribe scripts/valoracion_sectorial.py)."""
    try:
        v = json.loads((RAIZ / "explorador" / "valoracion.json").read_text(encoding="utf-8"))
        cols = ("sector", "ticker", "precio", "cap_mm", "per", "ev_ebitda", "fcf_yield_pct", "periodo", "notas")
        return {"generado": v.get("generado", ""), "aviso": v.get("aviso", ""), "filas": [{k: x.get(k) for k in cols} for x in v.get("filas", [])]}
    except Exception:
        return {}


def lista_md(carpeta, n):
    rutas = sorted((r for r in (RAIZ / carpeta).glob("*.md") if re.match(r"\d{4}-\d{2}-\d{2}", r.name)), reverse=True)[:n]
    try:    # informes/research/tipos.json: lo que NO es análisis de mercado (auditorías, calendarios, glosarios…) sale con la etiqueta «Informe»
        no_analisis = set(json.loads((RAIZ / carpeta / "tipos.json").read_text(encoding="utf-8")).get("informe", []))
    except Exception:
        no_analisis = set()
    return [{"titulo": titulo_md(r), "fecha": r.stem[:10], "ruta": r.relative_to(RAIZ).as_posix(), "resumen": resumen_md(r),
             "tipo": "informe" if r.name in no_analisis else "analisis"} for r in rutas]


def cubre(titulo):
    """Rutina de research que cubre este evento (eventos/vinculos.json) o None."""
    try:
        reglas = json.loads((RAIZ / "eventos" / "vinculos.json").read_text(encoding="utf-8"))["reglas"]
    except Exception:
        return None
    minus = titulo.lower()
    for r in reglas:
        if any(p in minus for p in r["palabras"]):
            return {"rutina": r["rutina"], "que": r["que"]}
    return None


def eventos(dias=150):
    with open(RAIZ / "eventos" / "calendario.toml", "rb") as f:
        evs = tomllib.load(f)["eventos"]
    hoy = date.today()
    out = []
    for e in sorted(evs, key=lambda e: e["fecha"]):
        try:
            d = date.fromisoformat(e["fecha"])
        except ValueError:
            continue
        fin = date.fromisoformat(e["hasta"]) if e.get("hasta") else d
        if fin >= hoy and (d - hoy).days <= dias:
            out.append({"fecha": e["fecha"], "hasta": e.get("hasta"), "titulo": e["titulo"], "detalle": e.get("detalle", ""),
                        "impacto": e.get("impacto", "bajo"), "aprox": bool(e.get("aproximado")), "fuente": e.get("fuente", ""), "cubre": cubre(e["titulo"])})
    return out


def noticias(n=20):
    """Foto inicial de las noticias del bot (rama datos); la app las refresca sola al abrirse. Se omiten los textos que mencionan la cartera."""
    try:
        t = subprocess.run(["git", "show", "origin/datos:noticias/noticias.json"], capture_output=True, text=True, encoding="utf-8", cwd=RAIZ).stdout
        lista = json.loads(t)["noticias"]
    except Exception:
        return None
    lista = [x for x in lista if str(x.get("puntuacion", "0")).isdigit() and int(x["puntuacion"]) >= 7]
    for x in lista:   # las noticias manuales (C18) traen fecha_envio/fecha_noticia en vez de fecha
        x["fecha"] = x.get("fecha") or x.get("fecha_envio") or x.get("fecha_noticia") or ""
    lista.sort(key=lambda x: x["fecha"], reverse=True)
    limpio = lambda s: "" if re.search(r"cartera|tesis|tu XRP|tu XLM", s, re.I) else s
    return [{"titulo": x["titulo"], "resumen": limpio(x.get("resumen", "")), "por_que": limpio(x.get("por_que", "")) if x.get("origen") == "manual" else "", "tema": x["tema"], "nota": int(x["puntuacion"]),
             "fuente": x["fuente"], "fecha": x["fecha"][:16], "url": x["url"]} for x in lista[:n]]


MONEDA_INDICE = {"^STOXX50E": "EUR", "^IBEX": "EUR", "^GDAXI": "EUR", "^N225": "JPY", "^HSI": "HKD", "000001.SS": "CNY", "^KS11": "KRW"}


def verificados():
    """C153: estado de contraste (confirmado, dudoso, desmentido) de titulares ya revisados (eventos/verificados.json) para etiquetar las noticias en la app."""
    try:
        d = json.loads((RAIZ / "eventos" / "verificados.json").read_text(encoding="utf-8"))
    except Exception:
        return []
    return [{"c": e["contiene"], "estado": e["estado"], "con": (e.get("con") or "")[:220], "url": e.get("url", ""), "f": (e.get("fecha") or "")[:10], "v": (e.get("verificado") or "")[:10]} for e in d.get("eventos", []) if e.get("contiene") and e.get("estado")]


def zona_madrid():
    """Europe/Madrid; en Windows sin el paquete tzdata, aproxima con la regla europea (UTC+1, UTC+2 del último domingo de marzo al de octubre)."""
    try:
        return ZoneInfo("Europe/Madrid")
    except Exception:
        class Madrid(tzinfo):
            def _ultimo_domingo(self, a, m):
                d = date(a, m, 31)
                return d.replace(day=31 - (d.weekday() + 1) % 7)

            def utcoffset(self, dt):
                a = dt.year
                ini = datetime.combine(self._ultimo_domingo(a, 3), datetime.min.time()) + timedelta(hours=2)
                fin = datetime.combine(self._ultimo_domingo(a, 10), datetime.min.time()) + timedelta(hours=3)
                return timedelta(hours=2 if ini <= dt.replace(tzinfo=None) < fin else 1)

            def dst(self, dt):
                return self.utcoffset(dt) - timedelta(hours=1)

            def fromutc(self, dt):
                u = dt.replace(tzinfo=None)
                return (u + timedelta(hours=1)).replace(tzinfo=self) if self.utcoffset(u + timedelta(hours=1)) == timedelta(hours=1)                     else (u + timedelta(hours=2)).replace(tzinfo=self)
        return Madrid()


def gasto_bot(dias=14):
    """Panel «Gasto del bot»: lee el registro `uso` (y `embudo`) de noticias.json en la rama datos. Solo cifras, sin secretos.
    Precios y topes salen de noticias/noticias.py y noticias/config.toml, para que cuadren con el propio bot."""
    t = subprocess.run(["git", "show", "origin/datos:noticias/noticias.json"], capture_output=True, text=True, encoding="utf-8", cwd=RAIZ).stdout
    db = json.loads(t)
    fuente = (RAIZ / "noticias" / "noticias.py").read_text(encoding="utf-8")
    precios = ast.literal_eval(re.search(r"PRECIOS_USD = (\{.*?\})", fuente, re.S).group(1))
    cfg = tomllib.loads((RAIZ / "noticias" / "config.toml").read_text(encoding="utf-8"))
    madrid = zona_madrid()

    def coste(u):
        p = next((v for k, v in precios.items() if str(u.get("modelo", "")).startswith(k)), precios["claude-sonnet-5-5"])
        return (u.get("entrada", 0) * p[0] + u.get("salida", 0) * p[1] + u.get("cache_lectura", 0) * p[2] + u.get("cache_escritura", 0) * p[3]) / 1e6

    modelo_corto = lambda m: "Haiku" if "haiku" in m else "Sonnet" if "sonnet" in m else "Opus" if "opus" in m else m
    por_dia, por_mes, por_origen, por_modelo = {}, {}, {}, {}
    hoy = datetime.now(madrid).date()
    for u in db.get("uso", []):
        f = datetime.fromisoformat(u["fecha"]).astimezone(madrid)
        c = coste(u)
        d = por_dia.setdefault(f.strftime("%Y-%m-%d"), {"total": 0.0, "llamadas": 0})
        d["total"] += c
        d["llamadas"] += 1
        por_mes[f.strftime("%Y-%m")] = por_mes.get(f.strftime("%Y-%m"), 0) + c
        if (hoy - f.date()).days < dias:
            por_origen[u.get("origen", "?")] = por_origen.get(u.get("origen", "?"), 0) + c
            por_modelo[modelo_corto(u.get("modelo", ""))] = por_modelo.get(modelo_corto(u.get("modelo", "")), 0) + c
    ultimos = sorted(por_dia)[-dias:]
    mes = hoy.strftime("%Y-%m")
    embudo = db.get("embudo", {})
    enviadas_dia = {}
    for n in db.get("noticias", []):
        k = datetime.fromisoformat(n["fecha_envio"]).astimezone(madrid).strftime("%Y-%m-%d")
        enviadas_dia[k] = enviadas_dia.get(k, 0) + 1
    r = lambda x: round(x, 3)
    return {
        "dias": [{"fecha": k, "usd": r(por_dia[k]["total"]), "llamadas": por_dia[k]["llamadas"]} for k in ultimos],
        "origen": {k: r(v) for k, v in sorted(por_origen.items(), key=lambda kv: -kv[1])},
        "modelo": {k: r(v) for k, v in sorted(por_modelo.items(), key=lambda kv: -kv[1])},
        "mes": {"clave": mes, "usd": r(por_mes.get(mes, 0)), "tope": cfg.get("tope_mensual_usd", 0)},
        "topes": {k: cfg.get(k, 0) for k in ("tope_mensual_usd", "tope_diario_usd", "max_llamadas_sonnet_dia", "max_alertas_urgentes_dia",
                                              "max_urgentes_dia", "max_noticias_dia", "max_tras_triaje", "nota_minima", "modelo_ahorro")},
        "embudo": [{"fecha": k, **embudo[k]} for k in sorted(embudo)[-7:]],
        "enviadas": [{"fecha": k, "n": enviadas_dia[k]} for k in sorted(enviadas_dia)[-7:]],
        "nota": "Solo cuenta las llamadas de este bot (noticias.json, rama datos). No incluye cerebro, revisión ni verificación mensual: la consola de Anthropic da más.",
    }


def _entidad(q):
    """C157: clave de la entidad de una voz (DTCC y su CEO cuentan como una sola)."""
    b = q.lower()
    if "dtcc" in b or "la salla" in b:
        return "dtcc"
    return re.split(r"\s*[(,]", b)[0].strip()


def voces(n=120, max_entidad=3):
    """Voces del móvil: máximo 3 por entidad (C157) para que una sola fuente no domine; el resto sigue en explorador/voces.json."""
    v = cargar("explorador/voces.json")
    lista = v["voces"] if isinstance(v, dict) else v
    cuenta, salida = {}, []
    # Las más recientes primero (si no, las voces nuevas, al final del archivo, no llegan nunca al límite de n)
    for x in sorted(lista, key=lambda y: y.get("cuando", ""), reverse=True):
        # el tope por entidad solo cuenta declaraciones; las tesis, datos y señales a vigilar de un vídeo comparten autor a propósito
        if x.get("tipo", "declaracion") == "declaracion":
            k = _entidad(x["quien"])
            cuenta[k] = cuenta.get(k, 0) + 1
            if cuenta[k] > max_entidad:
                continue
        salida.append({"quien": x["quien"], "texto": x["texto"], "nivel": x["nivel"], "conf": x["conf"], "cuando": x.get("cuando", ""),
                       "fuente": x.get("fuente"), "video": x.get("video"), "plazo": x.get("plazo"), "nota": x.get("nota", ""),
                       "tipo": x.get("tipo", "declaracion"), "vigilar": x.get("vigilar"), "revisar_en": x.get("revisar_en"),
                       "contra": "Contrapeso" in x.get("nota", ""),
                       "aplicacion": x.get("aplicacion"), "comprobado_el": x.get("comprobado_el"), "proxima_cita": x.get("proxima_cita"),
                       "nota_verificacion": x.get("nota_verificacion", ""), "contexto": x.get("contexto", "")})
    contra = [x for x in salida if x["contra"]]
    return (salida[:n - len(contra)] + contra) if len(salida) > n else salida


FRESCURA_JSON = (("paneles.json", "Paneles de mercado", ("leido",)), ("precios_vivos.json", "Precios vivos", ("leido",)),
                 ("indicadores-manual.json", "Indicadores (manual)", ("_actualizado",)), ("liquidez-manual.json", "Liquidez (manual)", ("_actualizado",)),
                 ("indicadores-historia.json", "Historia de indicadores", ("generado",)), ("valoracion.json", "Valoración sectorial", ("generado",)),
                 ("calificaciones.json", "Calificaciones", ("leido",)), ("reservas.json", "Reservas", ("leido",)), ("deuda-fmi.json", "Deuda (FMI)", ("leido",)),
                 ("estabilidad.json", "Estabilidad", ("leido",)), ("paises.json", "Países", ("leido",)), ("elecciones.json", "Elecciones", ("leido",)),
                 ("espana.json", "España", ("leido",)), ("espana-presupuesto.json", "Presupuesto de España", ("leido",)), ("espana-recaudacion.json", "Recaudación de España", ("leido",)),
                 ("cbdc-blockchains.json", "CBDC y blockchains", ("leido",)), ("rwa-por-cadena-manual.json", "RWA por cadena", ("leido",)),
                 ("mandatos.json", "Mandatos", ("leido",)))


def frescura_json():
    """C154: fecha de cada JSON de explorador que muestra el móvil. El color (verde ≤7 d, ámbar ≤14, rojo >14) lo calcula el móvil al abrir."""
    salida = []
    for fich, nombre, claves in FRESCURA_JSON:
        try:
            d = cargar("explorador/" + fich)
        except Exception:
            continue
        f = next((str(d[k])[:10] for k in claves if isinstance(d, dict) and d.get(k)), None)
        if f and re.match(r"\d{4}-\d{2}-\d{2}$", f):
            salida.append({"n": nombre, "f": f, "a": fich})
    return salida


def activos(previo=None):
    """C155: bloque «Mis activos» (XRP, XLM). Solo hechos con fuente y etiqueta P/S; sin recomendar y sin tesis personal.
    El precio lo pinta el móvil desde «mercado»; aquí van red, ETF y regulación, y qué cambió desde la última generación."""
    try:
        r = cargar("explorador/regulacion.json")
    except Exception:
        return {}
    cel = {(c["jur"], c["tema"]): c for c in r.get("celdas", [])}

    def c(j, tm, etq):
        x = cel.get((j, tm))
        if not x:
            return None
        txt = (x.get("estado") or "").strip()
        return {"e": etq, "txt": txt[:300].rsplit(" ", 1)[0] + "…" if len(txt) > 300 else txt, "f": x.get("fecha"), "n": x.get("nivel"), "u": x.get("url")}
    reg = [x for x in (c("eeuu", "etf", "ETF en EE. UU."), c("ue", "etf", "ETP en Europa"), c("eeuu", "ley_marco", "Ley de mercado en EE. UU.")) if x]
    red = None
    try:
        est = cargar("eventos/estado-onchain.json")
        red = {k: est[k] for k in est if k in ("xrpl", "stellar", "actualizado")} or None
    except Exception:
        red = None
    prev = (previo or {}).get("activos", {}).get("firmas", {})
    firmas = {x["e"]: [x.get("f"), x.get("n")] for x in reg}
    cambios = [f"{k}: actualizado a {firmas[k][0]}" for k in firmas if k in prev and prev[k] != firmas[k]]
    return {"reg": reg, "red": red, "firmas": firmas, "cambios": cambios, "revisado": r.get("revisado")}


def cambio_euro():
    fila = list(csv.DictReader(io.StringIO(descargar(URL_BCE))))[-1]
    return {"tipo": float(fila["OBS_VALUE"]), "fecha": fila["TIME_PERIOD"], "fuente": "BCE"}


def petroleo():
    salida = {}
    for clave, simbolo, nombre in PETROLEO:
        # 2-ene-2027: una respuesta vacía o con un solo cierre (IndexError) no debe tumbar el otro petróleo.
        try:
            d = json.loads(descargar(URL_YAHOO.format(s=urllib.request.quote(simbolo))))["chart"]["result"][0]
            pares = yahoo_diario.cierres(d)   # fecha de la sesión en hora de la bolsa, no la de la descarga (C132)
            (f0, c0), (f1, c1) = pares[-2], pares[-1]
        except Exception as e:
            print(f"aviso petróleo {clave}: {type(e).__name__}; se conserva el dato anterior")
            continue
        salida[clave] = {"nombre": nombre, "valor": round(c1, 2), "cambio_1d": round((c1 / c0 - 1) * 100, 2), "fecha": f1, "moneda": "USD"}
    return salida or None


def _n(v, d=0):
    """Número en formato español; lo no leído sale como «sin dato» (nunca «null»)."""
    if v is None:
        return "sin dato"
    return f"{v:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def tarjetas_extra():
    """Tarjetas nuevas del móvil (18-nov, pasada 4): Cadenas, flujos de ETF, fertilizantes y agua, y España ampliada.
    Cada fila es [nombre, valor con unidad, detalle]; la unidad y la escala van siempre en el texto."""
    def leer(f):
        try:
            return cargar("explorador/" + f)
        except Exception:
            return {}
    sal = {}
    c = leer("cadenas.json")
    if c.get("cadenas"):
        rw = c.get("rwa", {})
        sal["cad"] = {"leido": c.get("_actualizado"), "nivel": "P/S",
                      "unidad": "RWA.xyz (S, 14-nov-2026): millones de dólares (M$), sin stablecoins en «distribuido»; holders = unidades (direcciones)",
                      "cadenas": [[x["nombre"], x.get("token") or "", (x.get("tipo") or "")[:90]] for x in c["cadenas"]],
                      "rwa": [[x["cadena"], f"{_n(x.get('dist'), 1)} M$ distribuidos", f"representados {_n(x.get('rep'), 1)} M$ · stablecoins {_n(x.get('stable'), 0)} M$ · {_n(x.get('holders'))} holders"] for x in rw.get("filas", [])],
                      "tot": rw.get("totales"), "aviso": (c.get("aviso") or "")[:260]}
    if c.get("dtcc_ruta") or c.get("brecha_rwa"):
        # C339-C341 (19-nov): DTCC por red, préstamos, brecha representado/distribuido y qué vigilar. Importes en M$; sin dato = «sin dato».
        sd = lambda t: ("sin dato" if t is None or str(t).lower() == "null" else str(t).replace("null", "sin dato"))
        def src(v):
            if not v:
                return "sin fuente"
            return f"nivel {v.get('n') or 'sin dato'} · {sd(v.get('f') or 'sin dato')[:90]} · {v.get('d') or 'sin fecha'}"
        d1, r1, b1, v1 = c.get("dtcc_ruta") or {}, c.get("rendimiento_redes") or {}, c.get("brecha_rwa") or {}, c.get("vigilar") or {}
        cad2 = {"unidad": "Importes en M$ (millones de dólares). Nivel: P fuente primaria, S agregador o prensa, R cálculo propio, V documento interno. sin dato = no consta.",
                "dtcc_nota": sd(d1.get("nota") or ""),
                "dtcc": [[x["red"], f"{x['estado']} · {x['fecha']}", f"{sd(x.get('activos'))} · {src(x.get('celda'))}"] for x in d1.get("redes", [])]
                        + [[o["nombre"], f"{o['estado']} · {o['fecha']}", "No es cadena del explorador · " + src(o.get("celda"))] for o in d1.get("otras", [])],
                "dtcc_sd": d1.get("sin_dato") or [],
                "prest_nota": sd(r1.get("nota") or ""),
                "prest": [],
                "prest_sd": r1.get("sin_dato") or [],
                "brecha_nota": sd(b1.get("nota") or ""),
                "brecha_tot": [sd((b1.get("totales") or {}).get("t")), sd((b1.get("brecha") or {}).get("t")), sd((b1.get("reclasificacion") or {}).get("t"))],
                "brecha": [[x["red"], f"{_n(x.get('dist'), 1)} M$ distribuidos",
                            f"representados {_n(x.get('rep'), 1)} M$ · {_n(x.get('pct'), 1)} % distribuido · DeFi categoría RWA " + ("sin protocolo" if x.get("defi") is None else _n(x.get("defi"), 1) + " M$")
                            + f" · stablecoins {_n(x.get('stable'), 0)} M$ · TVL de la cadena {_n(x.get('tvl_cadena'), 0)} M$ · nivel S · RWA.xyz y DefiLlama, {x.get('fecha_dato') or '19-nov-2026'}"] for x in b1.get("filas", [])],
                "brecha_sd": b1.get("sin_dato") or [],
                "vig_nota": sd(v1.get("nota") or ""),
                "vig": [[x["cuando"], (x.get("que") or "")[:200], (x.get("nota") + " · " if x.get("nota") else "") + src(x.get("celda"))] for x in v1.get("filas", [])]}
        xv = r1.get("xrpl") or {}
        for k, nm in (("vault", "SingleAssetVault (XLS-65)"), ("lending", "LendingProtocol (XLS-66)")):
            if xv.get(k):
                cad2["prest"].append([f"XRPL · {nm}", f"{xv[k]['votos']} de {xv[k]['total']} votos (umbral {xv[k]['umbral']})", "sin activar en la red principal · " + src(xv.get("estado"))])
        if (xv.get("historia") or {}).get("t"):
            cad2["prest"].append(["XRPL · por qué siguen sin activarse", sd(xv["historia"]["t"])[:420], src(xv["historia"])])
        for x in r1.get("filas", []):
            cad2["prest"].append([f"{x['red']} · {x['protocolo']}", f"TVL {_n(x.get('tvl'), 1)} M$", f"prestado {_n(x.get('prestado'), 1)} M$ · {x.get('estado') or 'sin dato'} · {src(x.get('celda'))}"])
        sal["cad2"] = cad2
    rd = leer("rendimientos.json")
    if rd.get("filas"):
        # 19-nov: rendimientos (staking, préstamos, AMM) por plataforma; la cifra es un dato puntual con fecha, no rentabilidad futura
        sal["rend"] = {"leido": rd.get("_actualizado"), "nota": (rd.get("nota") or "")[:400],
                       "fil": [[f"{x['activo']} · {x['modalidad']}", (x["celda"].get("t") or "sin dato")[:220],
                                f"nivel {x['celda'].get('n') or 'sin dato'} · {(x['celda'].get('f') or 'sin fuente')[:80]} · {x['celda'].get('d') or 'sin fecha'} · riesgo: {(x.get('riesgo') or 'sin dato')[:160]}"]
                               for x in rd["filas"] if x.get("celda")]}
    # 21-nov: tokenizado con lectura y caducidad, pistas de las voces, instituciones que tokenizan y ETF según el 13F (tarjetas cortas)
    tk = leer("tokenizado.json")
    if tk.get("redes"):
        tt = tk.get("totales_rwaxyz") or {}
        def _pct(v):
            return "sin dato" if v is None else ("+" if v > 0 else "") + _n(v, 1) + " %"
        sal["tok"] = {"leido": tk.get("_leido"), "caduca_dias": tk.get("caduca_dias"), "nota": (tk.get("nota") or "")[:300],
                      "tot": f"RWA.xyz {tk.get('_leido')} [S]: distribuido {_n(tt.get('distribuido_musd'), 0)} M$ ({_pct(tt.get('distribuido_cambio_30d_pct'))} en 30 d) · representado {_n(tt.get('representado_musd'), 0)} M$ ({_pct(tt.get('representado_cambio_30d_pct'))}): no es distribuido, no se suman",
                      "fil": [[x["red"], f"{_n(x['rwaxyz'].get('distribuido_musd'), 1)} M$ · 30 d {_pct(x['rwaxyz'].get('distribuido_cambio_30d_pct'))}",
                               f"representado {_n(x['rwaxyz'].get('representado_musd'), 1)} M$ · DeFi RWA {_n((x.get('defillama') or {}).get('rwa_defi_musd'), 1)} M$ · nivel {x['rwaxyz'].get('nivel')} · leído {x['rwaxyz'].get('leido')}"] for x in tk["redes"]],
                      "caduca": {x["red"]: x["rwaxyz"].get("caduca") for x in tk["redes"]},
                      "caduca_g": min((x["rwaxyz"]["caduca"] for x in tk["redes"] if x["rwaxyz"].get("caduca")), default=None),
                      "trampa": "«Representado» no es «distribuido». La cifra de DeFi (DefiLlama) solo mide valor bloqueado en protocolos, no lo tokenizado. RWA.xyz es un tercero comercial sin auditoría [S]."}
        st = next((x for x in tk["redes"] if x["id"] == "stellar"), None)
        if st:
            sal["tok"]["stellar"] = f"Stellar: {_pct(st['rwaxyz'].get('distribuido_cambio_30d_pct'))} en 30 días ({_n(st['rwaxyz'].get('distribuido_hace_30d_musd'), 1)} a {_n(st['rwaxyz'].get('distribuido_musd'), 1)} M$ distribuidos), sobre todo por Franklin Templeton BENJI · RWA.xyz, leído {st['rwaxyz'].get('leido')} [S]"
    pi = leer("cadenas-pistas.json")
    if pi.get("pistas"):
        cnt = {}
        for x in pi["pistas"]:
            cnt[x["estado"]] = cnt.get(x["estado"], 0) + 1
        sal["pistas"] = {"n": len(pi["pistas"]), "act": pi.get("_actualizado"), "aviso": (pi.get("aviso") or "")[:300], "estados": pi.get("estados") or {}, "cnt": cnt,
                         "fil": [[f"{x['actor']} · {x.get('red_o_ambito') or 'general'}", (x.get("estado") or "").replace("_", " ") + " · nivel " + str(x.get("nivel")),
                                  ("Concreta: " + " · ".join(f"{k} {((x.get('concreta') or {}).get(k) or 'sin concretar')}" for k in ("token", "red", "producto")))[:200]] for x in pi["pistas"] if x["estado"] in ("confirmada_sin_concretar", "desmentida", "sin_confirmar", "matizada")]}
    ti = leer("tokenizacion-instituciones.json")
    if ti.get("actores"):
        sal["inst"] = {"n": len(ti["actores"]), "ni": sum(len(a["iniciativas"]) for a in ti["actores"]), "leido": ti.get("_leido"), "aviso": (ti.get("aviso") or "")[:260],
                       "sc": ti.get("sin_concretar_resumen") or []}
    ef = leer("etf-13f.json")
    if ef.get("etfs"):
        def _m(v):
            return "sin dato" if v is None else _n(v / 1000, 1) + " M$"
        ti3 = sorted(ef["etfs"], key=lambda z: -(z.get("valor_total_3T_miles_usd") or 0))[:3]
        sal["f13"] = {"leido": ef.get("leido"), "periodo": ef.get("periodo"), "caduca": ef.get("caduca"), "adv": (ef.get("advertencias") or [])[:3],
                      "fil": [[f"{z['ticker']} · {z['nombre']}", f"{_m(z.get('valor_total_3T_miles_usd'))} (2T {_m(z.get('valor_total_2T_miles_usd'))}) · {z.get('declarantes_3T')} declarantes",
                               "Mayor tenedor: " + (f"{z['tenedores_principales'][0]['tenedor']} ({_m(z['tenedores_principales'][0]['valor_miles_usd'])}, tipo del analista: {z['tenedores_principales'][0]['tipo']})" if z.get("tenedores_principales") else "sin dato")] for z in ti3],
                      "sob": [[x["entidad"], x["pais"] + " · " + x["tipo"], (x.get("lectura") or "")[:200]] for x in ef.get("fondos_soberanos_y_publicos", [])]}
    bq = (leer("indicadores-manual.json") or {}).get("_bloques")
    if bq:
        # 19-nov: bloques de indicadores (zona euro, UE-27, potencias, BRICS, agregados FMI, cuotas de moneda); una fila por bloque, compacta
        def _v(x):
            return "—" if not x or x.get("valor") is None else _n(x["valor"], 2).rstrip("0").rstrip(",") + " %"
        ks = (("pib_real_crec", "PIB"), ("ipc_media", "IPC"), ("deuda_bruta_pib", "deuda"), ("saldo_fiscal_pib", "saldo"), ("paro", "paro"))
        fil = []
        for blq in ("zona_euro", "ue27"):
            ind = (bq.get(blq) or {}).get("indicadores") or {}
            fil.append([(bq.get(blq) or {}).get("nombre", blq)[:60], " · ".join(f"{n} {_v(ind.get(k))}" for k, n in (("ipc", "IPC"), ("paro", "paro"), ("pib_interanual", "PIB"), ("deuda_pib", "deuda"), ("deficit_pib", "déficit"), ("tipo_bce", "BCE")) if ind.get(k)),
                        "nivel P · Eurostat y BCE · " + str((ind.get("ipc") or {}).get("fecha") or "")])
        for gr, tx in (("potencias_fmi", "Potencias"), ("brics_fmi", "BRICS")):
            for i, d in (bq.get(gr) or {}).items():
                fil.append([f"{tx}: {i} · FMI 2026 (proyección)", " · ".join(f"{n} {_v(d.get(k))}" for k, n in ks), "nivel P · FMI WEO (DataMapper) · 19-nov-2026"])
        ag = bq.get("agregados_fmi") or {}
        for i, d in ag.items():
            if isinstance(d, dict):
                fil.append([f"Agregado FMI: {i} · 2026 (proyección)", " · ".join(f"{n} {_n(v, 1)} %" for n, v in zip(("PIB", "IPC", "deuda", "saldo", "paro"), (d.get("pib_real_crec_2026"), d.get("ipc_2026"), d.get("deuda_2026"), d.get("saldo_2026"), d.get("paro_2026"))) if v is not None), "nivel P · FMI WEO · 19-nov-2026"])
        for k, nm in (("cofer_usd_pct", "Dólar en reservas (COFER)"), ("cofer_rmb_pct", "Renminbi en reservas (COFER)"), ("swift_rmb_pct", "Renminbi en pagos Swift")):
            x = (bq.get("monedas") or {}).get(k)
            if x:
                fil.append([nm, _v(x), f"nivel {x.get('nivel')} · {x.get('fecha')}"])
        sal["bloq"] = {"leido": bq.get("_actualizado"), "nota": (bq.get("_nota") or "")[:300], "fil": fil}
    e = leer("etf-flujos.json")
    if e.get("etfs"):
        fil = []
        for x in e["etfs"]:
            h = [r for r in x.get("historial", []) if r.get("fecha")]
            if not h:
                continue
            u = h[-1]
            aum, fl = u.get("aum_usd"), u.get("flujo_usd")
            cm = x.get("comision_pct")
            fil.append([f"{x['ticker']} · {x.get('activo')}", ("AUM " + _n(aum / 1e6, 1) + " M$") if aum is not None else "AUM sin dato",
                        f"{u['fecha']} · flujo del día " + (_n(fl / 1e6, 1) + " M$" if fl is not None else "[VERIFICAR] no calculable") + f" · {(x.get('emisor') or '')[:40]}"
                        + " · comisión " + (_n(cm, 2) + " % anual" if cm is not None else "sin dato") + " · custodio " + (x.get("custodio") or "sin dato")[:60]
                        + (" · lanzamiento " + x["lanzamiento"] if x.get("lanzamiento") else "")
                        + (" · inicio " + str(x["inicio_cotizacion"])[:60].rstrip(" (:;,") + (" [VERIFICAR]" if "VERIFICAR" in str(x["inicio_cotizacion"]) else "") if x.get("inicio_cotizacion") else "")
                        + (" · exención: " + str(x["exencion_vigente"])[:100].rstrip(" (:;,") + (" [VERIFICAR]" if "VERIFICAR" in str(x["exencion_vigente"]) else "") if x.get("exencion_vigente") else "")])
        for x in e["etfs"]:
            if not [r for r in x.get("historial", []) if r.get("fecha")]:
                fil.append([f"{x['ticker']} · {x.get('activo')}", "AUM sin dato", "[VERIFICAR] archivo del 10-Q no leído (404) · comisión y custodio sin dato"])
        tr = e.get("trackers_contraste", {})
        con = [x for x in e["etfs"] if x.get("flujo_usd") is not None]
        cob = (f"Flujo diario solo en {len(con)} de {len(e['etfs'])} fondos (" + ", ".join(f"{x['ticker']} {_n(x['flujo_usd'] / 1e6, 2)} M$" for x in con)
               + "); en el resto hay una sola lectura o dato trimestral del 10-Q: no se inventa flujo.")
        ins = []
        for x in e["etfs"]:
            if x["ticker"] in ("XRP", "QSOL"):
                for r in reversed([r for r in x.get("historial", []) if r.get("fecha")]):
                    ins.append([f"{x['ticker']} · {r['fecha']}", (_n(r["aum_usd"] / 1e6, 2) + " M$") if r.get("aum_usd") is not None else "sin dato",
                                f"NAV {_n(r.get('nav'), 2)} · acciones {_n(r.get('acciones'), 0)} · " + ("10-Q 30-sep por XBRL (SEC)" if "XBRL" in str(r.get("nivel")) else "web del emisor")])
        sf = tr.get("solana_farside") or {}
        sol = []
        if sf:
            sol = [[f"SOL total · {r['fecha']}", _n(r["total"], 1) + " M$", "Farside [S]"] for r in sf.get("serie_total", [])]
            sol.insert(0, [f"Suma de {len(sf.get('serie_total', []))} días hábiles", _n(sf.get("suma_10_dias_total"), 1) + " M$", "cálculo propio sobre Farside [S]; no incluye QSOL ni SOLC"])
        sal["etff"] = {"cob": cob, "ins": ins, "sol": sol, "sol_n": "Nivel S (agregador no auditado), leído " + str(sf.get("leido")) + ". XRP sin contraste: Farside sin página y SoSoValue bloqueado [VERIFICAR]. Una exención de comisión es temporal." if sf else "",
                       "gen": e.get("generado"), "nivel": "P (emisor; parte interesada)", "unidad": "AUM y flujos en millones de dólares (M$); el JSON de origen guarda USD y miles de USD",
                       "fil": fil, "farside": [[r["fecha"], _n(r["total"], 1) + " M$"] for r in tr.get("serie_btc", [])],
                       "farside_n": f"{tr.get('nivel', '')} · leído {tr.get('leido', '')} · flujo neto diario de todos los ETF spot de BTC de EE. UU., en M$"}
    f = leer("fertilizantes-agua.json")
    if f.get("bloques"):
        b = f["bloques"]
        sg = lambda v: ("+" if (v or 0) > 0 else "") + _n(v, 1)
        sal["fert"] = {"leido": f.get("leido"), "nivel": (f.get("nivel") or "")[:140], "unidad": f.get("unidad"),
                       "fert": [[x["nombre"], ("sin dato" if x.get("valor_usd_t") is None else _n(x.get("valor_usd_t"), 0) + " USD/t"), f"{x.get('ultimo_mes') or 'sin mes'} · mes " + ("sin dato" if x.get("var_mensual_pct") is None else sg(x.get("var_mensual_pct")) + " %") + " · 12 m " + ("sin dato" if x.get("var_12m_pct") is None else sg(x.get("var_12m_pct")) + " %") + " · máx. 2026 " + ("sin dato" if x.get("maximo_2026_usd_t") is None else _n(x.get("maximo_2026_usd_t"), 0) + " USD/t")] for x in b.get("fertilizantes", [])],
                       "agua": [[x["zona"], _n(x.get("2024"), 2) + " €/m³", f"2018 {_n(x.get('2018'), 2)} €/m³ · variación 2018-2024 {sg(x.get('var_2018_2024_pct'))} %"] for x in b.get("agua_por_ccaa", [])]}
    ct, sb, vo, po = leer("espana-contratacion.json"), leer("espana-subvenciones.json"), leer("espana-votaciones.json"), leer("espana-politica.json")
    esx = {}
    if ct.get("licitaciones"):
        li, me = ct["licitaciones"], ct.get("menores", {})
        ad, madj = li.get("adjudicaciones_con_importe", {}), me.get("adjudicaciones_con_importe", {})
        esx["contr"] = {"mes": ct.get("mes"), "nivel": "P", "unidad": "importes en euros sin IVA en origen; aquí en millones de euros (M€) o mil M€",
                        "fil": [["Licitaciones adjudicadas (con importe)", _n((ad.get("importe") or 0) / 1e9, 1) + " mil M€", f"{_n(ad.get('n'))} adjudicaciones; hay dos totales «adjudicado» distintos, ver nota del JSON [VERIFICAR]"],
                                ["Contratos menores", _n((madj.get("importe") or 0) / 1e6, 1) + " M€", f"{_n(madj.get('n'))} adjudicaciones"]] +
                               [[x["procedimiento"], _n((x.get("adjudicado") or 0) / 1e9, 2) + " mil M€", f"{_n(x.get('n'))} expedientes ({_n(x.get('pct_expedientes'), 1)} %) · presupuesto {_n((x.get('presupuesto') or 0) / 1e9, 2)} mil M€"] for x in li.get("por_procedimiento", [])[:6]],
                        "niv": [[x["nivel"].capitalize(), _n((x.get("adjudicado") or 0) / 1e6, 1) + " M€", f"{_n(x.get('n'))} contratos menores"] for x in me.get("por_nivel_administrativo", [])]}
    if sb.get("totales"):
        t = sb["totales"]
        esx["subv"] = {"nivel": "P", "unidad": "euros en origen; aquí en millones de euros (M€) o mil M€. BDNS publica concesiones, no pagos",
                       "fil": [["Concesiones en la ventana leída", _n((t.get("importe") or 0) / 1e9, 2) + " mil M€", f"{_n(t.get('concesiones'))} concesiones; ampliado {sb.get('ampliado')}"]] +
                              [[x["nivel"].capitalize(), _n((x.get("importe") or 0) / 1e6, 0) + " M€", f"{_n(x.get('n'))} concesiones"] for x in sb.get("por_nivel", [])],
                       "conc": (sb.get("concentracion") or {}).get("nota", "")}
    if vo.get("totales"):
        t, g26 = vo["totales"], vo.get("por_grupo_2026", {})
        esx["votos"] = {"nivel": vo.get("nivel", "P"), "unidad": vo.get("unidad"), "ult": vo.get("ultimo_dia"),
                        "fil": [["Votaciones del Pleno (XV legislatura)", _n(t.get("votaciones")) + " votaciones", f"{_n(t.get('dias'))} días de pleno · hasta {vo.get('ultimo_dia')}"],
                                ["Resultado «más sí» / «más no»", f"{_n(t.get('mas_si'))} / {_n(t.get('mas_no'))}", f"empates {_n(t.get('empate'))} · ajustadas {_n(t.get('ajustadas'))}"]] +
                               [[k, _n(v.get("si_pct"), 1) + " % sí", f"2026 · no {_n(v.get('no_pct'), 1)} % · abst. {_n(v.get('abstencion_pct'), 1)} % · {_n(v.get('votaciones'))} votaciones"] for k, v in list(g26.items())[:10]]}
    if po.get("composicion"):
        cm, ini = po["composicion"], po.get("iniciativas", {})
        esx["pol"] = {"nivel": "P", "unidad": po.get("unidad"), "nota": (cm.get("nota") or "")[:300],
                      "fil": [["Diputados activos en el fichero oficial", _n(cm.get("activos_total")), f"{cm.get('fecha_dato')} · bajas {_n(cm.get('bajas_total'))}; no es el reparto de escaños [VERIFICAR]"]] +
                             [[k, _n(v), "diputados en el fichero"] for k, v in (cm.get("por_grupo") or {}).items()] +
                             [["Proyectos de ley del Gobierno", _n((ini.get("proyectos_ley_gobierno") or {}).get("total")), "XV legislatura; la mayoría caducada por la disolución"],
                              ["Declaraciones de intereses", _n((po.get("intereses") or {}).get("declaraciones")), f"{_n((po.get('intereses') or {}).get('diputados_con_registro'))} diputados con registro"]]}
    if esx:
        sal["esx"] = esx
    return sal


def datos_panel():
    """Pestaña Datos del móvil: deuda, calificaciones, reservas, stablecoins/RWA y tenedores de deuda de EE. UU. (compactado de explorador/)."""
    try:
        pn = cargar("explorador/paneles.json")
    except Exception:
        return {}
    sal = {}
    dd = pn.get("deuda") or {}
    if dd.get("paises"):
        anios = dd.get("anios", [])
        i26, i30 = (anios.index("2026") if "2026" in anios else None), (anios.index("2030") if "2030" in anios else None)
        sal["deuda"] = {"edicion": dd.get("edicion"), "nivel": "P", "fuente": "FMI, WEO",
                        "paises": [{"id": x["id"], "n": x["nombre"], "d": x["deuda"][i26], "s": x["saldo"][i26], "d30": x["deuda"][i30]} for x in dd["paises"] if i26 is not None and i30 is not None],
                        "rend": {k: {"v": v.get("valor"), "f": v.get("fecha")} for k, v in (dd.get("rendimientos") or {}).items()}}
    try:
        cal = cargar("explorador/calificaciones.json")
        sal["calif"] = {"leido": cal.get("leido"), "paises": [{k: x.get(k) for k in ("id", "nombre", "moody", "sp", "fitch", "otras", "nivel", "fuente", "nota")} for x in cal.get("paises", [])]}
    except Exception:
        pass
    try:
        res = cargar("explorador/reservas.json")
        sal["cofer"] = res.get("cofer")
    except Exception:
        pass
    st, rw, tic = pn.get("stablecoins") or {}, pn.get("rwa") or {}, pn.get("tic") or {}
    if st:
        sal["stable"] = {"total": st.get("total"), "n": st.get("n_activos"), "nivel": st.get("nivel"), "leido": st.get("leido"),
                         "top": [{k: x.get(k) for k in ("simbolo", "nombre", "usd", "cambio_7d", "cambio_30d")} for x in st.get("top", [])[:6]],
                         "xrpl": {"total": (st.get("xrpl") or {}).get("total"), "top": [{k: x.get(k) for k in ("simbolo", "usd")} for x in (st.get("xrpl") or {}).get("top", [])[:3]]}}
    if rw:
        sal["rwa"] = {"total": rw.get("total"), "n": rw.get("n"), "nivel": rw.get("nivel"), "stellar": rw.get("stellar"), "xrpl": rw.get("xrpl"),
                      "top": [{k: x.get(k) for k in ("nombre", "usd", "cambio_7d")} for x in rw.get("top", [])[:5]]}
    if tic.get("paises"):
        sal["tic"] = {"mes": tic["meses"][0], "mes0": tic["meses"][-1], "nivel": tic.get("nivel"), "total": tic["total"][0], "total0": tic["total"][-1],
                      "paises": [{"n": x["nombre"], "v": x["serie"][0], "v0": x["serie"][-1]} for x in tic["paises"][:8]]}
    ep, al, ch = pn.get("energia_precios") or {}, pn.get("alimentos") or {}, pn.get("chips") or {}
    if ep.get("omie_diario"):
        pv = {x["fecha"]: x["media"] for x in ep.get("pvpc_diario", [])}
        sal["luz"] = {"nivel": ep.get("nivel"), "leido": ep.get("leido"),
                      "dias": [{"f": x["fecha"], "m": x["media"], "a": x["min"], "b": x["max"], "p": pv.get(x["fecha"])} for x in ep["omie_diario"][-7:]],
                      "tarifas": [{"k": k, "n": (ep.get("eurostat") or {}).get(k, {}).get("nombre"), "p": [{"n": y["pais"], "v": y["eur_kwh"], "v0": y.get("anterior_eur_kwh"), "t": y["periodo"]} for y in (ep.get("eurostat") or {}).get(k, {}).get("paises", [])]} for k in ("hogares", "empresas") if (ep.get("eurostat") or {}).get(k)]}
    if al.get("fao") or al.get("fred") or al.get("futuros"):
        sal["comida"] = {"nivel": al.get("nivel"), "leido": al.get("leido"), "mes": (al.get("fao") or {}).get("mes"),
                         "fao": [{k: x.get(k) for k in ("nombre", "valor", "interanual")} for x in (al.get("fao") or {}).get("indices", [])],
                         "fred": [{k: x.get(k) for k in ("nombre", "valor", "unidad", "fecha", "interanual")} for x in al.get("fred", [])],
                         "fut": [{k: x.get(k) for k in ("nombre", "valor", "unidad", "cambio_1m")} for x in al.get("futuros", [])]}
    if ch.get("produccion") or ch.get("cotizaciones"):
        sal["chips"] = {"nivel": ch.get("nivel"), "leido": ch.get("leido"),
                        "prod": [{k: x.get(k) for k in ("nombre", "valor", "fecha", "interanual")} for x in ch.get("produccion", [])],
                        "cot": [{k: x.get(k) for k in ("nombre", "simbolo", "valor", "cambio_1d", "cambio_1m")} for x in ch.get("cotizaciones", [])]}
    try:
        pg, mo, se = cargar("explorador/espana-pagos.json"), cargar("explorador/espana-mortalidad.json"), cargar("explorador/seguridad-eurostat.json")
    except Exception:
        pg = mo = se = None
    if pg and pg.get("bdns"):
        sal["pagos"] = {"nivel": pg.get("nivel"), "leido": pg.get("leido"), "nota": pg.get("nota"),
                        "dias": [{"f": x["fecha"], "t": x["total"], "n": x.get("por_nivel", {})} for x in pg["bdns"].get("dias", [])[-7:]],
                        "placsp": (pg.get("placsp") or {}).get("entradas_feed")}
    try:
        ley = cargar("explorador/espana-leyes.json")
    except Exception:
        ley = None
    if ley and ley.get("leyes"):
        sal["leyes"] = {"gen": ley.get("generado"), "fuente": ley.get("fuente"), "aviso": ley.get("aviso"),
                        "l": [{k: x.get(k) for k in ("nombre", "ref", "publicacion", "entrada_vigor", "estado", "que_cambia", "nivel")} for x in ley["leyes"]]}
    if mo and mo.get("semanas"):
        sal["muertes"] = {"nivel": mo.get("nivel"), "leido": mo.get("leido"), "nota": mo.get("nota"), "res": mo.get("resumen_anio_en_curso"),
                          "sem": [{k: x.get(k) for k in ("anio", "semana", "defunciones", "exceso_vs_2015_2019", "tipo_dato")} for x in mo["semanas"][-8:]]}
    if se:
        es = next((p for p in (se.get("delitos") or {}).get("paises", []) if p.get("id") == "ES"), None)
        sal["seg"] = {"leido": se.get("leido"), "aviso": (se.get("delitos") or {}).get("aviso"),
                      "via": {"nivel": (se.get("carretera") or {}).get("nivel"), "p": [{k: x.get(k) for k in ("pais", "anio", "muertes", "por_millon_hab")} for x in (se.get("carretera") or {}).get("paises", [])]},
                      "del": [{"n": v["delito"], "a": v["anio"], "v": v["registrados"], "v0": v["serie"].get(str(int(v["anio"]) - 5))} for v in ((es or {}).get("delitos") or {}).values()],
                      "nota": (es or {}).get("nota_definicion")}
    es = espana()
    if es:
        sal["espana"] = es
    try:
        sal.update(tarjetas_extra())
    except Exception as ex:
        print("AVISO tarjetas_extra:", type(ex).__name__, ex)
    return sal


def claves_espana():
    """Cifras clave de España (macro, pensiones, vivienda, energía): valor, unidad, periodo y nivel; sin notas para no pesar. Lo no leído (null) se omite."""
    def leer(f):
        try:
            return cargar("explorador/" + f)
        except Exception:
            return {}
    ma, pe, vi, en = leer("espana-macro.json"), leer("espana-pensiones.json"), leer("espana-vivienda.json"), leer("espana-energia.json")
    sal = []
    def add(n, v, u, a, niv):
        if v is not None:
            sal.append({"n": n, "v": v, "u": u, "a": a, "niv": niv})
    def busca(lista, inicio):
        return next((x for x in lista if x.get("nombre", "").startswith(inicio) and x.get("valor") is not None), None)
    def x_(g, lista, inicio, nombre, per="periodo", pa="periodo"):
        d = busca(lista or [], inicio)
        if d:
            add(nombre, d["valor"], d.get("unidad"), d.get(per) or pa, d.get("nivel") or g.get("nivel"))
    try:
        i = ma.get("ipc", {}); x_(i, i.get("general"), "IPC general, variación anual", "IPC general, variación anual")
        e = ma.get("epa", {}); x_(e, e.get("nacional"), "Tasa de paro, total", "Tasa de paro (EPA)", pa=e.get("periodo"))
        pb = ma.get("pib", {}); x_(pb, pb.get("valores"), "PIB, variación anual (corregido", "PIB, variación anual", pa=pb.get("periodo"))
        eu = ma.get("tipos", {}).get("euribor_12m", {}); add("Euríbor a 12 meses (media)", eu.get("valor"), eu.get("unidad"), eu.get("periodo"), eu.get("nivel"))
        sm = ma.get("salarios_smi", {}).get("smi", []); x_(ma, sm, "SMI 2026, por mes", "SMI mensual", per="x", pa="2026")
        pn = pe.get("pensiones", {}).get("valores", []); x_(pe, pn, "Pensión media del sistema", "Pensión media")
        sd = pe.get("saldo_ss", {}).get("valores", []); x_(pe, sd, "Saldo de la Seguridad Social", "Saldo de la Seguridad Social")
        fr = pe.get("fondo_reserva", {}).get("valores", []); x_(pe, fr, "Fondo de Reserva de la Seguridad Social", "Fondo de Reserva")
        b = vi.get("bloques", {}); ipv = b.get("precio_vivienda_ine_ipv", {})
        add("Precio de la vivienda (IPV), variación anual", ipv.get("nacional_var_anual_pct"), "%", ipv.get("periodo"), ipv.get("nivel"))
        ir = b.get("alquiler", {}).get("irav", {}); add("Alquiler (IRAV), variación anual", ir.get("oct_2026_pct"), "%", "oct-2026", ir.get("nivel"))
        dc = b.get("deuda_ccaa", {}); add("Deuda de las CCAA", dc.get("total_meur"), "M€", dc.get("periodo"), "P")
        for k, ini, nom in (("electricidad", "Precio mayorista (mercado diario OMIE), media de octubre", "Electricidad mayorista"), ("combustibles", "Gasolina 95 en España", "Gasolina 95"),
                            ("embalses", "Reserva hídrica", "Reserva hídrica"), ("gas", "Reservas de gas", "Reservas de gas")):
            x_(en, en.get(k), ini, nom, per="anio", pa=None)
    except Exception:
        pass
    return sal


def macro_espana():
    """España: bloques nuevos de espana-macro.json (IPC subyacente y especiales, EPA por sector y temporalidad, afiliación, paro registrado SEPE) para el móvil.
    Reutiliza scripts/espana_cifras.py (mismo aplanado que la Órbita). Cada fila: nombre, valor, unidad explícita, fecha, nivel, fuente y nota; sin valores vacíos."""
    try:
        import espana_cifras
        m = (espana_cifras.construir(RAIZ / "explorador") or {}).get("macro") or {}
    except Exception:
        return None
    claves = ("subyacente", "Ocupados por sector", "Temporalidad", "Afiliación", "Paro registrado")
    grupos = []
    for g in m.get("grupos", []):
        if any(k in g["grupo"] for k in claves):
            filas = [{"n": f["nombre"], "v": f["valor"], "u": f["unidad"], "a": f["fecha"], "niv": f["nivel"], "f": f["fuente"] if str(f["fuente"]).startswith("http") else "", "nota": f["nota"]}
                     for f in g["filas"] if f.get("valor") is not None]
            if filas:
                grupos.append({"t": g["grupo"], "filas": filas})
    return {"leido": m.get("leido"), "grupos": grupos} if grupos else None


def espana():
    """Tarjetas de España del móvil: ministerios, programas, beneficiarios y fiscal (explorador/espana*.json)."""
    try:
        b = cargar("explorador/espana-presupuesto.json")
        e = cargar("explorador/espana.json")
    except Exception:
        return None
    m = e.get("manual", {})
    dato = lambda x: {"n": x["nombre"], "v": x.get("valor"), "u": x.get("unidad"), "a": x.get("anio"), "niv": x.get("nivel"), "nota": x.get("nota")}
    fiscal = []
    for i in e.get("indicadores", []):
        if i["id"] in ("ingresos", "gasto", "imp_renta", "imp_produccion", "cotizaciones", "f_proteccion", "f_sanidad", "f_educacion", "f_defensa", "f_intereses"):
            a = sorted(i["serie"])
            fiscal.append({"n": i["nombre"].replace("·", "").strip(), "a": a[-1], "v": i["serie"][a[-1]], "v0": i["serie"][a[-2]], "pib": i.get("pct_pib", {}).get(a[-1])})
    cm, fm, pp, cp = b.get("capitulos_por_ministerio", {}), b.get("fuera_de_ministerios", {}), b.get("personal_publico", {}), b.get("cargos_politicos", {})
    detalle = {
        "ley": cm.get("leyenda"), "nota": cm.get("nota"),
        "sec": [{"n": s["seccion"], "t": s["total"], "p": s["pct_total_estado"], "h": s["por_habitante"], "c": {k: v for k, v in s["capitulos"].items() if v}, "pr": s["programas"][:6],
                 "ce": [{"n": c["n"], "o": c["o"]} for c in s["centros"][:6]], "de": s["destino"], "tr": [{"n": x["n"][:110], "d": x["dest"], "o": x["o"]} for x in s["transf_mayores"][:3]],
                 "ac": s["altos_cargos"]["obligaciones"], "ev": s["eventuales"]["obligaciones"]} for s in cm.get("secciones", []) if s["total"]],
        "ret": [dato(x) for x in cm.get("retribuciones", [])], "num_ac": dato(cm["altos_cargos_numero"]) if cm else None,
    } if cm else None
    fuera = {"ss": [dato(x) for x in fm["seguridad_social"]["datos"]], "org": [{"n": x["nombre"], "o": x["obligaciones_2025"], "h": x["por_habitante"], "nota": x["nota"]} for x in fm["organismos"]["lista"]],
             "sin": [dato(x) for x in fm["organismos"]["sin_dato"]], "adm": fm["administraciones_2024"], "par": dato(fm["parlamentos_autonomicos"]), "iue": [dato(x) for x in fm["intereses_y_ue"]]} if fm else None
    personal = {"ef": pp["efectivos"], "epa": pp["epa"], "rem": pp["remuneracion"], "ue": pp["comparativa_ue"]} if pp else None
    cargos = {"num": [dato(x) for x in cp["numero"]], "ret": [dato(x) for x in cp["retribuciones"]], "par": [dato(x) for x in cp["partidos"]], "suma": cp["suma_publicada"]} if cp else None
    return {"detalle": detalle, "fuera": fuera, "personal": personal, "cargos": cargos, "leido": b.get("leido"), "vigencia": b["vigencia"]["texto"], "lecturas": b.get("lecturas", {}), "como": b.get("como_leerlo", []),
            "total": b.get("totales"), "no_aislable": [{"t": x["tema"], "x": x["texto"], "niv": x["nivel"]} for x in b.get("no_aislable", [])],
            "minist": [{"n": x["nombre"], "i": x["inicial_2025"], "o": x["obligaciones_2025"], "o26": x["obligaciones_2026_sep"]} for x in sorted((s for s in b["secciones"] if s["tipo"] == "ministerio"), key=lambda s: -s["obligaciones_2025"])],
            "prog": [{"g": x["grupo"], "n": x["nombre"], "i": x["inicial_2025"], "o": x["obligaciones_2025"], "nota": x.get("nota")} for x in b["programas"]],
            "pob": [dato(x) for x in m.get("poblacion_referencia", [])], "benef": [dato(x) for x in m.get("beneficiarios", [])],
            "req": [{"n": x["nombre"], "x": x["nota"]} for x in m.get("requisitos_acceso", [])], "vg": [dato(x) for x in m.get("violencia_genero", [])],
            "fiscal": fiscal, "leido_eurostat": e.get("leido"), "claves": claves_espana(), "macro": macro_espana()}


def regulacion():
    """Radar regulatorio (explorador/regulacion.json) compactado para el móvil: una lista de temas por jurisdicción."""
    try:
        r = cargar("explorador/regulacion.json")
    except Exception:
        return {}

    def corta(t, n=260):
        t = (t or "").strip()
        if len(t) <= n:
            return t
        corte = t[:n].rsplit(". ", 1)[0]
        return (corte if len(corte) > 80 else t[:n].rsplit(" ", 1)[0]) + ("." if corte != t[:n].rsplit(" ", 1)[0] else "…")
    temas = {t["id"]: t["nombre"] for t in r.get("temas", [])}
    jurs = []
    for j in r.get("jurisdicciones", []):
        cel = [{"t": temas.get(c["tema"], c["tema"]), "e": c.get("etapa"), "txt": corta(c.get("estado")), "f": c.get("fecha"), "nv": c.get("nivel"), "u": c.get("url"), "px": c.get("proxima")}
               for c in r.get("celdas", []) if c["jur"] == j["id"]]
        if cel:
            jurs.append({"id": j["id"], "n": j["nombre"], "celdas": cel})
    return {"aviso": r.get("aviso"), "escala": r.get("escala"), "revisado": r.get("revisado"), "jurs": jurs}


def paises():
    """Una sola ficha por país (C60): política (C58), indicadores (C59) y estabilidad (C61), compactada para el móvil."""
    try:
        fich = cargar("explorador/paises.json")
        ind = {x["id"]: x["indicadores"] for x in cargar("explorador/paneles.json").get("indicadores", {}).get("paises", [])}
        est = {x["id"]: x for x in cargar("explorador/estabilidad.json").get("paises", [])}
    except Exception:
        return {}

    def fuente(url):
        return "Eurostat" if "eurostat" in (url or "") else "Banco Mundial" if "worldbank" in (url or "") else "FMI" if "imf.org" in (url or "") else (url or "")[:40]
    salida = []
    for f in fich.get("paises", []):
        i = f["id"]
        e = est.get(i, {})
        dims = {d: [{"n": c["nombre"], "v": c["valor"], "u": c["unidad"], "a": c["anio"], "f": fuente(c.get("fuente")), "nv": c.get("nivel"), "nota": c.get("nota", ""), "ant": c.get("anterior"), "anf": c.get("anterior_anio")} for c in v.get("cifras", [])] for d, v in e.get("dimensiones", {}).items()}
        hitos = [h for v in e.get("dimensiones", {}).values() for h in v.get("hitos", [])]
        bc = f.get("banco_central") or {}
        banco = (f"{bc.get('nombre')} · " + (bc.get("mandato") or bc.get("mandato_nota") or "mandato sin dato") + f" · [{bc.get('nivel') or 'sin nivel'}] · {bc.get('fecha_dato') or 'sin fecha'}") if bc.get("nombre") else None
        hd = [{"fecha": h.get("fecha"), "texto": h.get("hito"), "nivel": h.get("nivel")} for h in (f.get("hitos_datos") or [])]
        salida.append({"id": i, "pais": f["pais"], "bloque": f["bloque"], "banco": banco, "hitos_datos": hd, "pol": {k: f.get(k) for k in ("sistema", "reparto_poder", "jefe_estado", "jefe_gobierno", "gobierno", "familia", "apoyo", "oposicion", "proxima_eleccion", "ultima_eleccion", "temas_clave", "sistemas_publicos", "lectura", "fuente", "nivel", "fecha_dato")},
                       "ind": {k: {"v": x.get("valor"), "u": x.get("unidad"), "f": x.get("fecha"), "nv": x.get("nivel"), "def": x.get("definicion"), "fu": fuente(x.get("fuente")), "per": x.get("periodicidad"), "ant": x.get("anterior"), "antf": x.get("anterior_fecha")} for k, x in ind.get(i, {}).items()},
                       "est": dims, "hitos": hitos, "lectura_est": e.get("lectura")})
    def _san(v):
        """Nunca «null»/«None» como texto en el móvil: se sustituye por «sin dato»."""
        if isinstance(v, str):
            v = re.sub(r"\(null\)", "(sin dato)", v)
            v = re.sub(r"\bnull\b", "sin dato", v)
            return re.sub(r"\bNone\b", "sin dato", v)
        if isinstance(v, list):
            return [_san(x) for x in v]
        if isinstance(v, dict):
            return {k: _san(x) for k, x in v.items()}
        return v
    salida = _san(salida)
    return {"nota": fich.get("nota"), "nota_est": cargar("explorador/estabilidad.json").get("nota"), "paises": salida,
            "informes": ["informes/research/2026-10-30-C58-fichas-politicas.md", "informes/research/2026-10-30-C59-indicadores.md", "informes/research/2026-10-30-C61-estabilidad.md"]}


def centro():
    """Plano del Centro (explorador/centro.json) con el informe más reciente de cada módulo y el recuento por estado."""
    plano = cargar("explorador/centro.json")
    sys.path.insert(0, str(RAIZ / "scripts"))
    from construir_seguimiento import cola_r
    colas = {t["id"]: t for t in cola_r()}
    salida = []
    for m in plano["modulos"]:
        archivos = sorted({a for patron in m.get("patron", []) for a in RAIZ.glob(patron)}, key=lambda a: a.name[:10])
        ultimo = None
        for a in reversed(archivos):
            if re.match(r"\d{4}-\d{2}-\d{2}", a.name):
                ultimo = {"fecha": a.name[:10], "titulo": titulo_md(a).split(" — lanzada")[0]}
                break
        estados = [e["estado"] for e in m["elementos"]]
        for e in m["elementos"]:   # estado vivo de la tarea de la cola (research/COLA.md) para no depender de lo escrito a mano aquí
            t = colas.get(e.get("tarea", ""))
            if t:
                e["tarea_estado"], e["tarea_detalle"] = t["estado"], t["detalle"][:160]
        salida.append({"id": m["id"], "nombre": m["nombre"], "apodo": m["apodo"], "color": m["color"], "resumen": m["resumen"],
                       "elementos": m["elementos"], "ultimo": ultimo, "n": {k: estados.count(k) for k in ("hecho", "parcial", "falta")}})
    return salida


BU_T = {"ZW=F": 36.744, "ZS=F": 36.744, "ZC=F": 39.368}   # bushels por tonelada: trigo y soja 60 lb, maíz 56 lb
LB_T = 2204.62                                           # libras por tonelada


def control(p, datos):
    """C132: «Control» del móvil (arriba de Mercado). Una fila por cifra, una sola fuente por cifra.
    Campos: e etiqueta · u unidad · v valor · d decimales · t texto (si no es número) · c variación % · pp variación en puntos ·
    per periodo de la variación · f fecha de la sesión o del dato · n nivel P/S · fu fuente · url · col precio|neutro ·
    fr diario|semanal|mensual (para avisar de datos viejos) · x notas del detalle. Las cripto las pinta el móvil desde «mercado» (en vivo)."""
    YH = ("Yahoo Finance", "https://finance.yahoo.com/")

    def fila(e, v, u, f, n, fu, url, c=None, d=2, col="neutro", fr="diario", per="1 día", **extra):
        if v is None:
            return None
        return {k: x for k, x in {"e": e, "v": v, "u": u, "d": d, "c": c, "per": per, "f": f, "n": n, "fu": fu, "url": url, "col": col, "fr": fr, **extra}.items() if x not in (None, [], "")}

    grupos = []

    def grupo(t, filas, nota=None):
        filas = [x for x in filas if x]
        if filas:
            grupos.append({"t": t, "filas": filas, **({"nota": nota} if nota else {})})

    idx = {x["simbolo"]: x for x in p.get("indices", {}).get("indices", [])}
    orden = (("^GSPC", "S&P 500 · EE. UU."), ("^IXIC", "Nasdaq · EE. UU."), ("^DJI", "Dow Jones · EE. UU."), ("^STOXX50E", "Euro Stoxx 50 · zona euro"),
             ("^IBEX", "IBEX 35 · España"), ("^GDAXI", "DAX · Alemania"), ("^N225", "Nikkei 225 · Japón"), ("^HSI", "Hang Seng · Hong Kong"),
             ("000001.SS", "Shanghái · China"), ("^KS11", "Kospi · Corea del Sur"))

    def bolsa(s, e, col="precio"):
        x = idx.get(s)
        if not x:
            return None
        nota = [f"Para un inversor en dólares: {x['cambio_1d_usd']:+.2f} % (índice + divisa)".replace(".", ",")] if x.get("moneda") != "USD" and x.get("cambio_1d_usd") is not None else []
        moneda = x.get("moneda") or MONEDA_INDICE.get(s) or "USD"
        if abs(x.get("cambio_1d") or 0) >= 4:   # C152: un salto grande no se deja sin contexto
            nota = nota + ["Movimiento de más de un 4 % en un día: la causa no está verificada; lee el R00 de apertura de esa fecha (Seguimiento) antes de interpretarlo"]
        return fila(e, x["valor"], f"puntos · cotiza en {moneda}", x["fecha"], "S", *YH, c=x.get("cambio_1d"), col=col, x=nota)
    grupo("Bolsas", [bolsa(s, e) for s, e in orden] + [bolsa("^VIX", "VIX · miedo esperado en el S&P 500", col="neutro")],
          "Índices en puntos, no en dinero. El VIX sube cuando el mercado espera más sustos; va en gris.")

    wl = {x["ticker"]: x for x in p.get("watchlist", {}).get("valores", [])}
    etf = (("VWCE", "VWCE · todo el mundo (acumula)"), ("IWDA", "IWDA · países desarrollados (acumula)"), ("VUSA", "VUSA · S&P 500 (reparte)"),
           ("SPY", "SPY · S&P 500 (EE. UU.)"), ("QQQ", "QQQ · Nasdaq 100 (EE. UU.)"))

    def fondo(t, e):
        x = wl.get(t)
        if not x:
            return None
        notas = [f"{k}: {x[c]:+.2f} %".replace(".", ",") for k, c in (("1 semana", "cambio_1s"), ("3 meses", "cambio_3m"), ("en lo que va de año", "ytd")) if x.get(c) is not None]
        return fila(e, x["precio"], {"EUR": "€", "USD": "$"}.get(x.get("moneda"), x.get("moneda") or ""), x["fecha"], "S", *YH, c=x.get("cambio_1d"), col="precio", x=[x["nombre"]] + notas)
    grupo("ETFs y fondos indexados (referencia)", [fondo(t, e) for t, e in etf],
          "Son referencias, no posiciones ni recomendaciones. Un fondo indexado que copia el mismo índice se mueve casi igual que su ETF.")

    mat = {x["simbolo"]: x for x in p.get("materias", {}).get("materias", [])}
    fut = {x["simbolo"]: x for x in p.get("alimentos", {}).get("futuros", [])}
    eia = {x["id"]: x for x in (p.get("materias", {}).get("spot_eia") or {}).get("series", [])}

    def futuro(s, e, u, factor=1.0, d=2, fuente=None):
        x = mat.get(s) or fut.get(s)
        if not x:
            return None
        notas = [f"Unidad original: {fm_es(x['valor'], 2)} {x.get('unidad', '')}"] if factor != 1.0 else []
        if x.get("cambio_1m") is not None:
            notas.append(f"Desde {x.get('desde', '')}: {x['cambio_1m']:+.1f} %".replace(".", ","))
        return fila(e, round(x["valor"] * factor, d), u, x["fecha"], "S", *(fuente or YH), c=x.get("cambio_1d"), d=d, x=notas)

    pet = datos.get("petroleo") or {}

    def crudo(k, e):
        x = pet.get(k)
        if not x:
            return None
        notas = []
        s = eia.get(k)
        unidad = "$ el barril (futuro)"
        if s:   # C151: spot oficial visible en la propia fila, con su fecha (no se resta al futuro de otro día)
            unidad += f" · spot EIA [P] {fm_es(s['valor'], 2)} $ el {s['fecha'][8:]}/{s['fecha'][5:7]}"
            notas.append(f"{s['nombre']} (EIA, [P]): {fm_es(s['valor'], 2)} $ el {s['fecha']}. Es crudo físico y la EIA publica con ~3 días de retraso: compara solo con el futuro de la MISMA fecha (suele estar 3-7 $ por encima)")
        return fila(e, x["valor"], unidad, x["fecha"], "S", *YH, c=x.get("cambio_1d"), x=notas)

    ep = p.get("energia_precios", {})

    def luz(serie, e, fu):
        s = ep.get(serie) or []
        if not s:
            return None
        a, b = (s[-2] if len(s) > 1 else None), s[-1]
        return fila(e, b["media"], "€/MWh (media del día)", b["fecha"], "P", *fu, c=round((b["media"] / a["media"] - 1) * 100, 2) if a and a["media"] else None, per="frente al día anterior",
                    x=[f"Mínimo {fm_es(b['min'], 2)} · máximo {fm_es(b['max'], 2)} €/MWh"])
    grupo("Energía", [crudo("brent", "Petróleo Brent"), crudo("wti", "Petróleo WTI (EE. UU.)"),
                      futuro("NG=F", "Gas natural Henry Hub (EE. UU.)", "$ por MMBtu", d=3),
                      luz("omie_diario", "Luz España · mercado mayorista (OMIE)", ("OMIE", "https://www.omie.es/es/market-results/daily/daily-market/daily-hourly-price")),
                      luz("pvpc_diario", "Luz España · tarifa regulada PVPC", ("REE (Red Eléctrica)", "https://www.ree.es/es/datos/mercados/componentes-precio-energia-cierre-desglose"))],
          "Color de la flecha = solo dirección del precio; que la energía suba no es bueno ni malo para todos. Falta el gas europeo TTF (C111) y la gasolina y el diésel (boletín semanal de la UE).")

    fao = next((x for x in (p.get("alimentos", {}).get("fao") or {}).get("indices", []) if x.get("nombre") == "Food Price Index"), None)
    fao_meta = (p.get("alimentos", {}).get("fao") or {})
    grupo("Alimentos", [futuro("ZW=F", "Trigo", "$ por tonelada", BU_T["ZW=F"] / 100, 0), futuro("ZC=F", "Maíz", "$ por tonelada", BU_T["ZC=F"] / 100, 0),
                        futuro("ZS=F", "Soja", "$ por tonelada", BU_T["ZS=F"] / 100, 0), futuro("ZR=F", "Arroz", "$ por tonelada", LB_T / 100, 0),
                        futuro("KC=F", "Café arábica", "$ por libra", 0.01), futuro("SB=F", "Azúcar", "$ por tonelada", LB_T / 100, 0),
                        futuro("CC=F", "Cacao", "$ por tonelada", d=0),
                        fila("Índice FAO de precios de los alimentos", fao["valor"], f"índice ({fao_meta.get('base', '2014-2016 = 100')})", fao_meta.get("mes"), "P",
                             "FAO", fao_meta.get("fuente") or "https://www.fao.org/worldfoodsituation/foodpricesindex/en/", c=round((fao["valor"] / fao["mes_anterior"] - 1) * 100, 2) if fao.get("mes_anterior") else None,
                             d=1, fr="mensual", per="1 mes", x=[f"Frente a hace 12 meses: {fao['interanual']:+.1f} %".replace(".", ",")] if fao.get("interanual") is not None else []) if fao else None],
          "Futuros de Chicago y Nueva York convertidos a $ por tonelada (en el detalle, la unidad original). El índice FAO es mensual.")

    grupo("Metales", [futuro("GC=F", "Oro", "$ por onza troy"), futuro("SI=F", "Plata", "$ por onza troy"), futuro("HG=F", "Cobre", "$ por tonelada", LB_T, 0)])

    # C181: divisas separadas por tipo (con los mismos datos del panel, sin fuentes nuevas)
    dv = p.get("divisas", {})
    TIPO_DIV = (("USD", "Divisas · dólar"), ("GBP", "Divisas · euro y Europa fuera del euro"), ("CHF", "Divisas · refugio"), ("JPY", "Divisas · refugio"), ("CNY", "Divisas · emergentes"))
    por_cod, f_dv = {x["codigo"]: x for x in dv.get("divisas", [])}, {}
    for cod, g in TIPO_DIV:
        x = por_cod.get(cod)
        if x:
            f_dv.setdefault(g, []).append(fila(f"1 € en {x['nombre'].lower()}", x["valor"], x["codigo"], x["fecha"], "P", "BCE (tipo de referencia)", x["url"], c=x.get("cambio_1d"), d=2 if x["valor"] > 10 else 4))
    for x in dv.get("divisas", []):   # una moneda nueva del BCE no se pierde: va a «otras»
        if x["codigo"] not in dict(TIPO_DIV):
            f_dv.setdefault("Divisas · otras", []).append(fila(f"1 € en {x['nombre'].lower()}", x["valor"], x["codigo"], x["fecha"], "P", "BCE (tipo de referencia)", x["url"], c=x.get("cambio_1d"), d=2 if x["valor"] > 10 else 4))
    if not dv.get("divisas") and datos.get("eur"):
        f_dv.setdefault("Divisas · dólar", []).append(fila("1 € en dólar estadounidense", datos["eur"]["tipo"], "USD", datos["eur"]["fecha"], "P", "BCE (tipo de referencia)", "https://data.ecb.europa.eu/data/datasets/EXR/EXR.D.USD.EUR.SP00.A", d=4))
    if dv.get("dxy"):
        x = dv["dxy"]
        f_dv.setdefault("Divisas · dólar", []).append(fila(x["nombre"], x["valor"], "índice frente a 6 monedas", x["fecha"], "S", *YH, c=x.get("cambio_1d")))
    filas = []
    tv = {t["jur"]: t for t in p.get("tipos_vivos", {}).get("paises", [])}
    tb = {t["id"]: t for t in p.get("tipos_bis", {}).get("paises", [])}
    for t, e in ((tv.get("eeuu"), "Tipo oficial · Reserva Federal"), (tv.get("ue"), "Tipo oficial · BCE (depósito)"), (tb.get("JP"), "Tipo oficial · Banco de Japón")):
        if t:
            filas.append(fila(e, t["num"], "", t.get("dato_de"), "P", t.get("fuente") or "BIS (tipos oficiales)", "https://data.bis.org/topics/CBPOL" if t is tb.get("JP") else None,
                              t=t["valor"], fr="diario", x=[f"Último cambio: {t['ultimo_cambio']}"] if t.get("ultimo_cambio") else []))
    f_tipos, filas = filas, []
    bonos = {q["id"]: q for q in p.get("bonos", {}).get("paises", [])}
    for k, e in (("USA", "Bono a 10 años · EE. UU."), ("ESP", "Bono a 10 años · España"), ("EUR", "Bono a 10 años · zona euro AAA (curva BCE)")):
        q = bonos.get(k)
        if q and q["plazos"].get("10A") is not None:
            ant = (q.get("prev") or {}).get("10A")
            filas.append(fila(e, q["plazos"]["10A"], "% de rentabilidad", q["fecha"], q.get("nivel") or "P", q.get("fuente") or q.get("nombre") or "", q.get("url"),
                              pp=round(q["plazos"]["10A"] - ant, 2) if ant is not None else None, per="frente al dato anterior"))
    eur12 = next((s for s in p.get("credito", {}).get("series", []) if s["id"] == "euribor12"), None)
    if eur12:
        filas.append(fila("Euríbor a 12 meses (media del mes)", eur12["valor"], "%", eur12["fecha"], "P", "BCE", "https://data.ecb.europa.eu/data/datasets/FM/FM.M.U2.EUR.RT.MM.EURIBOR1YD_.HSTA",
                          d=3, pp=round(eur12["valor"] - eur12["anterior"], 3) if eur12.get("anterior") is not None else None, per="1 mes", fr="mensual",
                          x=[f"Hace 12 meses: {fm_es(eur12['hace_12m'], 3)} %"] if eur12.get("hace_12m") is not None else []))
    NOTAS_DIV = {"Divisas · dólar": "Cuánto vale 1 euro en dólares (BCE) y fortaleza del dólar frente a 6 monedas (DXY, Yahoo [S]). Si el euro baja frente al dólar, el DXY suele subir.",
                 "Divisas · euro y Europa fuera del euro": "Libra esterlina: 1 € en libras (tipos de referencia del BCE).",
                 "Divisas · refugio": "Franco suizo y yen: monedas que suelen buscarse en momentos de miedo. Más unidades por euro = moneda más débil.",
                 "Divisas · emergentes": "Yuan chino: con la divisa gestionada por el banco central. Faltan otros emergentes en el panel del BCE (no se añaden fuentes)."}
    for g in ("Divisas · dólar", "Divisas · euro y Europa fuera del euro", "Divisas · refugio", "Divisas · emergentes", "Divisas · otras"):
        grupo(g, f_dv.get(g, []), NOTAS_DIV.get(g))
    grupo("Tipos oficiales", f_tipos, "Tipos de los bancos centrales: la variación va en puntos porcentuales, no en %. Solo cambian en las reuniones.")
    grupo("Bonos y euríbor", filas, "Rentabilidad del bono a 10 años y euríbor: la variación va en puntos porcentuales, no en %.")
    return {"generado": datos["generado"], "leido": p.get("leido"), "grupos": grupos}


def fm_es(v, d=2):
    """Número en formato español (punto de miles, coma decimal)."""
    return f"{v:,.{d}f}".replace(",", " ").replace(".", ",").replace(" ", ".")


def main():
    previo = {}
    if SALIDA.exists():
        try:
            previo = json.loads(SALIDA.read_text(encoding="utf-8"))
        except Exception:
            previo = {}
    p = cargar("explorador/paneles.json")
    bonos = {q["id"]: q for q in p.get("bonos", {}).get("paises", [])}
    datos = {
        "generado": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "leido": p.get("leido"),
        "mercado": p.get("mercado", {}).get("activos", []), "indices": p.get("indices", {}).get("indices", []),
        "tipos": p.get("tipos_vivos", {}).get("paises", []), "tipos_bis": p.get("tipos_bis", {}).get("paises", []),
        "watchlist": p.get("watchlist", {}).get("valores", []),
        "defensa": p.get("defensa", {}).get("paises", []), "liquidez": liquidez_con_manual(p.get("liquidez", {})), "inflacion": p.get("inflacion", {}).get("paises", []), "ormuz": p.get("ormuz", {}), "hitos_petroleo": cargar("explorador/hitos_petroleo.json"), "elecciones": cargar("explorador/elecciones.json"), "paises": paises(), "regulacion": regulacion(), "datos": datos_panel(),
        "valoracion": valoracion(),
        "bonos": [{"id": k, "valor": bonos[k]["plazos"].get("10A"), "fecha": bonos[k]["fecha"]} for k in ("USA", "JPN", "EUR", "ESP", "FRA", "GBR") if k in bonos],
        "eventos": eventos(), "voces": voces(), "frescura_json": frescura_json(), "activos": activos(previo), "niveles": cargar("explorador/voces.json").get("niveles", {}), "tipos_voz": cargar("explorador/voces.json").get("tipos", {}), "verificados": verificados(),
        "informes": lista_md("informes", 6), "investigacion": lista_md("informes/research", 8), "videos": lista_md("informes/videos", 6), "centro": centro(),
    }
    fallos = []
    for clave, funcion in (("eur", cambio_euro), ("petroleo", petroleo), ("noticias", noticias), ("gasto", gasto_bot)):
        try:
            valor = funcion()
            if valor is None:
                raise ValueError("sin datos")
            if clave == "petroleo":
                valor = {**previo.get(clave, {}), **valor}   # el que no respondió conserva su lectura y su fecha
            datos[clave] = valor
        except Exception as e:
            fallos.append(f"{clave}: {type(e).__name__}: {e}")
            if clave in previo:
                datos[clave] = previo[clave]
    try:
        datos["control"] = control(p, datos)
    except Exception as e:
        fallos.append(f"control: {type(e).__name__}: {e}")
        if "control" in previo:
            datos["control"] = previo["control"]
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"data.json: {len(datos['eventos'])} eventos, {len(datos.get('noticias') or [])} noticias, {len(datos['voces'])} voces, "
          f"petróleo {', '.join(f'{k} {v['valor']}' for k, v in datos.get('petroleo', {}).items())}, USD/EUR {datos.get('eur', {}).get('tipo')}")
    for f in fallos:
        print("AVISO (se conserva lo anterior si existía):", f)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
