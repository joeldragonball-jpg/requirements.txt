"""Mantenimiento de imágenes de la Órbita (sin IA, solo Wikipedia/Commons).
1) completa imágenes de entidades y caras (construir_imagenes.py, reanuda)
2) completa fotos por tema hasta 4 (construir_fotos_tema.py, reanuda)
3) escribe research/imagenes-huecos.md con lo que sigue vacío.
Uso: python scripts/mantener_imagenes.py [--solo-informe]
Wikimedia limita (429): si falla, se reintenta otro día; no pasa nada."""
import json, subprocess, sys, datetime, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
IMG = R / 'docs/orbita/img'

def correr(nombre):
    print('==', nombre)
    subprocess.run([sys.executable, '-u', str(R / 'scripts' / nombre)], cwd=R)

if '--solo-informe' not in sys.argv:
    correr('construir_fotos_tema.py')
    correr('construir_imagenes.py')

tema = json.load(open(IMG / 'tema.json', encoding='utf8'))
idx = json.load(open(IMG / 'index.json', encoding='utf8'))
vacios = sorted(k for k, v in tema.items() if len(v['fotos']) == 0)
pocos = sorted(f"{k} ({len(v['fotos'])})" for k, v in tema.items() if 0 < len(v['fotos']) < 3)
txt = ['# Huecos de imágenes de la Órbita', '', f'Generado: {datetime.date.today()}', '',
       f'- Entidades/caras con imagen local: {sum(1 for x in idx.values() if x.get("f"))}',
       f'- Fotos por tema: {sum(len(v["fotos"]) for v in tema.values())} en {len(tema)} temas',
       f'- Temas SIN fotos: {", ".join(vacios) or "ninguno"}',
       f'- Temas con menos de 3: {", ".join(pocos) or "ninguno"}', '',
       'Si hay huecos: añadir consultas en TEMAS de scripts/construir_fotos_tema.py (o nombres exactos de Wikipedia en ENT/ENT2 de explorador/vistas.html) y volver a ejecutar.']
(R / 'research/imagenes-huecos.md').write_text('\n'.join(txt) + '\n', encoding='utf8')
print('\n'.join(txt))
