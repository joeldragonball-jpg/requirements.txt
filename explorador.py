"""Pestaña «🌌 Explorador» del Cerebro (la Órbita): resumen, capas de los raíles financieros, línea de tiempo, calendario, matriz
país × tema, mapa mundi, noticias, voces y paneles de datos, más la documentación relacionada (research, dossiers, apuntes y glosario).
Solo lee archivos del repositorio (explorador/, informes/, cerebro/): sin IA, sin APIs, sin coste.
Seguridad: el JSON se incrusta como datos (no como código) y el HTML/JS pinta todo con textContent, nunca con innerHTML."""
import hashlib
import json
import os
import re
import tomllib
import unicodedata
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlsplit

import streamlit as st
import streamlit.components.v1 as components

RAIZ = Path(__file__).parent
CARPETA = RAIZ / "explorador"
FUENTES_DOCS = [("Research", RAIZ / "informes" / "research"), ("Dossier", RAIZ / "informes" / "dossiers"),
                ("Apunte", RAIZ / "cerebro" / "documentos"),
                ("Research", RAIZ / "informes" / "videos"), ("Research", RAIZ / "informes" / "gemini")]


def _plano(texto):
    """Minúsculas y sin acentos, para comparar palabras clave."""
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn")


def _leer(ruta):
    try:
        return ruta.read_text(encoding="utf-8")
    except Exception:
        return ""


def _limpiar(md):
    md = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)          # enlaces: solo el texto
    md = re.sub(r"[*_`>#|]+", "", md)
    return re.sub(r"\s+", " ", md).strip()


def _resumen(texto):
    """Primeras frases de la sección «Resumen» (o del arranque del documento) en texto plano."""
    m = re.search(r"^##\s+Resumen[^\n]*\n(.*?)(?=^##\s|\Z)", texto, flags=re.S | re.M)
    base = m.group(1) if m else texto.split("\n", 1)[-1]
    base = re.sub(r"\A---.*?---\s*", "", base, flags=re.S)
    return _limpiar(base)[:650]


def _titulo(texto, ruta):
    sin_meta = re.sub(r"\A---.*?---\s*", "", texto, flags=re.S)
    m = re.search(r"^#\s+(.+)$", sin_meta, flags=re.M)
    return _limpiar(m.group(1))[:140] if m else ruta.stem


def _documentos():
    """Todos los documentos con título y resumen (research, dossiers y apuntes)."""
    out = []
    for tipo, carpeta in FUENTES_DOCS:
        if not carpeta.is_dir():
            continue
        for ruta in sorted(carpeta.glob("*.md")):
            if ruta.name == "MAPA.md":
                continue
            if carpeta.name == "gemini" and "verificado" not in ruta.name:
                continue               # lo crudo de Gemini no se indexa: solo lo ya contrastado
            texto = _leer(ruta)
            if not texto:
                continue
            m = re.search(r"-(R\d+[A-Za-z]*|G\d+)-", ruta.name)
            out.append({"tipo": tipo, "id": m.group(1) if m else "", "titulo": _titulo(texto, ruta), "resumen": _resumen(texto),
                        "archivo": f"{ruta.parent.relative_to(RAIZ).as_posix()}/{ruta.name}", "_plano": _plano(ruta.name + " " + texto[:3500])})
    return out


def _glosario(conceptos):
    """Términos del glosario de la app (apuntes) y de la tabla R16 del research."""
    out = [{"t": c["concepto"], "d": c["definicion"][:260]} for c in (conceptos or []) if c.get("concepto")]
    for ruta in sorted((RAIZ / "informes" / "research").glob("*R16-glosario*.md")):
        for linea in _leer(ruta).splitlines():
            m = re.match(r"^\|\s*\*\*(.+?)\*\*[^|]*\|\s*(.+?)\s*\|", linea)
            if m:
                out.append({"t": _limpiar(m.group(1)), "d": _limpiar(m.group(2))[:260]})
    vistos, unicos = set(), []
    for g in out:
        k = _plano(g["t"])
        if k not in vistos:
            vistos.add(k)
            unicos.append(g)
    return unicos


def _puntos(claves, titulo, cuerpo, definicion=False):
    t, c = _plano(titulo), cuerpo
    total = 0
    for k in claves:
        k = _plano(k)
        total += 4 * t.count(k) + min(c.count(k), 3)
    return total


@st.cache_data(ttl=300, show_spinner=False)
def _relacionados(conceptos_clave, firma):
    """Por capa: los documentos y términos del glosario más relacionados (por palabras clave)."""
    conceptos = json.loads(conceptos_clave)
    datos = json.loads((CARPETA / "datos.json").read_text(encoding="utf-8"))
    docs, glos = _documentos(), _glosario(conceptos)
    resultado = {}
    for capa in datos["capas"]:
        claves = capa.get("claves", [])
        puntuados = sorted(((_puntos(claves, d["titulo"], d["_plano"]), d) for d in docs), key=lambda x: -x[0])
        inv = []
        cupo = {"Research": 5, "Dossier": 3, "Apunte": 2}
        for p, d in puntuados:
            if p < 4 or cupo[d["tipo"]] == 0:
                continue
            cupo[d["tipo"]] -= 1
            inv.append({k: v for k, v in d.items() if k != "_plano"})
        gl = sorted(((_puntos(claves, g["t"], _plano(g["d"])), g) for g in glos), key=lambda x: -x[0])
        resultado[capa["id"]] = {"inv": inv, "glo": [g for p, g in gl if p >= 2][:8]}
    resultado["_totales"] = {"docs": len(docs), "glosario": len(glos)}
    return resultado


def _version():
    """Cambia al editar este archivo (para que la caché no sirva resultados de una versión antigua del código)."""
    try:
        return str(Path(__file__).stat().st_mtime)
    except Exception:
        return ""


def _firma():
    """Cambia cuando cambia algún documento, para refrescar la caché."""
    n, ultimo = 0, 0.0
    for _, carpeta in FUENTES_DOCS:
        if carpeta.is_dir():
            for p in carpeta.glob("*.md"):
                n += 1
                ultimo = max(ultimo, p.stat().st_mtime)
    for p in CARPETA.glob("*.json"):      # los paneles y datos de explorador/ también cambian la firma (si no, la app sirve la caché vieja)
        ultimo = max(ultimo, p.stat().st_mtime)
    for p in list((RAIZ / "eventos").glob("verificados.json")) + list((RAIZ / "research" / "verificaciones").glob("*.json")):
        ultimo = max(ultimo, p.stat().st_mtime)
    for p in CARPETA.glob("*.html"):
        ultimo = max(ultimo, p.stat().st_mtime)
    return f"{n}-{ultimo}-{_version()}"



# ---------------------------------------------------------------- calendario (eventos/calendario.toml)
TEMAS = {"reg": {"nombre": "Regulación", "color": "#ff7a59"},
         "tok": {"nombre": "Tokenización y digital assets", "color": "#2ee6a6"},
         "cbdc": {"nombre": "CBDC y bancos centrales digitales", "color": "#6cb4ff"},
         "fondos": {"nombre": "Fondos y ETF", "color": "#ffd166"},
         "macro": {"nombre": "Macro y política monetaria", "color": "#b8a1ff"},
         "fiscal": {"nombre": "Fiscalidad y reporte", "color": "#aab4c8"}}
# Orden de prioridad al clasificar: lo más específico primero
PALABRAS_TEMA = [("cbdc", ["euro digital", "cbdc", "mas bill", "rublo", "pontes", "nexus", "agora", "bis "]),
                 ("tok", ["tokeniz", "dtcc", "stellar", "xrpl", "escrow", "enmienda", "swell", "meridian", "protocolo", "rwa", "ripple"]),
                 ("fondos", ["13f", "etf", "xrpn", "evernorth", "21shares", "opciones de etf"]),
                 ("reg", ["comentarios", "sec:", "sec ", "cftc", "genius", "clarity", "mica", "esma", "regulaci", "licencia", "senado",
                          "stablecoin", "norma", "fsc", "corea", "brasil", "autorizaci"]),
                 ("fiscal", ["dac8", "modelo 721", "campana de la renta", "ejercicio fiscal", "renta 2026"]),
                 ("macro", ["fomc", "fed", "bce", "banco de japon", "ipc", "empleo", "pce", "pib", "brent", "opep", "eia", "aie", "petroleo",
                            "elecciones", "tesoro", "g20", "apec", "rbi", "lpr", "inflacion"])]
CAPA_DE_TEMA = {"reg": "reg", "cbdc": "cbdc", "fondos": "fondos", "macro": "reg", "fiscal": "custodia"}


def _tema_y_capa(titulo, detalle):
    t = _plano(titulo + " " + detalle)
    tt = _plano(titulo)
    if "jpmd" in tt or "jpm coin" in tt:               # depósitos tokenizados de bancos (si no, caían en «reg»)
        return "tok", "deposit"
    if "swift" in tt:
        return "cbdc", "cbdc"
    if not any(k in tt for k in PALABRAS_NORMA):      # el título manda: «Brasil: Copom» o «elecciones» no son regulación aunque el detalle cite una ley
        capa_t = _capa_macro(tt, None)
        if capa_t:
            return "macro", capa_t
    for tema, claves in PALABRAS_TEMA:
        if any(_plano(k) in t for k in claves):
            if tema == "tok":
                capa = "puente" if any(k in t for k in ("xrpl", "stellar", "escrow", "enmienda", "swell", "meridian", "protocolo")) else "token"
                return tema, capa
            capa = _capa_macro(t) if tema == "macro" else CAPA_DE_TEMA[tema]
            if tema == "reg":                     # la regulación se reparte entre las capas que afecta
                if any(k in t for k in ("stablecoin", "genius", "mica")):
                    capa = "stable"
                elif "custodia" in t:
                    capa = "custodia"
            return tema, capa
    if any(k in t for k in ("bono ", "bonos", "deuda publica", "subasta de deuda", "letras del tesoro")):
        return "macro", "deuda"            # emisiones y deuda soberana: capa «Deuda soberana y bonos»
    return "macro", _capa_macro(t)


# El tema «macro» se reparte entre las capas de datos según de qué trate (antes todo caía en «reg» y las demás capas quedaban sin fechas)
CAPAS_MACRO = [("deuda", [r"tesoro", r"subasta", r"refinanci", r"calificacion", r"\bbonos?\b", r"deuda"]),
               ("energia", [r"brent", r"opep", r"opec", r"\beia\b", r"\baie\b", r"petroleo", r"ormuz", r"\bsteo\b", r"gas natural", r"energi"]),
               ("politica", [r"eleccion", r"mitad de mandato", r"presidencial", r"referendum", r"\bg20\b", r"\bapec\b", r"cumbre"]),
               ("riesgos", [r"credito", r"sloos", r"morosidad", r"quiebra", r"vivienda", r"hipotec", r"\bbls\b", r"estabilidad financiera"]),
               ("liquidez", [r"fomc", r"\bfed\b", r"\bbce\b", r"\bbanco de\b", r"copom", r"\brba\b", r"\bboj\b", r"\brbi\b", r"\blpr\b", r"tipo", r"\bipc\b", r"\bpce\b", r"\bpib\b",
                            r"empleo", r"inflacion", r"bank rate", r"balance"])]


def _capa_macro(t, defecto="reg"):
    """Capa de un evento macro a partir de su texto (ya sin acentos ni mayúsculas)."""
    for capa, patrones in CAPAS_MACRO:
        if any(re.search(pat, t) for pat in patrones):
            return capa
    return defecto


PALABRAS_NORMA = ("cftc", "fincen", "comentarios", "ley ", "impuesto", "reglamento", "autoriz", "licencia", "antiblanqueo", "transferencias inmediatas",
                  "sec:", "mica", "clarity", "reporte", "carf")


VACIAS = set("reunion datos sobre segundo primer tercer evento plazo nueva nuevo entre hasta desde estados unidos zona euro septiembre octubre noviembre diciembre enero febrero".split())


def _pasados(hoy_iso, movimientos, dias=21):
    """«Esperado frente a ocurrido»: citas ya pasadas y hechos de esos días que comparten palabras del título (coincidencia automática)."""
    try:
        with open(RAIZ / "eventos" / "calendario.toml", "rb") as fh:
            crudos = tomllib.load(fh).get("eventos", [])
    except Exception:
        return []

    def llano(t):
        return "".join(c for c in unicodedata.normalize("NFD", str(t).lower()) if unicodedata.category(c) != "Mn")

    def claves(t):
        return {w for w in re.findall(r"[a-z0-9]{3,}", llano(t)) if w not in VACIAS and not w.isdigit()}

    hoy, out = date.fromisoformat(hoy_iso), []
    for e in crudos:
        try:
            ini, fin = date.fromisoformat(e["fecha"]), date.fromisoformat(e.get("hasta", e["fecha"]))
        except Exception:
            continue
        if not (hoy - timedelta(days=dias) <= fin < hoy) or e.get("impacto") == "bajo":
            continue
        k = claves(e.get("titulo", ""))
        cand = []
        for m in movimientos:
            f = str(m.get("fecha", ""))
            if ini.isoformat() <= f <= (fin + timedelta(days=1)).isoformat():
                comunes = k & claves("%s %s" % (m.get("actor"), m.get("texto")))
                if len(comunes) >= 2 or (comunes and len(k) == 1):
                    cand.append((len(comunes), f, m))
        cand.sort(key=lambda x: (-x[0], x[1]))
        out.append({"ini": ini.isoformat(), "titulo": str(e.get("titulo", ""))[:150], "esperado": _limpiar(str(e.get("detalle", "")))[:300],
                    "hechos": [{"fecha": f, "actor": m.get("actor"), "texto": m.get("texto"), "url": m.get("url"), "nivel": m.get("nivel")} for _, f, m in cand[:3]]})
    return sorted(out, key=lambda x: x["ini"], reverse=True)


@st.cache_data(ttl=600, show_spinner=False)
def _calendario(hoy_iso, version_codigo=""):
    """Eventos futuros del calendario, clasificados por tema y asignados a una capa del mapa."""
    try:
        with open(RAIZ / "eventos" / "calendario.toml", "rb") as fh:
            crudos = tomllib.load(fh).get("eventos", [])
    except Exception:
        return []
    hoy = date.fromisoformat(hoy_iso)
    limite = hoy + timedelta(days=270)
    out = []
    for e in crudos:
        try:
            ini = date.fromisoformat(e["fecha"])
            fin = date.fromisoformat(e.get("hasta", e["fecha"]))
        except Exception:
            continue
        if fin < hoy or ini > limite:
            continue
        tema, capa = _tema_y_capa(str(e.get("titulo", "")), str(e.get("detalle", "")))
        dominio = urlsplit(str(e.get("fuente", ""))).netloc.replace("www.", "")
        out.append({"ini": ini.isoformat(), "fin": fin.isoformat(), "titulo": str(e.get("titulo", ""))[:150],
                    "detalle": _limpiar(str(e.get("detalle", "")))[:1500], "impacto": str(e.get("impacto", "bajo")),
                    "aprox": bool(e.get("aproximado")), "fuente": dominio, "tema": tema, "capa": capa})
    return sorted(out, key=lambda x: x["ini"])


def _novedades(hoy_iso, dias=7):
    """Informes y dossiers de los últimos días (la fecha va al principio del nombre del archivo): lo que hay nuevo en los research."""
    corte = (date.fromisoformat(hoy_iso) - timedelta(days=dias)).isoformat()
    out = []
    for tipo, carpeta in FUENTES_DOCS:
        if tipo == "Apunte" or not carpeta.is_dir():
            continue
        for ruta in carpeta.glob("*.md"):
            m = re.match(r"(\d{4}-\d{2}-\d{2})", ruta.name)
            if not m or m.group(1) < corte or (carpeta.name == "gemini" and "verificado" not in ruta.name):
                continue
            texto = _leer(ruta)
            if not texto:
                continue
            titulo = _titulo(texto, ruta)
            _, capa = _tema_y_capa(titulo, "")
            idm = re.search(r"-(R\d+[A-Za-z]*|G\d+|[CWT]\d+[A-Za-z]*)-", ruta.name)
            out.append({"fecha": m.group(1), "tipo": tipo, "id": idm.group(1) if idm else "", "titulo": titulo, "resumen": _resumen(texto)[:260],
                        "archivo": f"{ruta.parent.relative_to(RAIZ).as_posix()}/{ruta.name}", "capa": capa})
    return sorted(out, key=lambda x: (x["fecha"], x["archivo"]), reverse=True)


# grupo -> claves de datos que solo usan algunas vistas (quién las pide: NECESITA en explorador/vistas.html)
PARTES = {"voces": ["voces"], "cumbres": ["cumbres"], "composicion": ["composicion"],
          "cadenas": ["cadenas", "usos", "cadenas_historial", "cadenas_onchain", "aporta_redes", "escenarios_redes", "cadenas_oferta"],
          "espana": ["espana", "espana_presupuesto", "espana_votaciones", "espana_judicial", "espana_cifras", "espana_leyes",
                     "espana_contratacion", "espana_subvenciones", "espana_empresas", "espana_politica", "espana_empleados",
                     "espana_energia", "espana_recaudacion"]}


def _html(conceptos, publico=False, aparte=None):
    """publico=True: versión para publicar (docs/orbita/) SIN nada de privado/ (contraste y cruce con la tesis).
    aparte: dict vacío que se rellena con {grupo: texto JSON} de los datos grandes; la página los pide al entrar en su vista."""
    plantilla = (CARPETA / "mapa.html").read_text(encoding="utf-8")
    datos = json.loads((CARPETA / "datos.json").read_text(encoding="utf-8"))
    rel = _relacionados(json.dumps(conceptos or [], ensure_ascii=False, sort_keys=True), _firma())
    for capa in datos["capas"]:
        capa["docs"] = rel.get(capa["id"], {"inv": [], "glo": []})
    try:
        datos["radar"] = json.loads((CARPETA / "regulacion.json").read_text(encoding="utf-8"))
    except Exception:
        datos["radar"] = None            # sin el archivo del radar, el mapa funciona igual (sin esa sección)
    try:                              # 3-dic: resumen OFAC SDN en archivo propio (lo escribe el bot; no choca con regulacion.json)
        if datos["radar"] is not None:
            datos["radar"]["ofac_sdn"] = json.loads((CARPETA / "ofac-sdn.json").read_text(encoding="utf-8"))
    except Exception:
        pass
    try:                              # contraste privado con la tesis: solo existe en tu PC (privado/ no se sube a GitHub)
        if publico:
            raise FileNotFoundError("versión pública: sin privado/")
        datos["contraste"] = json.loads((RAIZ / "privado" / "contraste-tesis.json").read_text(encoding="utf-8"))
    except Exception:
        datos["contraste"] = None
    try:                              # datos al día de los paneles (scripts/actualizar_paneles.py): sin el archivo, el mapa funciona igual
        datos["paneles"] = json.loads((CARPETA / "paneles.json").read_text(encoding="utf-8"))
    except Exception:
        datos["paneles"] = None
    try:                              # 31-dic: BOE y SEC leídos y resumidos (los añade la rutina de noticias)
        datos["oficiales"] = json.loads((CARPETA / "oficiales.json").read_text(encoding="utf-8"))
    except Exception:
        datos["oficiales"] = None
    try:                              # 1-dic: qué se está votando, aprobando o aplicando ahora (XRPL, Stellar, regulación)
        datos["en_curso"] = json.loads((CARPETA / "en-curso.json").read_text(encoding="utf-8"))
    except Exception:
        datos["en_curso"] = None
    try:                              # 1-dic: bancos centrales (dirigentes, leyes, calendario, postura sobre tokenización)
        datos["bancos_centrales"] = json.loads((CARPETA / "bancos-centrales.json").read_text(encoding="utf-8"))
    except Exception:
        datos["bancos_centrales"] = None
    try:                              # 24-nov: cumbres y declaraciones de líderes con impacto en mercado
        datos["cumbres"] = json.loads((CARPETA / "cumbres.json").read_text(encoding="utf-8"))
    except Exception:
        datos["cumbres"] = None
    try:                              # 10-dic: pestaña Geopolítica (frentes, hechos fechados y qué vigilar)
        datos["geopolitica"] = json.loads((CARPETA / "geopolitica.json").read_text(encoding="utf-8"))
    except Exception:
        datos["geopolitica"] = None
    try:                              # 25-nov: tráfico diario en Ormuz (scripts/leer_portwatch.py, IMF PortWatch)
        datos["ormuz"] = json.loads((CARPETA / "ormuz-portwatch.json").read_text(encoding="utf-8"))
    except Exception:
        datos["ormuz"] = None
    try:                              # índice de velas (scripts/leer_velas.py); cada serie se pide al abrir su gráfico
        datos["velas"] = json.loads((RAIZ / "docs" / "orbita" / "velas" / "index.json").read_text(encoding="utf-8"))
    except Exception:
        datos["velas"] = None
    for clave_h, arch_h in (("historia", "historia.json"), ("hilos", "hilos.json")):
        try:                          # 24-dic: series largas, cronología e hilos causa-efecto
            datos[clave_h] = json.loads((CARPETA / arch_h).read_text(encoding="utf-8"))
        except Exception:
            datos[clave_h] = None
    try:                              # 24-dic: enlaces caídos -> copia archivada
        datos["rotos"] = json.loads((CARPETA / "enlaces-rotos.json").read_text(encoding="utf-8"))
    except Exception:
        datos["rotos"] = {}
    try:                              # 24-dic: «qué ha cambiado» (scripts/construir_cambios.py, sin IA)
        datos["cambios"] = json.loads((CARPETA / "cambios.json").read_text(encoding="utf-8"))
    except Exception:
        datos["cambios"] = None
    try:                              # voces: declaraciones de personas e instituciones (informes de vídeos y research)
        datos["voces"] = json.loads((CARPETA / "voces.json").read_text(encoding="utf-8"))
    except Exception:
        datos["voces"] = None
    try:                              # cruce privado de las voces con la tesis: solo existe en tu PC (privado/ no se sube a GitHub)
        if publico:
            raise FileNotFoundError("versión pública: sin privado/")
        datos["voces_tesis"] = json.loads((RAIZ / "privado" / "voces-tesis.json").read_text(encoding="utf-8"))
    except Exception:
        datos["voces_tesis"] = None
    try:                              # hilos país↔evento↔activo↔voz↔predicción (C91): solo ids y rutas, sin tesis
        datos["enlaces"] = json.loads((CARPETA / "enlaces.json").read_text(encoding="utf-8"))
    except Exception:
        datos["enlaces"] = None
    try:                              # exposición soberana por banco (scripts/preparar_bancos_eba.py)
        datos["bancos"] = json.loads((CARPETA / "bancos-eba.json").read_text(encoding="utf-8"))
    except Exception:
        datos["bancos"] = None
    try:                              # noticias contrastadas (o dudosas): eventos/verificados.json; sin el archivo, todo lo que no sea fuente primaria queda «sin contrastar»
        datos["verificados"] = json.loads((RAIZ / "eventos" / "verificados.json").read_text(encoding="utf-8")).get("eventos", [])
    except Exception:
        datos["verificados"] = []
    for _p in sorted((RAIZ / "research" / "verificaciones").glob("*.json")):   # verificaciones de research/verificaciones/*.json: se suman; ausentes o inválidas se ignoran
        try:
            _ev = json.loads(_p.read_text(encoding="utf-8")).get("eventos", [])
            datos["verificados"] += [e for e in _ev if isinstance(e, dict)]
        except Exception:
            pass
    for clave, archivo in (("calificaciones", "calificaciones"), ("deuda_fmi", "deuda-fmi"), ("valoracion", "valoracion"), ("reservas", "reservas"), ("rwa_cadena_manual", "rwa-por-cadena-manual"), ("cbdc_blockchains", "cbdc-blockchains"), ("paises_fichas", "paises"), ("estabilidad", "estabilidad"), ("elecciones", "elecciones"), ("hitos_petroleo", "hitos_petroleo"), ("espana", "espana"), ("espana_presupuesto", "espana-presupuesto"), ("fertilizantes_agua", "fertilizantes-agua"), ("espana_recaudacion", "espana-recaudacion"), ("espana_pagos", "espana-pagos"), ("espana_leyes", "espana-leyes"), ("fichas_activos", "fichas-activos"), ("chips_manual", "chips-manual"), ("espana_contratacion", "espana-contratacion"), ("espana_subvenciones", "espana-subvenciones"),("espana_empresas", "espana-empresas"), ("espana_politica", "espana-politica"), ("espana_votaciones", "espana-votaciones"),("espana_empleados", "espana-empleados"), ("espana_mortalidad", "espana-mortalidad"), ("espana_judicial", "espana-judicial"), ("seguridad_eurostat", "seguridad-eurostat"),("precios_historico", "precios_historico"), ("indicadores_historia", "indicadores-historia"), ("mandatos", "mandatos"), ("precios_r00", "precios_r00"), ("cadenas", "cadenas"), ("usos", "usos"), ("cadenas_historial", "cadenas-historial"), ("cuantica_calendario", "cuantica-calendario"), ("escenarios_redes", "escenarios-redes"), ("cadenas_oferta", "cadenas-oferta"), ("cadenas_onchain", "cadenas-onchain"), ("mica_registro", "mica-registro"), ("eeuu_fiscal", "eeuu-fiscal"), ("ocde_bis", "ocde-bis"), ("etf_flujos", "etf-flujos"), ("espana_energia", "espana-energia-vivienda"), ("calendario_oficial", "calendario-oficial"), ("conflictos_gdelt", "conflictos-gdelt"), ("liquidez_manual", "liquidez-manual"), ("corredores_liquidez", "corredores-liquidez"), ("pais_corredores", "pais-corredores"), ("ley_eeuu", "ley-eeuu"), ("leyes_pais", "leyes-pais"), ("congreso_reuniones", "congreso-reuniones"), ("truth_trump", "truth-trump"), ("profundidad_multidivisa", "profundidad-multidivisa"), ("swift_liquidacion", "swift-liquidacion"), ("cadenas_validadores", "cadenas-validadores"), ("cadenas_incidentes", "cadenas-incidentes"), ("cadenas_gobernanza", "cadenas-gobernanza"), ("comparativa_liquidacion", "comparativa-liquidacion"), ("pruebas_bancos", "pruebas-bancos"), ("empresas_redes", "empresas-redes"), ("aporta_redes", "aporta-redes"), ("interconexion", "interconexion"), ("rendimientos", "rendimientos"), ("tokenizado", "tokenizado"), ("cadenas_pistas", "cadenas-pistas"), ("tokenizacion_instituciones", "tokenizacion-instituciones"), ("etf_13f", "etf-13f"), ("etf_13f_2t_edgar", "etf-13f-2T-edgar"), ("bolsas", "bolsas"), ("mercados", "mercados"), ("gestoras_13f", "gestoras-13f"), ("reservas_oficiales", "reservas-oficiales"), ("hitos_redes", "hitos-redes"), ("vigilante_paginas", "vigilante-paginas"), ("frescura", "frescura"), ("senales", "senales"), ("portada", "portada"), ("relaciones", "relaciones"), ("composicion", "composicion")):   # precios_historico: cierres diarios para «Ver reacción» de la línea de tiempo (scripts/actualizar_precios_historico.py)
        try:                          # tablas de los paneles de datos (solo lectura); sin el archivo, esa tabla no sale
            datos[clave] = json.loads((CARPETA / f"{archivo}.json").read_text(encoding="utf-8"))
        except Exception:
            datos[clave] = None
    for _p in (datos.get("vigilante_paginas") or {}).get("paginas", []):   # los fragmentos solo sirven para comparar: no van a la página
        _p.pop("fragmentos", None)
    try:                          # 21-nov C366: serie histórica de ETF (etf-historial.jsonl) en forma compacta: {ticker: [{f,a,n}]}, solo fecha, acciones y NAV
        _h = {}
        for _l in (CARPETA / "etf-historial.jsonl").read_text(encoding="utf-8").splitlines():
            if _l.strip():
                _r = json.loads(_l)
                _h.setdefault(_r["ticker"], []).append({"f": _r["fecha"], "a": _r.get("acciones"), "n": _r.get("nav"), "m": _r.get("tenencia_monedas"), "u": _r.get("aum_usd")})
        datos["etf_historial"] = {k: sorted(v, key=lambda x: x["f"]) for k, v in _h.items()}
    except Exception:
        datos["etf_historial"] = None
    try:                          # 7-dic: ETF de BTC, ETH, XRP y SOL comparados (scripts/construir_etf_comparativa.py, nivel S)
        datos["etf_comparativa"] = json.loads((CARPETA / "etf-comparativa.json").read_text(encoding="utf-8"))
    except Exception:
        datos["etf_comparativa"] = None
    try:                          # 22-nov C375: flujo neto diario de los ETF de XRP (explorador/etf-flujos-diarios.csv, SoSoValue, nivel S)
        _meta, _filas = {}, []
        for _l in (CARPETA / "etf-flujos-diarios.csv").read_text(encoding="utf-8").splitlines():
            if _l.startswith("#"):
                _k, _, _v = _l[1:].partition("=")
                _meta[_k] = _v
            elif _l.strip():
                _f, _fl, _ac = _l.split(",")
                _filas.append([_f, float(_fl), float(_ac)])
        datos["etf_flujos_diarios"] = {"fuente": _meta.get("fuente"), "nivel": _meta.get("nivel"), "leido": _meta.get("leido"), "filas": _filas}
    except Exception:
        datos["etf_flujos_diarios"] = None
    try:                          # 19-nov: bloques de indicadores-manual.json (zona euro, UE-27, potencias, BRICS, agregados FMI, monedas) para Países › Comparar países
        datos["indicadores_bloques"] = json.loads((CARPETA / "indicadores-manual.json").read_text(encoding="utf-8")).get("_bloques")
    except Exception:
        datos["indicadores_bloques"] = None
    _mi = datos.get("mica_registro")      # C289: el registro MiCA pesa ~160 KB; se embebe solo el resumen y las entidades españolas
    if isinstance(_mi, dict):
        _mi["casp_es"] = [e for e in _mi.pop("casp_entidades", []) if e.get("pais") == "ES"]
        _mi.pop("no_conformes_entidades", None)
    try:                          # 17-nov: macro, energía, vivienda, pensiones e investigaciones de España (solo lectura, forma común)
        import sys as _sys
        _sys.path.insert(0, str(RAIZ / "scripts"))
        import espana_cifras
        datos["espana_cifras"] = espana_cifras.construir(CARPETA)
    except Exception:
        datos["espana_cifras"] = None
    datos["biblioteca"] = rel.get("_totales", {})
    hoy = date.today().isoformat()
    datos["calendario"] = {"hoy": hoy, "temas": TEMAS, "eventos": _calendario(hoy, _version()), "pasados": _pasados(hoy, datos.get("movimientos", []))}
    datos["novedades"] = _novedades(hoy)
    if aparte is not None:        # carga partida (solo la Órbita publicada): los datos grandes salen a docs/orbita/datos/
        datos["_aparte"] = {}
        for grupo, claves in PARTES.items():
            t = json.dumps({k: datos.pop(k, None) for k in claves}, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
            aparte[grupo] = t
            datos["_aparte"][grupo] = {"v": hashlib.sha1(t.encode("utf-8")).hexdigest()[:10]}
    # Dentro de <script type="application/json"> hay que evitar que el texto cierre la etiqueta
    texto = json.dumps(datos, ensure_ascii=False, allow_nan=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--")
    _vt = (CARPETA / "vistas.html").read_text(encoding="utf-8")
    try:    # fotos concretas por noticia (img/n/indice.json) incrustadas: así están antes de pintar
        _ix = CARPETA.parent / "docs" / "orbita" / "img" / "n" / "indice.json"
        if _ix.exists():
            _vt = _vt.replace("LOCN=[],IMGB=", "LOCN=" + json.dumps(json.loads(_ix.read_text(encoding="utf-8")), ensure_ascii=False) + ",IMGB=", 1)
    except Exception:
        pass
    if publico or os.environ.get("ORBITA_MEZCLA") == "1":    # estilo nuevo: publicado desde el 29-dic-2026
        import runpy
        plantilla, _vt = runpy.run_path(str(CARPETA / "mezcla" / "montar.py"))["montar"](plantilla, _vt)
    vistas = json.dumps(_vt, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
    return plantilla.replace("__VISTAS__", vistas).replace("__DATOS__", texto)


def mostrar(conceptos=None):
    # El mapa ocupa todo el ancho de la página (sin los márgenes de Streamlit)
    # Fondo de toda la página igual que el del mapa (el mapa es transparente), para que se vea como una sola pantalla
    st.markdown("<style>.block-container{max-width:100% !important;padding-left:0 !important;padding-right:0 !important;"
                "padding-top:0 !important;padding-bottom:0 !important}"
                # el marco del mapa llena toda la altura de la ventana (sin franja inferior)
                "[data-testid='stElementContainer'][height='860px']{position:fixed !important;inset:0 !important;height:auto !important;"
                "min-height:0 !important;width:100% !important}"
                "[data-testid='stElementContainer'][height='860px'] iframe{height:100% !important;display:block}"
                "[data-testid='stMainBlockContainer'] [data-testid='stVerticalBlock']{gap:0 !important}"
                # en el Explorador no hay barra inferior: Seguimiento y Privado se abren desde el menú «Apartados»
                ".stApp:has(.modo-barra) .st-key-seccion{display:none !important}"
                "html,body,.stApp,[data-testid='stAppViewContainer'],[data-testid='stMain']{background:"
                "radial-gradient(ellipse 55% 38% at 14% 12%,rgba(99,102,241,.22),transparent 70%),"
                "radial-gradient(ellipse 45% 34% at 92% 30%,rgba(190,70,130,.15),transparent 70%),"
                "radial-gradient(ellipse 45% 30% at 72% 4%,rgba(34,160,190,.13),transparent 70%),"
                "radial-gradient(ellipse 80% 60% at 50% 32%,#0b1230 0%,#050816 85%) fixed !important}"
                "[data-testid='stHeader']{display:none !important}"
                "html,body,.stApp,[data-testid='stAppViewContainer'],[data-testid='stMain']{overflow:hidden !important}"
                "[data-testid='stPopover']{position:fixed !important;right:14px;bottom:84px;z-index:1000;width:auto !important}"
                "[data-testid='stPopover'] button{padding:4px 10px !important;min-height:0 !important;font-size:.78rem !important;opacity:.85}"
                "[data-testid='stPopoverBody'] .st-key-grupo_menu_cerebro div[role='radiogroup']{display:flex !important;flex-direction:column !important;gap:2px !important}"
                "[data-testid='stPopoverBody'] .st-key-grupo_menu_cerebro label[data-testid='stRadioOption']{min-height:0 !important;height:auto !important;padding:4px 10px !important;flex-direction:row !important;text-align:left !important}"
                "[data-testid='stPopoverBody'] .st-key-grupo_menu_cerebro label p{font-size:.9rem !important}"
                "[data-testid='stPopoverBody'] .st-key-grupo_menu_cerebro label p::first-line{font-size:.9rem !important}"
                "*{scrollbar-width:thin;scrollbar-color:rgba(226,232,240,.22) transparent}"
                "*::-webkit-scrollbar{width:3px;height:3px}*::-webkit-scrollbar-track{background:transparent}"
                "*::-webkit-scrollbar-thumb{background:rgba(226,232,240,.22);border-radius:2px}*::-webkit-scrollbar-thumb:hover{background:rgba(241,213,138,.7)}</style>", unsafe_allow_html=True)
    try:
        html = _html(conceptos)
    except Exception as e:
        st.error(f"No se pudo cargar el explorador ({type(e).__name__}).")
        return
    components.html(html, height=860, scrolling=False)
