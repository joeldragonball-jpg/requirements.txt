# PLANNING (autogenerado, no editar a mano) · 2026-12-16 05:47 UTC

Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. `/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.

## Vista en 5 grupos (C131)
**Hoy (máx. 3):** R00 Apertura del día · W03 Países (huecos del radar) · Gemini Evento: Reunión del BCE
**Periódicas (próxima):** W03 12-16 · W05 12-17 · W06 12-18 · W09 12-18 · W10 12-19 · W01 12-21 · W02 12-22 · W08 12-23 · W04 12-24 · W07 01-02
**Bloqueadas (0):** ninguna
**Parciales (5):** C470 falta: Citi, CTO actual de Ripple, republicanos del Senad · C471 falta: Leer en Chrome el panel de Compound (tasa de ofert · C473 falta: Leer en la web oficial (HKMA/SFC, BCB/CVM, VARA/CB · C474 falta: Leer en congreso.es y los autos (403 en Confilegal · C479 falta: Regla en CLAUDE.md y memoria recomprobar-siempre-f
**Vigiladas (12, sin cerrar; las revisa W05 o W08):** C261 (12-17) · C340 (12-17) · C341 (12-17) · C342 (12-17) · C68B (12-17) · C472 (12-18) · C230 (12-25) · C245 (12-25)
**Hechas en 7 días (2):** C450, C475
**Actividad real en 7 días:** 145 commits · 246 movimientos nuevos o reescritos · 215 voces añadidas (los lotes de actualidad no tienen fila en el plan)

## Hoy (mié 2026-12-16): solo lo casi obligatorio
- R00 apertura ⏳ pendiente · cierre ⏳ pendiente (desde las 22:00, cierre de EE. UU.) · racha 38 días
- Sin rutina fija hoy: elige por prioridad en las secciones de abajo.

## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)
- Gemini del día: toca **Evento: Reunión del BCE** · prompt `research/gemini/NOTICIAS-DIA.md` · ⏳ pendiente
- Norma: 1 consulta ligera al día (unas 15 fuentes), sin repetirla. Rutina G (C20): una rotación por día; si Gemini avisa de límite o llegas al 80 %, se para por hoy y se anota en «parada». La cuota se comparte con NotebookLM.
- Aviso de límite (antes del 2026-10-27): Una consulta de ~47 fuentes lanzada 2-3 veces agotó el límite; la cuota ya estaba gastada en NotebookLM.
- Aviso de límite (2026-10-27): Tras W03 Sudáfrica+Indonesia, Deep Research queda desactivado hasta las 04:00 (hora de Madrid) del 27-oct, con el uso general en ~4 %. Hizo 200+ búsquedas web aunque el prompt pedía máx. 15 fuentes: el tope del prompt no se respeta. Límite oficial de Deep Research sin confirmar; de momento, 1 Deep Research por ventana (reinicio 04:00).
- Aviso de límite (2026-10-31): Joel propone probar 2 Deep Research al dia (lleva ~7 % semanal con Pro alto). Se prueba unos dias; si Gemini avisa de limite, vuelta a 1. Anotar en sesiones cada lanzamiento y si hubo aviso.

## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)
- W08 · Auditoría mensual · ~4 % · última semana del mes · último 2026-11-25 · `research/prompts/W08-*.md`
- W03 · Países (huecos del radar) · ~4 % · cada miércoles · último 2026-12-09 · `research/prompts/W03-*.md`
- W05 · Verificación por lotes · ~3 % · cada jueves · último 2026-12-10 · `research/prompts/W05-*.md`
- W06 · Voces y predicciones · ~3 % · cada viernes · último 2026-12-11 · `research/prompts/W06-*.md`
- W09 · Resumen semanal · ~1,5 % · cada viernes · último 2026-12-11 · `research/prompts/W09-*.md`
- W10 · Energía y geopolítica · ~2 % · fin de semana · último 2026-12-12 · `research/prompts/W10-*.md`
Hechas en este periodo: W01, W02, W04, W07

## Research nuevo pendiente (por sección)
**Centro y revisión del cerebro (C)**
- C470 ◐ en parte · Bloque Voces: quién dijo qué y si se cumple ·   · ~ · ``
- C471 ◐ en parte · Bloque Cadenas: refrescar datos y completar fichas ·   · ~ · ``
- C473 ◐ en parte · Bloque Países y Latinoamérica ·   · ~ · ``
- C474 ◐ en parte · Bloque España: justicia, contratos, subvenciones y cuentas ·   · ~ · ``
- C476 · Bloque Diseño de la Órbita y el móvil ·   · ~ · ``
- C477 · Seguridad: tus pasos en los paneles (doble factor, tope de gasto, tokens, Worker ·   · ~ · ``
- C479 ◐ en parte · Auditoría de todas las voces (releer fuentes, retranscribir, fotogramas) antes d · Sonnet L · ~ · `Auditar explorador/voces.json (~640): releer fuente primaria de cada voz, re-transcribir/traducir vídeos, sacar fotogramas cuando el presentador enseñe algo, graduar veredictos sin ser radical; no fiarse de notas viejas. Pedido por Joel 11-dic.`

## Auditorías abiertas
- B1 (Media): Buscar la URL vigente (InfoLEG / CNV); si no se lee, bajar a [VERIFICAR]. No se ha tocado: ambos archivos los 
- B2 (Media): Leer el PDF en el navegador, fijar moneda y fecha, y añadir url; si no cuadra, bajar a S. [VERIFICAR]
- B3 (Baja): Decidir si se añade campo estado; hoy lo cubre informes/predicciones.md.
- B4 (Baja): Mantener [VERIFICAR] o vaciar la celda.
- Auditoría mensual W08: última semana del mes (miércoles)

## Verificaciones abiertas ([VERIFICAR]; las cierra W05 o W08)
- ninguna anotada

## Verificaciones pendientes con antigüedad (noticias de prensa sin contrastar y [VERIFICAR]; se anotan en eventos/verificados.json)
- [alta] 2026-12-15 (1 d) · Inflación mayorista más alta de lo esperado mantiene viva una subida de la Fed en enero.
- [media] 2026-10-25 (52 d) · [VERIFICAR] Precio y cierre de cada adquisición de Ripple sin precio publicado (Standard Custody, Palisade, So
- [media] 2026-10-25 (52 d) · [VERIFICAR] Integración de Chainlink CCIP en producción en SWIFT.
- [media] 2026-10-25 (52 d) · [VERIFICAR] Cloture CLARITY 49-50 en fuente oficial (senate.gov)
- [media] 2026-10-25 (52 d) · [VERIFICAR] Consulta DGT V0648-24 leída en petete
- [media] 2026-10-25 (52 d) · BOE DAC8 y modelos 172/175/721, relectura 24-nov
- [media] 2026-10-25 (52 d) · Texto definitivo de los modelos 172/175/721 y de DAC8 en el BOE
- [media] 2026-10-25 (52 d) · Consulta DGT V0648-24 leída en petete
- … y 168 más en el Seguimiento

## Qué se está quedando viejo (frescura)
- 🔴 Radar regulatorio: Celdas sin revisar en más de 30 días (34) → W03 · Se revisan con la rutina de países
- 🔴 Radar regulatorio: Fechas previstas ya pasadas sin actualizar (1) → W03 · EEUU/ley_marco
- 🔴 Voces: Voces sin confirmar (30) → W06 · 17 llevan más de 14 días
- 🔴 Datos a mano: Liquidez de Japón y China (2) → W01 · JP (2026-10), CN (2026-10)
- 🔴 Explorador: JSON con dato viejo o sin fecha (más de 7 días) (46) → rutina de cada tema (ver explorador/frescura.json) · verdes 54, amarillos 27, rojos 19, grises 0. Rojos: bancos-eba, conflictos-gdelt
- 🟡 Radar regulatorio: Celdas sin dato (15) → W03 · Más huecos: IR 3, AR 2, SV 2, MX 2, AE 1
- 🟡 ETF de XRP: Serie diaria de flujos (último día) (5) → W21 · Último dato 2026-12-11; fuente SoSoValue (se lee con Chrome; si Cloudflare bloqu

## Bots con problema
- Despertador de la app

## Calendario: ya pasaron (10 días) y qué falta decidir
- 2026-12-07 · EE. UU.: el Senado vota si avanza el vehículo de la financiación tempo (medio) → ✓ revisado (hecho)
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
- 2026-12-14 · Cumbre del G20 en Miami (medio) → ⏳ SIN research: decidir (EV)
- 2026-12-15 · España: IPC definitivo de noviembre (INE) (medio) → ⏳ SIN research: decidir (EV)
«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).
Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.

## Calendario: próximos 14 días de impacto y qué los cubre
- 2026-12-16 · EE. UU.: ventas minoristas de noviembre (medio) → sin rutina: valorar research EV
- 2026-12-16 · Reino Unido: inflación (IPC de noviembre) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-16 · India-UE: firma prevista del acuerdo de libre comercio en Br (medio) → sin rutina: valorar research EV
- 2026-12-16 · UE: trílogo del euro digital (posible acuerdo político antes (medio) → sin rutina: valorar research EV
- 2026-12-17 · Reunión del BCE (alto) → cubre W01 (Tipos de interés)
- 2026-12-17 · Zona euro: IPCA definitivo de noviembre (Eurostat) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-17 · Reino Unido: decisión del Banco de Inglaterra (Bank Rate hoy (alto) → cubre W01 (Tipos de interés)
- 2026-12-17→12-18 · Consejo Europeo (17-18 dic, Bruselas) (medio) → sin rutina: valorar research EV
- 2026-12-17 · Noruega: decisión de tipos del Norges Bank (medio) → sin rutina: valorar research EV
- 2026-12-17 · México: decisión de tipos de Banxico (medio) → sin rutina: valorar research EV
- 2026-12-18 · Reunión del Banco de Japón (medio) → cubre W01 (Tipos de interés)
- 2026-12-20 · FMI: aprobación prevista del Directorio de la tercera revisi (medio) → sin rutina: valorar research EV

## Predicciones que vencen en 14 días
- ninguna

## Próximas fechas clave
- 2026-12-16 · EE. UU.: ventas minoristas de noviembre
- 2026-12-16 · Reino Unido: inflación (IPC de noviembre)
- 2026-12-16 · India-UE: firma prevista del acuerdo de libre comercio en Bruselas (visita de Modi)
- 2026-12-16 · UE: trílogo del euro digital (posible acuerdo político antes de fin de año)
- 2026-12-17 · Reunión del BCE
- 2026-12-17 · Zona euro: IPCA definitivo de noviembre (Eurostat)
- 2026-12-17 · Reino Unido: decisión del Banco de Inglaterra (Bank Rate hoy 4,00 %)
