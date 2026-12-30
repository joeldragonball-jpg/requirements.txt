# W08 · Auditoría mensual de coherencia y huecos (30-dic-2026)

La W08 anterior se adelantó al 27-dic. Esta no la repite: cierra lo que quedó abierto, revisa lo añadido desde entonces y mira lo que aquella declaró sin mirar (cifras entre archivos, niveles P y las tareas C61 y C331). Es un muestreo con scripts más lectura de fuentes oficiales; no es una relectura de todos los informes.

## Resumen
- **Sin contradicciones de cifras** en lo comparado: `coherencia.py`, 19 cifras y 0 avisos. Los tipos de interés de EE. UU., zona euro, Reino Unido, Canadá, Brasil y Australia coinciden entre el panel que se actualiza solo y el radar.
- **Tres voces tenían un nivel inflado** (P, fuente primaria leída, cuando la fuente era prensa). Corregidas a S.
- **Tres plazos anunciados no estaban en el calendario.** Añadidos.
- `revisar_explorador.py`: 0 avisos (13 capas, 1244 movimientos). `validar_ids.py`: 584 ids, 0 fallos (ambos antes de corregir).

## Hallazgos nuevos
| Id | Gravedad | Hallazgo | Estado |
|---|---|---|---|
| E1 | Media | v315 y v322 (fondos tokenizados de BlackRock) y v323 (stablecoin FIDD de Fidelity) iban como P con enlace a The Block o crypto.news. | **Corregido** a S. Las webs oficiales confirman una parte (abajo). |
| E2 | Baja | v326 (nominados a la SEC y la CFTC) enlazaba a prensa aunque el texto oficial estaba leído. | **Corregido:** texto de las nominaciones del 12-nov en The American Presidency Project. |
| E3 | Media | Plazos de voces sin evento: Binance (31-dic), Coinbase (19-ene) y firmas poscuánticas de XRPL (31-mar). | **Corregido:** tres eventos nuevos. |
| E4 | Baja | «Brent» aparece sin decir el contrato: el 29-dic conviven 88,62 $ (marzo) y unos 90-91 $ (otro contrato o cierre). No es un error, pero lo parece. | Abierto: poner siempre el mes del contrato. |
| E5 | Baja | La diversidad de voces depende de cómo se cuente (ver A5). | Abierto: contar por canal de origen. |

## Qué confirman las webs oficiales (leídas el 30-dic)
- **MAS, banco central de Singapur [P]:** el 14-oct mantuvo el ritmo de apreciación, la anchura y el centro de la banda de su moneda. Inflación subyacente de 2026, 1,5-2,0 %; general, en torno al 2,0 %. Coincide con el radar.
- **BlackRock Hong Kong [P]:** existe el fondo, con valor liquidativo constante, y admite dinero digital apto, que puede incluir stablecoins reguladas en Hong Kong. Los 100 M$ y la cita de Dan Maley siguen siendo de prensa [S].
- **Fidelity Digital Assets [P]:** FIDD vale 1:1 con el dólar y PwC examina cada mes el informe de reservas. Los 50 M en circulación siguen siendo de prensa [S].
- **XRPL [P]:** el objetivo es tener las firmas listas para el voto de los validadores a fin del primer trimestre de 2027. Proponer no es activar.

En claro: P = documento oficial leído; S = prensa o agregador. Una stablecoin es una moneda digital que intenta valer siempre lo mismo que una divisa.

## Hallazgos anteriores
| Id | Gravedad | Hallazgo | Estado hoy |
|---|---|---|---|
| D2 | Baja | Evento de la AIE del 11-dic duplicado | Abierto. Dos eventos para el informe de la AIE del 11-dic. Unirlos exige borrar uno; el sobrante es `ev-2026-12-11-aie-informe-petroleo`. |
| D3 | Baja | Enlace 404 en v291 | **Cerrado.** v291 enlaza al mismo teletipo de Reuters en The Star. |
| D4 | Baja | Un mismo canal con muchos nombres | Abierto. El canal Despeja La X sigue escrito de decenas de formas. |
| D5 | Media | Singapur y BRICS (política) en P sin enlace | En parte. Singapur ya tiene enlace oficial; la celda BRICS resume a varios bancos y no admite uno solo. |
| D6 | Media | Plazos de voces que vencen el 31-dic | Abierto. Nueve plazos vencen mañana, 31-dic (v014, v041, v286, v287, v290, v291, v447, v456, v761). Se cierran a partir del 1-ene. |
| A3 | Baja | Celdas del radar con etapa y sin enlace | Abierto. Mismas 6 celdas con etapa y sin enlace, todas S: UE ETF, Indonesia (3), Egipto CBDC, Etiopía custodia. |
| A4 | Baja | Voces sin enlace | **Cerrado.** v036 ya tiene enlace; v171 y v220 son análisis propios (nivel R) y no les corresponde una URL única. |
| A5 | Baja | Diversidad de canales | Matizado. En 104 de 814 voces habla el canal, pero 261 llegaron a través de sus vídeos (32 %). El «94 de 792» del 27-dic solo contaba lo primero. |
| A7 | Baja | Celdas del radar sin etapa | Abierto. 38 de 225 celdas sin etapa. El 27-dic se dividió entre 263, un total distinto; 24 de las 38 son de política monetaria, donde la etapa no aplica, así que los huecos reales son 14. |
| B2, B3, B4 | Media y bajas | ETF de Hong Kong, estado de eventos pasados, CBDC de Egipto | Abiertos, no revisados hoy. |

## Enlaces
1008 comprobados: 867 correctos, 127 con 403 (bloqueo de robots, no rotos), 1 con 404 (el de v291, ya cambiado), 2 con 410 (cryptonews.net y digitaltoday.co.kr, página retirada) y 11 con otros fallos o sin respuesta. Ningún 404 nuevo.

## Huecos por capa (voces)
Pocas en liquidez (5), riesgos (21) y política (33), frente a regulación (359) y tokenización (210). Solo 8 de 814 figuran como contradichas y 31 sin confirmar.

## Tareas vigiladas
- **C61** (vivienda vacía en China, India y Rusia): sin cifra oficial nueva. El censo de India 2027 cerró en 2026 su fase de viviendas; es la vía más probable. Próxima revisión, 29-ene-2027.
- **C331** (XRP o XLM como puente real entre redes): sin fuente oficial nueva. Próxima revisión, 29-ene-2027.
- C230, C245, C267 y C275 se revisaron el 27-dic (próxima, 26-ene).

## No revisado
Las lecciones de `cerebro/`, la comparación línea a línea entre informes y el resto de las 347 voces que eran P: solo se han mirado sus dominios.

## Confianza por área (estimación propia)
Macro: alta en tipos, media en materias primas (E4). Regulación: media-alta. Ripple y Stellar: media. Calendario: media-alta.

## Dos cosas a vigilar
1. Los nueve plazos del 31-dic, Binance incluido: el cierre de cuentas en España solo consta por prensa y correos a clientes [S].
2. Que las voces nuevas no lleven nivel P si lo leído es prensa.

# Segunda pasada (30-dic, 16:10)

La W08 se lanzó otra vez a mano. No repite la de la mañana: comprueba que sigue en pie, mira lo añadido después y revisa lo que aquella dejó sin mirar (B2, B3, B4 y el resto de voces P).

**Comprobadores después de corregir:** `revisar_explorador.py`, 0 avisos en 1253 movimientos; `coherencia.py`, 19 cifras y 0 avisos; `validar_ids.py`, 589 ids y 0 fallos.

| Id | Gravedad | Hallazgo | Estado |
|---|---|---|---|
| B2 | Media | ETF de Hong Kong: 451 M US$ frente a «$4.3 billion». No se contradicen: son 451 M US$ a 30-jun-2026 [P, informe trimestral de la SFC] y 4.300 M a 31-mar-2026 [P, informe anual de la SFC]. | **Cerrado.** El informe anual solo pone «$»; que sean dólares de Hong Kong es cálculo propio: +90 % y +55 % desde el lanzamiento solo cuadran así. |
| B3 | Baja | El calendario no distingue «cumplido» de «sin revisar». | Abierto: es una decisión de diseño de Joel. |
| B4 | Baja | Moneda digital de Egipto: se dudaba si el E-Pound era de Marruecos. Es de Egipto [S, Enterprise, 7-jul-2026], en prueba de concepto y con 2030 como objetivo aproximado. | **Cerrada la duda de país.** Falta un documento del banco central que confirme la fase [VERIFICAR]. |
| E6 | Media | Dos citas ya oficiales faltaban en el calendario: debate de investidura en España (12 y 13-ene) [P, Congreso] y relevo en la presidencia del BCE (8-feb) [P, Servicio Exterior de la UE]. | **Corregido:** dos eventos nuevos. |
| E7 | Baja | v683 y v690 son el mismo mensaje de la CFTC (mesa sobre derivados 24/7), y ambas seguían «sin leer el resultado» 15 días después. | Resultado añadido [S, FIA, 16-dic]. Abierto: unirlas exige borrar una. |
| E8 | Baja | `revisar_explorador.py` termina diciendo «Radar regulatorio: 0 celdas» cuando hay 225. | Abierto: fallo solo del mensaje final. El bucle de la línea 450 reutiliza la variable `r`; las comprobaciones se hacen antes y sí recorren las celdas. Arreglo: cambiar el nombre de esa variable. |

## Niveles de evidencia
De 815 voces, 345 son P. Se ha mirado el dominio de todas y la ficha de las 47 que no enlazan a un organismo o empresa evidente (X, YouTube, transcripciones, notas de prensa). Ninguna más baja de nivel: enlazan a la cuenta oficial, la transcripción o el comunicado del propio autor. No se ha releído la fuente de las 345.

## Egipto y A3
Con el enlace de Egipto, quedan cinco celdas con etapa y sin enlace: UE (ETF), Indonesia (tres) y Etiopía (custodia).

## No revisado en esta pasada
Los 1008 enlaces (comprobados por la mañana), las tareas vigiladas (revisadas hoy o el 27-dic) y la web de la CFTC, que pide un control anti-robots que no se salta.

## Duplicados borrados (30-dic, con el OK de Joel)
D2 y E7 cerrados. Borrados el evento `ev-2026-12-11-aie-informe-petroleo` (con su marca en `eventos/revisados.json`) y la voz v690. Lo único que añadían se ha pasado al evento de la AIE que queda y a v683.
