"""Lectores lentos que NO caben en GitHub Actions (GDELT se corta a los 60 min, BDNS a los 30): se ejecutan en este PC,
en un clon aparte (%LOCALAPPDATA%\\cartera-lecturas; no toca tu carpeta de trabajo ni tus cambios), pasan la guarda de diff
y suben SOLO el JSON resultante con «gh api», igual que subir_sesiones.py. Sin IA y sin claves propias (usa tu sesión de «gh»).
Uso:  python scripts/subir_lecturas_pc.py gdelt|bdns
Lo lanzan dos tareas de Windows: GDELT los domingos y BDNS el día 3 (con «iniciar en cuanto se pueda» si el PC estaba apagado)."""
import base64
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = "joeldragonball-jpg/requirements.txt"
CLON = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "cartera-lecturas"
LECTORES = {
    "gdelt": ("scripts/leer_gdelt.py", "explorador/conflictos-gdelt.json", "Conflictos (GDELT)", 90),
    "bdns": ("scripts/leer_bdns.py", "explorador/espana-subvenciones.json", "Subvenciones (BDNS)", 90),
}


def run(args, cwd=None, entrada=None, timeout=300):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf8", errors="replace", input=entrada,
                          timeout=timeout, env=dict(os.environ, PYTHONIOENCODING="utf-8"))


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in LECTORES:
        print(__doc__)
        return 2
    script, salida, nombre, minutos = LECTORES[sys.argv[1]]
    if not (CLON / ".git").exists():
        CLON.parent.mkdir(parents=True, exist_ok=True)
        r = run(["git", "clone", "--depth", "1", f"https://github.com/{REPO}.git", str(CLON)], timeout=600)
        if r.returncode:
            print("ERROR clonando:", r.stderr[:300])
            return 1
    for a in (["fetch", "--depth", "1", "origin", "main"], ["checkout", "-f", "-B", "main", "origin/main"]):
        r = run(["git", *a], cwd=CLON)
        if r.returncode:
            print("ERROR git", a[0], r.stderr[:300])
            return 1
    try:
        r = run([sys.executable, script], cwd=CLON, timeout=minutos * 60)
        print((r.stdout or "")[-400:])
        if r.returncode:
            print("el lector salió con error; se sigue por si guardó algo:", (r.stderr or "")[-300:])
    except subprocess.TimeoutExpired:
        print(f"ERROR: {nombre} superó {minutos} min; no se sube nada")
        return 1
    g = run([sys.executable, "scripts/guarda_diff.py", "--restaurar"], cwd=CLON)
    print((g.stdout + g.stderr)[-300:])
    if run(["git", "diff", "--quiet", "--", salida], cwd=CLON).returncode == 0:
        print("sin cambios: no se sube nada")
        return 0
    texto = (CLON / salida).read_bytes()
    cuerpo = {"message": f"{nombre}: actualización automática desde el PC (sin IA)", "branch": "main",
              "content": base64.b64encode(texto).decode()}
    rc = run(["gh", "api", f"repos/{REPO}/contents/{salida}?ref=main", "--jq", ".sha"])
    if rc.returncode == 0 and rc.stdout.strip():
        cuerpo["sha"] = rc.stdout.strip()
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf8") as f:
        json.dump(cuerpo, f)
        tmp = f.name
    try:
        r = run(["gh", "api", "-X", "PUT", f"repos/{REPO}/contents/{salida}", "--input", tmp], timeout=120)
    finally:
        os.unlink(tmp)
    print("subido" if r.returncode == 0 else "ERROR subiendo: " + r.stderr[:300], f"({len(texto)//1024} KB)")
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
