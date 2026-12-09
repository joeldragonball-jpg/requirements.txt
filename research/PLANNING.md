# PLANNING (autogenerado, no editar a mano) · 2026-12-09 06:11 UTC

Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. `/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.

## Vista en 5 grupos (C131)
**Hoy (máx. 3):** R00 Apertura del día · W03 Países (huecos del radar) · Gemini Evento: Reunión de la Fed (FOMC) con proyecciones económicas
**Periódicas (próxima):** W03 12-09 · W04 12-10 · W05 12-10 · W06 12-11⚠ · W09 12-11 · W10 12-12 · W01 12-14 · W02 12-15 · W08 12-23 · W07 01-02
**Bloqueadas (0):** ninguna
**Parciales (6):** C470 falta: Citi, CTO actual de Ripple, republicanos del Senad · C471 falta: Coinbase Earn y Bitvavo (403), Compound, cuadrar l · C472 falta: FMI sobre Argentina (mediados de dic), India-UE (1 · C473 falta: Novedad oficial de Hong Kong, Brasil, Emiratos y E · C474 falta: Causas sin releer (pieza de Cerdán, Adif, Guardia  · C475 falta: Flujos diarios por emisor, custodio de XRPC y XRPR
**Vigiladas (11, sin cerrar; las revisa W05 o W08):** C261 (12-10) · C340 (12-10) · C341 (12-10) · C342 (12-10) · C68B (12-10) · C230 (12-25) · C245 (12-25) · C267 (12-25)
**Hechas en 7 días (0):** ninguna

## Hoy (mié 2026-12-09): solo lo casi obligatorio
- R00 apertura ⏳ pendiente · cierre ⏳ pendiente (desde las 22:00, cierre de EE. UU.) · racha 31 días
- Sin rutina fija hoy: elige por prioridad en las secciones de abajo.

## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)
- Gemini del día: toca **Evento: Reunión de la Fed (FOMC) con proyecciones económicas** · prompt `research/gemini/NOTICIAS-DIA.md` · ⏳ pendiente
- Norma: 1 consulta ligera al día (unas 15 fuentes), sin repetirla. Rutina G (C20): una rotación por día; si Gemini avisa de límite o llegas al 80 %, se para por hoy y se anota en «parada». La cuota se comparte con NotebookLM.
- Aviso de límite (antes del 2026-10-27): Una consulta de ~47 fuentes lanzada 2-3 veces agotó el límite; la cuota ya estaba gastada en NotebookLM.
- Aviso de límite (2026-10-27): Tras W03 Sudáfrica+Indonesia, Deep Research queda desactivado hasta las 04:00 (hora de Madrid) del 27-oct, con el uso general en ~4 %. Hizo 200+ búsquedas web aunque el prompt pedía máx. 15 fuentes: el tope del prompt no se respeta. Límite oficial de Deep Research sin confirmar; de momento, 1 Deep Research por ventana (reinicio 04:00).
- Aviso de límite (2026-10-31): Joel propone probar 2 Deep Research al dia (lleva ~7 % semanal con Pro alto). Se prueba unos dias; si Gemini avisa de limite, vuelta a 1. Anotar en sesiones cada lanzamiento y si hubo aviso.

## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)
- W06 · Voces y predicciones · ~3 % · cada viernes · último 2026-11-25 · ATRASADA · `research/prompts/W06-*.md`
- W08 · Auditoría mensual · ~4 % · última semana del mes · último 2026-11-25 · `research/prompts/W08-*.md`
- W03 · Países (huecos del radar) · ~4 % · cada miércoles · último 2026-12-02 · `research/prompts/W03-*.md`
- W05 · Verificación por lotes · ~3 % · cada jueves · último 2026-12-04 · `research/prompts/W05-*.md`
- W09 · Resumen semanal · ~1,5 % · cada viernes · último 2026-12-04 · `research/prompts/W09-*.md`
- W10 · Energía y geopolítica · ~2 % · fin de semana · último 2026-12-05 · `research/prompts/W10-*.md`
Hechas en este periodo: W01, W02, W04, W07

## Research nuevo pendiente (por sección)
**Centro y revisión del cerebro (C)**
- C450 · Rutinas W20-W24: comprobar si .claude/settings.json evita la espera de permiso,  · Joel S · ~~0,5 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (apartado Automatización). 1) Mira con list_task_runs las ejecuciones de W20b, W23, W22 y W12 de esta noche y del 7-dic: ¿terminan o se quedan ~48 min esperando? Con list_events localiza la herramienta que pedía permiso. 2) Propón a Joel (sin aplicarlo sin su OK) la lista mínima que falte en .claude/settings.json (por ejemplo Bash(PYTHONIOENCODING=utf8 python *), Bash(cd *), Bash(head *), Bash(tail *), Bash(mkdir *), herramientas mcp del navegador) y las denegaciones (Edit/Write en privado/**, Bash(git clean*), Bash(git config*), Bash(git remote*), Bash(git branch -D*)). Avisa de que Bash(python *) equivale a ejecutar cualquier código. 3) Compara en la app el modo de permisos de R00/W12/W14 (terminan en 2-4 min) con el de W20-W24. 4) Con OK de Joel, mueve W16 al día 11 y W19 al 12 para que no coincidan con W05 el 10-dic.`
- C470 ◐ en parte · Bloque Voces: quién dijo qué y si se cumple ·   · ~ · ``
- C471 ◐ en parte · Bloque Cadenas: refrescar datos y completar fichas ·   · ~ · ``
- C472 ◐ en parte · Bloque Cumbres y geopolítica ·   · ~ · ``
- C473 ◐ en parte · Bloque Países y Latinoamérica ·   · ~ · ``
- C474 ◐ en parte · Bloque España: justicia, contratos, subvenciones y cuentas ·   · ~ · ``
- C475 ◐ en parte · Bloque ETF: flujos y productos ·   · ~ · ``
- C476 · Bloque Diseño de la Órbita y el móvil ·   · ~ · ``
- C477 · Seguridad: tus pasos en los paneles (doble factor, tope de gasto, tokens, Worker ·   · ~ · ``

## Auditorías abiertas
- B1 (Media): Buscar la URL vigente (InfoLEG / CNV); si no se lee, bajar a [VERIFICAR]. No se ha tocado: ambos archivos los 
- B2 (Media): Leer el PDF en el navegador, fijar moneda y fecha, y añadir url; si no cuadra, bajar a S. [VERIFICAR]
- B3 (Baja): Decidir si se añade campo estado; hoy lo cubre informes/predicciones.md.
- B4 (Baja): Mantener [VERIFICAR] o vaciar la celda.
- Auditoría mensual W08: última semana del mes (miércoles)

## Verificaciones abiertas ([VERIFICAR]; las cierra W05 o W08)
- ninguna anotada

## Verificaciones pendientes con antigüedad (noticias de prensa sin contrastar y [VERIFICAR]; se anotan en eventos/verificados.json)
- [alta] 2026-12-08 (1 d) · La SEC propone reglas para que los brokers custodien cripto.
- [alta] 2026-12-08 (1 d) · EE. UU. aprueba la norma definitiva sobre cripto en los planes 401(k).
- [media] 2026-05-16 (207 d) · China y EE. UU. acordaron recortar aranceles a escalas equivalentes
- [media] 2026-10-07 (63 d) · El RBI subió el repo 25 pb a 5,50 % el 7-oct-2026 (6-0).
- [media] 2026-10-07 (63 d) · El RBI subió el repo a 5,50 % el 7-oct-2026 con postura de «calibrated tightening».
- [media] 2026-10-16 (54 d) · Hungría con Magyar bloquea clusters de Ucrania y apoya prorrogar sanciones
- [media] 2026-10-25 (45 d) · [VERIFICAR] Precio y cierre de cada adquisición de Ripple sin precio publicado (Standard Custody, Palisade, So
- [media] 2026-10-25 (45 d) · [VERIFICAR] Integración de Chainlink CCIP en producción en SWIFT.
- … y 147 más en el Seguimiento

## Qué se está quedando viejo (frescura)
- 🔴 Radar regulatorio: Celdas sin revisar en más de 30 días (11) → W03 · Se revisan con la rutina de países
- 🔴 Radar regulatorio: Fechas previstas ya pasadas sin actualizar (2) → W03 · EEUU/custodia; AU/politica
- 🔴 Voces: Voces sin confirmar (39) → W06 · 24 llevan más de 14 días
- 🔴 Explorador: JSON con dato viejo o sin fecha (más de 7 días) (35) → rutina de cada tema (ver explorador/frescura.json) · verdes 63, amarillos 26, rojos 9, grises 0. Rojos: bancos-eba, espana-empleados,
- 🟡 Radar regulatorio: Celdas sin dato (15) → W03 · Más huecos: IR 3, AR 2, SV 2, MX 2, AE 1
- 🟡 ETF de XRP: Serie diaria de flujos (último día) (5) → W21 · Último dato 2026-12-04; fuente SoSoValue (se lee con Chrome; si Cloudflare bloqu

## Bots con problema
- Votos de noticias, Paneles de datos

## Calendario: ya pasaron (10 días) y qué falta decidir
- 2026-11-29 · España: elecciones generales anticipadas (alto) → ✓ revisado (hecho)
- 2026-11-29 · OPEP+: reunión mensual (fecha según prensa) (medio) → ◐ rutina ejecutada (W10 del 2026-12-05); dato sin marcar como leído
- 2026-12-01 · Zona euro: IPCA adelantado de noviembre (Eurostat) (medio) → ✓ revisado (hecho)
- 2026-12-02 · Reunión del RBI (India) (medio) → ✓ revisado (hecho)
- 2026-12-04 · Empleo EE. UU. (informe de noviembre) (alto) → ✓ revisado (hecho)
- 2026-12-07 · EE. UU.: el Senado vota si avanza el vehículo de la financiación tempo (medio) → ⏳ SIN research: decidir (EV)
- 2026-12-08 · EIA: perspectivas de energía a corto plazo (STEO de diciembre) (medio) → ⏳ SIN research: decidir (EV)
- 2026-12-08 · Australia: decisión del RBA sobre el tipo de efectivo (4,85 % vigente) (medio) → ⏳ SIN research: decidir (EV)
- 2026-12-08 · EE. UU.: subasta de notas del Tesoro a 10 años (reapertura) (medio) → ◐ rutina ejecutada (W02 del 2026-12-08); dato sin marcar como leído
«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).
Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.

## Calendario: próximos 14 días de impacto y qué los cubre
- 2026-12-09 · Reunión de la Fed (FOMC) con proyecciones económicas (alto) → cubre W01 (Tipos de interés)
- 2026-12-09 · Decisión del Banco de Canadá (tipo a un día) (medio) → cubre W01 (Tipos de interés)
- 2026-12-09 · Brasil: decisión del Copom sobre la Selic (medio) → cubre W01 (Tipos de interés)
- 2026-12-10 · Inflación EE. UU. (IPC de noviembre) (alto) → cubre W01 (Datos macro y tipos)
- 2026-12-10 · Suiza: evaluación de política monetaria del SNB (medio) → sin rutina: valorar research EV
- 2026-12-10 · EE. UU.: subasta de bonos del Tesoro a 30 años (reapertura) (medio) → cubre W02 (Deuda y subastas)
- 2026-12-11 · EE. UU.: vence la financiación federal temporal (resolución  (medio) → sin rutina: valorar research EV
- 2026-12-11 · AIE: informe mensual del petróleo (diciembre) (medio) → cubre W10 (Energía y geopolítica)
- 2026-12-14→12-15 · Cumbre del G20 en Miami (medio) → cubre W03 (Regulación por países)
- 2026-12-14 · CFTC: fin de comentarios al ANPRM de mercados de criptoactiv (medio) → sin rutina: valorar research EV
- 2026-12-15 · España: IPC definitivo de noviembre (INE) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-15 · EE. UU.: precios de producción (IPP de noviembre) (medio) → sin rutina: valorar research EV

## Predicciones que vencen en 14 días
- #18 · 2026-12-09 · Minutas del FOMC (16-sep), federalreserve.gov

## Próximas fechas clave
- 2026-12-09 · Reunión de la Fed (FOMC) con proyecciones económicas
- 2026-12-09 · Decisión del Banco de Canadá (tipo a un día)
- 2026-12-09 · Brasil: decisión del Copom sobre la Selic
- 2026-12-10 · Inflación EE. UU. (IPC de noviembre)
- 2026-12-10 · Suiza: evaluación de política monetaria del SNB
- 2026-12-10 · EE. UU.: subasta de bonos del Tesoro a 30 años (reapertura)
- 2026-12-11 · EE. UU.: vence la financiación federal temporal (resolución continuada)
