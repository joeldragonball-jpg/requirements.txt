# PLANNING (autogenerado, no editar a mano) · 2027-01-02 12:02 UTC

Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. `/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.

## Vista en 5 grupos (C131)
**Hoy (máx. 3):** Gemini Evento: EE. UU.: fin del 119.º Congreso (límite para aprobar la Clarit
**Periódicas (próxima):** W07 01-02 · W10 01-02 · W01 01-04 · W02 01-05 · W03 01-06⚠ · W05 01-07 · W06 01-08 · W09 01-08 · W04 01-14 · W08 01-27
**Bloqueadas (2):** C507 (Joel elige) · C511 (Clave de Joel)
**Parciales (7):** C470 falta: Citi, CTO actual de Ripple, republicanos del Senad · C471 falta: Solo Bitvavo: su web pide una verificación anti-bo · C473 falta: Sin leer: FSRA (Abu Dabi) y CVM (Brasil); las Res. · C474 falta: Nota oficial o auto con las fechas de enero del ca · C483 falta: Descargar modelo (~1,4 GB, con permiso de Joel) y  · C506 falta: Línea de tiempo pasada el 1-ene-2027. Faltan: Noti · …
**Vigiladas (12, sin cerrar; las revisa W05 o W08):** C472 (12-18) · C261 (01-07) · C340 (01-07) · C341 (01-07) · C342 (01-07) · C68B (01-07) · C230 (01-26) · C245 (01-26)
**Hechas en 7 días (0):** ninguna
**Actividad real en 7 días:** 848 commits · 494 movimientos nuevos o reescritos · 61 voces añadidas (los lotes de actualidad no tienen fila en el plan)

## Hoy (sáb 2027-01-02): solo lo casi obligatorio
- R00 apertura ✓ · cierre ⏳ pendiente (desde las 22:00, cierre de EE. UU.) · racha 56 días
- Sin rutina fija hoy: elige por prioridad en las secciones de abajo.

## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)
- Gemini del día: toca **Evento: EE. UU.: fin del 119.º Congreso (límite para aprobar la Clarity en esta legislatura)** · prompt `research/gemini/NOTICIAS-DIA.md` · ⏳ pendiente
- Norma: 1 consulta ligera al día (unas 15 fuentes), sin repetirla. Rutina G (C20): una rotación por día; si Gemini avisa de límite o llegas al 80 %, se para por hoy y se anota en «parada». La cuota se comparte con NotebookLM.
- Aviso de límite (antes del 2026-10-27): Una consulta de ~47 fuentes lanzada 2-3 veces agotó el límite; la cuota ya estaba gastada en NotebookLM.
- Aviso de límite (2026-10-27): Tras W03 Sudáfrica+Indonesia, Deep Research queda desactivado hasta las 04:00 (hora de Madrid) del 27-oct, con el uso general en ~4 %. Hizo 200+ búsquedas web aunque el prompt pedía máx. 15 fuentes: el tope del prompt no se respeta. Límite oficial de Deep Research sin confirmar; de momento, 1 Deep Research por ventana (reinicio 04:00).
- Aviso de límite (2026-10-31): Joel propone probar 2 Deep Research al dia (lleva ~7 % semanal con Pro alto). Se prueba unos dias; si Gemini avisa de limite, vuelta a 1. Anotar en sesiones cada lanzamiento y si hubo aviso.

## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)
- W03 · Países (huecos del radar) · ~4 % · cada miércoles · último 2026-12-23 · ATRASADA · `research/prompts/W03-*.md`
- W08 · Auditoría mensual · ~4 % · última semana del mes · último 2026-12-30 · `research/prompts/W08-*.md`
Hechas en este periodo: W01, W02, W04, W05, W06, W07, W09, W10

## Research nuevo pendiente (por sección)
**Centro y revisión del cerebro (C)**
- C470 ◐ en parte · Bloque Voces: quién dijo qué y si se cumple ·   · ~ · ``
- C471 ◐ en parte · Bloque Cadenas: refrescar datos y completar fichas ·   · ~ · ``
- C473 ◐ en parte · Bloque Países y Latinoamérica ·   · ~ · ``
- C474 ◐ en parte · Bloque España: justicia, contratos, subvenciones y cuentas ·   · ~ · ``
- C476 · Bloque Diseño de la Órbita y el móvil ·   · ~ · ``
- C477 · Seguridad: tus pasos en los paneles (doble factor, tope de gasto, tokens, Worker ·   · ~ · ``
- C483 ◐ en parte · Modelo propio pequeño de noticias (verificado frente a bulo) y velas: aplazado a · Opus L · ~ · `Sigue CLAUDE.md (español, sin recomendaciones). Revisa cuántos ejemplos etiquetados hay en eventos/verificados.json y los votos del bot, y el resultado del experimento Kronos; propone modelo abierto, coste y prueba local con 100 noticias antes de entrenar nada. Sin API de Anthropic ni descargas sin permiso.`
- C506 ◐ en parte · Órbita · Rediseño: auditoría de 67 vistas y tres maquetas de Hoy, Cadenas y Voce · Opus L · ~≈8 % · `Sigue CLAUDE.md; sin API de Anthropic. El estilo elegido es Mezcla. Lee explorador/mezcla/ (base.js, pantallas.js, carcasa.js, montar.py; carpeta excluida en .git/info/exclude) y maqueta/rediseno/. Pasa la siguiente sección con datos vivos; se activa con ORBITA_MEZCLA=1 y se ve con python maqueta/orbita_prueba/abrir.py. Un solo escritor; no publiques sin su OK.`
- C507 ◐ en parte · Sala de control · Rediseño: auditoría de 11 pantallas, tres maquetas completas ( · Opus L · ~≈8 % · `Sigue CLAUDE.md; sin API de Anthropic. Lee maqueta/sala/AUDITORIA.md y mejoras.js. Aplica a scripts/sala_plantilla.html y scripts/sala_control.py la propuesta y las mejoras que Joel elija; publica solo estados, nunca textos de sesiones. No toques tareas programadas ni publiques sin su OK.`
- C511 · Petróleo al contado del tablero parado en el 15-dic: leer la EIA con su API · Sonnet S · ~1 % · `Sigue CLAUDE.md; sin API de Anthropic. Con el secreto EIA_API_KEY ya creado (no lo muestres), cambia _spot_eia de scripts/actualizar_paneles.py para leer api.eia.gov/v2, pásalo por paneles.yml y comprueba que la fecha del spot avanza.`
- C512 · Cartera: mejoras de estructura que faltan de la auditoría del 2-ene · Sonnet M · ~3 % · `Sigue CLAUDE.md; sin API de Anthropic. Mejoras 4-7 de la auditoría de estructura (Codex, 2-ene): avisar en el móvil cuando muestra una copia guardada; revisar lecturas-lentas.yml y votos.yml sin horario; separar los cálculos de cartera de app.py; dividir construir_movil.py por bloques. Una cada vez, con pruebas.`

## Auditorías abiertas
- E4 (Baja): Abierto: poner siempre el mes del contrato.
- E5 (Baja): Abierto: contar por canal de origen.
- D4 (Baja): Abierto. El canal Despeja La X sigue escrito de decenas de formas.
- D5 (Media): En parte. Singapur ya tiene enlace oficial; la celda BRICS resume a varios bancos y no admite uno solo.
- D6 (Media): Abierto. Nueve plazos vencen mañana, 31-dic (v014, v041, v286, v287, v290, v291, v447, v456, v761). Se cierran
- A3 (Baja): Abierto. Mismas 6 celdas con etapa y sin enlace, todas S: UE ETF, Indonesia (3), Egipto CBDC, Etiopía custodia
- A5 (Baja): Matizado. En 104 de 814 voces habla el canal, pero 261 llegaron a través de sus vídeos (32 %). El «94 de 792» 
- A7 (Baja): Abierto. 38 de 225 celdas sin etapa. El 27-dic se dividió entre 263, un total distinto; 24 de las 38 son de po
- B3 (Baja): Abierto: es una decisión de diseño de Joel.
- E8 (Baja): Abierto: fallo solo del mensaje final. El bucle de la línea 450 reutiliza la variable r; las comprobaciones se
- Auditoría mensual W08: última semana del mes (miércoles)

## Verificaciones abiertas ([VERIFICAR]; las cierra W05 o W08)
- ninguna anotada

## Verificaciones pendientes con antigüedad (noticias de prensa sin contrastar y [VERIFICAR]; se anotan en eventos/verificados.json)
- [alta] 2027-01-02 (0 d) · QatarEnergy, la empresa estatal de gas y petróleo de Catar, suspende el sábado 2-ene todas las operaciones en 
- [alta] 2027-01-02 (0 d) · El puerto de Sohar, en Omán, pide a los barcos que salgan a aguas internacionales después de la amenaza de Irá
- [alta] 2027-01-02 (0 d) · Según Bloomberg, el ejército de EE. UU. comunica a las navieras que suspende el apoyo de seguridad a los barco
- [alta] 2027-01-02 (0 d) · La represalia de Irán del sábado 2-ene alcanza a Israel y seis países árabes: Arabia Saudí, Emiratos, Catar, B
- [alta] 2027-01-02 (0 d) · Medios iraníes dan por muertos en los ataques a Saeed Jalili, antiguo jefe negociador nuclear, y a Ali Bagheri
- [media] 2026-10-25 (69 d) · [VERIFICAR] Precio y cierre de cada adquisición de Ripple sin precio publicado (Standard Custody, Palisade, So
- [media] 2026-10-25 (69 d) · [VERIFICAR] Integración de Chainlink CCIP en producción en SWIFT.
- [media] 2026-10-28 (66 d) · EE. UU. avisa al Golfo
- … y 70 más en el Seguimiento

## Qué se está quedando viejo (frescura)
- 🔴 Radar regulatorio: Celdas sin revisar en más de 30 días (18) → W03 · Se revisan con la rutina de países
- 🔴 Radar regulatorio: Fechas previstas ya pasadas sin actualizar (13) → W03 · UE/fiscal; HK/custodia; HK/fiscal; KR/fiscal
- 🔴 ETF de XRP: Serie diaria de flujos (último día) (9) → W21 · Último dato 2026-12-24; fuente SoSoValue (se lee con Chrome; si Cloudflare bloqu
- 🔴 Voces: Voces sin confirmar (30) → W06 · 23 llevan más de 14 días
- 🔴 Explorador: JSON con dato viejo o sin fecha (más de 7 días) (23) → rutina de cada tema (ver explorador/frescura.json) · verdes 65, amarillos 17, rojos 3, grises 3. Rojos: congreso-reuniones, espana-en
- 🟡 Radar regulatorio: Celdas sin dato (14) → W03 · Más huecos: IR 3, AR 2, SV 2, MX 2, BRICS 1

## Bots con problema
- ninguno

## Calendario: ya pasaron (10 días) y qué falta decidir
- 2026-12-23 · PCE de noviembre y PIB de EE. UU. (3.ª estimación) (medio) → ✓ revisado (hecho)
- 2026-12-23 · España: PIB del 3T (Contabilidad Nacional Trimestral, INE) (medio) → ✓ revisado (hecho)
- 2026-12-30 · España: IPC adelantado de diciembre (INE) (medio) → ✓ revisado (hecho)
- 2026-12-30 · EE. UU.: actas de la reunión de la Fed del 8-9 de diciembre (medio) → ✓ revisado (hecho)
- 2026-12-31 · DTCC: Collateral AppChain en producción (previsto en el 4T de 2026) (medio) → ⏳ SIN research: decidir (EV)
«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).
Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.

## Calendario: próximos 14 días de impacto y qué los cubre
- 2027-01-01→03-31 · Modelo 721 (criptomonedas en custodia extranjera) (medio) · EN CURSO → sin rutina: valorar research EV
- 2027-01-03 · EE. UU.: fin del 119.º Congreso (límite para aprobar la Clar (alto) → cubre W06 (Voces y predicciones)
- 2027-01-06 · Zona euro: IPCA adelantado de diciembre (Eurostat) (medio) → cubre W01 (Datos macro y tipos)
- 2027-01-08 · UE: posible fin del plazo de ESMA para servicios con stablec (medio) → cubre W03 (Regulación por países)
- 2027-01-08 · Empleo EE. UU. (informe de diciembre de 2026) (alto) → cubre W01 (Datos macro y tipos)
- 2027-01-09 · EE. UU.: entra en vigor la orden de FinCEN que veta las tran (medio) → sin rutina: valorar research EV
- 2027-01-12 · EE. UU.: subasta del Tesoro a 10 años (enero 2027) (medio) → cubre W02 (Deuda y subastas)
- 2027-01-12 · España: debate de investidura de Alberto Núñez Feijóo (12 y  (medio) → sin rutina: valorar research EV
- 2027-01-12 · EIA: previsiones de energía a corto plazo (STEO de enero) (medio) → cubre W10 (Energía y geopolítica)
- 2027-01-13 · Inflación EE. UU. (IPC de diciembre de 2026) (alto) → cubre W01 (Datos macro y tipos)
- 2027-01-13 · EE. UU.: subasta del Tesoro a 30 años (enero 2027) (medio) → cubre W02 (Deuda y subastas)
- 2027-01-13 · España: Javier Pérez Dolset declara ante el juez Pedraz (cas (medio) → sin rutina: valorar research EV

## Predicciones que vencen en 14 días
- #70 · 2027-01-03 · Adrian Wall (Digital Sovereignty Alliance), vía Cointelegraph
- #66 · 2027-01-04 · Richard Blumenthal (senador demócrata), cartas del 5-nov

## Próximas fechas clave
- 2027-01-03 · EE. UU.: fin del 119.º Congreso (límite para aprobar la Clarity en esta legislatura)
- 2027-01-06 · Zona euro: IPCA adelantado de diciembre (Eurostat)
- 2027-01-08 · Empleo EE. UU. (informe de diciembre de 2026)
- 2027-01-09 · EE. UU.: entra en vigor la orden de FinCEN que veta las transferencias con el exchange MEX
- 2027-01-12 · EE. UU.: subasta del Tesoro a 10 años (enero 2027)
- 2027-01-12 · España: debate de investidura de Alberto Núñez Feijóo (12 y 13 de enero)
- 2027-01-12 · EIA: previsiones de energía a corto plazo (STEO de enero)
