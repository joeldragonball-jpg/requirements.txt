# Contradicciones entre paneles (autogenerado 2026-12-28, no editar a mano)

Lo regenera `python scripts/contradicciones_paneles.py`. Compara la terminal (`explorador/paneles.json`) con el móvil (`docs/movil/data.json`). Una diferencia = el móvil está desfasado: `python scripts/construir_movil.py`.

- Cifras comparadas: **69** · diferencias: **0**

## Avisos (no son errores)

- Bonos 10 a. (valor): sin pareja en el otro lado → CHN, DEU, ITA
- Brent: terminal 88.22 (2026-12-24) y móvil 88.75 (2026-12-28) son de días distintos: no comparables
- Brent spot EIA 83.33 (2026-12-15) frente al futuro 88.22 (2026-12-24): son medidas distintas (spot fechado vs futuro), con fechas lejanas
