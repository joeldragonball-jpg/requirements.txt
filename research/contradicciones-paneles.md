# Contradicciones entre paneles (autogenerado 2026-11-30, no editar a mano)

Lo regenera `python scripts/contradicciones_paneles.py`. Compara la terminal (`explorador/paneles.json`) con el móvil (`docs/movil/data.json`). Una diferencia = el móvil está desfasado: `python scripts/construir_movil.py`.

- Cifras comparadas: **68** · diferencias: **0**

## Avisos (no son errores)

- Bonos 10 a. (valor): sin pareja en el otro lado → CHN, DEU, ITA
- Brent: terminal 90.84 (2026-11-27) y móvil 91.87 (2026-11-30) son de días distintos: no comparables
- Brent spot EIA 91.8 (2026-11-24) frente al futuro 90.84 (2026-11-27): son medidas distintas (spot fechado vs futuro), con fechas lejanas
