"""Velas OHLCV para los gráficos de la Órbita: diarias (2 años), semanales (10 años) y mensuales (20 años) en docs/orbita/velas/. Sin IA y sin claves.

Símbolos: watchlist.toml, índices de bolsas.json, activos de actualizar_precios_historico.py, valoración sectorial y OPV recientes.
Fuente: Yahoo Finance, chart API v8 (agregador, NO oficial) -> nivel [S]. Precios ajustados por splits, no por dividendos.
Cada archivo se carga solo al abrir su gráfico, así la página no engorda. Si un símbolo falla se conserva el archivo anterior.

Uso:  python scripts/leer_velas.py                     (diarias, semanales y mensuales -> docs/orbita/velas/)
      python scripts/leer_velas.py --hoy CARPETA       (velas de 1 hora de los últimos 5 días -> CARPETA/velas_hoy.json;
                                                        lo lanza precios.yml cada hora y va a la rama «datos»)
"""
import json
import re
import sys
import time
import tomllib
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "docs" / "orbita" / "velas"
URL = "https://query1.finance.yahoo.com/v8/finance/chart/{s}?range={r}&interval={i}"


def _json(ruta):
    try:
        return json.loads((RAIZ / ruta).read_text(encoding="utf-8"))
    except Exception:
        return {}


def simbolos():
    """{símbolo de Yahoo: {nombre, grupo, alias}} sin repetidos; el primero que aparece manda el nombre y el grupo."""
    out = {}

    def add(s, nombre, grupo, alias=None):
        if not s or not re.fullmatch(r"[A-Za-z0-9^=.\-]{1,24}", s):
            return
        e = out.setdefault(s, {"n": nombre or s, "g": grupo, "a": []})
        if alias and alias != s and alias not in e["a"]:
            e["a"].append(alias)

    with open(RAIZ / "watchlist.toml", "rb") as fh:
        for v in tomllib.load(fh).get("valores", []):
            add(v.get("yahoo"), v.get("nombre"), "Seguimiento", v.get("ticker"))
    sys.path.insert(0, str(RAIZ / "scripts"))
    from actualizar_precios_historico import ACTIVOS, GRUPOS
    for s, (nombre, grupo, *_) in ACTIVOS.items():
        add(s, nombre, GRUPOS.get(grupo, grupo), s[:-4] if s.endswith("-USD") else None)
    b = _json("explorador/bolsas.json")
    for x in b.get("indices", []):
        add(x.get("simbolo"), x.get("nombre"), "Índices")
    for x in _json("explorador/valoracion.json").get("filas", []):
        add(x.get("ticker"), x.get("empresa"), "Valoración sectorial")
    for x in (b.get("ipos") or {}).get("recientes", []):
        add(x.get("ticker"), x.get("empresa"), "OPV recientes")
    # mayores pesos de los índices de referencia (explorador/composicion.json, scripts/leer_composicion.py) para repartir cada caída entre empresas
    # los fondos que salen en «Las mayores de cada índice» (ORD en explorador/vistas.html)
    TABLA = "SPY QQQ FEZ EWJ EWY EWG EWU EWQ EWP EWH EWT INDY DIA IWM SOXX".split()
    for clave, f in (_json("explorador/composicion.json").get("fondos") or {}).items():
        add(f.get("indice"), f.get("nombre"), "Índices con pesos")
        for t in f.get("top", [])[:20 if clave in TABLA else f.get("n_atrib", 20)]:   # en los fondos de la tabla, las 20 con gráfico
            add(t.get("y"), t.get("n"), "Mayores pesos de índices")
    # contexto macro y de cripto que se cruza con las noticias (yen y carry, bonos, cobre, Strategy, ETF de bitcoin)
    for s, n in (("MSTR", "Strategy (MicroStrategy)"), ("IBIT", "iShares Bitcoin Trust ETF"), ("USDJPY=X", "Dólar/yen (USD/JPY)"),
                 ("EURUSD=X", "Euro/dólar (EUR/USD)"), ("^FVX", "Bono 5 años EE. UU."), ("HG=F", "Cobre (futuro)")):
        add(s, n, "Macro y contexto")
    return out


def vela(marca, o, h, l, c, v):
    """Fila [marca, apertura, máximo, mínimo, cierre, volumen], o None si no hay vela.
    Yahoo a veces solo tiene el cierre y pone a 0 lo demás (26-dic: Euro Stoxx 50 y Stoxx 600 del 24-12, dos días después seguía igual; en el
    VIX solo la apertura). Se guarda el cierre y se deja null lo que falta: 0 aplastaba el gráfico y repetir el cierre sería inventar.
    Solo cuenta el 0 exacto: el WTI tuvo un mínimo negativo real en abril de 2020."""
    if None in (o, h, l, c) or c == 0:
        return None
    red = lambda x: round(float(x), 6 if x < 10 else 4 if x < 1000 else 2)
    if 0 in (o, h, l):
        return [marca, None, None, None, red(c), int(v or 0)]
    return [marca, red(o), red(h), red(l), red(c), int(v or 0)]


def velas(simbolo, rango, intervalo):
    peticion = urllib.request.Request(URL.format(s=urllib.parse.quote(simbolo, safe=""), r=rango, i=intervalo),
                                      headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=40) as r:
        d = json.loads(r.read().decode("utf-8", errors="replace"))["chart"]["result"][0]
    desfase = max(int(d["meta"].get("gmtoffset") or 0), 0)
    q = d["indicators"]["quote"][0]
    filas = {}
    # 23-dic: Yahoo deja a veces la última barra diaria SIN cierre (NVDA el 22-12) y el gráfico perdía «ayer».
    # Si es la misma sesión que la cotización de mercado, se usa esa cotización como cierre (igual que yahoo_diario.py).
    cierres = list(q["close"])
    precio, hora = d["meta"].get("regularMarketPrice"), d["meta"].get("regularMarketTime")
    sellos = d.get("timestamp") or []
    dia = lambda t: datetime.fromtimestamp(t + desfase, timezone.utc).date()
    if intervalo == "1d" and sellos and cierres and cierres[-1] is None and precio and hora and dia(hora) == dia(sellos[-1]):
        cierres[-1] = precio
    for t, o, h, l, c, v in zip(sellos, q["open"], q["high"], q["low"], cierres, q["volume"]):
        fecha = datetime.fromtimestamp(t + desfase, timezone.utc).date().isoformat()
        f = vela(fecha, o, h, l, c, v)
        if f and (f[1] is not None or fecha not in filas):      # un «solo cierre» no pisa la vela completa de la misma fecha
            filas[fecha] = f
    return [filas[f] for f in sorted(filas)], d["meta"].get("currency") or "", d["meta"].get("fullExchangeName") or ""


def texto(cab, diarias, semanales, mensuales):
    """Una vela por línea: así git guarda solo lo que cambia cada día."""
    lista = lambda f: "[\n" + ",\n".join(json.dumps(x, separators=(",", ":")) for x in f) + "\n]"
    return json.dumps(cab, ensure_ascii=False)[:-1] + ',\n"d":' + lista(diarias) + ',\n"w":' + lista(semanales) + ',\n"mes":' + lista(mensuales) + "}\n"


# 23-dic (Joel): «ayer y hoy» hora a hora. Solo los grupos que se miran a diario; el resto usa la vela diaria.
GRUPOS_HOY = ("Seguimiento", "Cripto", "Índices", "Índices con pesos", "Macro y mercados", "Macro y contexto",
              "Bolsas asiáticas", "Bolsas europeas", "Petróleo y energía", "Stablecoins")
SUELTOS_HOY = ("NVDA", "AMD", "AVGO", "TSM", "AAPL", "MSFT", "GOOGL", "AMZN", "META", "TSLA", "MSTR", "COIN")


def horarias(simbolo):
    """Velas de 1 hora de los últimos 5 días con sesión: (desfase de la bolsa en segundos, [[epoch, o, h, l, c, v], ...])."""
    peticion = urllib.request.Request(URL.format(s=urllib.parse.quote(simbolo, safe=""), r="5d", i="60m"),
                                      headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=20) as r:
        d = json.loads(r.read().decode("utf-8", errors="replace"))["chart"]["result"][0]
    q = d["indicators"]["quote"][0]
    filas = [vela(int(t), o, h, l, c, v)
             for t, o, h, l, c, v in zip(d.get("timestamp") or [], q["open"], q["high"], q["low"], q["close"], q["volume"])]
    return int(d["meta"].get("gmtoffset") or 0), [f for f in filas if f and f[1] is not None]     # por horas, la que solo trae cierre no aporta


def hoy(carpeta):
    trozos, fallos, leidos = [], 0, 0
    try:        # lo leído la vez anterior: se conserva para los símbolos que fallen ahora
        previo = json.loads((Path(carpeta) / "velas_hoy.json").read_text(encoding="utf-8"))["s"]
    except Exception:
        previo = {}

    def linea(s, desfase, filas):
        lineas = ",\n".join(json.dumps(x, separators=(",", ":")) for x in filas)
        return f'{json.dumps(s)}:{{"off":{desfase},"h":[\n{lineas}\n]}}'
    for s, info in simbolos().items():
        if info["g"] not in GRUPOS_HOY and s not in SUELTOS_HOY:
            continue
        try:
            desfase, filas = horarias(s)
            if not filas:
                raise ValueError("sin velas")
            trozos.append(linea(s, desfase, filas))
            leidos += 1
        except Exception:
            fallos += 1
            if s in previo:
                trozos.append(linea(s, previo[s]["off"], previo[s]["h"]))
        time.sleep(0.2)
    print(f"velas de 1 hora: {leidos} leídos, {len(trozos)} en el archivo, {fallos} fallos")
    if leidos:      # si la fuente no responde se deja el archivo anterior
        cab = {"leido": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "fuente": "Yahoo Finance (agregador, no oficial)", "nivel": "S"}
        destino = Path(carpeta)
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "velas_hoy.json").write_text(json.dumps(cab, ensure_ascii=False)[:-1] + ',\n"s":{\n' + ",\n".join(trozos) + "\n}}\n",
                                                encoding="utf-8", newline="\n")
    return 0


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    indice, fallos = {}, []
    previo = _json("docs/orbita/velas/index.json").get("simbolos", {})
    for s, info in simbolos().items():
        # ojo: GitHub Pages (Jekyll) NO publica archivos que empiezan por «_» o «.», y los índices empiezan por «^»
        fichero = re.sub(r"[^A-Za-z0-9.\-]", "_", re.sub(r"^\^", "idx-", s)) + ".json"
        try:
            diarias, moneda, bolsa = velas(s, "2y", "1d")
            semanales = velas(s, "10y", "1wk")[0]
            try:
                mensuales = velas(s, "20y", "1mo")[0]
            except Exception:
                mensuales = []
            if len(diarias) < 5:
                raise ValueError(f"solo {len(diarias)} velas")
            (SALIDA / fichero).write_text(texto({"s": s, "n": info["n"], "m": moneda, "x": bolsa}, diarias, semanales, mensuales), encoding="utf-8", newline="\n")
            indice[s] = {**info, "f": fichero, "u": diarias[-1][0], "x": bolsa}
        except Exception as e:
            fallos.append(f"{s}: {type(e).__name__} {str(e)[:60]}")
            if s in previo and (SALIDA / previo[s]["f"]).exists():
                indice[s] = previo[s]
        time.sleep(0.4)
    fichas = RAIZ / "explorador" / "empresas-descripciones.json"   # «qué hace cada empresa», bajo su gráfico
    if fichas.exists():
        (SALIDA / "descripciones.json").write_text(fichas.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    (SALIDA / "index.json").write_text(json.dumps(
        {"leido": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "fuente": "Yahoo Finance (agregador, no oficial)", "nivel": "S",
         "simbolos": indice, "fallos": fallos}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(f"velas: {len(indice)} símbolos, {len(fallos)} fallos")
    for f in fallos:
        print("  fallo", f)
    return 1 if fallos and not indice else 0


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--hoy":
        sys.exit(hoy(sys.argv[2]))
    sys.exit(main())
