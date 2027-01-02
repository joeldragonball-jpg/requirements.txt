"""Órbita para la tablet (C141): genera docs/orbita/index.html, el Explorador completo (Resumen, Capas, Línea de tiempo,
Calendario, Matriz, Noticias, Voces, Países, España y Paneles) como página suelta, sin Streamlit, sin IA y sin claves.
Usa el mismo código que la pestaña «Cerebro» del PC (explorador.py) pero en modo público: NO incluye nada de privado/
(ni el contraste ni el cruce con la tesis). Uso: python scripts/construir_orbita.py"""
import json
import sys
import types
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

# explorador.py importa Streamlit solo para la pestaña del PC; aquí se sustituye por un módulo vacío (cache_data = no hace nada)
st = types.ModuleType("streamlit")
st.cache_data = lambda *a, **k: (a[0] if a and callable(a[0]) else (lambda f: f))
comp = types.ModuleType("streamlit.components")
comp_v1 = types.ModuleType("streamlit.components.v1")
sys.modules.update({"streamlit": st, "streamlit.components": comp, "streamlit.components.v1": comp_v1})
st.components = comp
comp.v1 = comp_v1

import explorador  # noqa: E402

SALIDA = RAIZ / "docs" / "orbita"
CABECERA = ('<meta name="theme-color" content="#050816"><meta name="mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Órbita">'
            '<title>Órbita · Tablero de inteligencia</title><link rel="manifest" href="manifest.webmanifest">'
            '<link rel="icon" type="image/png" href="../assets/orbita.png"><link rel="apple-touch-icon" href="../assets/icono-180.png">'
            '<style>html,body{background:#050816;margin:0;min-height:100%}</style>')


def sincronizar_manuales():
    """C161: copia la clave _actualizado de los JSON manuales a datos.json (clave «manuales») para el semáforo de frescura."""
    ruta = RAIZ / "explorador" / "datos.json"
    crudo = ruta.read_bytes().decode("utf-8")
    datos = json.loads(crudo)
    man = datos.setdefault("manuales", {"_nota": "Fecha de comprobación de los JSON manuales."})
    for clave, archivo in (("indicadores", "indicadores-manual.json"), ("liquidez", "liquidez-manual.json")):
        try:
            man[clave] = json.loads((RAIZ / "explorador" / archivo).read_text(encoding="utf-8")).get("_actualizado")
        except Exception:
            man[clave] = None
    nuevo = json.dumps(datos, ensure_ascii=False, indent=2).replace("\n", "\r\n")
    if nuevo != crudo:
        ruta.write_bytes(nuevo.encode("utf-8"))

    # 1-dic: el bloque manual de liquidez que lleva paneles.json puede estar desfasado; se copia siempre el de liquidez-manual.json (fuente viva)
    try:
        rp = RAIZ / "explorador" / "paneles.json"
        cp = rp.read_bytes().decode("utf-8")
        pan = json.loads(cp)
        if isinstance(pan.get("liquidez"), dict):
            sys.path.insert(0, str(RAIZ / "scripts"))
            import liquidez_comun
            nueva = liquidez_comun.marcar(pan["liquidez"])
            if nueva != pan["liquidez"]:
                pan["liquidez"] = nueva
                sep = "\r\n" if "\r\n" in cp else "\n"
                rp.write_bytes(json.dumps(pan, ensure_ascii=False, indent=2).replace("\n", sep).encode("utf-8"))
    except Exception:
        pass


def main():
    try:    # C366: añade el último punto de cada ETF a explorador/etf-historial.jsonl (sin IA, idempotente)
        sys.path.insert(0, str(RAIZ / "scripts"))
        import etf_historial
        _argv = sys.argv; sys.argv = [_argv[0]]
        try:
            etf_historial.main()
        finally:
            sys.argv = _argv
    except Exception as e:
        print("aviso: etf_historial no se actualizó:", e)
    sincronizar_manuales()
    partes = {}
    html = explorador._html(None, publico=True, aparte=partes)
    todo = html + "".join(partes.values())      # los controles de privacidad miran también los ficheros aparte
    if "privado" in todo.lower() and "contraste-tesis" in todo.lower():
        sys.exit("La página pública menciona archivos de privado/: no se escribe.")
    # C205: además, ninguna conclusión de la tesis privada (huellas de privado/) puede acabar en la página pública
    sys.path.insert(0, str(RAIZ / "scripts"))
    import huellas_privado
    if huellas_privado.buscar(todo):
        sys.exit("La página pública contiene texto de la tesis privada (privado/): no se escribe.")
    import hashlib
    build = hashlib.sha1(html.encode("utf-8")).hexdigest()[:10]
    # Autoactualización (tablet instalada como app): si hay una versión nueva publicada, recarga sola una vez. Sin claves ni datos privados.
    # 26-dic: se mira version.txt (10 letras); antes se descargaba la página entera (2,8 MB) al abrir, al volver y cada 10 min
    auto = ('<meta name="orbita-build" content="%s"><script>(function(){var B="%s",u=0;function k(){var n=Date.now();if(n-u<60000)return;u=n;'
            'fetch("version.txt?v="+n,{cache:"no-store"}).then(function(r){return r.ok?r.text():""}).then(function(t){t=t.trim();'
            'if(/^[0-9a-f]{10}$/.test(t)&&t!==B&&!sessionStorage.getItem("orbita-rec-"+t)){sessionStorage.setItem("orbita-rec-"+t,"1");location.reload()}}).catch(function(){})}'
            'k();document.addEventListener("visibilitychange",function(){if(!document.hidden)k()});setInterval(k,600000)})()</script>') % (build, build)
    html = html.replace("<head>", "<head>" + auto + CABECERA, 1)
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / "datos").mkdir(exist_ok=True)
    for grupo, texto in partes.items():     # antes que la página, para que nunca apunte a un fichero que falta
        (SALIDA / "datos" / f"{grupo}.json").write_text(texto, encoding="utf-8", newline="\n")
    (SALIDA / "index.html").write_text(html, encoding="utf-8")
    (SALIDA / "version.txt").write_text(build + "\n", encoding="utf-8", newline="\n")
    (SALIDA / "manifest.webmanifest").write_text(
        '{"name":"Órbita · Tablero de inteligencia","short_name":"Órbita","start_url":"./","scope":"./","display":"standalone",'
        '"background_color":"#050816","theme_color":"#050816","icons":[{"src":"../assets/orbita.png","sizes":"256x256","type":"image/png"}]}',
        encoding="utf-8")
    print(f"docs/orbita/index.html: {len(html) // 1024} KB (versión pública, sin privado/) + {sum(map(len, partes.values())) // 1024} KB en datos/")


if __name__ == "__main__":
    main()
