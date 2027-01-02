"""Pruebas locales de la liquidez: regla compartida y guarda de diff. Uso: python scripts/prueba_liquidez.py"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import liquidez_comun as lc  # noqa: E402

fallos = []


def ok(cond, texto):
    if not cond:
        fallos.append(texto)


r = lc.marcar({"us": {"fecha": "2026-11-01"}, "manual": {"fed": {"fecha": "2026-12-23"}}},
              {"fed": {"fecha": "2026-12-30"}, "eurosistema": {"fecha": "2026-W52", "semana_empieza": "2026-12-21"}, "jp": {"fecha": "2026-11"}})
ok(r["manual"]["fed"]["fecha"] == "2026-12-30", "manda el manual vivo, no la copia")
ok(r["manual"]["fed"]["viejo_desde"] == "2027-01-13", "Fed: +14 días")
ok(r["manual"]["eurosistema"]["viejo_desde"] == "2027-01-08", "Eurosistema: lunes +18")
ok(r["manual"]["jp"]["viejo_desde"] == "2027-01-20" == r["us"]["viejo_desde"], "mensual: día 1 +80")
ok(lc.viejo_desde("fed", {}) is None, "sin fecha no se inventa")

# Guarda de diff en un repositorio temporal
with tempfile.TemporaryDirectory() as d:
    def git(*a):
        subprocess.run(["git", "-c", "user.name=p", "-c", "user.email=p@p", *a], cwd=d, check=True, capture_output=True)
    git("init", "-q")
    f = Path(d) / "explorador"
    f.mkdir()
    j = f / "x.json"
    antes = {"fallos": ["jp: error largo de lectura"], "jp": {"conservado_sin_actualizar": True, "v": 1}, "nota": {"revisado": "2026-12-01"}, "texto": "x" * 2000}
    j.write_text(json.dumps(antes), encoding="utf-8")
    git("add", "-A")
    git("commit", "-qm", "base")

    def guarda():
        return subprocess.run([sys.executable, "-B", str(AQUI / "guarda_diff.py")], cwd=d, capture_output=True, env={**os.environ, "PYTHONUTF8": "1"}).returncode

    j.write_text(json.dumps({"fallos": [], "jp": {"v": 1}, "nota": {"revisado": "2026-12-01"}, "texto": "x" * 2000}), encoding="utf-8")
    ok(guarda() == 0, "recuperarse de un fallo no dispara la guarda")
    j.write_text(json.dumps({"fallos": [], "jp": {"v": 1}, "nota": {}, "texto": "x" * 2000}), encoding="utf-8")
    ok(guarda() == 1, "perder una revisión a mano sí la dispara")

print("Todo bien" if not fallos else "FALLA: " + "; ".join(fallos))
sys.exit(1 if fallos else 0)
