# Contradicciones entre paneles (autogenerado 2026-12-07, no editar a mano)

Lo regenera `python scripts/contradicciones_paneles.py`. Compara la terminal (`explorador/paneles.json`) con el móvil (`docs/movil/data.json`). Una diferencia = el móvil está desfasado: `python scripts/construir_movil.py`.

- Cifras comparadas: **68** · diferencias: **0**

## Avisos (no son errores)

- Bonos 10 a. (valor): sin pareja en el otro lado → CHN, DEU, ITA
- Brent: terminal 91.63 (2026-12-04) y móvil 93.42 (2026-12-07) son de días distintos: no comparables
- Brent spot EIA 98.28 (2026-12-01) frente al futuro 91.63 (2026-12-04): son medidas distintas (spot fechado vs futuro), con fechas lejanas
