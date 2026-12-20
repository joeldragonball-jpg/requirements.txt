"""Mide tus sesiones de Claude (transcripciones locales, solo contadores; sin textos de conversaciones) y sube
docs/sala/sesiones.json al repo con la API de GitHub vía «gh» (no toca tu carpeta de trabajo ni tus cambios).
Al cambiar ese archivo, el workflow «sala.yml» reconstruye la página. Lo lanza una tarea de Windows cada hora.
Uso:  python scripts/subir_sesiones.py"""
import base64
import json
import os
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import sala_control as sc

RUTA = "docs/sala/sesiones.json"


def gh(*args, entrada=None):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=120, input=entrada)
    return r.returncode, r.stdout, r.stderr


def main():
    datos = sc.sesiones_para_publicar()
    texto = json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
    cuerpo = {"message": "Sala de control: foto de sesiones (automático, sin IA)", "branch": "main",
              "content": base64.b64encode(texto.encode("utf8")).decode()}
    rc, out, _ = gh("api", f"repos/{sc.REPO}/contents/{RUTA}?ref=main", "--jq", ".sha")
    if rc == 0 and out.strip():
        cuerpo["sha"] = out.strip()
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf8") as f:
        json.dump(cuerpo, f)
        tmp = f.name
    try:
        rc, out, err = gh("api", "-X", "PUT", f"repos/{sc.REPO}/contents/{RUTA}", "--input", tmp)
    finally:
        os.unlink(tmp)
    print("subido" if rc == 0 else "ERROR: " + err[:300], f"({len(datos['sesiones'])} sesiones, {len(texto)//1024} KB)")
    return rc


if __name__ == "__main__":
    sys.exit(main())
