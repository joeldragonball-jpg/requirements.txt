# PLANNING (autogenerado, no editar a mano) · 2026-12-18 07:27 UTC

Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. `/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.

## Vista en 5 grupos (C131)
**Hoy (máx. 3):** W06 Voces y predicciones · W09 Resumen semanal · Gemini Bulos y desmentidos de la semana
**Periódicas (próxima):** W06 12-18 · W09 12-18 · W10 12-19 · W01 12-21 · W02 12-22 · W08 12-23 · W04 12-24 · W05 12-24⚠ · W07 01-02 · W03 01-06
**Bloqueadas (0):** ninguna
**Parciales (6):** C470 falta: Citi, CTO actual de Ripple, republicanos del Senad · C471 falta: Leer en Chrome el panel de Compound (tasa de ofert · C473 falta: Leer en la web oficial (HKMA/SFC, BCB/CVM, VARA/CB · C474 falta: Leer en congreso.es y los autos (403 en Confilegal · C479 falta: Regla en CLAUDE.md y memoria recomprobar-siempre-f · C483 falta: Descargar modelo (~1,4 GB, con permiso de Joel) y 
**Vigiladas (12, sin cerrar; las revisa W05 o W08):** C472 (12-18) · C261 (12-24) · C340 (12-24) · C341 (12-24) · C342 (12-24) · C68B (12-24) · C230 (12-25) · C245 (12-25)
**Hechas en 7 días (2):** C450, C475
**Actividad real en 7 días:** 3 commits · 0 movimientos nuevos o reescritos · 87 voces añadidas (los lotes de actualidad no tienen fila en el plan)

## Hoy (vie 2026-12-18): solo lo casi obligatorio
- R00 apertura ✓ · cierre ⏳ pendiente (desde las 22:00, cierre de EE. UU.) · racha 41 días
- Fija de hoy (viernes: resumen semanal): **W09 Resumen semanal** (~1,5 %) · último 2026-12-11 · `research/prompts/W09-*.md`

## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)
- Gemini del día: toca **Bulos y desmentidos de la semana** · prompt `research/gemini/NOTICIAS-DIA.md` · ⏳ pendiente
- Norma: 1 consulta ligera al día (unas 15 fuentes), sin repetirla. Rutina G (C20): una rotación por día; si Gemini avisa de límite o llegas al 80 %, se para por hoy y se anota en «parada». La cuota se comparte con NotebookLM.
- Aviso de límite (antes del 2026-10-27): Una consulta de ~47 fuentes lanzada 2-3 veces agotó el límite; la cuota ya estaba gastada en NotebookLM.
- Aviso de límite (2026-10-27): Tras W03 Sudáfrica+Indonesia, Deep Research queda desactivado hasta las 04:00 (hora de Madrid) del 27-oct, con el uso general en ~4 %. Hizo 200+ búsquedas web aunque el prompt pedía máx. 15 fuentes: el tope del prompt no se respeta. Límite oficial de Deep Research sin confirmar; de momento, 1 Deep Research por ventana (reinicio 04:00).
- Aviso de límite (2026-10-31): Joel propone probar 2 Deep Research al dia (lleva ~7 % semanal con Pro alto). Se prueba unos dias; si Gemini avisa de limite, vuelta a 1. Anotar en sesiones cada lanzamiento y si hubo aviso.

## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)
- W08 · Auditoría mensual · ~4 % · última semana del mes · último 2026-11-25 · `research/prompts/W08-*.md`
- W05 · Verificación por lotes · ~3 % · cada jueves · último 2026-12-04 · ATRASADA · `research/prompts/W05-*.md`
- W06 · Voces y predicciones · ~3 % · cada viernes · último 2026-12-11 · `research/prompts/W06-*.md`
- W09 · Resumen semanal · ~1,5 % · cada viernes · último 2026-12-11 · `research/prompts/W09-*.md`
- W10 · Energía y geopolítica · ~2 % · fin de semana · último 2026-12-12 · `research/prompts/W10-*.md`
Hechas en este periodo: W01, W02, W03, W04, W07

## Research nuevo pendiente (por sección)
**Centro y revisión del cerebro (C)**
- C470 ◐ en parte · Bloque Voces: quién dijo qué y si se cumple ·   · ~ · ``
- C471 ◐ en parte · Bloque Cadenas: refrescar datos y completar fichas ·   · ~ · ``
- C473 ◐ en parte · Bloque Países y Latinoamérica ·   · ~ · ``
- C474 ◐ en parte · Bloque España: justicia, contratos, subvenciones y cuentas ·   · ~ · ``
- C476 · Bloque Diseño de la Órbita y el móvil ·   · ~ · ``
- C477 · Seguridad: tus pasos en los paneles (doble factor, tope de gasto, tokens, Worker ·   · ~ · ``
- C479 ◐ en parte · Auditoría de todas las voces (releer fuentes, retranscribir, fotogramas) antes d · Sonnet L · ~ · `Auditar explorador/voces.json (~640): releer fuente primaria de cada voz, re-transcribir/traducir vídeos, sacar fotogramas cuando el presentador enseñe algo, graduar veredictos sin ser radical; no fiarse de notas viejas. Pedido por Joel 11-dic.`
- C483 ◐ en parte · Modelo propio pequeño de noticias (verificado frente a bulo) y velas: aplazado a · Opus L · ~ · `Sigue CLAUDE.md (español, sin recomendaciones). Revisa cuántos ejemplos etiquetados hay en eventos/verificados.json y los votos del bot, y el resultado del experimento Kronos; propone modelo abierto, coste y prueba local con 100 noticias antes de entrenar nada. Sin API de Anthropic ni descargas sin permiso.`

## Auditorías abiertas
- B1 (Media): Buscar la URL vigente (InfoLEG / CNV); si no se lee, bajar a [VERIFICAR]. No se ha tocado: ambos archivos los 
- B2 (Media): Leer el PDF en el navegador, fijar moneda y fecha, y añadir url; si no cuadra, bajar a S. [VERIFICAR]
- B3 (Baja): Decidir si se añade campo estado; hoy lo cubre informes/predicciones.md.
- B4 (Baja): Mantener [VERIFICAR] o vaciar la celda.
- Auditoría mensual W08: última semana del mes (miércoles)

## Verificaciones abiertas ([VERIFICAR]; las cierra W05 o W08)
- ninguna anotada

## Verificaciones pendientes con antigüedad (noticias de prensa sin contrastar y [VERIFICAR]; se anotan en eventos/verificados.json)
- [alta] 2026-12-17 (1 d) · El BCE sube los tipos al 2,75 % por tercera vez este año.
- [alta] 2026-12-17 (1 d) · Irán ataca un récord de ocho petroleros en Ormuz.
- [alta] 2026-12-17 (1 d) · Irán ataca el mayor número de petroleros en un solo día desde el inicio de la guerra.
- [alta] 2026-12-17 (1 d) · El personal de la SEC dice que ciertas actividades de préstamo DeFi no exigen registro.
- [alta] 2026-12-18 (0 d) · El Banco de Japón sube tipos al 1,5 %, máximo en 31 años.
- [media] 2026-10-25 (54 d) · [VERIFICAR] Precio y cierre de cada adquisición de Ripple sin precio publicado (Standard Custody, Palisade, So
- [media] 2026-10-25 (54 d) · [VERIFICAR] Integración de Chainlink CCIP en producción en SWIFT.
- [media] 2026-10-25 (54 d) · [VERIFICAR] Cloture CLARITY 49-50 en fuente oficial (senate.gov)
- … y 177 más en el Seguimiento

## Qué se está quedando viejo (frescura)
- 🔴 Radar regulatorio: Celdas sin revisar en más de 30 días (32) → W03 · Se revisan con la rutina de países
- 🔴 Radar regulatorio: Fechas previstas ya pasadas sin actualizar (2) → W03 · EEUU/ley_marco; UE/politica
- 🔴 Voces: Voces sin confirmar (33) → W06 · 18 llevan más de 14 días
- 🔴 Datos a mano: Liquidez de Japón y China (1) → W01 · JP (2026-10)
- 🔴 Explorador: JSON con dato viejo o sin fecha (más de 7 días) (49) → rutina de cada tema (ver explorador/frescura.json) · verdes 57, amarillos 31, rojos 17, grises 1. Rojos: bancos-eba, espana-empleados
- 🟡 Radar regulatorio: Celdas sin dato (15) → W03 · Más huecos: IR 3, AR 2, SV 2, MX 2, AE 1
- 🟡 ETF de XRP: Serie diaria de flujos (último día) (7) → W21 · Último dato 2026-12-11; fuente SoSoValue (se lee con Chrome; si Cloudflare bloqu

## Bots con problema
- Paneles de datos

## Calendario: ya pasaron (10 días) y qué falta decidir
- 2026-12-08 · EIA: perspectivas de energía a corto plazo (STEO de diciembre) (medio) → ✓ revisado (hecho)
- 2026-12-08 · Australia: decisión del RBA sobre el tipo de efectivo (4,85 % vigente) (medio) → ✓ revisado (hecho)
- 2026-12-08 · EE. UU.: subasta de notas del Tesoro a 10 años (reapertura) (medio) → ✓ revisado (hecho)
- 2026-12-09 · Reunión de la Fed (FOMC) con proyecciones económicas (alto) → ✓ revisado (hecho)
- 2026-12-09 · Decisión del Banco de Canadá (tipo a un día) (medio) → ✓ revisado (hecho)
- 2026-12-09 · Brasil: decisión del Copom sobre la Selic (medio) → ✓ revisado (hecho)
- 2026-12-10 · Inflación EE. UU. (IPC de noviembre) (alto) → ✓ revisado (hecho)
- 2026-12-10 · EE. UU.: subasta de bonos del Tesoro a 30 años (reapertura) (medio) → ✓ revisado (hecho)
- 2026-12-11 · AIE: informe mensual del petróleo (diciembre) (medio) → ✓ revisado (hecho)
- 2026-12-11 · AIE: informe mensual de petróleo (medio) → ✓ revisado (hecho)
- 2026-12-14 · Cumbre del G20 en Miami (medio) → ◐ rutina ejecutada (W03 del 2026-12-16); dato sin marcar como leído
- 2026-12-15 · España: IPC definitivo de noviembre (INE) (medio) → ✓ revisado (hecho)
- 2026-12-16 · Reino Unido: inflación (IPC de noviembre) (medio) → ⏳ SIN research: decidir (EV)
- 2026-12-17 · Reunión del BCE (alto) → ⏳ SIN research: decidir (EV)
- 2026-12-17 · Zona euro: IPCA definitivo de noviembre (Eurostat) (medio) → ⏳ SIN research: decidir (EV)
- 2026-12-17 · Reino Unido: decisión del Banco de Inglaterra (Bank Rate hoy 4,00 %) (alto) → ⏳ SIN research: decidir (EV)
«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).
Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.

## Calendario: próximos 14 días de impacto y qué los cubre
- 2026-12-17→12-18 · Consejo Europeo (17-18 dic, Bruselas) (medio) · EN CURSO → sin rutina: valorar research EV
- 2026-12-18 · Reunión del Banco de Japón (medio) → cubre W01 (Tipos de interés)
- 2026-12-20 · FMI: aprobación prevista del Directorio de la tercera revisi (medio) → sin rutina: valorar research EV
- 2026-12-22 · España: la Diputación Permanente votaría la convalidación de (medio) → sin rutina: valorar research EV
- 2026-12-23 · PCE de noviembre y PIB de EE. UU. (3.ª estimación) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-23 · España: PIB del 3T (Contabilidad Nacional Trimestral, INE) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-23 · España: constitución de las nuevas Cortes (XVI Legislatura) (medio) → sin rutina: valorar research EV
- 2026-12-30 · España: IPC adelantado de diciembre (INE) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-31 · Cierre del ejercicio fiscal 2026 (medio) → sin rutina: valorar research EV
- 2026-12-31 · Euro digital: objetivo de acuerdo político en el trílogo (medio) → sin rutina: valorar research EV
- 2026-12-31 · DTCC: Collateral AppChain en producción (previsto en el 4T d (medio) → cubre W04 (ETF y flujos)
- 2026-12-31 · Swift: libro mayor en vivo con al menos 19 bancos (previsto  (medio) → sin rutina: valorar research EV

## Predicciones que vencen en 14 días
- #2 · 2026-12-31 · Patrick McHenry, citado por Despeja La X
- #3 · 2026-12-31 · Patrick Witt (Casa Blanca), citado por Despeja La X
- #6 · 2026-12-31 · Mercados de predicción (Polymarket / Kalshi)
- #16 · 2026-12-31 · Consorcio Qivalis (37 bancos europeos), según prensa
- #17 · 2026-12-31 · EIA (STEO de octubre de 2026)
- #26 · 2026-12-31 · WSJ (citado por Khaleej Times), fuentes oficiales anónimas
- #29 · 2026-12-31 · Sudhakar Dalela (secretario de Relaciones Económicas de India), según prensa
- #30 · 2026-12-31 · Donald Trump (citado por prensa india)

## Próximas fechas clave
- 2026-12-18 · Reunión del Banco de Japón
- 2026-12-20 · FMI: aprobación prevista del Directorio de la tercera revisión de Argentina (≈0,9 mil M$)
- 2026-12-22 · España: la Diputación Permanente votaría la convalidación de los RDL 42 a 45/2026
- 2026-12-23 · PCE de noviembre y PIB de EE. UU. (3.ª estimación)
- 2026-12-23 · España: PIB del 3T (Contabilidad Nacional Trimestral, INE)
- 2026-12-23 · España: constitución de las nuevas Cortes (XVI Legislatura)
- 2026-12-30 · España: IPC adelantado de diciembre (INE)
