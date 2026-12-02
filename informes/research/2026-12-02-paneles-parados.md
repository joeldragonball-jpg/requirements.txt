# Paneles parados en paneles.json · diagnóstico y arreglo (2-dic-2026)

## Causas (HECHOS, comprobados en el registro del último workflow de paneles y ejecutando el lector local)
1. **spreads, estres, bis_deuda, banca, depeg (parados desde 8-nov)**: `actualizar_paneles.py` tenía `LIMITE_S = 200` s de descarga total. Las lecturas anteriores (bonos 42 s, crédito 72 s, liquidez 15 s, etc.) lo agotaban y esos paneles salían como «omitido por tiempo» (y divisas, energía, alimentos y chips con ellos). Registro del workflow del 2-dic, 07:04 UTC. Las fuentes (BIS, BCE SUP, DefiLlama) responden bien: leídas hoy en local.
2. **liquidez (parado desde 4-nov)**: la lectura de M2 de EE. UU. en FRED daba `TimeoutError` a los 15 s y abortaba también el M3 del BCE, que sí responde. Mismo fallo en local (FRED responde a `curl`, pero se cuelga con el User-Agent `cartera-joel/1.0`; el propio repo documenta en `automatizar_manuales.py` que FRED corta conexiones según el User-Agent). Por eso **spreads y estres (también FRED) siguen sin leerse**.

## Cambios (solo `scripts/actualizar_paneles.py` y `explorador/paneles.json`)
- `LIMITE_S` 200 -> 420 s (el paso del workflow corta a los 480 s).
- `leer_liquidez`: si FRED falla, conserva el M2 anterior (marcado [VERIFICAR]) y actualiza el M3 del BCE, en vez de abortar el panel.

## Resultado en paneles.json (comparado con HEAD: mismas claves, mismas series, ninguna fecha retrocede)
- bis_deuda: 14 series, leído 2-dic-2026 (BIS, stats.bis.org).
- banca: 8 series, leído 2-dic-2026 (BCE SUP; último dato 2026-T2). Un 503 puntual del BCE falló una pasada; la repetición funcionó.
- depeg: 5 series, precios hasta 2-dic-2026 (DefiLlama, nivel S).
- liquidez: M3 zona euro 3,56 % a/a, 2026-10 (BCE BSI; antes 3,50 % 2026-09). M2 EE. UU. sigue en 2026-09, 5,71 % a/a (lectura anterior, [VERIFICAR]).
- spreads y estres: sin cambios (siguen en 8-nov).

## Pendiente que requiere decisión de Joel
FRED (spreads, estrés, M2) solo se lee con el User-Agent `curl/8.4.0`, como ya hacen `leer_liquidez.py` y `automatizar_manuales.py`. No lo he cambiado en este lector por la instrucción de no tocar User-Agent. Propuesta: aplicar la misma cabecera en `_fred_csv` y `leer_liquidez` si Joel lo aprueba, o sustituir por la API oficial de FRED con clave gratuita (secret de GitHub) [VERIFICAR] que requiere crear la clave.

## Notas
- El workflow ya tiene guarda de diff; el CRLF de Windows se normalizó a LF antes de comparar.
- `revisar_explorador.py`: 0 avisos.
