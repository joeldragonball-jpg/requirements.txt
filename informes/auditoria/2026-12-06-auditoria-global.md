# Auditoría global del sistema · 6-dic-2026

Sesión de auditoría (Opus 5.5) en `main` tras `git pull` (sin cambios remotos en `main`). Repo PÚBLICO: aquí no hay nada de `privado/` ni comparación con la tesis de Joel. Sin recomendaciones de compra ni de venta. Etiquetas: [P] primaria · [D] dato calculado · [S] secundaria · [RAZONADO] · [ESPECULACIÓN] · [VERIFICAR].

## 1. Resumen ejecutivo (15 líneas)
1. **🔴 Las rutinas nuevas no funcionan desde hace días.** Del 2 al 6-dic, W20, W20b, W21, W22, W23 y W24 terminan casi todas «stopped» a los ~48 min (esperan un permiso que nadie da). R00, W12, W14 y W06 sí terminan en 2-8 min.
2. **Aún no se puede saber si `.claude/settings.json` lo arregla.** Se creó a las 15:36 (hora de Madrid), después de todas las ejecuciones de hoy. La prueba llega con W20b (≈19:10), W23 (≈20:07), W12 (≈20:59), R00 cierre (≈21:49) y W22 (≈22:40) de esta noche.
3. **🔴 Consecuencia visible:** Cumbres tiene 19 citas pasadas sin cerrar y 3 cumbres sin ninguna entrada de seguimiento (APEC Shenzhen 18-nov, Consejo Europeo 16-oct, Davos 2026). Esa sección la mantiene W21, que se corta todos los días.
4. **🔴 Hay 6 `git stash` sin revisar.** El del 1-dic (R00 cierre) guarda 46 campos de `voces.json` que no están en `main`; puede ser trabajo perdido. No he borrado nada (C451).
5. **🟡 Verificación independiente de 25 datos:** 16 bien, 1 bien en parte, 2 mal (la fuente citada no dice lo que se escribe) y 6 sin poder comprobar. Error sobre lo comprobable: 2/19 ≈ 11 % (3/19 ≈ 16 % contando el parcial). Además hay 3 URL que solo llevan a la portada de la web y 2 niveles mal puestos.
6. **Caída del mercado: tus cifras, contrastadas.** Nasdaq Composite el viernes 4-dic: **−2,37 %** (24.186,78; api.nasdaq.com [P]). BTC: mínimo horario de **41.334 $** (5-dic, 13:00 UTC; CoinGecko [S]). ETH: mínimo de **1.281 $**. **XRP 0,60 $ y XLM 0,09 $ no aparecen**: los mínimos horarios son 0,708 $ y 0,102 $ (R00 leyó 0,690 $ y 0,0997 $ el 4-dic a las 23:13 UTC). Para hablar de 0,60 $ haría falta una mecha intradía de algún exchange concreto [VERIFICAR].
7. **Estudio de caídas (script nuevo, sin IA):** la sesión del 5-dic es la mayor caída diaria de BTC (−16,3 %) en los 13 meses de serie. BTC está un −60 % y XRP un −71 % por debajo del máximo de la serie (2-nov-2025) [D sobre Yahoo, S].
8. **🔴 Hueco temático grave: la IA.** «AI Act» aparece 1 vez en todo `explorador/` y la IA no tiene celda en la Matriz, aunque está en el objetivo del sistema (C452).
9. **🔴 Hueco de liquidez:** no hay líneas swap de bancos centrales en ningún JSON, y la Fed no tiene ficha propia en Bancos centrales: va junto al BCE (C453).
10. **🟡 Voces (423):** ninguna tiene un campo de sesgo; 419 no tienen fecha de alta; 13 % salen de un solo canal (Despeja La X). La pestaña mide unos 100.000 px de alto en tablet.
11. **🟡 El semáforo de frescura engaña.** Cuenta como fecha del dato la de `_actualizado`. Así, `cumbres.json` y `empresas-redes.json` salen «verdes, 0 días» aunque su contenido se leyó el 15-nov o no tiene fecha. Hay 8 archivos en rojo de verdad (bancos-eba, 524 días; seguridad-eurostat, 705; mandatos, 139…).
12. **🟢 Bien:** los workflows de GitHub están en verde (0 fallos en las últimas 80 ejecuciones); seguridad 🟢 (pip-audit, KEV); las 10 fuentes nuevas que propongo se leen por script; tema oscuro sin desbordes en tablet.
13. **🟡 El precio «casi en vivo» no lo es.** `precios.yml` tiene una ejecución por hora en el cron, pero GitHub solo lo lanza 2-3 veces al día (último: 6-dic a las 10:14 UTC).
14. **🟡 `research/tareas.csv` tenía 5 filas con columnas corridas** (C368-C371 y C376): salían como pendientes estando hechas. Ya está corregido.
15. **No he podido comprobar:** FRED (el script no recibe respuesta y el navegador no navegó), la mecha de XRP a 0,60 $, los vídeos de YouTube (sin subtítulos en esta sesión) y si los permisos nuevos funcionan (habrá que mirarlo esta noche).

## 2. Estado real (Fase 0)
| Elemento | Recuento (6-dic) |
|---|---|
| Pestañas de la Órbita | 15: Resumen, Capas, Fondos y bolsa, Línea de tiempo, Calendario, Matriz país × tema, Noticias, Voces, Cumbres, Bancos centrales, Países, España, Paneles de datos, Fichas por activo, Cadenas |
| JSON de datos en `explorador/` | 97 |
| `tareas.csv` | 589 filas: 412 hechas (395 «hecha» + 17 «hecho…»), 80 en parte (57 «parcial» + 23 «en parte»: hay dos nombres para el mismo estado), 38 pendientes (6 nuevas de hoy), 25 recurrentes, 18 cubiertas, 11 vigiladas, 5 programadas |
| Voces | 423 (v001-v425) |
| Leyes por país (`leyes-pais.json`) | 6 jurisdicciones: EE. UU., UE, China, Japón, Singapur y Hong Kong; 6 conexiones |
| Cadenas | 16 redes; bloque de seguridad cuántica con 8 entradas |
| Cumbres | 32 cumbres y 83 próximas citas (19 ya pasadas y sin cerrar) |
| Bancos centrales | 18 fichas (la Fed comparte ficha con el BCE; BoK y Banxico sin ninguna cita futura) |
| En curso | 10 en curso y 19 entradas |
| Movimientos en la línea del tiempo | 561 |
| Seguridad | `seguridad_rapida.py` 🟢 «sin novedades» hoy; 8 observaciones de endurecimiento (pip sin versión fijada; ya en C101) |
| `graphify-out/GRAPH_REPORT.md` | De 15-nov (commit 453932b2): desactualizado; `graphify update .` no cuesta nada |

## 3. Semáforo por pestaña (Fase 1)
Datos medidos en el navegador integrado (configuración `orbita`, puerto 8797, tablet de 768 px): caracteres de texto, alto en px y número de [VERIFICAR] visibles.

| Pestaña | Estado | Problema concreto | Arreglo propuesto | Esfuerzo |
|---|---|---|---|---|
| Resumen | 🟢 | La cabecera dice «Lo más viejo: Radar de regulación (hace 4 d)», pero `frescura.json` tiene 8 archivos en rojo (bancos-eba 524 d, mandatos 139 d) | Que «lo más viejo» lea el rojo real de `frescura.json` | S |
| Capas | 🟡 | 50.000 caracteres y 16.900 px; 18 [VERIFICAR] | Sin cambio estructural; cerrar [VERIFICAR] con W05 | — |
| Fondos y bolsa | 🟡 | 29 [VERIFICAR]; precios con la hora de R00, que cambia (20:50, 21:10, 23:13 UTC) | Sección «Mercados» (C222, ampliada hoy) | M |
| Línea de tiempo | 🟢 | Corta (5.000 caracteres) | — | — |
| Calendario | 🟢 | 103 eventos oficiales | — | — |
| Matriz país × tema | 🔴 | No hay tema de IA; 37 [VERIFICAR] | C452 | M |
| Noticias | 🟡 | 155.000 caracteres y 65.000 px de alto | Paginar o cargar al bajar (C223) | L |
| Voces | 🔴 | 276.000 caracteres y 100.000 px; 8 desplegables ocupan media pantalla en tablet; sin campo de sesgo | C455 + C223 | M |
| Cumbres | 🔴 | 19 citas pasadas sin cerrar; APEC Shenzhen, Consejo Europeo de 16-oct y Davos 2026 con el seguimiento vacío (`null`); 38 [VERIFICAR] | Que W21 vuelva a funcionar (C450) y vaciar lo atrasado | M |
| Bancos centrales | 🟡 | La Fed va dentro de «bce-eurosistema-y-fed»; BoK y Banxico sin cita futura; sin líneas swap | C453 | M |
| Países | 🟡 | `mandatos.json` lleva 139 días sin dato; C137 y C140 bloqueadas | Seguir con C140 en Chrome | S |
| España | 🟡 | `espana-votaciones` 65 d y `espana-empleados` 309 d en rojo; 41 [VERIFICAR] | Lectores ya existentes; revisar por qué no actualizan | S |
| Paneles de datos | 🟡 | 96.000 caracteres y 41.700 px; 54 [VERIFICAR] | Carga por pestaña (C223) | L |
| Fichas por activo | 🟡 | 72 [VERIFICAR], el que más tiene | Lote de W05 dedicado | M |
| Cadenas | 🟡 | 1 aviso del validador: `brecha_rwa.lectura_actual` caducada el 5-dic (bloque manual sin dueño); 165 fuentes sin URL (C327) | C454 (6) | S |
| Móvil / Seguimiento | 🟢 | Se regenera con los `construir_*`; hasta hoy, filas mal leídas por el CSV roto | Corregido hoy | — |

Rendimiento: la Órbita no borra las vistas que ya has visitado; las esconde. Después de pasar por todas, la página tiene 270 `<details>` y 165 tablas a la vez. Confirma la prioridad de C223. Contraste: fondo `rgb(14,20,32)` con texto `rgb(230,235,245)`, correcto. No hay desbordamiento horizontal a 768 px.

## 4. Hallazgos por gravedad
### 🔴 Corrige ya
1. **Rutinas W20-W24 colgadas** (ver §7). Las 4-5 ejecuciones por rutina del 2 al 6-dic quedaron casi todas «stopped» a los ~48 min, salvo un éxito suelto el 4-5-dic. La transcripción de W21 de hoy termina en «(called Bash)» seguido de «Request interrupted»: se quedó esperando permiso en su primer comando de shell (`git pull --rebase --autostash`).
2. **6 stash sin revisar** (`git stash list`: 29-oct, 12-nov, 13-nov, 19-nov, 1-dic y 5-dic). El del 5-dic (W22) sí llegó a `main`; el del 1-dic (R00 cierre) tiene 46 campos de voces que no están en `main`. Causa [RAZONADO]: `git pull --rebase --autostash` deja el stash sin aplicar cuando hay conflicto, y la rutina sigue como si nada. → C451.
3. **Cumbres sin seguimiento** (consecuencia del punto 1). → C450 y después W21.
4. **IA y líneas swap ausentes** del tablero (§5). → C452 y C453.

### 🟡 Mejora
5. **2 errores de atribución en la muestra** (§9): `cadenas.json` › `cadenas[3].matriz.interop` afirma con nivel [P] que «EVM es el estándar de facto (Besu, Avalanche, Polygon, L2)», pero la nota de Swift solo dice que su MVP usa una arquitectura compatible con EVM sobre Hyperledger Besu. `cumbres.json` › COP31 `seguimiento[0]` cita el informe del ENB del 18-nov para la «decisión de cubierta», y esa página no habla de eso. → C454.
6. **URL de portada** como fuente: `https://www.frbservices.org/` (Fedwire e ISO 20022), `https://www.consilium.europa.eu` (presidencia del BCE) y `https://www.theblock.co/` (RedCoin). → C454.
7. **Niveles:** Farside aparece como [P] en `cumbres[12].seguimiento[6]`, pero es un agregador [S] (las cifras sí cuadran). `wisevoter.com` (artículo con «AI Illustration») es la fuente de los 3.200 M$ en fondos tokenizados del XRPL: la cifra cuadra, pero la fuente es débil. → C454.
8. **El semáforo de frescura** se basa en `_actualizado`, no en la fecha de lectura (§1, punto 11). Propuesta: que el semáforo use `min(fecha_dato, fecha_lectura)`, y en gris cuando no haya fecha de lectura.
9. **El planning marca W06 como «ATRASADA, último 2026-11-25»**, pero W06 terminó bien el 27-nov y el 4-dic (commits f35b1672 y 7f8b7538). El generador no lee la fecha real de la rutina.
10. **Choque de rutinas el 10-dic:** W05 (09:08), W16 (10:00), W19 (10:00, anual) y W04 caen el mismo jueves y todas escriben en `explorador/` y `research/`. Los lunes coinciden W01 y W13, y los miércoles W03 y W08. Cuando funcionan, W20b (19:10), W23 (20:07), W12 (20:59), R00 cierre (21:49) y W22 (22:40) se solapan. Por ejemplo, el 4-dic W23 duró de las 20:40 a las 23:31 UTC.
11. **`precios.yml` (cron cada hora) solo corre 2-3 veces al día** (15 ejecuciones del 29-nov al 6-dic). GitHub retrasa o salta los cron programados a la misma hora que muchos otros [RAZONADO]. Mover el minuto (por ejemplo :41) y llamarlo «varias veces al día», no «casi en vivo».
12. **La conexión «Cripto cae sola… mientras la bolsa aguanta» (4-dic)** se escribió antes del cierre de EE. UU. Ese día el Nasdaq cayó un 2,37 %. **Corregido hoy** con una línea fechada (regla «titular con umbral: no es el cierre»).
13. **Hay dos nombres para el mismo estado** en `tareas.csv` («parcial» y «en parte»; «hecha» y «hecho 2026-…»). El generador los normaliza, pero lo que se lee del CSV confunde. Propuesta: usar uno solo al escribir.

### 🟢 OK
14. Los workflows sin IA (alertas, onchain, precios, eventos, votos, despertador) están en verde. `votos.yml` no usa la IA aunque instala `anthropic` (ya anotado en C101).
15. `seguridad_rapida.py` 🟢. Ningún secreto en el diff de hoy.
16. Voces: 0 ids repetidos, 0 sin fuente, 0 plazos vencidos sin cerrar en `plazo.estado`.

## 5. Conexiones que faltan (Fase 2)
Cobertura medida con grep en `explorador/*.json` (número de menciones / archivos):

| Tema | Menciones | Lectura |
|---|---|---|
| Ormuz / sanciones / OFAC / aranceles | 432 / 172 / 46 / 117 | Bien cubierto |
| mBridge / Agorá / Nexus / Pontes / Appia | 106 / 96 / 70 / 105 / 31 | Bien cubierto |
| CIPS / SPFS / BRICS Pay | 23 / 3 / 6 | Flojo en raíles alternativos rusos y BRICS |
| COFER (reservas en dólares) | 17 | Cubierto, pero sin serie |
| **Líneas swap de bancos centrales** | **0** | **Hueco** (C453) |
| **AI Act / regulación de IA** | **1** | **Hueco** (C452) |
| FedNow / rupia digital / Project Pine | 1 / 1 / 0 | Huecos menores |
| ML-DSA / Falcon (poscuántica) | 42 / 36 | Bien; BIP-360 solo 4 menciones |

Propuestas de enlace (todas dentro de lo que ya existe; sin capa nueva):
1. **Petróleo → inflación → bono a 10 años → Fed → cripto.** Ya existe como conexión en `leyes-pais.json` (Bonos, 3-dic; Irán, 4-dic). Falta medirla: añadir al estudio de caídas la correlación de 30 sesiones de BTC con el bono a 10 años y con el DXY [D]. Periodicidad mensual (W15).
2. **Sanciones (OFAC/UE) → corredores de pago → raíles alternativos** (CIPS, SPFS, mBridge). Vincular `ofac-estado.json` con `pais-corredores.json` por país. Periodicidad trimestral (W18).
3. **Dicho → hecho por país.** De los 38 plazos de voces, se han cerrado 7: 5 cumplidos, 1 incumplido y 1 retrasado. Es poca muestra para un «retraso medio» fiable [D]. Para medirlo hace falta guardar `plazo.prometido` y `plazo.fecha_hecho` como fecha ISO. Hoy el resultado va en texto libre. Propuesta: campo `fecha_hecho` en `plazo` y cálculo en `construir_seguimiento.py`.
4. **Criptografía poscuántica.** El calendario está en Cadenas › Seguridad cuántica (escala A-D, 8 entradas). Comprobado hoy: el comunicado de CISA del 2-dic dice literalmente que los avances «do not present an immediate and widespread threat» [P]. En esa página no aparece «CNSA 2.0»: la petición de la NSA necesita su propia URL [VERIFICAR].
5. **IA ↔ pagos y criptografía.** La conexión del 3-dic sobre Jensen Huang en el Senado existe, pero no hay calendario regulatorio de la IA (C452).
6. **XRP/XLM como lente** (sin recomendar nada). Hechos comprobados hoy: xrpld 3.5.0 con la enmienda fixCleanup3_5_0 (xrpl.org [P]); DTCC prevé activos tokenizados en Stellar en el 1S-2027 y en Solana en el 2S-2027 (dtcc.com [P]); la Collateral AppChain de DTCC con Chainlink, prevista para el 4T-2026 (dtcc.com [P]), sigue sin anuncio de puesta en marcha a 6-dic [VERIFICAR]. Contraargumento: la capitalización de XRP en `cadenas.json` pasó de 60.523 M$ (26-nov) a 45.774 M$ (5-dic, recalculado hoy), y las stablecoins se quedan en unos 310.000 M$ en un año (Fed, FSR de 13-nov [P]). La adopción institucional no se ha traducido en precio en este tramo [D]; atribuir causas sería [ESPECULACIÓN].

## 6. Apartado «Mercados» (Fase 3): diseño y primer borrador
**Dónde va:** como sección de **Fondos y bolsa** (sin capa nueva; regla «una sola página»). Absorbe C222 (ampliada hoy en `tareas.csv`).

**Qué muestra** (cada fila con valor, hora UTC y de Madrid, si es «cierre oficial» o «intradía», y la fuente):
| Bloque | Dato | Fuente (formato) | Script sin IA | Frecuencia |
|---|---|---|---|---|
| Índices | Nasdaq Composite, S&P 500, Euro Stoxx 50, IBEX, Nikkei | api.nasdaq.com (JSON, cierre oficial de Nasdaq) + Yahoo [S] (ya en `bolsas.json`) | Sí | Diaria, tras el cierre |
| Volatilidad | VIX | Yahoo [S]; FRED VIXCLS si se puede leer | Sí | Diaria |
| Bonos | Bono a 10 años y curva | home.treasury.gov (XML, oficial) y api.fiscaldata.treasury.gov | Sí | Diaria |
| Dólar | DXY y EUR/USD | Yahoo [S]; BCE (data-api.ecb.europa.eu, oficial) | Sí | Diaria |
| Materias primas | Oro y Brent | Yahoo (futuro continuo; avisar de los cambios de contrato) | Sí | Diaria |
| Cripto | BTC, ETH, XRP y XLM (cierre a las 00:00 UTC, mínimo y máximo intradía) | CoinGecko market_chart/range | Sí | Diaria + intradía |
| Flujos de ETF | BTC, ETH, XRP | farside.co.uk (HTML legible por script) | Sí | Diaria |
| Sentimiento | Miedo y codicia | api.alternative.me (hoy: 8, «Extreme Fear») | Sí | Diaria |
| Estrés de liquidez | Stablecoins en circulación, líneas swap y repo de la Fed | stablecoins.llama.fi; H.4.1 de la Fed | Sí | Diaria/semanal |

**Dato frente a lectura:** dos columnas separadas. La lectura solo enlaza (noticias del día, voces de los 7 días anteriores, calendario de FOMC, BCE y datos) y lleva [RAZONADO] o [ESPECULACIÓN]. Nunca «cae porque…» sin una fuente que lo diga.

**Reglas de «titular con umbral»:** comparar siempre el mismo instrumento, a la misma hora y en la misma zona. Una noticia de las 13:00 no describe el cierre. Un mínimo intradía no es el cierre. Los cripto cierran a las 00:00 UTC y la bolsa, en la sesión local.

**Primer borrador implementado:** `scripts/estudio_caidas.py` (sin IA, sin red, sin claves). Lee `explorador/precios_historico.json` y saca la situación actual y los episodios anteriores. Resultado a 5-dic [D sobre Yahoo, S]:

| Serie | Cierre | 1 sesión | 30 sesiones | Desde el máximo de la serie |
|---|---|---|---|---|
| Bitcoin | 44.161 $ (5-dic) | −16,3 % | −45,1 % | −60,1 % (máx. 2-nov-2025) |
| Ethereum | 1.392 $ | −13,6 % | −42,5 % | −64,4 % |
| XRP | 0,7229 $ | −15,0 % | −44,6 % | −71,4 % |
| XLM | 0,1037 $ | −11,5 % | −38,2 % | −66,0 % |
| Nasdaq Composite | 24.186,78 (4-dic) | −2,4 % | −7,0 % | −12,4 % (máx. 6-oct-2026) |
| S&P 500 | 7.297,07 | −1,5 % | −4,8 % | −6,7 % |
| VIX | 21,67 | +17,4 % | +11,4 % | máx. 35,89 el 20-nov |

Caídas anteriores (BTC ≤ −8 % en una sesión): solo 3 en 13 meses (5-feb-2026 −14,1 %, 3-dic −10,4 % y 5-dic −16,3 %). Tras el 5-feb: +5,6 % a 7 sesiones y +7,3 % a 30 [D]. **Tres casos no son estadística**: no sirve como pronóstico [ESPECULACIÓN si se usa así]. El estudio R49 (velas horarias de Binance de 2023-01 a 2026-10) es la base de washouts; falta ampliarlo hasta el 6-dic con el mismo script (`scripts/estudio_eventos.py washouts`).

**Caso alcista y bajista del momento (separando hechos):**
- Hechos: el miedo extremo (8) llega con caídas de dos dígitos y salidas récord de ETF en noviembre (Farside: −5.780 M$ en BTC del 2 al 27-nov [S, cotejado]). El bono a 10 años está por encima del 5 % y el FOMC se reúne el 8 y 9 de diciembre (federalreserve.gov [P]).
- Lectura alcista [ESPECULACIÓN]: los episodios de miedo extremo y las caídas de un 15 % o más en una sesión coincidieron en 2026 con rebotes a corto plazo (feb-2026).
- Lectura bajista [ESPECULACIÓN]: con el tipo real alto y salidas de ETF continuadas, el rebote de febrero no tiene por qué repetirse. La serie tiene un máximo descendente desde nov-2025.

## 7. Automatización (Fase 4)
### Inventario de workflows de GitHub
| Workflow | IA | Frecuencia | Últimas ejecuciones |
|---|---|---|---|
| noticias.yml | Sí (Sonnet 5.5; triaje con Haiku 4.5) | Cada hora | 15/15 bien (decisión de Joel: se queda con IA) |
| poder-judicial.yml | Sí | 4 al día, laborables | — |
| revision.yml | Sí | Domingo 19:17 | — |
| cerebro.yml y verificar.yml | Sí | Manual | — |
| votos.yml | No (instala `anthropic` sin usarlo) | Cada 15 min | 2/2 bien |
| alertas, onchain | No | Cada 30 min | 28/28 y 29/29 bien |
| precios.yml | No | Cada hora en el cron; 2-3 al día en la práctica | 15/15 bien |
| boe, edgar, federal-register, escrow, eventos, paneles, lecturas-lentas, despertador | No | 1-4 al día / semanal | Bien |

### Rutinas programadas de la app (23)
| Rutina | Hora (Madrid) | Estado del 2 al 6-dic |
|---|---|---|
| R00 apertura / cierre | 08:07 / 21:49 | 🟢 Terminan en 2-4 min (el 4-dic, cierre de 2 h) |
| W12 volcado | 20:59 | 🟢 |
| W14 domingo, W06 viernes | 11:05 / 09:14 | 🟢 |
| **W20 mañana** | 06:44 | 🔴 «stopped» los 4 días |
| **W20b tarde** | 19:11 | 🔴 3 de 4 «stopped» |
| **W21 cumbres y bancos centrales** | 12:35 | 🔴 «stopped» los 4 días |
| **W22 en curso** | 22:40 | 🔴 3 de 4 «stopped» |
| **W23 verificación de noticias** | 20:07 | 🔴 3 de 4 «stopped» |
| **W24 Truth Social** | 07:42 | 🔴 hoy «stopped»; ayer bien |
| W01-W05, W08, W10, W13, W15-W19 | Semanales, mensuales o trimestrales | Sin fallos a la vista |

**Permisos.** `.claude/settings.json` (sin subir, creado hoy a las 15:36) autoriza Read, Edit, Write, WebFetch, WebSearch, `git *`, `python *` y lecturas de shell, y deniega `push --force`, `reset --hard` y `rm -rf`. Avisos para Joel:
- **`Bash(python *)` y `PowerShell(python *)` permiten ejecutar cualquier código**: en la práctica es «todo permitido». Es la vía más sencilla, pero conviene saberlo.
- **`Bash(git *)` incluye** `git clean -fdx`, `git checkout -- .`, `git branch -D`, `git config` y `git remote set-url`. Propuesta: añadirlos a `deny`.
- **`Edit` y `Write` sin ruta** dejan escribir en `privado/` y en `cerebro/`. Propuesta: `deny` para `Edit(privado/**)` y `Write(privado/**)`.
- **Puede seguir pidiendo permiso** [VERIFICAR esta noche]: `PYTHONIOENCODING=utf8 python …` (el prefijo de variable puede no casar con `Bash(python *)`), `cd … && …`, `head`, `tail`, `mkdir`, y las herramientas del navegador o de Chrome si una rutina las usa.
- **R00, W12 y W14 terminan sin `settings.json`**: lo más probable es que tengan otro modo de permisos en la app [RAZONADO]. Compararlo en la ficha de cada rutina es lo más barato (C450). No he cambiado modos de permiso: eso lo decide Joel.

**Choques en git:** todas las rutinas hacen `git pull --rebase --autostash` y `push` en `main`. Propuestas: (1) que ninguna rutina empiece si `git stash list` ha crecido desde la última vez; (2) separar 30 min las cinco de la noche, con R00 cierre a las 22:15 y W22 a las 23:00; (3) mover W16 y W19 fuera del 10-dic.

**Rutinas nuevas, fusiones y bajas:**
| Propuesta | Qué hace | Coste estimado | Fila que actualiza |
|---|---|---|---|
| Nueva: «Mercados» por script (sin IA) | `estudio_caidas.py` + api.nasdaq + CoinGecko + Farside + alternative.me en `paneles.yml` | 0 € (Actions) | C222 |
| Fusionar W20 y W20b | Una sola pasada diaria de voces mientras no se demuestre que dos aportan más | Ahorra ~1-2 % semanal [RAZONADO] | C450 |
| W24 a script + IA solo para traducir | El workflow sin IA ya guarda los posts; la rutina solo traduce | Ya está así; falta que termine | — |
| Pasar a script lo que hoy hace la IA leyendo webs | FedWatch (no legible: Chrome), Tesoro (XML), Farside, SoSoValue, XRPL/Stellar (APIs), BOE (ya hay workflow) | Ahorro de cuota en W01, W02 y W23 | C144 |

## 8. Fuentes (Fase 5)
Probadas hoy con una lectura real (anotado en `research/ACCESOS-CHROME.md`):
| Capa | Fuente | Formato | Script / navegador | Sesgo |
|---|---|---|---|---|
| Bolsa | api.nasdaq.com (histórico de COMP) | JSON | Script ✔ | Operador del índice [P] |
| Cripto | api.coingecko.com market_chart/range | JSON | Script ✔ | Agregador [S] |
| ETF | farside.co.uk | HTML | Script ✔ | Agregador [S] |
| Fed | federalreserve.gov (FOMC, H.4.1, FSR en PDF) | HTML/PDF | Script ✔ | Oficial [P] |
| Tesoro EE. UU. | api.fiscaldata.treasury.gov; curvas en XML | JSON/XML | Script ✔ | Oficial [P] |
| BCE | data-api.ecb.europa.eu | CSV (SDMX) | Script ✔ | Oficial [P] |
| BIS | stats.bis.org/api/v2 (tipos oficiales) | CSV | Script ✔ | Oficial [P] |
| FMI | api.imf.org (COFER) | SDMX-XML | Script ✔ | Oficial [P] |
| Stablecoins | stablecoins.llama.fi | JSON | Script ✔ | Tercero [S] |
| Sentimiento | api.alternative.me/fng | JSON | Script ✔ | Índice privado [S] |
| IA y PQC | eur-lex.europa.eu (2024/1689), csrc.nist.gov | HTML | Script ✔ | Oficial [P] |
| UE / BCE / RBA / CISA / Swift | consilium, rba.gov.au, cisa.gov, swift.com | HTML | 403 al script, ✔ en el navegador integrado | Oficial [P] |
| No legibles hoy | FRED (sin respuesta) y Stooq (prueba anti-bots: no se evade) | — | Probar FRED en Chrome | — |

OSINT y redes: `research/OSINT-ARSENAL.md` sigue siendo la guía. X, Truth Social y Telegram solo como [S] marcado (la cita de Lummis en X se leyó y cuadra).
Extracción: en este equipo hay `pdftotext` (mingw64), pero no `pypdf`/`pdfplumber`: los PDF de ESMA, del Consejo y de la Fed se leyeron con `pdftotext` sin problema.

## 9. Verificación independiente (Fase 7)
Muestra: 18 datos al azar (semilla fija 20261206; en cada archivo, 1 del cuarto más antiguo y el resto al azar), más 7 elegidos para cubrir bolsa, precios, calendario, criptografía, cadenas y voces.

| # | Capa (archivo) | Dato | Resultado |
|---|---|---|---|
| 1 | Cadenas | Taurus abre Hedera a más de 40 instituciones (CACEIS, State Street), 5-ago-2026 | ✔ ffnews |
| 2 | Cadenas | «EVM estándar de facto (Besu, Avalanche, Polygon, L2)» [P, Swift] | ✗ Swift solo dice «EVM-compatible basada en Besu» |
| 3 | Cadenas | Fedwire pasó a ISO 20022 el 14-jul-2025 | ? URL de portada; no se ve en la página citada |
| 4 | Cumbres | Citas de Trump en Davos (OTAN, Canadá) | ✔ literales en Al Jazeera |
| 5 | Cumbres | Flujos de ETF de BTC del 23 al 27-nov (−569,7…) | ✔ cifras; nivel P → debería ser S |
| 6 | Cumbres | COP31: «decisión de cubierta» bloqueada (PMA y LMDC) | ✗ la página del ENB citada no lo dice |
| 7 | Bancos centrales | Posición del Consejo sobre el euro digital, 19-dic-2025 | ✔ consilium |
| 8 | Bancos centrales | Decisión sobre la presidencia del BCE el 17-dic | ? URL de portada; ya marcado [VERIFICAR] |
| 9 | Bancos centrales | Informe final de Project Acacia (mayo de 2026) | ✔ RBA, 18-may-2026 |
| 10 | Leyes por país | Fin del periodo transitorio de MiCA el 1-jul-2026 | ✔ PDF de ESMA |
| 11 | Leyes por país | Lummis sobre lo que pidieron los demócratas | ✔ X [S] |
| 12 | Leyes por país | MISP: ESMA supervisa los CASP; tope del régimen piloto de 6.000 M€ a 100.000 M€ | ✔ PDF del Consejo |
| 13 | En curso | Fondo monetario tokenizado en HKD vía RedCoin | ? URL de portada |
| 14 | En curso | 3.200 M$ en fondos tokenizados del XRPL | ✔ cifra; fuente débil (wisevoter) |
| 15 | Voces | Peirce: «Tokenized securities are still securities» | ✔ The Block |
| 16 | Voces | BIS: «we must remain alert to the inflation risks» | ✔ bis.org |
| 17 | Voces | Entrevista sobre el lending de XRP (YouTube) | ? sin subtítulos en esta sesión |
| 18 | Tokenización | Swift y Consensys en Sibos 2025, más de 30 instituciones | ✔ The Block |
| 19 | Bolsas | Nasdaq Composite −2,37 % el 4-dic | ✔ api.nasdaq.com |
| 20 | Precios R00 | BTC 43.193 $ el 5-dic a las 20:50 UTC | ✔ CoinGecko 43.193,86 |
| 21 | Cuántica | CISA: no es una amenaza «inmediata y generalizada» | ◐ cierto; la parte de la NSA (CNSA 2.0) no está en esa página |
| 22 | Calendario | FOMC del 8 y 9 de diciembre | ✔ federalreserve.gov |
| 23 | Cadenas | Fedwire, centro de implantación de ISO 20022 | ? la fecha no está en la página |
| 24 | Voces | v425: Punchbowl, «Clarity en 2027» | ? con muro de pago |
| 25 | En curso | xrpld 3.5.0 con fixCleanup3_5_0 | ✔ xrpl.org |

**Tasas:** ✔ 16 · ◐ 1 · ✗ 2 · ? 6. Error sobre lo comprobable: 2/19 (≈11 %).
- Por capa: Cadenas 1 de 2 comprobables mal; Cumbres 1 de 3; Bancos centrales, Leyes por país, Voces, Bolsas, Precios y Calendario sin errores en la muestra.
- Por quién lo escribió [RAZONADO, según el dueño de cada archivo]: los errores están en archivos que actualizan W21 (Cumbres) y las sesiones C de Cadenas. Los datos que escriben los scripts (bolsas, precios de R00, calendario) acertaron todos.
- Conclusión: hay que reforzar la verificación en lo que escriben IA y agentes, sobre todo en el paso de «la fuente dice X» a «X es el estándar». Los lectores por script no fallan.
- Además: 3 de 25 URL (12 %) son solo la portada de la web.

## 10. Voces y vídeos (Fase 6)
- 423 voces; 0 ids repetidos; 0 textos duplicados; 0 sin fuente; 220 con `video` (27 sin URL de vídeo); 330 con `comprobado_el`; solo 4 con `anadido` (el campo empezó el 5-dic).
- Confirmación: 162 confirmadas, 223 compatibles, 29 sin confirmar, 9 contradichas. Niveles: S 130, P 122, D 75, R 53, C 37, E 6.
- Plazos (`plazo.estado`): 31 pendientes, 5 cumplidos, 1 incumplido, 1 retrasado; ninguno vencido sin anotar. Próxima cita ya pasada: v360 (3-dic) y v362 (4-dic, audiencia en Corea).
- **Sesgo:** no hay campo; 70 lo mencionan en texto libre. 57 voces (13 %) vienen de Despeja La X o de su análisis V01: es un canal con incentivo de audiencia [S/C], y conviene que la pestaña lo deje ver.
- **Contrastadas hoy con fuente primaria:** v001 DTCC-Stellar, 1S-2027 ✔ · v003 AppChain, 4T-2026 ✔ (sin anuncio de puesta en marcha a 6-dic) · v014 Swift, 17 bancos en piloto ✔ [S] · v181 DTCC-Solana, 2S-2027 ✔ · v306 BCE, colateral DLT en junio de 2027 ✔ · v307 Suecia en T2 en febrero de 2030 y cita de Lagarde ✔ · v311 Fed: stablecoins «around $310 billion» ✔ (subida a confirmada hoy) · v286 objetivo de JPMorgan para el S&P 500 en 7.500: a 4-dic, 7.297, un 2,7 % por debajo, plazo abierto (anotado hoy). No contrastables hoy: v041 (403), v054 y v132 (Ripple no ha publicado el porcentaje que mueve en cadena).
- **Flujo de vídeo:** hay informes en `informes/videos/` y las voces se cargan en `voces.json`, y en `leyes-pais.json > dichos` cuando el vídeo habla de una ley (ejemplo: Despeja La X, 4-dic, en las dos). Propuestas: (1) una cola `research/videos-pendientes.csv` con URL, canal, fecha y estado; (2) que `scripts/videos.py` saque frases comprobables con el minuto (cifra, fecha o nombre propio) y las deje como candidatas [C] para que alguien las coteje.

## 11. Cambios aplicados hoy (pequeños y seguros)
1. `research/tareas.csv`: arregladas las comillas de C368, C369, C370, C371 y C376 (salían como pendientes o con estado «S/Sonnet/M»); C222 ampliada con el diseño de «Mercados»; 6 filas nuevas (C450-C455).
2. `explorador/voces.json`: v311 pasa a «confirmada» tras leer el PDF de la Fed; v286 con el estado del plazo a 4-dic.
3. `explorador/leyes-pais.json`: línea fechada en la conexión del 4-dic («la bolsa aguanta» ya no valía al cierre).
4. `explorador/cadenas.json` y `explorador/tokenizado.json`: los recalculan sus propios scripts sin IA (`calcular_captura.py --escribir`, `leer_tokenizado.py`) para quitar 1 de los 2 avisos del validador.
5. `research/ACCESOS-CHROME.md`: qué se lee por script, qué en el navegador integrado y qué no.
6. `scripts/estudio_caidas.py` (nuevo, sin IA).
7. Este informe. Se regeneran la Órbita, el móvil y el planning con los `construir_*`.

No toqué `cerebro/` ni `privado/`. Los cambios previos en `cerebro/documentos/` que ya había en el árbol de trabajo no son de esta sesión.

## 12. Lo que NO se pudo comprobar
- Si `.claude/settings.json` arregla W20-W24: hay que mirarlo esta noche (C450).
- La mecha de XRP a 0,60 $ y de XLM a 0,09 $ (haría falta un exchange concreto con velas de 1 min).
- FRED (sin respuesta) y el cierre oficial del VIX de Cboe.
- Si los 46 campos del stash del 1-dic son trabajo perdido o versiones viejas (C451).
- Los vídeos de YouTube de la muestra.
- El resto de [VERIFICAR] del tablero (más de 400 visibles entre todas las pestañas): no se tocaron.
