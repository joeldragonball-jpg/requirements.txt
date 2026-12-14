# PLANNING (autogenerado, no editar a mano) · 2026-12-14 05:46 UTC

Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. `/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.

## Vista en 5 grupos (C131)
**Hoy (máx. 3):** R00 Apertura del día · W01 Tipos de interés · Gemini Noticias XRP / XLM de las últimas 24 h
**Periódicas (próxima):** W01 12-14 · W02 12-15 · W03 12-16 · W05 12-17 · W06 12-18 · W09 12-18 · W10 12-19 · W08 12-23 · W04 12-24 · W07 01-02
**Bloqueadas (0):** ninguna
**Parciales (7):** C470 falta: Citi, CTO actual de Ripple, republicanos del Senad · C471 falta: Leer en Chrome el panel de Compound (tasa de ofert · C472 falta: FMI sobre Argentina (mediados de dic), India-UE (1 · C473 falta: Leer en la web oficial (HKMA/SFC, BCB/CVM, VARA/CB · C474 falta: Leer en congreso.es y los autos (403 en Confilegal · C475 falta: Desglose de TOXR y GXRP (7-dic: −14,07 M$ en total · …
**Vigiladas (11, sin cerrar; las revisa W05 o W08):** C261 (12-17) · C340 (12-17) · C341 (12-17) · C342 (12-17) · C68B (12-17) · C230 (12-25) · C245 (12-25) · C267 (12-25)
**Hechas en 7 días (0):** ninguna

## Hoy (lun 2026-12-14): solo lo casi obligatorio
- R00 apertura ⏳ pendiente · cierre ⏳ pendiente (desde las 22:00, cierre de EE. UU.) · racha 36 días
- Fija de hoy (lunes: semana de bancos centrales): **W01 Tipos de interés** (~2 %) · último 2026-12-07 · `research/prompts/W01-*.md`

## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)
- Gemini del día: toca **Noticias XRP / XLM de las últimas 24 h** · prompt `research/gemini/NOTICIAS-DIA.md` · ⏳ pendiente
- Norma: 1 consulta ligera al día (unas 15 fuentes), sin repetirla. Rutina G (C20): una rotación por día; si Gemini avisa de límite o llegas al 80 %, se para por hoy y se anota en «parada». La cuota se comparte con NotebookLM.
- Aviso de límite (antes del 2026-10-27): Una consulta de ~47 fuentes lanzada 2-3 veces agotó el límite; la cuota ya estaba gastada en NotebookLM.
- Aviso de límite (2026-10-27): Tras W03 Sudáfrica+Indonesia, Deep Research queda desactivado hasta las 04:00 (hora de Madrid) del 27-oct, con el uso general en ~4 %. Hizo 200+ búsquedas web aunque el prompt pedía máx. 15 fuentes: el tope del prompt no se respeta. Límite oficial de Deep Research sin confirmar; de momento, 1 Deep Research por ventana (reinicio 04:00).
- Aviso de límite (2026-10-31): Joel propone probar 2 Deep Research al dia (lleva ~7 % semanal con Pro alto). Se prueba unos dias; si Gemini avisa de limite, vuelta a 1. Anotar en sesiones cada lanzamiento y si hubo aviso.

## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)
- W08 · Auditoría mensual · ~4 % · última semana del mes · último 2026-11-25 · `research/prompts/W08-*.md`
- W01 · Tipos de interés · ~2 % · cada lunes · último 2026-12-07 · `research/prompts/W01-*.md`
- W02 · Deuda y subastas · ~2 % · cada martes · último 2026-12-08 · `research/prompts/W02-*.md`
- W03 · Países (huecos del radar) · ~4 % · cada miércoles · último 2026-12-09 · `research/prompts/W03-*.md`
- W05 · Verificación por lotes · ~3 % · cada jueves · último 2026-12-10 · `research/prompts/W05-*.md`
- W06 · Voces y predicciones · ~3 % · cada viernes · último 2026-12-11 · `research/prompts/W06-*.md`
- W09 · Resumen semanal · ~1,5 % · cada viernes · último 2026-12-11 · `research/prompts/W09-*.md`
- W10 · Energía y geopolítica · ~2 % · fin de semana · último 2026-12-12 · `research/prompts/W10-*.md`
Hechas en este periodo: W04, W07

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
- [media] 2026-10-25 (50 d) · [VERIFICAR] Precio y cierre de cada adquisición de Ripple sin precio publicado (Standard Custody, Palisade, So
- [media] 2026-10-25 (50 d) · [VERIFICAR] Integración de Chainlink CCIP en producción en SWIFT.
- [media] 2026-10-25 (50 d) · [VERIFICAR] Cloture CLARITY 49-50 en fuente oficial (senate.gov)
- [media] 2026-10-25 (50 d) · [VERIFICAR] Consulta DGT V0648-24 leída en petete
- [media] 2026-10-25 (50 d) · BOE DAC8 y modelos 172/175/721, relectura 24-nov
- [media] 2026-10-25 (50 d) · Texto definitivo de los modelos 172/175/721 y de DAC8 en el BOE
- [media] 2026-10-25 (50 d) · Consulta DGT V0648-24 leída en petete
- [media] 2026-10-25 (50 d) · Vigencia 2026 de la escala del ahorro
- … y 144 más en el Seguimiento

## Qué se está quedando viejo (frescura)
- 🔴 Radar regulatorio: Celdas sin revisar en más de 30 días (21) → W03 · Se revisan con la rutina de países
- 🔴 Radar regulatorio: Fechas previstas ya pasadas sin actualizar (2) → W03 · HK/politica; AE/politica
- 🔴 Voces: Voces sin confirmar (28) → W06 · 17 llevan más de 14 días
- 🔴 Explorador: JSON con dato viejo o sin fecha (más de 7 días) (39) → rutina de cada tema (ver explorador/frescura.json) · verdes 60, amarillos 24, rojos 15, grises 0. Rojos: bancos-eba, espana-empleados
- 🟡 Radar regulatorio: Celdas sin dato (15) → W03 · Más huecos: IR 3, AR 2, SV 2, MX 2, AE 1

## Bots con problema
- Paneles de datos

## Calendario: ya pasaron (10 días) y qué falta decidir
- 2026-12-02 · Reunión del RBI (India) (medio) → ✓ revisado (hecho)
- 2026-12-04 · Empleo EE. UU. (informe de noviembre) (alto) → ✓ revisado (hecho)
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
«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).
Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.

## Calendario: próximos 14 días de impacto y qué los cubre
- 2026-12-14→12-15 · Cumbre del G20 en Miami (medio) → cubre W03 (Regulación por países)
- 2026-12-14 · CFTC: fin de comentarios al ANPRM de mercados de criptoactiv (medio) → sin rutina: valorar research EV
- 2026-12-14 · Polygon: bifurcación Salvador (recupera POL de 5 direcciones (medio) → sin rutina: valorar research EV
- 2026-12-15 · España: IPC definitivo de noviembre (INE) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-15 · EE. UU.: precios de producción (IPP de noviembre) (medio) → sin rutina: valorar research EV
- 2026-12-16 · EE. UU.: ventas minoristas de noviembre (medio) → sin rutina: valorar research EV
- 2026-12-16 · Reino Unido: inflación (IPC de noviembre) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-16 · India-UE: firma prevista del acuerdo de libre comercio en Br (medio) → sin rutina: valorar research EV
- 2026-12-16 · UE: trílogo del euro digital (posible acuerdo político antes (medio) → sin rutina: valorar research EV
- 2026-12-17 · Reunión del BCE (alto) → cubre W01 (Tipos de interés)
- 2026-12-17 · Zona euro: IPCA definitivo de noviembre (Eurostat) (medio) → cubre W01 (Datos macro y tipos)
- 2026-12-17 · Reino Unido: decisión del Banco de Inglaterra (Bank Rate hoy (alto) → cubre W01 (Tipos de interés)

## Predicciones que vencen en 14 días
- ninguna

## Próximas fechas clave
- 2026-12-14 · Cumbre del G20 en Miami
- 2026-12-14 · CFTC: fin de comentarios al ANPRM de mercados de criptoactivos
- 2026-12-14 · Polygon: bifurcación Salvador (recupera POL de 5 direcciones bloqueadas)
- 2026-12-15 · España: IPC definitivo de noviembre (INE)
- 2026-12-15 · EE. UU.: precios de producción (IPP de noviembre)
- 2026-12-16 · EE. UU.: ventas minoristas de noviembre
- 2026-12-16 · Reino Unido: inflación (IPC de noviembre)
