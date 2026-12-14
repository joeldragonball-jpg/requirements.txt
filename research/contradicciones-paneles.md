# Contradicciones entre paneles (autogenerado 2026-12-14, no editar a mano)

Lo regenera `python scripts/contradicciones_paneles.py`. Compara la terminal (`explorador/paneles.json`) con el móvil (`docs/movil/data.json`). Una diferencia = el móvil está desfasado: `python scripts/construir_movil.py`.

- Cifras comparadas: **69** · diferencias: **0**

## Avisos (no son errores)

- Bonos 10 a. (valor): sin pareja en el otro lado → CHN, DEU, ITA
- Brent: terminal 83.78 (2026-12-11) y móvil 83.72 (2026-12-14) son de días distintos: no comparables
- Brent spot EIA 101.36 (2026-12-08) frente al futuro 83.78 (2026-12-11): son medidas distintas (spot fechado vs futuro), con fechas lejanas
