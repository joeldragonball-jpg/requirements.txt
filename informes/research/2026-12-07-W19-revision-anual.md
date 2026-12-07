# W19 · Revisión anual (7-dic-2026)

Rutina desatendida. Sin recomendaciones de compra o venta. Nada de lo propuesto en §2 a §5 se ha aplicado: decide Joel. Etiquetas: [P] fuente oficial leída · [S] secundaria · [VERIFICAR].

## 0. En corto
1. Calendario 2027 añadido: 122 entradas nuevas y la Fed de enero corregida (26-27 ene).
2. **Las rutinas W20, W21 y W24 siguen cortándose hoy** (§3). Es lo más urgente.
3. Matriz: no propongo capas ni temas nuevos; propongo ordenar lo que hay (§2).
4. Archivo de informes: solo conviene con los que nadie cita (§4).
5. Registro de hechos con identificador: sí, en versión mínima (§5).

## 1. Calendario 2027 (`eventos/calendario.toml`)

### HECHOS
| Bloque | Entradas | Fuente (leída el 7-dic-2026) |
|---|---|---|
| Fed, BCE, Japón, Inglaterra, Canadá, Australia, Suiza, Rusia | 59 + Fed de enero | web de cada banco [P] |
| IPC y empleo de EE. UU. | 24 | bls.gov [P] |
| PIB y PCE de EE. UU. | 12 | bea.gov/news/schedule/next-year [P] |
| Subastas EE. UU. (ene-abr) y Japón (ene-feb) | 18 | Tesoro de EE. UU. (calendario provisional) y MOF [P] |
| Elecciones | 5 (Francia ya estaba) | España: LOREG art. 42.3 [P]; el resto [VERIFICAR] |
| Cumbres y reuniones | 3 | [VERIFICAR], sin fecha oficial |
| Recordatorio de huecos | 1 | — |

- Canadá y Australia devuelven 403 a un script: sus fechas salen del lector web de la sesión y no las he releído por segunda vía.
- La página de la Fed rotula una «Monetary Policy Strategy Meeting» junto a octubre de 2027 y no lista diciembre [VERIFICAR].
- Sin calendario 2027 leído: Brasil (la página no carga contenido), Suecia (hay calendario anunciado, no abierto), Corea (solo publica 2026), India, Noruega, Nueva Zelanda (403) y subastas del Tesoro de España.
- Sin fecha oficial: G7, G20, BRICS, ASEAN, APEC, OTAN y COP32. La entrada única con fecha 31-dic es un marcador, no una fecha.
- El «modo evento» del bot de noticias está apagado (`modo_evento = false`), así que los 44 días de impacto alto de 2027 no suben el gasto de IA. Si se enciende, sí contarían.
- Las entradas «aproximado» no generan aviso por Telegram; las demás sí.
- No he regenerado la Órbita ni el móvil (esta rutina solo sube `informes/` y `eventos/`): lo recogerá la próxima rutina que los construya.

## 2. Matriz de regulación (`explorador/regulacion.json`)

### HECHOS
- 24 jurisdicciones × 9 temas = 216 celdas; el archivo pesa unos 390 KB. Revisado: 2-dic.
- **Política monetaria:** 23 de 24 celdas sin etapa (la escala de madurez 0-5 no le sirve).
- **IA:** 20 de 24 celdas en [S] y 10 sin etapa.
- **Longitud del texto:** media de 977 caracteres en «ley marco» y 883 en «stablecoins»; máximo 3.635.
- **`huecos`:** 15 entradas, varias son diarios de sesión (W03, C42) y no huecos abiertos.
- Línea de tiempo: la capa «Depósitos tokenizados» lleva 7 hechos y el último es del 19-oct (49 días) (`research/COBERTURA.md`).
- 14 celdas [P] sin hecho cercano en la Línea de tiempo.

### PROPUESTAS (opinión, sin aplicar)
| # | Cambio | Por qué | Esfuerzo |
|---|---|---|---|
| M1 | Texto de celda en dos partes: «hoy» (máx. ~400 caracteres) e «historial» plegado | Se lee de un vistazo en tablet | Medio |
| M2 | Mostrar «política monetaria» como tipo + dirección, fuera del color por etapas | Hoy sale casi toda vacía | Pequeño |
| M3 | Un lote de verificación dedicado a IA (pasar [S] a [P]) | Es el tema más flojo | Medio |
| M4 | `huecos`: dejar solo los abiertos, con fecha y dueño (rutina W) | Ahora no se sabe qué falta | Pequeño |
| M5 | «Depósitos tokenizados»: dar a W16 la obligación de actualizarla; si en un trimestre no se mueve, unirla a Tokenización | Evitar una capa parada | Pequeño |
| M6 | No crear capas ni temas nuevos en 2027 | Criterio ya fijado: vincular a lo existente | — |

## 3. Rutinas: cadencia y gasto

### HECHOS
Coste anotado en `informes/rutinas/` (el medidor no da decimales; son aproximados):

| Rutina | Frecuencia | Coste por pasada (% semanal) | Informes guardados |
|---|---|---|---|
| R00 apertura y cierre | 2 al día | <1 | 52 |
| W12 volcado | diaria | ~1 (una vez 2-3) | 26 |
| W01, W02, W03, W05, W10, W13, W14 | semanal | ~0 a 2 | 4-5 cada una |
| W06 + W09 | semanal | <1 a 3 | 4 |
| W15, W16 | mensual | ~1 / 2-3 (estimado) | 1 cada una |
| W20b, W22, W23 | diaria | ~1-2 (estimado) | 2 cada una |
| W20, W21, W24 | diaria | sin dato | casi ninguno |

Estado de las ejecuciones (historial de la app, 7-dic):
- **W20, W21 y W24: «stopped» hoy**, a los ~48 minutos. W20 acumula al menos 4 seguidas y W21 al menos 3.
- W20b, W22 y W23: la última (6-dic) terminó bien; las anteriores que miré, «stopped».
- La transcripción de W21 de hoy llega hasta un comando Bash posterior a `get_usage` y acaba en interrupción. `.claude/settings.json` (modificado el 6-dic a las 21:53) no lo ha evitado.
- Hay 6 `git stash` guardados sin revisar (ya señalado en la auditoría del 6-dic, C451).

### OPINIÓN / PROPUESTAS
- [RAZONADO] El patrón apunta a un permiso que nadie aprueba. No lo he comprobado: hay que abrir una sesión parada de W21 y ver qué comando pedía. No he tocado permisos.
- Si las diarias llegan a funcionar todas, el gasto estimado de W12 + W20-W24 podría rondar 40-60 puntos semanales [ESPECULACIÓN, a partir de 1-2 por pasada]. Propuesta: unir W20 y W20b en una sola pasada y dejar W21 en 3 días por semana (lun, mié, vie).
- Semanales y mensuales: mantener la cadencia.
- R00: mantener; es barata.

## 4. Informes que se podrían archivar (no se ha movido ni borrado nada)

### HECHOS
- `informes/research/`: 904 informes; 403 no aparecen citados en `explorador/`, `cerebro/`, `research/`, `scripts/`, `eventos/` ni `noticias/`. No he mirado `docs/`.
- Informes diarios: 114; 55 anteriores al 7-nov, de ellos 24 citados y 31 sin cita.
- «Sin cita» no significa «sin valor».

### PROPUESTA
Mover a `informes/archivo/` (mover, nunca borrar), en este orden:
1. **Sin ninguna cita y ya superados:**
   - `research/2026-10-15-calendario-regiones.md`
   - `research/2026-10-20-radar-v4-research.md`
   - `research/2026-10-20-R39-auditoria-final.md`
   - `research/2026-12-01-auditoria-estructura-huecos.md` y `research/2026-12-01-auditoria-tablero.md` (hay auditoría global del 6-dic)
   - `borrador-predicciones-y-puntuacion-de-fuentes.md` (comprobar antes si Joel lo sigue queriendo)
2. **Los 31 informes diarios anteriores al 7-nov sin cita.**
3. **No mover** los que tienen cita (por ejemplo R02-india, R10-calendario, R21, radar v2 y v3): se romperían enlaces.

Los 403 sin cita no conviene moverlos en bloque: muchos son de las últimas semanas.

## 5. ¿Registro único de hechos con identificador?

### HECHOS
- W13 del 7-dic: 68 cifras comparadas entre paneles, 0 diferencias y 3 avisos.
- `COBERTURA.md`: 15 posibles repeticiones en la Línea de tiempo, 21 hechos de 563 sin nivel, 36 sin informe de respaldo y 14 celdas [P] sin hecho cercano.
- Auditoría del 6-dic: 2 errores de atribución en 19 datos comprobables.
- Los movimientos de `explorador/datos.json` (574 hoy) no tienen `id`.

### OPINIÓN
**Sí, pero mínimo.** Las cifras de los paneles ya cuadran; lo que falla es saber que dos textos son el mismo hecho y de dónde sale cada celda. Un registro nuevo y aparte sería otra copia que mantener.

### PROPUESTA (sin aplicar)
1. Añadir `id` a cada movimiento (`h-AAAA-MM-DD-actor-xxxx`), generado por script y sin IA; la Línea de tiempo pasa a ser el registro.
2. En las celdas de la Matriz y en Cumbres, un campo opcional `hechos: [id]`.
3. `validar_ids.py` comprueba ids repetidos o rotos; W12 deja de volcar un hecho cuyo id ya exista.
4. Migrar solo lo nuevo y las 14 celdas sueltas. Valorar a los 3 meses si bajan las repeticiones.

## Para decidir
- ¿Se revisa el atasco de W20, W21 y W24?
- ¿Se aplican M1 a M5?
- ¿Se archivan los grupos 1 y 2 de §4?
- ¿Se hace el `id` de hechos?
