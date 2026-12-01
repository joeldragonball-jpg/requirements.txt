# Auditoría del tablero Órbita (solo lectura) · 1-dic-2026

Alcance: contraste punto por punto de `informes/research/2026-11-27-auditoria-orbita.md` con el estado de hoy de `explorador/cumbres.json` (26 fichas, 64 `proximas`), `explorador/voces.json` (292 voces), `explorador/cadenas.json`, `eventos/verificados.json` (585 eventos) y `research/PLANNING.md` (generado 30-nov 21:11 UTC). Todo por script con `json`; no se ha abierto la web ni editado ningún dato. Los hallazgos son del contenido de los archivos; los marcados [R] son cálculo o deducción mía. Informativo, sin recomendaciones de compra ni venta. Los índices de `proximas[n]` y `verificados[n]` cuentan desde 0 y pueden moverse si alguien inserta filas: usar fecha + texto para localizar.

## Resumen en 8 líneas
1. De los 24 puntos del 27-nov: 5 cerrados (1, 3, 6, 11, y 2 en lo principal), 4 parciales, el resto abiertos. Los de frescura (14, 15) no se han re-medido: `frescura.json` no estaba en el alcance.
2. `verificados.json`: ya no hay estados fuera de {confirmado, matizado, dudoso, desmentido} (214/192/169/10), pero los `dudoso` han pasado de 79 a 169 (122 de nov; 90 con fecha del evento anterior al 17-nov) y hay 14 grupos de entradas duplicadas, 8 con estados discordantes.
3. 15 `url` de `verificados` no son enlaces válidos: 10 llevan « [S]» pegado, 5 son varias URL en un campo, 14 apuntan a un archivo local; 6 eventos siguen sin `url`.
4. Hay dos hechos con varias cifras vigentes a la vez: PCE de octubre (3,8 % [P, BEA, leído 28-nov] frente a entradas dudosas) y la regla GENIUS de la OCC (confirmada y dudosa a la vez).
5. `cumbres.proximas`: 7 filas con fecha pasada (29 y 30-nov) sin cierre; la de las elecciones sigue en «HOY» y OPEP+ del 29-nov no está en la lista aunque ya hay hechos en `verificados`.
6. Fichas de `cumbres` con pendientes ya resueltos en la propia ficha (FedWatch leído, Consejo Europeo del 26-nov leído) y OPEP+ con titular «Aún no ha ocurrido».
7. `voces.json`: la contradicción de v008 (DTCC «aún no operativo») sigue; v250 (Cook, 20-nov) cita el PCE de octubre, que se publicó el 25-nov. No hay duplicados reales de voces.
8. Se proponen 19 correcciones inequívocas en el bloque JSON final.

---

## A. Seguimiento de los hallazgos de la auditoría del 27-nov

| # 27-nov | Estado hoy | Comprobación |
|---|---|---|
| 1 FedWatch pegado en FOMC y XRPL | **Cerrado** | `proximas[20]` (FOMC) y `[21]` (XRPL) ya no tienen el texto contaminado; el FOMC trae FedWatch 98,4 % [P, 29-nov]. Queda un resto: el campo `que` de `[20]` dice «las fuentes discrepan sobre el tipo vigente», pero el `estado` ya fija 3,75-4,00 % [P] (ver B-12). |
| 2 Consejo Europeo 26-nov «En curso» | **Parcial** | La fila 26-nov ya no existe; `proximas[40]` (17-dic) recoge «el 26-nov no hubo acuerdo» [P, Costa]; fecha de ficha y fila coinciden (17-dic). Abierto: `cumbres[consejo-europeo-2026-12].pendientes[1]` sigue «Resultado del Consejo Europeo especial del 26-27 nov [VERIFICAR]» aunque `seguimiento[2]` de la misma ficha ya lo lee [P] el 29-nov. |
| 3 Empleo/IPC/BCE «[VERIFICAR]» | **Cerrado** | `proximas[15]` empleo 4-dic, `[27]` IPC 10-dic y `[39]` BCE 16-17 dic ya van con [P] y fuente oficial. Queda `[17]` STEO 8-dic «[VERIFICAR en eia.gov]» con fuente «EIA (calendario habitual)» (no es URL). |
| 4 Faltan 29-nov elecciones y OPEP+ | **Parcial** | Elecciones: `proximas[0]` existe pero con el texto de ayer («HOY: colegios cierran a las 20:00»). OPEP+: sigue sin fila. IPCA zona euro 1-dic (`[8]`) y STEO (`[17]`) añadidos. |
| 5 Elecciones: 9 pendientes | **Abierto** | La ficha `espana-elecciones-2026-11-29` sigue con 9 pendientes (incluido «Resultado del 29-nov, reacción de mercado del 30-nov»), su `mercado.dia` es 23-nov y `seguimiento` no tiene entrada posterior al 10-nov en las últimas 3 (orden no cronológico). `verificados[584]` (29-nov): «sin resultados citables». |
| 6 `verificados` con `estado` libre (258-267) | **Cerrado** | 0 estados fuera de lista en las 585 filas. |
| 7 Seis eventos sin `url` | **Abierto** | Mismas seis: [82] Waller, [128] subasta, [129] Moody's Francia, [130] S&P Italia, [131] DBRS España (cuatro sin la clave `url`) y [82], [321] con `url: ""`. Corrección para 82, 128 y 131 en el JSON; 129, 130 y 321 requieren leer fuente. |
| 8 79 «dudoso» sin cierre | **Abierto, peor** | 169 dudosos; 15 con `verificado` ≤17-nov. Duplicados en B-3. |
| 9 Tres cifras de PCE | **Abierto** | Ver B-5. |
| 10 v008 vs v002 | **Abierto** | `voces[v008].plazo.contexto` conserva «el servicio de tokenización de DTCC aún no consta operativo» (v002, v111, v214 y v181 lo dan operativo desde el 28-oct). Corrección en el JSON. (La auditoría del 27-nov llamaba «contexto» a un campo que está en `plazo.contexto`.) |
| 11 v041 JPMorgan Kinexys | **Cerrado** | `plazo.resultado` ahora lleva «[29-nov] JPMD en Canton sigue sin confirmación desde el anuncio de enero [S]». Sigue `pendiente`, plazo 2026-12, sin `comprobado_el`. |
| 12 v036, v171, v220 sin URL | **Abierto** | Siguen sin `fuente.url`. Son las únicas 3 de 292; las tres son nivel R. |
| 13 voces `sin_confirmar` | **Parcial** | 55 → 44 (11 vigilar, 17 declaración, 6 tesis, 6 dato, 4 sin tipo); 7 anteriores al 28-oct (antes 13); 21 sin `comprobado_el`. PLANNING dice «25 llevan más de 14 días». |
| 14, 15 frescura | **No re-medido** | Fuera del alcance de hoy. |
| 16 RWA.xyz doble lectura | **Parcial** | `rwa.filas` sigue en la lectura del 14-nov (`rwa.fecha_dato` 2026-11-14) con `reconciliacion_19nov` explícita; `brecha_rwa.lectura_actual` es del 21-nov y caduca el 5-dic. Aceptable mientras la reconciliación siga visible. |
| 17 Celdas sin `u` y niveles V | **Abierto** | 442 celdas: P 249, S 170, R 13, V 9, D 1; 35 sin `u` (antes 36). Las 8 «V» de `iso` son búsquedas negativas («Sin integración primaria encontrada»), y `leyenda` define V como «no leído o sin enlace». Además, un nivel «D» (`rwa_stablecoins_27nov`) que la leyenda no define. |
| 18 13F del 4T «≈15-feb-2027» | **Abierto** | `vigilar/filas/3` sigue en V. [R] Los 45 días tras el 31-dic caen en domingo 14-feb-2027; el lunes 15-feb es festivo federal (tercer lunes de febrero); el plazo operativo sería el martes 16-feb-2027. La auditoría del 27-nov proponía 17-feb, que no cuadra con ese cálculo. Confirmar en sec.gov. |
| 19 Tregua EE. UU.–China 10-ene-2027 | **Abierto** | `proximas[51]` y `verificados[203]` (dudoso) sin cambios. Pista: `verificados[470]` (dudoso) dice que China formalizó hacia el 9-nov dos meses más de suspensión; 10-nov + 2 meses = 10-ene, lo que encajaría con la fecha [R, sin leer USTR/MOFCOM]. |
| 20 Fichas BCE y BoJ | **Abierto** | Ninguna de las 26 fichas es de BCE ni de BoJ. `proximas[44]` (BoJ) mezcla dos campos en `estado` con « | » y su `fuente` es `financecalendar.com` aunque el texto dice «confirmadas en boj.or.jp [P]». |
| 21 PLANNING: eventos sin rutina | **Abierto** | PLANNING (30-nov) marca «SIN research» para elecciones y OPEP+ del 29-nov; «sin rutina» para Fed stablecoins 30-nov, Estonia 1-dic, Abu Dabi 1-dic, CFTC 5-dic y SEC 7-dic. PCE/PIB y subastas «dato sin marcar como leído». Corea 26-nov y S&P Francia 27-nov ya constan revisados. |
| 22 Predicciones #80 y #76 | **Abierto** | PLANNING: #80 (22-nov) y #76 (27-nov) vencidas sin resultado; W06 «cada viernes, último 25-nov» → toca el 4-dic. |
| 23 Series vacías de cumbres futuras | **Cambiado** | Las 3 fichas futuras siguen con `series: []` (correcto). Nuevo: OPEP+ 29-nov sigue como «Aún no ha ocurrido» siendo pasada (B-12). |
| 24 Guterres con PDF | **Abierto** | `proximas[47]`: además, la URL está cortada dentro del texto de `estado` (corrección en el JSON). |

---

## B. Incoherencias y fallos nuevos

### B-1. `voces.json` frente a `cumbres.json` y `verificados.json` (punto 1)

| Archivo / id | Qué falla | Corrección propuesta |
|---|---|---|
| voces v250 (Cook, 20-nov, nivel P, `confirmada`, aplicacion `cumplido`) | Dice que «sitúa el PCE de octubre en 3,8 %». El PCE de octubre se publicó el 25-nov (`verificados[525]`, `[254]`): un discurso del 20-nov no puede citarlo; el último dato publicado era septiembre (3,7 % en BEA leído, 3,6 % en `verificados[254]`). Además la nota dice «cita de resumen por lector; leer el texto completo». | Releer `federalreserve.gov/newsevents/speech/cook20261120a.htm`; si la cifra es de septiembre, corregir el texto; si no se localiza, bajar a `compatible` y quitar `cumplido`. |
| voces v270 (XRPL, `confirmada`, nivel P) | El texto dice que LendingProtocol «está a un voto del umbral»; la propia nota (29-nov) cotejó que ya tenía mayoría desde el 27-nov (30/35). `confirmada` solo cubre SingleAssetVault. | Cambiar `conf` a `compatible` o dividir en dos entradas (SingleAssetVault confirmada; LendingProtocol «distinto»). |
| voces v027 (Pontes, plazo `cumplido`, `compatible`, nivel S) | El plazo figura cumplido el 21-sep, pero `verificados[446]` (mismo hecho) está `dudoso` («algunos lo llaman piloto; ecb.europa.eu no leída»). | Leer ecb.europa.eu; mientras tanto, plazo `pendiente de confirmar` o alinear con el dudoso. |
| voces v062 (Yi He, plazo `cumplido`, `compatible`, nivel S) | Plazo «cumplido» apoyado solo en S. | Mantener, pero anotar «cumplido según X; sin primaria». |
| cumbres `fomc-2026-12-09`.`declaraciones[2]` frente a `verificados[410]` | La ficha cita a Waller (10-nov) con «Discurso de Waller, federalreserve.gov» [P]; `verificados[410]` (`confirmado`) dice «texto del discurso en federalreserve.gov no leído» y se apoya en titulares [D]. | Unificar: o se lee el discurso (y se fija P), o la ficha baja a [D/S]. |
| cumbres `fomc-2026-12-09`.`contexto[1]` frente a `verificados[254]` y `cumbres[fomc-2026-10-28].seguimiento[6]` | PCE de septiembre: 3,7 % (Waller y ficha) frente a 3,6 % (`verificados[254]`, seguimiento[6]). | Fijar una cifra en BEA y anotar la otra como «de otra revisión o fuente». |
| cumbres `fomc-2026-12-09`.`declaraciones[6]` | PCE «~3,5 %» atribuido a Williams (23-nov): no es ni septiembre ni octubre (3,7 / 3,8 %). | Marcar como «cita de orador, cifra aproximada» y no compararla con BEA. |

Coincidencias que sí cuadran (no hace falta tocar): FedWatch 98,4 % (ficha, `proximas[20]`, `verificados[550]`); mantener 3,75-4,00 %; paquete 22; Eurogrupo/Consejo y Hernández de Cos (`verificados[547]`); XRPL SingleAssetVault 30/35 (v270, `verificados[572]`, `proximas[21]`, `[33]`).

### B-2. Voces con `aplicacion` y `conf` discordantes (punto 2)

El campo `aplicacion` toma estos valores: ninguno 156, `sin_plazo` 69, `cumplido` 42, `en_plazo` 19, `distinto` 6. Combinaciones:

| id | aplicacion / conf | Qué falla | Corrección propuesta |
|---|---|---|---|
| v206 (vigilar, flujos de ETF de XRP) | `cumplido` / `sin_confirmar` | Una vigilancia no «se cumple» sin dato; la nota dice solo «C280 muestra GXRP −5,17 M$ el 16-nov». | `aplicacion` → `en_plazo` (revisar semanalmente) o `sin_plazo`. |
| v229 (Fink/Aligned) | `cumplido` / `sin_confirmar` | La nota dice «12.500 M$ no localizado» y «noticia de oct-2025 presentada como actual». | `aplicacion` → `distinto`. |
| v244 (Barrot, Euronews/RTL) | `cumplido` / `sin_confirmar` | Cita no abierta en origen [VERIFICAR]; la declaración no tiene plazo. | `aplicacion` → `sin_plazo`. |
| v017, v021, v032, v037, v044, v056, v057, v067, v068, v070, v074, v078, v188, v213 (14) | `cumplido` / `compatible` | `cumplido` con solo `compatible`: no hay primaria que lo cierre (v021 nivel S; v044 bajado a S/compatible por la auditoría C21; v074 «leído solo el resultado de búsqueda»). v017 y v213 son nivel D. | Revisar caso por caso; hasta leer la primaria, `aplicacion` → `en_plazo` o `sin_plazo`. |
| v015, v194, v266 | `distinto` con conf `confirmada` / `sin_confirmar` / `compatible` | Coherente en v194 (campo `nota_verificacion`); en v266 la `nota_verificacion` dice «informe de dic-2025», pero `cuando` es «2026». | v266: `cuando` → «2025-12» tras leer fitchratings.com. |
| `aplicacion` `en_plazo` con conf `confirmada` (v182, v183, v253, v257, v267) | Coherente: la declaración se confirmó y el hecho está pendiente. | Nada. |

No hay ninguna `aplicacion: cumplido` con `contradicha` ni ninguna `confirmada` con un plazo vencido sin resultado. Hay 4 vigencias con `revisar_en` vencido: v107 y v234 (2026-11-30) y v195/v196 (texto «13F del 4T-2026», no fecha). Para v195/v196 convendría usar `2027-02-16` [R].

### B-3. `cumbres.proximas` con fecha pasada sin seguimiento (punto 3)

Hoy es 1-dic: 7 filas con fecha anterior (la del 1-dic, JOLTS/escrow y IPCA, se considera de hoy).

| Fila | Fecha | Qué falla | Corrección propuesta |
|---|---|---|---|
| `[0]` Elecciones generales | 29-nov | `estado`: «HOY: colegios cierran a las 20:00 … escrutinio esta noche». Obsoleto; la ficha tampoco tiene resultado. | Reescribir: «Celebradas el 29-nov; resultado y pactos pendientes de lectura en Junta Electoral Central / Congreso [VERIFICAR]; reacción de Ibex y bono del 30-nov por leer» y enlazar `espana-elecciones-2026-11-29`. |
| (no existe) OPEP+ | 29-nov | Hay ficha `opep-plus-2026-11-29` y `verificados[549]` y `[584]`, pero no fila. | Si se conserva la lista de `proximas` solo para futuras, no hace falta; si se mantiene el pasado reciente, añadir «Celebrada: comunicado de los 7 sin cifras de cuotas [P]; prórroga 1T-2027 solo Bloomberg [S]». |
| `[1]` PIB India T2 FY27 | 30-nov | Sin lectura ni cierre. | Leer mospi.gov.in y anotar resultado o mover a «sin dato». |
| `[2]` ETF 3x de GraniteShares (XRP) | 30-nov | «Sin decisión de la SEC hallada». | Leer SEC/emisor; cerrar con resultado. |
| `[3]` Comentarios regla provisional del Tesoro | 30-nov | Sin cierre. | Marcar como vencido y, si hay interés, EV. |
| `[4]` Strategy sale del índice MSCI | 30-nov | Sin cierre; se apoya en 8-K y prensa [S]. | Leer MSCI y 8-K. |
| `[5]` Banco de la República (Colombia) | 30-nov | Sin cierre. | Leer banrep.gov.co. |
| `[6]` PMI de China (NBS) | 30-nov | «Patrón habitual», sin cotejar. | Leer stats.gov.cn. |
| `[63]`, `[61]`, `[62]`, `[60]` | varias o «sin fecha» | Añadidas al final: no están ordenadas por fecha. | Reordenar al generar la lista. |

La lista tiene 15 `fuente` que no son URL (por ejemplo `[17]` «EIA (calendario habitual)», `[34]`, `[46]`, `[51]`, `[61]`, `[62]`, `[63]`); `[44]` BoJ usa `financecalendar.com` aunque el texto cita boj.or.jp.

### B-4. `verificados.json`: estados, url y contradicciones con su texto (punto 4)

**Estado.** Todas las filas tienen estado válido (confirmado 214, matizado 192, dudoso 169, desmentido 10).

**URL con defecto (15 entradas):**
- Con « [S]» pegado (corregir quitándolo; en el JSON): [303], [305], [306], [308], [309], [310], [311], [313], [314], [315].
- Varias URL en un campo (separadas por « y », « ; »): [304], [307], [312], [316], [318]. Propuesta: dejar la primera en `url` y pasar las demás a `con`.
- Rutas locales en vez de URL: [87]–[97] (nueve de ellas apuntan a `informes/research/2026-11-1x-….md`) y [352], [357], [361], [365], [368] (`explorador/precios_historico.json`). Son válidas como referencia interna pero un `confirmado` debe llevar el enlace primario; propuesta: añadir el enlace oficial leído en el propio informe o bajar a `matizado`.
- Sin `url` (seis): ver tabla A, punto 7.

**Contradicciones entre estado y texto:**

| Índice | Estado | Qué falla | Corrección propuesta |
|---|---|---|---|
| [82] «Waller apoya subir tipos en diciembre» | confirmado | `con`: «posturas contradictorias, sin fuente primaria… [VERIFICAR]»; `url` vacía. Mientras, [410] (mismo hecho, mismo día) está `confirmado`. | [82] → `dudoso` o eliminar como duplicado de [410] (en el JSON: estado y url). |
| [2] «La Fed mantiene los tipos» | dudoso | `con`: «el mantenimiento es cierto (Fed 28-oct)»; solo se matiza fecha y el adjetivo «máximos de tres años». | → `matizado` (en el JSON). |
| [254] «PCE de octubre y PIB 3T» | dudoso | Dice «cifras no leídas»; [525] (28-nov, BEA leído) dio 3,8 % [P]. | Cerrar con el resultado de [525]. |
| [394], [466] (PCE 3,8 %, 3,3 % subyacente) | dudoso | Informe de agente; mismo dato que [525] `confirmado` y [312] `matizado`. | Marcar como duplicados de [525]; la subyacente 3,3 % sigue [S] (solo [312], [394], [466]). |
| [408], [523] (regla GENIUS de la OCC, 21-oct) | dudoso | [458] la confirma con la nota NR 2026-92 [P]; [344] `matizado`. | [408] y [523] → `confirmado` con la url de [458], o eliminar. |
| [130] S&P Italia 13-nov | dudoso | [145] (mismo día y texto) `confirmado` con resumen del emisor y prensa [S]. | [130] → `matizado`, con la url de [145]; no `confirmado` hasta abrir la página de S&P. |
| [131] DBRS España 30-oct | dudoso | [144] la confirma en la página del emisor [P]. | → `confirmado` (en el JSON). |
| [423] Huang dimitió el 13-nov | confirmado | `con`: «comunicado de NVIDIA no leído» y solo titulares [D]; [568] (27-nov) está `dudoso` por «titulares de dimisión y reposición», y [309]/[494] hablan de «reposición de Huang» el 23-nov. | → `matizado` hasta leer el comunicado; no mantener a la vez confirmado y dudoso para la secuencia. |
| [459] OCC aprueba Ripple National Trust Bank | matizado | [4] y [22] (mismo hecho) `confirmado`; [469] `dudoso`. | Unificar un solo estado y url. |
| [24 entradas] `confirmado` cuyo `con` dice «no leído / sin cotejar / solo prensa» | confirmado | Por ejemplo [38], [56], [58], [66], [67], [70], [76], [114], [156], [224], [248], [329], [331], [334], [336], [356], [379], [381], [410], [416], [419], [423], [548]. | Revisar: o `matizado`, o anotar la primaria leída. |

### B-5. Duplicados (punto 5)

**`verificados.json`: 14 grupos con la misma fecha y el mismo texto** (los 8 marcados con * tienen estados discordantes):
[17, 35]; [27, 148]*; [49, 140]*; [53, 141, 196, 211]; [59, 152, 213]; [73, 125, 146]*; [79, 147]*; [91, 142]; [104, 150]*; [119, 124, 149]*; [121, 143]*; [130, 145]*; [131, 144]*; [133, 151, 197]*. Propuesta general: conservar la entrada con la lectura más reciente y mover a ella las demás `con`; los `dudoso` duplicados siguen reabriéndose en cada pasada de W05.

**`voces.json`: no hay duplicados reales.** 292 ids únicos y 0 coincidencias de `quien` + texto. Siete grupos comparten `quien` y URL, pero con textos distintos (declaraciones diferentes del mismo vídeo): [v026, v164], [v035, v110], [v037, v146], [v100, v101], [v104, v105], [v231, v232, v233, v237], [v277, v279]. No hace falta fusionarlos. Comprobación de textos casi idénticos (similitud >80 % dentro de un mismo `quien`): ninguno.

### B-6. Otros fallos de la lectura de hoy

| Archivo / id | Qué falla | Corrección propuesta |
|---|---|---|
| cumbres `[opep-plus-2026-11-29]` | `titular` previo, `mercado.nota` «Aún no ha ocurrido», `series: []`; solo hay 1 entrada de `seguimiento` (el comunicado de los siete). La reunión ya ocurrió. | Reescribir titular con el comunicado [P] y la prórroga [S]; rellenar `mercado` tras el cierre del 1-dic. |
| cumbres `[fomc-2026-12-09].hipotesis[0].porque` | Dice que FedWatch es de segundas fuentes «sin leerlo [VERIFICAR]», pero `no_hay[2]` y `seguimiento[2]` de la misma ficha lo leen [P] (98,4 %). | Actualizar el texto con el 98,4 % [P] y quitar [VERIFICAR]. |
| cumbres `[fomc-2026-12-09].pendientes[0]` y `[2]` | «Leer CME FedWatch» ya hecho; «Fechas del IPC y del empleo [VERIFICAR]» ya oficiales (4-dic y 10-dic, BLS). | Marcar hechos o eliminarlos. |
| cumbres `[consejo-europeo-2026-12].pendientes[1]` | Ver tabla A, punto 2. | Sustituir por «resultado leído el 29-nov: sin acuerdo de presupuesto; préstamo a Ucrania con 24 Estados». |
| cumbres `[espana-elecciones-2026-11-29]` | `fecha` 29-nov y `mercado.dia` 23-nov; sin resultado; `seguimiento` no cronológico. | Tras leer la Junta Electoral Central: titular, `firmado`/resultado, `mercado` del 30-nov. |
| cumbres `proximas[44]` | `estado` contiene « | Fechas 17-18 dic confirmadas…»: separador colado de otro campo. | Cambiar « | » por «. » y apuntar `fuente` a `boj.or.jp`. |
| cumbres `proximas[20]` | `que` conserva «las fuentes discrepan sobre el tipo vigente». | Quitar esa frase (el `estado` ya fija 3,75-4,00 % [P]). |
| verificados [112], [374] | `contiene` truncado («(54–44» sin cerrar; [374] termina en «Kyiv Independ»). | **No corregir sin más:** `contiene` es una clave de búsqueda por texto del titular; añadir caracteres puede romper la coincidencia. Anotar en la regla que el truncado es admisible. |
| verificados [253] | `fecha` 2026-12-09 (futura) para un dato leído el 29-nov. | `fecha` → 2026-11-29 (como [550]). |
| cadenas `vigilar/filas/3` | Ver tabla A, punto 18. | Fijar 16-feb-2027 [R], leer sec.gov. |

---

## C. Qué quedaría tras aplicar el bloque JSON

- `verificados.json`: 10 URL limpias, 3 `url` añadidas (82, 128, 131), 3 `estado` (82 → dudoso, 2 → matizado, 131 → confirmado). Los cambios no alteran el recuento de confirmados de forma apreciable; no hay inconsistencia del enunciado de las filas.
- `voces.json`: v008 sin la contradicción con v002/v111/v214.
- `cumbres.json`: `proximas[47].estado` sin URL partida.
- `cadenas.json`: un solo nivel «D» menos fuera de leyenda.
- Fuera del JSON, por requerir lectura de fuente: v250, v270, v027, PCE ([254], [394], [466]), OCC ([408], [523]), Huang ([423]), tabla de `proximas` pasadas, fichas de OPEP+ y elecciones, 13F del 4T.

## D. Bloque de correcciones inequívocas

Formato `[{archivo, id, campo, valor_nuevo, motivo}]`. Los `id` de `verificados` se dan como `verificados[índice] fecha «inicio del texto»` porque la hoja no tiene id; localizar por fecha + `contiene`. Los de `proximas` igual, con fecha y tema.

```json
[
 {
  "archivo": "explorador/cumbres.json",
  "id": "proximas[47] 2026-12-31 Guterres",
  "campo": "estado",
  "valor_nuevo": "Según Security Council Report (PDF indicado en la fuente) [S]; sin texto oficial leído",
  "motivo": "La URL quedó cortada dentro del texto («%7B65BFCF9B-6D2 [S]»); la URL completa ya está en el campo fuente."
 },
 {
  "archivo": "explorador/voces.json",
  "id": "v008",
  "campo": "plazo.contexto",
  "valor_nuevo": "Catalizadores que se retrasaron desde entonces (hechos, no sabemos si Claver los citaría): la Clarity sigue sin ley (cierre fallido 49-50 el 15-sep-2026); el servicio de tokenización de DTCC está operativo desde el 28-oct-2026 en Canton y Besu, sin el XRPL entre sus redes [P, nota de DTCC; ver v002 y v111]; y la guerra ha tensado los mercados (Brent ~91 $ a 24-nov [P, EIA]; los más de 100 $ son de octubre).",
  "motivo": "El texto actual dice que DTCC «aún no consta operativo» (contradice v002, v111, v214) y que el petróleo está por encima de 100 $ (contradice verificados[552], desmentido)."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[303] 2026-11-12 «Jensen Huang dimite como CEO de Nvidia por in»",
  "campo": "url",
  "valor_nuevo": "https://www.cnbc.com/2026/11/23/anthropic-nvidia-shares.html",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[305] 2026-11-14 «Bitcoin cae a ~62.000 $ (mínimo de cuatro mes»",
  "campo": "url",
  "valor_nuevo": "https://investinglive.com/cryptocurrency/weekend-bitcoin-fell-to-four-month-low-near-62-000-as-crypto-liquidations-top-2-billion/",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[306] 2026-11-18 «S&P 500 cierra en 7.323,63, -6,33 % desde el »",
  "campo": "url",
  "valor_nuevo": "https://www.morningstar.com/news/dow-jones/202611188038/sp-500-falls-023-to-732363-data-talk",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[308] 2026-11-21 «Bitcoin toca ~55.106 $ (mínimo desde sept-202»",
  "campo": "url",
  "valor_nuevo": "https://247wallst.com/investing/2026/11/21/bitcoin-crashes-below-56000-as-2-7-billion-crypto-liquidation-wipes-out-traders/",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[309] 2026-11-23 «Nvidia +31,48 % tras reposición de Huang como»",
  "campo": "url",
  "valor_nuevo": "https://www.cnbc.com/2026/11/23/anthropic-nvidia-shares.html",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[310] 2026-11-24 «S&P 7.201,09 (-0,50 %), Nasdaq 23.733,54 (-1,»",
  "campo": "url",
  "valor_nuevo": "https://cappnotes.substack.com/p/closing-look-tuesday-november-24",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[311] 2026-11-25 «Cierre mixto: S&P 7.182,78 (-0,25 %, llegó a »",
  "campo": "url",
  "valor_nuevo": "https://abcnews.com/Business/wireStory/major-us-stock-indexes-fared-wednesday-11252026-138453529",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[313] 2026-11-25 «Houthis reclaman ataque a Ras Tanura (Arabia »",
  "campo": "url",
  "valor_nuevo": "https://www.thenationalnews.com/business/energy/2026/11/26/oil-rebounds-to-95-per-barrel-after-saudi-refinery-attack/",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[314] 2026-11-25 «USTR propone aranceles Sección 301 a 14 socio»",
  "campo": "url",
  "valor_nuevo": "https://cappnotes.substack.com/p/closing-look-wednesday-november-25",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[315] 2026-11-25 «Stoxx 600 -1,06 % a 626,03; IBEX 35 -2,00 % a»",
  "campo": "url",
  "valor_nuevo": "https://mlq.ai/news/european-stocks-close-down-1-as-chipmakers-slide-with-a-4-nasdaq-drop-carmakers-hold-gains-on-eu-hybrid-caps/",
  "motivo": "La URL lleva pegada la etiqueta « [S]»; no es un enlace válido."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[82] 2026-11-10 «Waller apoya subir tipos en diciembre»",
  "campo": "estado",
  "valor_nuevo": "dudoso",
  "motivo": "El propio campo con dice «posturas contradictorias, sin fuente primaria» y que no localiza «en diciembre»; un confirmado no puede decir eso (la versión leída con titulares coincidentes es verificados[410])."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[82] 2026-11-10 «Waller apoya subir tipos en diciembre»",
  "campo": "url",
  "valor_nuevo": "https://www.federalreserve.gov/newsevents/speeches.htm",
  "motivo": "Sin url; mismo hecho (Waller, 10-nov) que verificados[410]."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[2] 2026-10-27 «La Fed mantiene los tipos»",
  "campo": "estado",
  "valor_nuevo": "matizado",
  "motivo": "El con dice «el mantenimiento es cierto (Fed 28-oct)» y solo matiza fecha y adjetivo: es la definición de matizado, no de dudoso."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[128] 2026-11-05 «Subasta de Obligaciones a ~4 años y 9 meses (»",
  "campo": "url",
  "valor_nuevo": "https://www.tesoro.es/deuda-publica/subastas/resultado-ultimas-subastas/obligaciones-del-estado",
  "motivo": "Sin url; mismo evento (subasta de Obligaciones del 5-nov) que verificados[146], que sí la tiene."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[131] 2026-10-30 «DBRS España, 30-oct»",
  "campo": "url",
  "valor_nuevo": "https://dbrs.morningstar.com/research/492420/morningstar-dbrs-confirms-kingdom-of-spain-at-a-high-stable-trend",
  "motivo": "Sin url; duplicado de verificados[144], que cita la nota de Morningstar DBRS."
 },
 {
  "archivo": "eventos/verificados.json",
  "id": "verificados[131] 2026-10-30 «DBRS España, 30-oct»",
  "campo": "estado",
  "valor_nuevo": "confirmado",
  "motivo": "Duplicado de verificados[144] (mismo día y texto) leído en la página del emisor [P] el 19-nov: DBRS confirmó A (high), estable, el 30-oct. El dudoso del 16-nov quedó superado."
 },
 {
  "archivo": "explorador/cadenas.json",
  "id": "rwa_stablecoins_27nov",
  "campo": "n",
  "valor_nuevo": "S",
  "motivo": "El nivel «D» no existe en la leyenda de cadenas.json (P, S, V, R); la propia celda dice «[D/S]» con fuente DefiLlama y RWA.xyz, terceros comerciales."
 }
]
```
