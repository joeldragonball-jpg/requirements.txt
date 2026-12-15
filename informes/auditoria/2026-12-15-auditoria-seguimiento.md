# Auditoría del Seguimiento, capas y actualidad · 15-dic-2026

Sesión de auditoría de **solo lectura** (Opus 5.5, 15-dic-2026, tarde-noche, hora de Madrid). Lo único que escribe es este informe. No he tocado `explorador/`, `research/` ni `cerebro/` y no he lanzado workflows ni nada que llame a la API de Anthropic. Repo PÚBLICO: aquí no aparece la tesis de Joel ni ninguna recomendación de compra o venta.

**Etiquetas:** [P] primaria · [D] dato calculado aquí con script sobre los JSON del repo · [S] secundaria · [RAZONADO] · [ESPECULACIÓN] · [VERIFICAR].
**Base medida** (todo [D], contado con Python sobre los archivos tal como estaban hoy a las ~19:15): `docs/movil/seguimiento.json` (generado 18:12 UTC), `research/PLANNING.md` (18:13 UTC), `research/tareas.csv` (613 filas), `explorador/datos.json` (837 movimientos), `voces.json` (689 voces), `cumbres.json` (51 cumbres y 170 próximas citas), `bancos-centrales.json` (20 fichas), `regulacion.json` (225 celdas), `cadenas.json` (16 redes), `frescura.json`, las 24 rutinas de `C:\Users\HP\.claude\scheduled-tasks\*\SKILL.md` y su historial de ejecuciones (herramienta de tareas programadas de la app).

> **Aviso de método:** al empezar ejecuté `git log` (solo lectura) para ver la actividad de la última semana, antes de fijarme en que el encargo decía «no uses git». No cambió nada del repo, pero lo dejo dicho. Por la misma regla **no** he revisado los `git stash` pendientes (C451).

---

## 0. Resumen en 15 líneas

1. **El «98 % hecho» es real, pero engaña:** 433 hechas frente a 10 abiertas (97,7 %) [D]. De las 10 abiertas, **4 ya podrían cerrarse o pasar a «vigilada»** (C450, C472, C475 y buena parte de C479). Las de verdad pendientes son C470, C471, C473, C474 y C476 (diseño). **C477 la tienes que hacer tú.**
2. **El Seguimiento no ve el trabajo de esta semana.** Dice «Hechas en 7 días: 0» y «Bloqueadas: 0», cuando del 8 al 15-dic hay más de 130 commits con 145 movimientos y 252 voces nuevas o revisadas. El generador solo cuenta una fila si su detalle dice «Hecho AAAA-MM-DD», y los lotes de actualidad no se anotan como filas.
3. **🔴 Dato desfasado en Bancos centrales:** la ficha de la Fed sigue diciendo «Tipo vigente 3,75-4,00 % (28-oct)», pero la Fed **subió a 4,00-4,25 % el 9-dic**. Lo dicen `cumbres.json`, `datos.json` y `regulacion.json` [P, federalreserve.gov, según el repo]. Pasa lo mismo con SNB, BCB y BoE: los `datos_vivos` no se tocan después de cada decisión. Además, el semáforo de frescura pinta el archivo en verde porque toma como «fecha del dato» una cita futura del calendario.
4. **🔴 El cierre diario (R00) corre antes del cierre de Wall Street.** Está programado a las 21:40 (+ hasta 9 min de margen aleatorio), y la bolsa de EE. UU. cierra a las 22:00 hora de Madrid. El propio planning dice «desde las 22:00».
5. **🔴 La cuota semanal se agota al final de la semana.** El 14-dic (domingo) se saltaron R00 cierre, W12, W20b, W22 y W23 (cuota al 89-90 %). El 15-dic, con la cuota ya reiniciada (~10 %), todo volvió a correr. Las rutinas se paran a umbrales distintos (85 % unas, 90 % otras) y ninguna tiene prioridad sobre las demás.
6. **Voces: demasiado peso de un solo canal.** Despeja La X / David Martínez son **247 de 689 voces (36 %)**, **27 de las 30 «sin confirmar»** y **las 5 «contradichas»** [D]. El 6-dic eran el 13 % de 423.
7. **Voces sin geopolítica:** ninguna voz lleva la capa `energia` ni `liquidez`, y solo 5 llevan `politica` y 5 `riesgos`. Las declaraciones de Irán, OPEP+, Putin o la OTAN viven solo dentro de `cumbres.json` y no entran en el seguimiento dicho → hecho.
8. **País sin rellenar:** el 66 % de los movimientos de los últimos 7 días (95 de 145) no tiene `pais_id`. En total son 228 de 837 (27 %). Con eso, el filtro por país de la Órbita no sirve para la actualidad.
9. **Calidad:** 265 movimientos sin URL (32 %; solo 10 de diciembre), 58 sin nivel, 1 con fecha futura (2027-04-18). El «nivel R» (razonado) aparece 167 veces: 86 en hipótesis de cumbres, 53 en voces y 25 en lecturas de Cadenas. Está bien usado, pero el validador lo cuenta como «sin fuente verificable».
10. **Actualidad: los huecos más claros** son las salidas a bolsa (0 movimientos), los chips (0 en 7 días), Strategy (1), el Congreso como fuente diaria (no hay RSS de congress.gov ni de la Casa Blanca) y **una lista de cuentas de X para seguir cada día, que no existe** (en todo el repo solo hay 32 @cuentas sueltas).
11. **Cumbres:** 9 citas pasadas siguen sin cierre claro, hay citas duplicadas (FMI-Argentina ×3, tregua EE. UU.-China ×3, G20 día 2 ×3) y **falta la Conferencia Central de Trabajo Económico de China** (suele ser a mediados de diciembre [VERIFICAR fecha de 2026]).
12. **Predicciones cumplidas que siguen abiertas:** la n.º 32 (acuerdo sobre el euro digital antes de fin de 2026) se cumplió el 10-dic, y la n.º 77 («la Fed va a apretar») el 9-dic, pero las dos siguen «abiertas».
13. **Las rutinas ya no se cuelgan:** desde el 10-dic, W20, W20b, W21, W22, W23 y W24 terminan «succeeded». El problema de permisos de C450 parece resuelto. Lo que queda de C450 (mover W16 y W19) ya no hace falta este año.
14. **Hay choques de horario:** W25 y W21 caen el sábado a las ~12:35, y W12 (volcado) corre antes que R00 cierre y W22, así que lo del día no entra en la Órbita hasta el día siguiente.
15. **Las dos mejoras de más valor y menos coste:** (a) actualizar `datos_vivos` justo después de cada decisión de un banco central y que la frescura lo mida bien; (b) mover R00 cierre a las 22:15 y W12 al final de la noche. Las dos son de esfuerzo S.

---

## 1. Las pendientes del Seguimiento («98 % hecho»)

**Cifras** [D, `seguimiento.json` › `resumen`]: 433 hechas, 10 abiertas (3 sin empezar y 7 en parte); 433/443 = 97,7 %. Fuera de ese porcentaje quedan 11 vigiladas, 13 aparcadas, 7 programadas y 76 «agrupadas», que ya se cuentan dentro de los bloques C470-C476.

| ID | Qué es | Causa real de que siga abierta | Qué la cierra | Coste estimado | Veredicto |
|---|---|---|---|---|---|
| **C450** | Rutinas W20-W24: permisos y separar W05/W16/W19 | Diagnóstico del 8-dic: seis tareas sin modo «Auto» se paraban al primer comando | **Ya está resuelto en la práctica.** Desde el 10-dic, W20, W20b, W21, W22, W23 y W24 acaban «succeeded» en 1-6 min (historial de la app). Solo hubo «stopped» el 8 y el 9-dic. Mover W16/W19 ya no hace falta: W19 es anual (la próxima vez será el 10-dic-2027, viernes) y W16 cae el 10-ene-2027 (domingo, sin choque) | 0,1 % (anotarlo) | **Cerrar** |
| **C470** | Bloque Voces: quién dijo qué y si se cumple | Bolsa de cosas sueltas: Citi, CTO actual de Ripple, republicanos del Senado, fondo de Schwab en la SEC y aviso de ICE sobre USDC (21-dic) | Dividirla: ICE/USDC como **vigilada con fecha 21-dic**; Schwab, una búsqueda en EDGAR (Chrome); Citi, CTO y republicanos, tres voces nuevas con fuente primaria (X oficial, senate.gov) | ~2-3 % | Mantener, pero dividida |
| **C471** | Bloque Cadenas: datos y fichas | Cifras de terceros que no cuadran (Compound 3,22 % frente a 2,21 %; Blend 32,5 M$ frente a 15,33 M$) y 403 (Bitvavo) | **No se van a cuadrar:** dos agregadores miden cosas distintas. Lo que la cierra es dejar las dos cifras con fuente y hora y una nota de por qué difieren. Lo de mBridge, Nexus y Agorá es lectura en la web oficial | ~2 % | Mantener; cerrar con «discrepancia documentada» |
| **C472** | Bloque Cumbres y geopolítica | Espera a que pasen eventos: FMI-Argentina (Directorio la semana del 14-dic), India-UE (firma prevista el 16-dic [S]) y pagos BRICS | Que pasen esos eventos. W21 ya los vigila a diario | ~0,5 % | **Pasar a «vigilada» (próxima revisión el 18-dic)** |
| **C473** | Bloque Países y Latinoamérica | Lo del 9-dic se vio solo por buscador (HKMA/SFC, BCB/CVM, VARA/CBUAE) y sigue abierta la fecha de la DAF Act de Australia (8 o 9-abr-2027) | **W03 corre mañana (16-dic):** que lea esas cuatro webs oficiales. Para Australia, poner las dos fechas, cada una con su fuente | ~3 % (dentro de W03) | Mantener; la cierra W03 |
| **C474** | Bloque España: justicia, contratos y cuentas | 403 en Confilegal e idealista; votación de los RDL 42-45 prevista el 22-dic [S]; citaciones en enero | La votación del 22-dic (congreso.es) y las citaciones de enero. Lo bloqueado por 403 se lee en Chrome o se deja anotado | ~2 % | **Pasar a «vigilada» con fecha 22-dic** |
| **C475** | Bloque ETF: flujos y productos | Falta el desglose de TOXR y GXRP del 7-dic y del 1-3 dic | W25 (sábados) y W13 (lunes) ya leen SoSoValue. Si el desglose por fondo no se publica, anotarlo («no publicado por fondo») y cerrar | ~0,5 % | **Cerrar** con nota |
| **C476** | Bloque Diseño de la Órbita y el móvil | Nadie la ha empezado: reúne 8 mejoras (C162, C221, C222, C223, C236, C354, C461 y C465) y su prioridad es baja (memoria: «contenido del tablero antes que diseño») | Separarla. Lo único urgente para la actualidad es **C465 (portada corta del móvil con EE. UU., cumbres y noticias)**. C354 necesita que mires la tablet. C223 (rendimiento) es la más cara | Todo junto ~15 %; solo C465, ~3 % | Mantener; empezar por C465 |
| **C477** | Seguridad: tus pasos en los paneles | Depende solo de ti (doble factor, tope de gasto, tokens, Worker de votos; guía en `privado/`) | Que lo hagas tú: 30-60 min, sin coste de Claude | 0 % (Claude) | **Debería salir como «Bloqueada: Joel»**: hoy no sale porque su campo `bloqueo` está vacío |
| **C479** | Auditoría de todas las voces | La fila está **desfasada**: de lo que dice que falta, el 14-dic ya se hizo v547 (8-K de Strategy, confirmada), v485 (FMI-Argentina), v581/v582 (posts originales leídos), v633/v634/v641 (recotejadas) y v086. Las fichas de FMI Bangkok y Sibos 2026 ya existen en `cumbres.json` | Faltan unas 30 voces bloqueadas por 403 o vídeos sin transcripción, el total de RLUSD (v332) y la causa de la caída del TVL de Blend [VERIFICAR]. Actualizar la fila y hacer un último lote | ~3-4 % (Sonnet) | Mantener; muy avanzada |

**Coste total para cerrar las 10:** ~14-16 % semanal de Claude si se hace todo C476, o ~5-6 % sin C476. Las que se cierran solo anotándolas (C450, C472, C475): ~1 %.

**Dos fallos del propio Seguimiento** (afectan a cómo lees el 98 %):
- **«Hechas en 7 días: 0»:** `construir_seguimiento.py` (función `grupos`, ~línea 700) solo cuenta una fila «hecha» si su `detalle` lleva `Hecho AAAA-MM-DD`. Los lotes de actualidad del 8 al 15-dic (lotes 5-12 de voces, 30 voces del lote 10, auditoría de 183 voces el 13-dic) no se anotan como filas. **Arreglo:** que la sección lea también los informes de `informes/rutinas/` y `informes/research/` de los últimos 7 días, o abrir una fila diaria «Actualidad AAAA-MM-DD» con el recuento.
- **«Bloqueadas: 0»:** C450 (modelo «Joel») y C477 («Lo haces tú») dependen de ti, pero el generador solo mira la columna `bloqueo`, que está vacía en las dos. **Arreglo:** que también cuente como bloqueada una fila con `modelo = Joel` o con «Lo haces tú» en `falta`.

---

## 2. Avance frente al plan por tema

### 2.1 Rutinas del plan W01-W10 (`seguimiento.json` › `rutinas`)
Ninguna va atrasada [D]. Últimas: W01 14-dic, W02 15-dic, W03 9-dic (próxima 16-dic), W04 10-dic, W05 10-dic, W06 11-dic, W07 5-dic, W08 25-nov, W09 11-dic, W10 12-dic.
- **Discrepancia:** el planning pone W08 el **23-dic**, pero su SKILL solo actúa el **último miércoles del mes**, y ese es el **30-dic** (el 23 «dentro de 7 días sigue siendo diciembre»). Una de las dos fechas está mal: o se corrige el planning o se adelanta la regla.

### 2.2 Filas de `tareas.csv` por tema (prefijo del título) [D]
| Tema | Filas | Hechas | Agrupadas en bloque | Vigiladas / aparcadas | Lectura |
|---|---|---|---|---|---|
| Centro (tablero general) | 105 | 76 | 13 | 2 / 5 | Bien. Lo aparcado son ideas de producto o familia (C95, C96, C107…) |
| Cadenas | 50 + 6 (Órbita › Cadenas) | 43 | 9 | 4 / 0 | Bien; lo que queda está en C471 |
| Órbita (diseño) | 42 | 27 | 12 | 2 / 1 | **El tema con menos avance**: todo está en C476, sin empezar |
| Países | 16 | 8 | 7 | 1 / 0 | La mitad está dentro de C473 |
| España | 8 + vigiladas C68B, C230, C245 | 8 | — (C474) | 3 / 0 | Las vigiladas esperan respuestas de transparencia; 6 JSON de España en rojo o amarillo (§4) |
| Cumbres | 6 | 4 | 2 | 0 | Al día por W21 (diaria) |
| Voces | 5 | 5 | — | — | El trabajo va por lotes (C470, C479) y no por filas |
| PROFUNDO (informes largos) | 18 | 17 | — | 0 / 1 | Terminado |
| Rutinas recurrentes y programadas | 25 + 7 | — | — | — | W20-W25 y C456/C457 funcionando |

### 2.3 Avance por tema frente a la prioridad de Joel (ACTUALIDAD primero) [RAZONADO sobre los recuentos]
| Prioridad | Estado | Evidencia [D] |
|---|---|---|
| Voces de X y YouTube | 🟢 mucho volumen / 🟡 poca diversidad | 252 voces añadidas o revisadas en 7 días; 36 % de un solo canal; solo 49 voces con fuente en X |
| Cumbres | 🟢 | 51 cumbres; W21 diaria; seguimiento del 14-dic en 11 fichas |
| Geopolítica | 🟡 | Ormuz/Irán: 13 movimientos en 7 días; Ucrania/Rusia: 5. Casi sin voces (capa `politica` = 5 voces) |
| Bancos centrales | 🟡 | Calendario al día, pero `datos_vivos` desfasados (§4.4) |
| EE. UU. | 🟢 en volumen | 201 movimientos con US (el país más cubierto); 22 en 7 días |
| China | 🟡 | 20 movimientos en total y 4 en 7 días; falta la Conferencia de Trabajo Económico |
| Singapur | 🔴 en actualidad | 19 movimientos en total, **1** en 7 días; 9 voces en total |
| Europa | 🟢 | 42 movimientos UE + 14 zona euro; euro digital y PSR seguidos |
| Histórico | 🟢 | 783 movimientos de 2026 y 54 anteriores; R48 y estudio de caídas |

---

## 3. Cobertura por capa, por país y por tipo

### 3.1 Por capa (`datos.json` › `movimientos` + `voces.json` › `capas`) [D]
| Capa | Movim. | Últimos 30 d | Último | Nivel P / S / sin nivel | Sin URL | Voces | Lectura |
|---|---|---|---|---|---|---|---|
| reg | 131 | 51 | 15-dic | 90 / 33 / 8 | 42 | 308 | Fuerte |
| politica | 108 | 53 | **2027-04-18** (error) | 80 / 19 / 8 | 56 | **5** | Muchos hechos, **sin voces** |
| liquidez | 103 | 61 | 15-dic | 65 / 36 / 2 | 35 | **0** | Muchos hechos, **sin voces**; S alto (35 %) |
| token | 85 | 42 | 15-dic | 59 / 20 / 6 | 7 | 184 | Fuerte |
| stable | 65 | 24 | 15-dic | 45 / 11 / 9 | 12 | 139 | Bien |
| puente | 65 | 31 | 15-dic | 44 / 11 / 10 | 3 | 52 | Bien; **32 de 65 sin país** |
| energia | 63 | 34 | 14-dic | 32 / 30 / 0 | 30 | **0** | **Floja en calidad:** S = 48 %, 61 de 63 son «anuncio», sin voces |
| riesgos | 52 | 25 | 15-dic | 40 / 4 / 8 | 16 | 5 | Bien en hechos; los escenarios son ESP (correcto) |
| deuda | 51 | 18 | **11-dic** | 45 / 5 / 1 | 36 | 63 | Va más lenta (W02 semanal); 70 % sin URL |
| fondos | 34 | 11 | 15-dic | 24 / 8 / 2 | 5 | 79 | **Floja** para la actividad real de ETF (TOXR, GXRP, 13F) |
| cbdc | 33 | 9 | 15-dic | 25 / 7 / 1 | 15 | 54 | **Floja** en volumen; el euro digital tira de ella |
| custodia | 27 | 9 | 15-dic | 21 / 3 / 3 | 7 | 72 | **Floja** |
| deposit | 20 | 7 | 15-dic | 15 / 5 / 0 | 1 | 48 | **La más floja**, aunque las voces dicen que los depósitos tokenizados «superarán a las stablecoins» (v634) |

**Qué faltaría en las capas flojas** [RAZONADO]:
- **deposit:** fuentes primarias de JPM Kinexys (JPMD en Base), Citi Token Services, HSBC Tokenised Deposit Service, Partior y SBI. Hoy hay 1 en producción, 1 piloto y 1 plan dentro de `capas`. Es la capa que más se cita en las voces sin tener hechos detrás (48 voces frente a 20 movimientos).
- **custodia:** custodios de los ETF de XRP (leídos en la SEC el 9-dic: Coinbase Custody, BitGo, Anchorage) y regla de custodia de la SEC. Pasar esas lecturas a movimientos.
- **cbdc:** e-CNY (cifras del PBoC), rupia digital (1 mención en todo el repo, según la auditoría del 6-dic), Digital Dirham (fecha del 31-dic en `bancos-centrales.json` › CBUAE, pero sin movimiento).
- **fondos:** flujos semanales de ETF (W25) como movimiento resumen («semana del X: BTC −…, XRP +…»), 13F del 4T a partir del 15-feb-2027, y salidas a bolsa y ETF nuevos (hoy 0).
- **energia:** subir de S a P con EIA, AIE, OPEP y PortWatch, y añadir voces (ministro saudí, Irán, CENTCOM) con capa `energia`.
- **liquidez y politica en voces:** añadir la capa correspondiente a las declaraciones de Powell/Warsh, Lagarde, Ueda, Trump y Xi, aunque hoy estén solo en cumbres.

### 3.2 Por país [D]
**Movimientos (837):** sin país 228 (27 %) · US 201 · Internacional 83 · ES 73 · EU 42 · JP 26 · RU 26 · IR 22 · CN 20 · SG 19 · GB 18 · HK 15 · FR 14 · EA 14 · AE 14 · BR 13 · IN 13 · KR 11 · DE 11 · el resto ≤7.
**Últimos 7 días (145):** **sin país 95 (66 %)** · US 22 · EU 6 · INT 5 · IR 4 · CN 4 · CH 3 · BR 2 · IN 2 · SG 1 · ES 1.
**Voces** (no tienen campo de país; recuento aproximado por palabras clave en `quien` y `texto`, así que es orientativo): EE. UU. 278 · Ripple/Stellar/XRPL 113 · Internacional (BIS/FMI/FSB/Swift) 58 · UE 54 · Japón 17 · China 15 · Latam 14 · Rusia 14 · España 12 · Hong Kong 10 · Reino Unido 10 · Singapur 9 · Corea 9 · Golfo 4 · India 2.

**Huecos de país:** México 0 movimientos (aunque Banxico tiene ficha y la Matriz celdas), Chile 0, Nigeria y Kenia 0, Indonesia 2, Turquía 3, Arabia Saudí 7 (siendo clave para el petróleo), India 2 voces. Y la propia rutina W20b lo dice el 15-dic: «voces de Latinoamérica sin cubrir (no había ninguna en la cola de hoy)».

### 3.3 Por tipo: hecho / dicho / especulación [D]
| Tipo | Dónde vive | Cantidad | Lectura |
|---|---|---|---|
| **Hecho** | Movimientos P/S | 777 (P 585, S 192) | La línea del tiempo es casi solo de hechos: correcto |
| | Voces `dato` | 182 | |
| **Dicho** | Voces `declaracion` / nivel D | 230 / 115 | Bien cubierto en voces |
| | Movimientos nivel V | **2** | Lo dicho no entra en la línea del tiempo (bien) |
| | Declaraciones en cumbres | 143 de nivel D | **No están enlazadas a voces:** quien solo mira Voces no las ve |
| **Especulación** | Voces `tesis` + nivel E | 46 + 13 | Poca y bien marcada |
| | Capas `riesgos` (ESP) | 8 | Correcto |
| | Movimientos ESP | 0 | Correcto |
| **Sin tipo** | Voces sin `tipo` | 95 (14 %) | Hay que clasificarlas: con 95 sin tipo, el filtro «hecho / dicho / especulación» de la Órbita se queda corto |

**Dicho → hecho:** solo 47 voces tienen `plazo` (36 pendientes, 6 cumplidas, 4 incumplidas, 1 retrasada); el «retraso medio» sale 0,0 días con 4 casos [D]. Es poca muestra (lo mismo que decía la auditoría del 6-dic).

---

## 4. Calidad

### 4.1 Movimientos sin URL [D]
- **265 de 837 (32 %)** no tienen `url` ni enlace en `fuente`. Por nivel: P 199, S 52, sin nivel 12, V 2. Por capa: politica 56, reg 42, deuda 36, liquidez 35, energia 30.
- **De diciembre solo hay 10**, y la mayoría son lecturas reales con el nombre de la fuente pero sin enlace: FRED DGS10/DCOILBRENTEU (W15), cbr.ru (2-dic), nsa.gov (2-dic), rbi.org.in, Eurostat, BCE (2-dic) y BIS/Basilea (3-dic). **Arreglo barato:** son fuentes oficiales con URL estable; un lote de W05 lo deja en 0.
- **Además, en todo `explorador/` hay 1.439 celdas P/S/V con fuente pero sin URL** [D, la misma regla que `revisar_explorador.py` C327]. Las que más: voces 466 (la URL está en `video.url`, pero la regla solo mira `fuente.url`: es un **falso positivo del validador** a corregir), fichas-activos 143, aporta-redes 141, ocde-bis 82, gestoras-13f 71.
- **58 movimientos sin `nivel`**, **182 sin `informe`** y **1 con fecha futura** (2027-04-18, primera vuelta de una presidencial, capa `politica`, «Prensa [S]; ver elecciones.json · C30»): es una cita del calendario, no un movimiento, y debería estar en `cumbres.json` › `proximas` o en `elecciones.json`.
- La cabecera de `datos.json` sigue diciendo `"version": "2026-10-27"` y «informes R01P a R49», aunque el contenido llega al 15-dic (detalle menor).

### 4.2 Nivel R (razonado) [D]
167 celdas en total: `cumbres.json` 86 (casi todas en `hipotesis[]`), `voces.json` 53, `cadenas.json` 14, `aporta-redes.json` 11, `leyes-pais.json` 2 y `bancos-centrales.json` 1. **Está bien usado**: es una lectura sacada de los datos del repo, no una afirmación de una fuente. El problema es de etiqueta: `revisar_explorador.py` lo llama «sin fuente verificable», cuando la leyenda de `aporta-redes.json` lo define como «razonado a partir de datos del repo». Propuesta: que el validador lo cuente aparte («R: lectura propia») y solo avise si una celda R sostiene una cifra.

### 4.3 Voces sin confirmar y contradichas [D]
**Estado de las 689:** confirmada 359 · compatible 295 · **sin confirmar 30** · **contradicha 5**. Nivel: P 284, S 182, D 115, R 53, C 42, E 13. **Nunca comprobadas: 42.**

**Las 30 sin confirmar**, por tipo de problema:
| Grupo | IDs | Qué falta |
|---|---|---|
| Despeja La X: afirmaciones sin cita primaria («según le han informado», «Ripple nos deja claro») | v083, v085, v192, v231, v280, v614, v630, v636, v678 | Fuente primaria o pasar a «tesis del canal». **v630** (prórroga de la prohibición de un dólar digital de la Fed votada el 9-dic) se puede comprobar en congress.gov. **v614** (XLS-65/66 rehechas) se puede comprobar en la lista de enmiendas del XRPL y en GitHub |
| Previsiones (E/C): por definición no se confirman hasta su fecha | v063, v190, v406, v439, v581, v582, v612, v629 | Nada: lo correcto es dejarlas «sin confirmar» con su fecha de vigilancia. v439 (BoJ 17-18 dic) se resuelve el **18-dic** |
| Datos de terceros | v174 (Bitvavo, 95 % en frío), v232/v233 (cartera y simulación de un banco sueco), v291 (Bernstein y Citi), v548 (banca sueca sin nombre) | v548 no tiene fuente identificable: rebajarla a S o dejarla solo como contexto |
| Vigilancia (R) | v132, v134, v172, v222 | Son «vigilar», no afirmaciones: su `conf` debería ser «sin_plazo» o tener `revisar_en` |
| Políticos | v059 (Alsobrooks) | Sin localizar desde el 30-oct: cerrar como «no localizada» |
| Técnicas | v335 (votos de enmiendas del XRPL), v677 (BlackRock y tokens nativos), v692 (xrpld «retired») | v335 y v692 se comprueban en cadena y en GitHub; **v677 tiene el informe del 14-dic** (PDF original de BlackRock): si el PDF no dice «van a subir de precio», debería pasar a «contradicha» o «en parte» |

**Las 5 contradichas:** v026 (euro digital «listo» a mediados de 2027 frente a piloto en 2027 y emisión en 2029), v087 (recargo del 20 % frente al 15 % real), v193 (Deutsche Bank «se salta» Swift), v437 (BRICS «>50 %» del comercio mundial frente a «casi una cuarta parte» de las exportaciones) y v642 (Franklin y los activos puente: XRP no aparece en el texto). **Las cinco vienen del mismo canal**, y las cinco están bien documentadas con el dato que las contradice. Según la regla del 11-dic, v437 podría ser **«en parte»**: el canal atribuye mal la cifra, pero Putin sí habló de peso comercial.

**Concentración** [D]: 247 de 689 voces vienen del mismo canal (36 %), y de él salen 27 de las 30 sin confirmar y 5 de las 5 contradichas. No es un juicio sobre el canal: es un riesgo de **sesgo de muestra**. La Órbita refleja sobre todo lo que comenta un canal, y no la agenda institucional.

### 4.4 Coherencia entre archivos (hallazgos nuevos) [D]
1. **🔴 Fed:** `bancos-centrales.json` › `fed.datos_vivos` dice «3,75-4,00 % (28-oct)» y «próxima reunión: 9-dic»; `cumbres.json` (fomc-2026-12-09), `datos.json` (9-dic) y `regulacion.json` (eeuu/politica) dicen 4,00-4,25 % desde el 9-dic.
2. **🔴 SNB** (decisión del 10-dic, 0 %), **BCB** (Selic del 9-dic, 13,75 %) y **BoE**: los `datos_vivos` siguen con la fecha y la «próxima reunión» ya pasadas. El resultado solo se apunta en `calendario[].que` («[10-dic] Decidido…»). **BoC y RBA ni siquiera tienen `datos_vivos`.**
3. **🟡 Frescura engañosa:** `frescura.json` da `bancos-centrales.json` como verde («fecha_dato 15-dic») porque toma una fecha del calendario. Ya pasaba con `_actualizado` el 6-dic. La regla debería ser: la fecha más reciente de `datos_vivos[].fecha` que no sea futura.
4. **🟡 Predicciones ya resueltas por hechos del repo** que siguen «abiertas»: n.º 32 (euro digital, cumplida el 10-dic según `cumbres.json`) y n.º 77 (Fed «apretará», cumplida el 9-dic). La n.º 78 (BoJ) se resuelve el 18-dic.
5. **🟡 Cumbres › próximas:** 46 citas ya pasadas y **9 sin cierre claro** (escrutinio del 29-N, NFP y Michigan del 4-dic ya con dato pero sin cerrar, informe de estabilidad del BdE sin leer, Senado de Francia, gira de Modi…). Hay duplicados exactos (tregua EE. UU.-China del 10-ene; FMI-Argentina) y casi duplicados (G20 día 2 ×3, BoE del 17-dic ×2, BoJ ×2, COT de la CFTC ×2).
6. **🟡 Matriz:** 34 celdas llevan más de 30 días sin revisar. **España tiene 5** (ley_marco, stablecoins, tokenizacion, custodia, cbdc), **EE. UU. tokenizacion lleva 56 días**, UE etf 56 y Reino Unido política 36 (el Bank Rate puede cambiar el 17-dic). La celda eeuu/ley_marco tiene como `proxima` el 14-dic, ya pasado (es la «fecha prevista ya pasada» que marca el planning).
7. **🟡 Frescura roja de verdad:** bancos-eba (533 d), seguridad-eurostat (714 d), espana-recaudacion (349 d), indicadores-historia-manual (349 d), espana-empleados (318 d), etf-13f-2T-edgar (168 d, normal hasta el 13F del 4T), mandatos (148 d), espana-votaciones (74 d: **con elecciones el 29-nov y las Cortes constituyéndose el 23-dic**, este sí importa), swift-liquidacion (54 d) y hitos_petroleo (39 d).

---

## 5. Cobertura de actualidad: qué está y qué no

**Fuentes automáticas que existen hoy** [D]: 40 RSS en `noticias/config.toml` (Google News XRP/Stellar/Ormuz/BRICS/regulación/mercados; SEC, Fed (comunicados y discursos), BCE, CFTC, BIS, FSB, EIA; CNBC, MarketWatch, Cinco Días, Expansión, El País, BBC); workflows de `edgar.yml`, `federal-register.yml`, `boe.yml`, `poder-judicial.yml`, `onchain.yml` y `vigilante-paginas.yml` (8 páginas: DTCC, Chainlink CCIP, Swift con 403…); `truth-trump.json` (60 posts, W24 diaria).

| Tema diario | ¿Está? | Evidencia [D] (movimientos / voces, últimos 7 días) | Qué falta |
|---|---|---|---|
| **Casa Blanca / Trump** | 🟢 | 5 / 12; Truth Social traducido a diario | RSS de whitehouse.gov (órdenes ejecutivas, hojas informativas). Hoy solo llega por prensa |
| **Congreso (Senado/Cámara)** | 🟡 | 3 / 23 | **No hay RSS de congress.gov ni de los comités** (Senate Banking, House Financial Services, Agricultura del Senado por la CFTC). La votación del 9-dic (v630) sigue sin confirmar por eso |
| **SEC** | 🟢 | 6 / 15; RSS de comunicados + EDGAR | **EDGAR lleva 13 días sin actualizar** (último 2-dic). Faltan las órdenes 19b-4 y los S-1 nuevos de ETF |
| **CFTC** | 🟢 | 6 / 8; RSS | — |
| **Fed** | 🟢 | 9 / 14; RSS de comunicados y discursos | Los `datos_vivos` desfasados (§4.4) |
| **Tesoro / OCC / FDIC** | 🟡 | 8 / 10 | Sin RSS: el licenciamiento de stablecoins de la OCC (14-dic) sigue «sin contrastar» |
| **Bolsas (Nasdaq, NYSE, S&P)** | 🟡 | 4 / 5 | El cierre oficial se lee en R00 cierre, **que corre antes del cierre** (§6) |
| **Salidas a bolsa (OPV / IPO)** | 🔴 | **0 movimientos en todo el repo** | No hay fuente: calendario de OPV de Nasdaq y NYSE y formularios S-1 / F-1 en EDGAR fuera de cripto |
| **ETF nuevos** | 🟡 | 0 de alta en 7 días; W25 y W13 miden flujos | Altas, cierres y aprobaciones (19b-4, S-1/A, 8-A12B) de ETF cripto: `edgar.yml` ya consulta esos formularios, pero va con retraso y solo busca «XRP / XLM / Ripple / Stellar» |
| **BTC** | 🟡 | 5 / 7; precios por script | El flujo de los ETF de BTC entra en W25 (semanal). Falta una línea diaria de BTC en R00 con una fuente fija (hoy la noticia «BTC cae a 44.000 $» del 15-dic está sin contrastar) |
| **Strategy (MSTR)** | 🔴 | 1 / 2 | El 8-K semanal (los lunes) solo se ha leído a mano (14-dic). Debería ser una lectura fija de los lunes (W13) desde EDGAR, que es [P] |
| **IA** | 🟡 | 2 / 9; existe la celda `ia` de la Matriz (hueco del 6-dic cerrado) | Sin RSS ni rutina. Faltan la AI Act de la UE (calendario de aplicación) y las órdenes de EE. UU. |
| **Chips** | 🔴 | **0 / 3** | `chips-manual.json` existe, pero nada lo alimenta a diario: ventas mensuales de TSMC (citadas en próximas), resultados de Nvidia y Micron (17-dic), controles a la exportación (BIS de Comercio) |
| **Criptografía, cuántica y NSA** | 🟢 | 8 / 21 | NSA, CISA, NIST, RBI Q-SAFE y ML-DSA de Canton cubiertos. Falta la URL propia de la NSA para CNSA 2.0 (pendiente desde el 6-dic) |
| **China** | 🟡 | 4 movimientos, 7 voces nuevas | Sin RSS oficial (PBoC, MOFCOM, Xinhua en inglés). **Falta la Conferencia Central de Trabajo Económico** [VERIFICAR fecha de 2026] |
| **Singapur** | 🔴 en actualidad | 1 / 2 | Sin RSS de la MAS; BLOOM sin URL en el vigilante (C457) |
| **Europa** | 🟢 | 22 / 40 | — |
| **Geopolítica (Ormuz, Ucrania)** | 🟢 hechos / 🔴 verificación | 13 + 5 movimientos | **6 noticias de impacto alto del 14-15 dic siguen «sin contrastar»** porque W23 del 14-dic no corrió (cuota) |

**Cuentas para seguir a diario: la lista no existe.** En todo el repo aparecen 32 @cuentas sueltas (StellarOrg, CFTC, SECGov, Ripple, DavidMartinezX8, EleanorTerrett, SecScottBessent…), pero no hay una lista con qué cuentas mirar, con qué frecuencia y con qué nivel. Es el mayor hueco de la prioridad «voces de X y YouTube». **Propuesta** (para la segunda auditoría, la de fuentes, PROMPT-2): `research/CUENTAS-DIARIAS.md` con 4 bloques: (1) oficiales de EE. UU. (@WhiteHouse, @SECGov, @CFTC, @federalreserve, @USTreasury, @USOCC, @FDICgov, @SenateBanking, @FinancialCmte); (2) personas con cargo (Atkins, Bessent, Warsh, Lummis, Scott, Warren, Hagerty); (3) industria con fuente primaria (Ripple, RippleX, StellarOrg, SDF, DTCC, Circle, Strategy/Saylor, Garlinghouse, Schwartz, McCaleb); (4) periodistas de datos (Eleanor Terrett y otros, como [S]). Las cuentas de aficionados (como las de v692) solo como **pista**, nunca como fuente. Las direcciones exactas de cada cuenta están por comprobar [VERIFICAR].

---

## 6. Revisión de las rutinas programadas

### 6.1 Horario real (hora de Madrid; cron + margen aleatorio, según la app) [P, app]
| Hora | Diario | Lun | Mar | Mié | Jue | Vie | Sáb | Dom | Mensual / otras |
|---|---|---|---|---|---|---|---|---|---|
| 06:33-06:45 | **W20** voces (Asia/Europa) | | | | | | | | |
| 07:40-07:42 | **W24** Truth Social | | | | | | | | |
| 08:00-08:07 | **R00 apertura** | | | | | | | | |
| 09:00-09:14 | | W01 tipos | W02 deuda | W03 países | W05 verificación (+W04 cada 2) | W06 voces (+W09) | | | |
| 10:00-10:10 | | W13 cobertura | | W08 (solo el último miércoles) | | | W10 energía (+W07 el 1.er sábado) | | W15 (día 3), W17 (día 15, trimestral), W18 (día 20, trimestral) |
| 11:05 | | | | | | | | W14 calendario | |
| 12:33-12:35 | **W21** cumbres y bancos centrales | | | | | | **W25 ETF (12:25 + hasta 10 min)** | | |
| 15:00-15:11 | | | | | | | | | W16 (día 10) |
| 17:00 | | | | | | | | | W19 (10-dic, anual) |
| 19:03-19:11 | **W20b** voces (EE. UU./Latam) | | | | | | | | |
| 20:00-20:07 | **W23** verificación de noticias | | | | | | | | |
| 20:50-20:59 | **W12** volcado de hechos | | | | | | | | |
| 21:40-21:49 | **R00 cierre** | | | | | | | | |
| 22:35-22:40 | **W22** en curso | | | | | | | | |

### 6.2 Problemas encontrados
1. **🔴 R00 cierre antes del cierre de EE. UU.** Cron `40 21 * * *` con margen de 551 s: termina de arrancar como muy tarde a las 21:49. Wall Street cierra a las 22:00 (16:00 ET). El «cierre» está leyendo precios intradía, justo lo que prohíbe la regla «titular con umbral: no es el cierre». **Arreglo:** cron a las 22:15. Ojo con los cambios de hora: entre el 14-mar y el 28-mar-2027 EE. UU. ya está en horario de verano y Europa no, así que el cierre será a las 21:00 de Madrid (y otra ventana parecida entre finales de octubre y principios de noviembre).
2. **🔴 Sin cuota a final de semana.** Hay umbrales distintos (R00, W12, W13, W14 y W08 se paran al 90 %; W20-W23 al 85 %) y no hay prioridad. El 14-dic cayeron cinco rutinas a la vez, entre ellas la verificación de noticias en un día con Ormuz y el 22.º paquete de sanciones. **Arreglo:** tres niveles. (a) Siempre, salvo por encima del 95 %: R00 apertura y cierre y W23. (b) Hasta el 85 %: W20, W20b, W21 y W22. (c) Hasta el 75 %: W12, W13, W14 y el resto. Cuando W12 se salta, lo recupera al día siguiente porque lee «hoy y ayer». Las demás no recuperan lo perdido.
3. **🟡 W12 corre antes que R00 cierre y W22.** Vuelca a las ~20:59, así que los hechos del cierre y de W22 de ese día entran al día siguiente: un día de retraso, sin pérdida. **Arreglo:** ponerla a las 23:15, la última de la noche.
4. **🟡 Choque del sábado:** W21 (12:33 + hasta 1,7 min) y W25 (12:25 + hasta 9,8 min) pueden arrancar en el mismo minuto. Las dos hacen `git pull --rebase --autostash` y escriben en `explorador/` y `docs/orbita/index.html`. **Arreglo:** W25 a las 13:30.
5. **🟡 Miércoles:** W03 (09:04) y W08 (10:05) escriben en `explorador/`. W08 no hace nada 3 miércoles de cada 4, pero el último miércoles del mes coinciden. Además, el planning da a W08 el 23-dic y su SKILL dice 30-dic (§2.1).
6. **🟡 Ejecuciones muy cortas:** W20 y W20b revisan 7-8 voces en 1,5-3 min, y W21 tarda 1,5 min el 15-dic. Es posible si las fuentes se leen por script, pero hay que comprobar en las transcripciones si se leen de verdad las fuentes primarias que pide la regla «recomprobar siempre» del 11-dic [VERIFICAR]. Por ejemplo, el informe W20b del 15-dic dice que leyó sec.gov y cftc.gov en Chrome: es compatible, pero muy rápido para 7 voces.
7. **🟡 W21 actualiza el calendario de los bancos centrales pero no `datos_vivos`.** Su SKILL no lo pide (paso 3: «dirigentes, leyes, calendario, postura»). Es la causa del dato desfasado de la Fed (§4.4).
8. **🟡 Huecos sin rutina** (según `PLANNING.md` › «Calendario: próximos 14 días»): IPP de EE. UU. (15-dic), ventas minoristas (16-dic), India-UE (16-dic), trílogo del euro digital (16-dic, ya sin objeto), Consejo Europeo (17-18 dic) y Norges Bank (17-dic) salen como «sin rutina: valorar research EV». W14 solo los recoge el domingo siguiente.
9. **🟢 Lo que va bien:** W20, W20b, W21, W22, W23 y W24 terminan desde el 10-dic. W24 no hace commit cuando no hay posts nuevos (correcto). W23 marca bien el estado de cada noticia (el 13-dic: 4 confirmadas, 5 matizadas y 1 dudosa).
10. **No hay rutina** para: lista de cuentas de X y canales de YouTube, chips e IA, salidas a bolsa y ETF nuevos, 8-K de Strategy (lunes), Congreso de EE. UU. a diario y China / Singapur a diario.

### 6.3 Orden diario propuesto (mañana / tarde / noche) [RAZONADO; los cambios de hora necesitan tu OK porque tocan las tareas programadas]
**Mañana (Asia cerrada, Europa abriendo):**
- 06:35 **W20** voces (Asia, Europa y bancos centrales de la noche), como ahora.
- 07:40 **W24** Truth Social, como ahora.
- 08:00 **R00 apertura**, como ahora. Al terminar, que genere el **panel «Hoy»** (§7) por script, sin IA.
- 09:00 la rutina semanal que toque (W01-W06), como ahora.
- 10:00 W13, W10 o W08, como ahora.

**Mediodía y tarde (tu franja de 12:30 a 19:10):**
- 12:35 **W21** cumbres y bancos centrales, añadiendo **«actualizar datos_vivos tras cada decisión»**.
- 13:30 **W25** (solo sábados; movida para no chocar con W21).
- 14:30-15:30 hueco para ti: datos de EE. UU. (salen a las 08:30 ET) y apertura de Wall Street. Si quieres automatizarlo, una **«W26 EE. UU. mediodía»** ligera a las 15:45: Casa Blanca, Congreso, SEC, CFTC, Tesoro, OCC y FDIC del día, más el dato macro publicado a las 14:30 [propuesta].
- 19:05 **W20b** voces (EE. UU. y Latam), como ahora.

**Noche (después del cierre de EE. UU.):**
- 20:05 **W23** verificación de noticias, como ahora.
- **22:15 R00 cierre** (antes 21:40).
- **22:40 W22** en curso, como ahora.
- **23:15 W12** volcado (antes 20:50): la última, para que entre todo lo del día.

---

## 7. Panel «Hoy» para la mañana (modelo, rellenado para el miércoles 16-dic-2026)

> Propuesta: que lo genere un script sin IA (`construir_seguimiento.py` ya tiene casi todos los datos) en la cabecera del móvil y del planning, con 4 bloques de 5 líneas como máximo. Debajo, el contenido de mañana sacado del repo a fecha de hoy.

**🔄 Qué cambió (últimas 24 h)**
- Fed: 4,00-4,25 % desde el 9-dic [P], pero la ficha de Bancos centrales aún dice 3,75-4,00 %: **corregir**.
- G20 de Miami (14-15 dic): cena Trump–Xi el 15-dic [S]; **declaración final no localizada** [VERIFICAR].
- Strategy, 8-K del 14-dic [P]: vende 364,9 M$ en MSTR, recompra 307,2 M$ de STRC y compra 500 BTC.
- XRPL: mint de 200 M de RLUSD comprobado en cadena (v334, confirmada); cambio de nombre de rippled a xrpld visto en GitHub, pero «officially retired» sin anuncio oficial (v692, sin confirmar).
- CFTC: mesa redonda sobre derivados 24/7 (15-dic) y COT dos veces por semana desde el 16-dic [P].

**📅 Qué vence (16-18 dic)**
- **16-dic:** Riksbank (09:30), IPC del Reino Unido, ventas minoristas de EE. UU. (14:30), firma prevista India-UE en Bruselas [S, no confirmada], 11.ª votación informal de la ONU para secretario general [S], **W03** (países).
- **17-dic:** **BCE (14:15 / 14:45)**, **BoE (13:00)**, Norges Bank, Banxico, Banco de Egipto, IPCA definitivo, Consejo Europeo (17-18), resultados de Micron y Nike.
- **18-dic:** **BoJ** (madrugada; resuelve la predicción n.º 78 y la voz v439), Banco de Rusia (11:30).
- Más adelante: Canton ML-DSA en la red principal (19-dic), LPR de China (21-dic), votos de enmiendas del XRPL y RDL 42-45 en el Congreso (22-dic [S]), PCE y PIB de EE. UU. y constitución de las Cortes (23-dic).

**🔍 Por verificar (prioridad alta)**
- 3 noticias de Ormuz del 14-dic (petroleros alcanzados, ataque a una base de EE. UU.): **sin contrastar** (W23 no corrió el 14-dic).
- 22.º paquete de sanciones de la UE (cripto y banca), licenciamiento de stablecoins de la OCC, «BTC cae a 44.000 $» (15-dic).
- FMI-Argentina: decisión del Directorio sobre la 3.ª revisión [VERIFICAR en imf.org].
- Predicciones n.º 32 y n.º 77: marcar como cumplidas.

**⛔ Sigue bloqueado**
- **C477** (tu seguridad en los paneles): solo tú.
- 403: Confilegal e idealista (C474), Bitvavo (C471), libro mayor de Swift (vigilante), Interior (escrutinio del 29-N), Washington Post / WSJ; stellar.org no se lee por script.
- Gemini del día («Macro y tipos»): pendiente de que pegues el prompt.

---

## 8. Mejoras priorizadas (esfuerzo y valor)

**Esfuerzo:** S < 1 h o < 1 % semanal · M 1-3 % · L > 3 %. **Valor:** ★★★ cambia lo que ves cada día · ★★ evita errores · ★ orden o estética.

| # | Mejora | Esfuerzo | Valor | Por qué |
|---|---|---|---|---|
| 1 | Corregir `datos_vivos` de Fed, SNB, BCB y BoE y añadirlos a BoC y RBA. Añadir al SKILL de W21: «tras cada decisión, actualiza datos_vivos (tipo, fecha, frase oficial y próxima reunión)» | S | ★★★ | Hoy el tablero contradice a la Fed (§4.4) |
| 2 | Mover R00 cierre a las 22:15 y W12 a las 23:15; W25 a las 13:30 (necesita tu OK) | S | ★★★ | Un cierre con datos de cierre de verdad, y la Órbita al día esa misma noche |
| 3 | Niveles de cuota para las rutinas (siempre: R00 y W23; hasta 85 %: W20-W22; hasta 75 %: el resto) y un único umbral escrito en cada SKILL | S | ★★★ | Que el domingo y el lunes no se queden sin verificación |
| 4 | Panel «Hoy» generado por script (§7) en el móvil y el planning | M | ★★★ | Es lo que pides para la mañana |
| 5 | `research/CUENTAS-DIARIAS.md` con cuentas oficiales y de cargos de EE. UU. primero, y añadirla a la cola de W20b (ver PROMPT-2) | M | ★★★ | Hoy no hay lista; reduce la dependencia de un solo canal (36 %) |
| 6 | RSS nuevos sin IA: whitehouse.gov, congress.gov (comités Banking y FSC), Tesoro, OCC, FDIC, MAS, HKMA, PBoC (inglés), ESMA y NSA/CISA | S-M | ★★★ | Cubre el Congreso, el Tesoro, Singapur y China, que van flojos (§5) |
| 7 | W12 y el validador: obligar a poner `pais_id` (o «INT») y `nivel` en cada movimiento nuevo, con aviso en `revisar_explorador.py` | S | ★★ | 66 % sin país en los últimos 7 días |
| 8 | Seguimiento: «Hechas en 7 días» a partir de los informes de rutinas y lotes; «Bloqueadas» incluyendo `modelo = Joel` | S | ★★ | El 98 % y el «0 hechas» engañan |
| 9 | Cerrar C450, C475 y la parte hecha de C479; pasar C472 y C474 a «vigilada» con fecha | S | ★★ | Seguimiento más limpio sin trabajo nuevo |
| 10 | Cerrar las predicciones n.º 32 y n.º 77, y la n.º 78 el 18-dic | S | ★★ | Dicho → hecho con casos reales |
| 11 | Cumbres › próximas: quitar duplicados, cerrar las 9 pasadas y añadir la Conferencia de Trabajo Económico de China | S | ★★ | §4.4 punto 5 |
| 12 | Frescura: fecha del dato = la más reciente no futura de `datos_vivos`, `fecha_dato` o `seguimiento`, nunca una cita del calendario | S | ★★ | Hoy da verde a datos viejos |
| 13 | Voces: capas `energia`, `liquidez` y `politica` para las declaraciones de bancos centrales y geopolítica; enlazar cumbres › declaraciones con voces (un id común) | M | ★★ | Las voces no ven la geopolítica |
| 14 | Lectura fija de los lunes en W13: 8-K de Strategy y formularios de ETF nuevos en EDGAR (19b-4, S-1, 8-A12B) más allá de XRP y XLM; y revisar por qué `edgar.json` lleva 13 días sin actualizar | M | ★★ | Hueco de Strategy, ETF y salidas a bolsa |
| 15 | Chips e IA: añadir a W10 (sábado) o a una rutina corta propia ventas de TSMC, resultados de Nvidia y Micron, controles a la exportación y calendario de la AI Act | M | ★★ | 0 movimientos de chips en 7 días |
| 16 | Lote de W05: URL de los 10 movimientos de diciembre sin enlace y de los 58 sin nivel; sacar el movimiento con fecha 2027-04-18 a `elecciones.json` | S | ★★ | Calidad |
| 17 | Validador: no contar como «sin URL» las voces que tienen `video.url` (466 falsos positivos) y contar el nivel R aparte | S | ★ | Que los avisos sean de verdad |
| 18 | Clasificar las 95 voces sin `tipo` y revisar las 42 que nunca se han comprobado | M | ★★ | Filtros de la Órbita |
| 19 | W03 de mañana: las 5 celdas de España con más de 30 días, EE. UU. tokenizacion (56 d) y Reino Unido política tras el BoE del 17-dic | M (dentro de W03) | ★★ | Matriz fresca |
| 20 | `espana-votaciones.json` (74 d) antes de la constitución de las Cortes (23-dic) | S | ★★ | Coincide con la actualidad española |
| 21 | Separar C476 y hacer primero C465 (portada del móvil con actualidad de EE. UU.) | M | ★★ | Lo único de diseño que sirve a la prioridad actual |
| 22 | Planning: fecha de W08 (23 o 30-dic) y cabecera de `datos.json` (`version`) | S | ★ | Coherencia |
| 23 | `graphify update .` (el grafo es del 15-nov) | S (sin coste de API) | ★ | El mapa que pide CLAUDE.md está desfasado |
| 24 | C476 completa (rendimiento de la Órbita, glosario, tablet, estética) | L | ★ | Después del contenido |

**Orden recomendado para esta semana** [RAZONADO]: 1 → 2 → 3 (las tres S, hoy o mañana) · 9-10-11 (limpieza S) · 6 y 5 (fuentes: unir con la auditoría de fuentes, PROMPT-2) · 4 (panel «Hoy») · 7, 8, 12 y 16 (calidad) · el resto.

---

## 9. Lo que no he podido comprobar
- **`git stash` pendientes (C451):** no revisados (regla de no usar git en esta tarea).
- **Si W20, W20b y W21 leen de verdad las fuentes primarias en 1,5-3 min** (§6.2 punto 6): haría falta leer sus transcripciones con `list_events` [VERIFICAR].
- **Fechas de 2026** de la Conferencia Central de Trabajo Económico de China y de la decisión del FMI sobre Argentina: no busqué fuera del repo [VERIFICAR].
- **El recuento de voces por país** es aproximado (por palabras clave): `voces.json` no tiene campo de país.
- **Las direcciones exactas de las cuentas de X** del §5 están sin comprobar [VERIFICAR].
- No abrí la Órbita en el navegador: el estado visual de cada pestaña es el de la auditoría del 6-dic.
