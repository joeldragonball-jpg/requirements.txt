"""Comprueba tres fallos de datos de la Órbita vistos el 26-dic-2026, sin red ni escritura:
1. velas que solo traen el cierre (apertura, máximo y mínimo a 0 en Yahoo): ni se guardan a 0 ni aplastan el gráfico;
2. mapa de Empresas: el cambio lleva el plazo o la fecha reales, nunca «hoy» sobre un dato de 5 días o de otra fecha;
3. ilustración «tipo oficial»: solo si el porcentaje es el tipo de interés del banco que se nombra.
El JavaScript se saca de explorador/vistas.html y se ejecuta con Node, así que se prueba el código real.

Uso:  python scripts/prueba_datos_orbita.py [otro vistas.html]      (sale con 1 si algo falla)
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import leer_velas  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
fallos = []


def ok(nombre, cumple, detalle=""):
    print(("bien   " if cumple else "FALLO  ") + nombre + ("" if cumple else f" -> {detalle}"))
    if not cumple:
        fallos.append(nombre)


# ---------- 1. lector de velas, con la respuesta de Yahoo del 24-dic-2026 ----------
def respuesta(barras, desfase=3600):
    """barras: [(epoch, o, h, l, c, v)] -> objeto con la forma de urlopen()"""
    cols = list(zip(*barras))
    cuerpo = json.dumps({"chart": {"result": [{
        "meta": {"gmtoffset": desfase, "currency": "EUR", "fullExchangeName": "Zurich"}, "timestamp": cols[0],
        "indicators": {"quote": [dict(zip(("open", "high", "low", "close", "volume"), cols[1:]))]}}]}}).encode()

    class R:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return cuerpo
    return lambda *a, **k: R()


D23, D24 = 1798012800, 1798131600       # 23-dic 08:00 UTC y 24-dic 17:00 UTC de 2026
original = leer_velas.urllib.request.urlopen
try:
    leer_velas.urllib.request.urlopen = respuesta([(D23, 6187.53, 6261.96, 6187.53, 6241.5, 12924300), (D24, 0, 0, 0, 6257.19, 0)])
    f = leer_velas.velas("^STOXX50E", "2y", "1d")[0]
    ok("velas: ninguna apertura, máximo o mínimo a 0", all(0 not in x[1:4] for x in f), f)
    ok("velas: el cierre del 24-dic se conserva sin inventar el resto", f[-1] == ["2026-12-24", None, None, None, 6257.19, 0], f[-1])
    h = leer_velas.horarias("^STOXX50E")[1]
    ok("velas de 1 hora: se descarta la que no trae precios", len(h) == 1, h)
    leer_velas.urllib.request.urlopen = respuesta([(D24, 0, 14.82, 14.82, 14.82, 0)])
    f = leer_velas.velas("^VIX", "10y", "1wk")[0]
    ok("velas: con solo la apertura a 0 (VIX) también cuenta como solo cierre", f[-1][1:5] == [None, None, None, 14.82], f)
    leer_velas.urllib.request.urlopen = respuesta([(D23, 17.73, 18.26, -40.32, 16.94, 5)])
    f = leer_velas.velas("CL=F", "10y", "1wk")[0]
    ok("velas: el mínimo negativo real del WTI (abril de 2020) se respeta", f[-1][3] == -40.32, f)
    leer_velas.urllib.request.urlopen = respuesta([(D23, 1, 2, 1, 2, 5), (D23 + 60, 0, 0, 0, 2, 0)])
    f = leer_velas.velas("X", "10y", "1wk")[0]
    ok("velas: un «solo cierre» no pisa la vela completa de la misma fecha", f == [["2026-12-23", 1, 2, 1, 2, 5]], f)
finally:
    leer_velas.urllib.request.urlopen = original


# ---------- 2 y 3. JavaScript de la página ----------
vistas = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "explorador" / "vistas.html"
JS = r"""
const fs=require('fs'),lin=fs.readFileSync(process.argv[2],'utf8').split(/\r?\n/);
/* bloque que empieza por «ini»: hasta que cuadran las llaves (sirve para estas funciones, sin llaves sueltas en textos) */
const saca=ini=>{const i=lin.findIndex(l=>l.startsWith(ini));if(i<0)return '';let n=0,o='';for(let j=i;j<lin.length;j++){o+=lin[j]+'\n';for(const c of lin[j].replace(/\/(?![*\/])(?:\\.|\[(?:\\.|[^\]])*\]|[^\/\\\n])+\//g,''))n+=c==='{'?1:c==='}'?-1:0;if(n<=0)return o}return ''};
const R={};
const D={bancos:JSON.parse(fs.readFileSync(process.argv[3],'utf8')).bancos};
const pon=(k,f)=>{try{R[k]=f()}catch(e){R[k]='ERROR '+e.message}};
/* velas ya guardadas con ceros */
pon('velas',()=>{let resp;const fetch=()=>Promise.resolve({ok:true,json:()=>JSON.parse(resp)});
  const pide=new Function('fetch',saca('function velasLimpias(')+saca('function velaPide(')+'return velaPide')(fetch);
  resp=fs.readFileSync(process.argv[4],'utf8');return pide('x.json')});
/* mapa de Empresas */
pon('mapa',()=>{const f=new Function(saca('function movMapa(')+'return movMapa')();
  const P={'1 día':{hasta:'2026-12-16'},'5 días':{hasta:'2026-12-16'}},d=[['2026-12-23',1,1,1,100,0],['2026-12-24',1,1,1,101,0]];
  return {msft:f({'5 días':-7.77},P),nvda:f({'1 día':3.41,'5 días':-7.18},P),velas:f({'5 días':-7.77},P,d),nada:f({},P)}});
/* tipos de interés */
pon('tipos',()=>{const c=new Function('BCE','collage','el','LOCN','LOCT','IMGB','entidadDe','isoDe',
    lin.find(l=>l.startsWith('const BANCOS_RX='))+'\n'+lin.find(l=>l.startsWith('const ACT_RX='))+'\n'+saca('function colMercado(')+saca('function colMacro(')+saca('function tipoEnTexto(')+saca('function colTipos(')+saca('function bannerEntidad(')+'return bannerEntidad')
    (D,o=>o,()=>({}),[],{},'',()=>null,t=>/Jap/.test(t)?'jp':/EE\. UU|Fed/.test(t)?'us':'eu');
  return JSON.parse(fs.readFileSync(0,'utf8')).map(t=>{const r=c(t,110);return r&&r.cifra?r.cifra.v+' | '+r.cifra.l+' | '+r.cifra.dir:null})});
Promise.all(Object.entries(R).map(async([k,v])=>[k,await Promise.resolve(v).catch(e=>'ERROR '+e.message)])).then(x=>console.log(JSON.stringify(Object.fromEntries(x))));
"""
TIPOS = [   # (texto real de la Órbita, ilustración esperada)
    ("En Kraken: bitcoin a unos 48.337 $, XRP a 0,744 $. Frente a las 7:02, bitcoin baja un 0,7 %, XRP un 1,7 % y XLM un 3 %.", "0,7 % | Bitcoin · baja | -1"),
    ("El BCE sube los tipos al 2,75 % por tercera vez este año.", "2,75 % | Banco Central Europeo / Eurosistema · tipo oficial | 1"),
    ("El Banco de Japón sube tipos al 1,5 %, máximo en 31 años.", "1,5 % | Banco de Japón · tipo oficial | 1"),
    ("El Banco de Japón sube su tipo de referencia a un día de alrededor del 1,25 % a alrededor del 1,5 %, en vigor el 21-dic, por 7 votos a 2.", "1,5 % | Banco de Japón · tipo oficial | 1"),
    ("El Banco de Inglaterra mantiene el tipo oficial en el 4 % por 5 votos a 4 (cuatro querían subir al 4,25 %). IPC británico de noviembre: 3,6 %.", "4 % | Banco de Inglaterra · tipo oficial | 0"),
    ("El FOMC mantiene el tipo en 3,75–4,00 % (votación 10-2). Que suba el tipo es expectativa de mercado.", "3,75–4,00 % | Reserva Federal (Fed) · tipo oficial | 0"),
    ("El banco central de Australia (RBA) publica las actas de su reunión del 7 y 8 de diciembre, en la que mantuvo el tipo en el 4,85 % por unanimidad.", "4,85 % | Banco de la Reserva de Australia (RBA) · tipo oficial | 0"),
    ("El BCE sube 25 puntos básicos sus tres tipos de interés oficiales por la «perturbación energética». Proyecciones: inflación media del 3,1 % en 2026.", "25 puntos básicos | Banco Central Europeo / Eurosistema · variación | 1"),
    ("El paro de Japón sube al 2,5 % en noviembre, la primera subida en tres meses. En claro: otro dato que mira el Banco de Japón para decidir si sube tipos.", "2,5 % | Paro · Japón | 1"),
    ("Los precios que se cobran las empresas japonesas por sus servicios suben un 3,7 % en un año, según el Banco de Japón. En claro: es una pista de la inflación y de los tipos.", None),
    ("El indicador de salarios del BCE apunta a una subida salarial del 2,7 % en 2027. En claro: pesa en la decisión de tipos.", None),
    ("Trump pide bajar tipos, pero el mercado da más del 90 % a una subida de la Fed en diciembre.", None),
    ("La Fed se prepara para subir tipos mañana por encima del 4 %.", None),
    ("El mercado espera que la Fed suba el tipo al 4,25 % en enero.", None),
    ("El Banco de Inglaterra sube tipos y avisa de una inflación cercana al 5 %.", None),
    ("Fija el tipo base en 4,25 % con efecto inmediato, tras la subida de 25 pb de la Fed del 16-sep.", None),
    ("Fed (3,75–4,00 %), BCE (2,50 %) y BoJ (1,25 %) han subido tipos a la vez; el BoJ promete seguir.", None),
    ("Sube el interés de la deuda europea: el bono alemán a 10 años está en el 3,23 %. El mercado espera que el BCE, que subió tipos, no los toque.", None),
    ("El Banco de Noruega sigue a la Fed y sube el tipo al 4,5 %.", None),
    ("La Fed recorta los tipos y el dólar cae frente a un tipo de cambio del 5 %.", None),
]
node = shutil.which("node")
if not node:
    ok("hay Node para probar la página", False, "no está instalado")
else:
    viejo = {"d": [["2026-12-23", 6187.53, 6261.96, 6187.53, 6241.5, 9], ["2026-12-24", 0.0, 0.0, 0.0, 6257.19, 0]],
             "w": [["2026-12-21", 17.74, 18.22, 14.69, 14.82, 0], ["2026-12-24", 0.0, 14.82, 14.82, 14.82, 0]],
             "mes": [["2026-12-01", 1.0, 2.0, 1.0, 2.0, 0], ["2026-12-24", None, None, None, 2.0, 0]]}
    import tempfile
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "p.cjs").write_text(JS, encoding="utf-8")
        (Path(t) / "v.json").write_text(json.dumps(viejo), encoding="utf-8")
        p = subprocess.run([node, str(Path(t) / "p.cjs"), str(vistas), str(RAIZ / "explorador" / "bancos-centrales.json"), str(Path(t) / "v.json")],
                           input=json.dumps([x[0] for x in TIPOS]), capture_output=True, encoding="utf-8")
    if p.returncode or not p.stdout.strip():
        ok("el JavaScript de la página se ejecuta", False, p.stderr[-400:])
    else:
        r = json.loads(p.stdout)
        v = r["velas"]
        for k, cierre in (("d", 6257.19), ("w", 14.82), ("mes", 2.0)):
            fila = v[k][-1] if isinstance(v, dict) else v
            ok(f"visor: vela de solo cierre ya guardada ({k}) se dibuja como una raya en el cierre", isinstance(fila, list) and fila[1:5] == [cierre] * 4, fila)
        m = r["mapa"] if isinstance(r["mapa"], dict) else {}
        ok("mapa: Microsoft con solo 5 días no dice «hoy»", m.get("msft") == {"v": -7.77, "et": "% en 5 días (al 16-12)"}, r["mapa"])
        ok("mapa: el cambio de 1 día lleva su fecha", m.get("nvda") == {"v": 3.41, "et": "% el 16-12"}, r["mapa"])
        ok("mapa: con velas manda la última sesión", (m.get("velas") or {}).get("et") == "% el 24-12" and abs(m["velas"]["v"] - 1) < 1e-9, r["mapa"])
        ok("mapa: sin datos no inventa", "nada" in m and m["nada"] is None, r["mapa"])
        fuente = vistas.read_text(encoding="utf-8")
        ok("mapa: ya no se rotula «% hoy» a mano", not re.search(r"num\(v,1\)\+' % hoy'", fuente), "sigue el rótulo fijo")
        for (texto, espera), sale in zip(TIPOS, r["tipos"] if isinstance(r["tipos"], list) else [r["tipos"]] * len(TIPOS)):
            ok("tipos: " + texto[:70] + "…", sale == espera, f"sale {sale!r}, se esperaba {espera!r}")

print(f"\n{len(fallos)} fallos" if fallos else "\nTodo bien")
sys.exit(1 if fallos else 0)
