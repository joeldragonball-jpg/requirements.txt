#!/usr/bin/env python3
"""Copia de seguridad local (C105): historial completo del repo + carpeta privado/, y ensayo de restauración.

Uso:  python scripts/copia_seguridad.py
Destino: carpeta «copias-cartera» en tu usuario (fuera del repo; no se sube a ningún sitio).
El .bundle es público (lo mismo que GitHub). El .zip de privado/ NO: no lo subas a un sitio compartido.
Guarda las 4 copias más recientes. No usa IA ni gasta cuota.
"""
import shutil
import subprocess
import tempfile
import zipfile
from datetime import date
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DESTINO = Path.home() / "copias-cartera"


def git(*args, cwd=REPO):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, encoding="utf-8").stdout


def main():
    DESTINO.mkdir(exist_ok=True)
    hoy = date.today().isoformat()
    try:
        git("fetch", "--all", "--quiet")
    except subprocess.CalledProcessError:
        print("Aviso: sin conexión con GitHub; se copia lo que hay en el ordenador.")

    bundle = DESTINO / f"repo-{hoy}.bundle"
    git("bundle", "create", str(bundle), "--all")
    # Ensayo de restauración: clonar desde la copia y comprobar que el último commit coincide
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        git("clone", "--quiet", "--no-checkout", str(bundle), tmp + "/restaurado")
        if git("rev-parse", "HEAD", cwd=tmp + "/restaurado") != git("rev-parse", "HEAD"):
            raise SystemExit("ERROR: la copia restaurada no coincide con el repo.")
    print(f"Repo:    {bundle} ({bundle.stat().st_size / 1e6:.0f} MB) · restauración probada")

    privado = REPO / "privado"
    if privado.is_dir():
        zip_ruta = DESTINO / f"privado-{hoy}.zip"
        archivos = [p for p in privado.rglob("*") if p.is_file()]
        with zipfile.ZipFile(zip_ruta, "w", zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
            for p in archivos:
                z.write(p, p.relative_to(REPO))
        with zipfile.ZipFile(zip_ruta) as z:
            if z.testzip() is not None:
                raise SystemExit("ERROR: el zip de privado/ está dañado.")
        print(f"Privado: {zip_ruta} ({len(archivos)} archivos) · comprobado")

    for patron in ("repo-*.bundle", "privado-*.zip"):
        for viejo in sorted(DESTINO.glob(patron))[:-4]:
            viejo.unlink()


if __name__ == "__main__":
    main()
