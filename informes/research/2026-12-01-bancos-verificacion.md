# Verificación de bancos-centrales.json (1-dic-2026)

Método: lectura de páginas oficiales con WebFetch y Chrome; búsquedas web para lo que no cargó. Etiquetas: [P] primaria leída por mí; [D] secundaria/prensa; [S] sin contrastar; [VERIFICAR] pendiente. Sin recomendaciones.

## 1. Calendarios de política monetaria

| Banco | Próxima | Siguiente(s) | Nivel | Fuente |
|---|---|---|---|---|
| BoE | 17-dic-2026 | 4-feb, 18-mar, 29-abr, 17-jun, 29-jul, 16-sep, 4-nov, 16-dic-2027 | [P] | bankofengland.co.uk/monetary-policy/upcoming-mpc-dates |
| BoJ | 17-18 dic-2026 | 21-22 ene, 17-18 mar, 27-28 abr, 10-11 jun, 21-22 jul, 21-22 sep, 28-29 oct, 16-17 dic-2027 | [P] | boj.or.jp/en/mopo/mpmsche_minu/index.htm |
| Banco de Canadá | 9-dic-2026 | 27-ene (con IPM), 3-mar, 28-abr, 2-jun, 21-jul, 8-sep, 27-oct, 8-dic-2027 | [P] | bankofcanada.ca/core-functions/monetary-policy/key-interest-rate/ |
| RBA | 7-8 dic-2026 | 8-9 feb, 22-23 mar, 3-4 may, 21-22 jun, 9-10 ago, 27-28 sep, 1-2 nov, 13-14 dic-2027 | [P] | rba.gov.au/schedules-events/board-meeting-schedules.html |
| Banco de Rusia | 18-dic-2026 | 12-feb, 19-mar, 30-abr, 11-jun, 30-jul, 10-sep, 22-oct, 17-dic-2027 | [P] | cbr.ru/eng/dkp/cal_mp/ |
| SNB | 10-dic-2026 | 18-mar, 24-jun, 23-sep, 16-dic-2027 | [D] (la página de decisiones no listaba fechas futuras; la agenda de medios del SNB aparece en el buscador pero no la leí entera) | snb.ch/en/ifor/media/id/media_events |
| RBI | 2-4 dic-2026 (decisión 4-dic) | 3-5 feb-2027 | [D] (calendario FY27 publicado el 23-mar-2026; no leí la nota oficial) | rbi.org.in (Annualpolicy / nota de prensa) |
| BCB/Copom | 8-9 dic-2026 | 26-27 ene, 16-17 mar, 27-28 abr, 15-16 jun, 3-4 ago, 21-22 sep, 26-27 oct, dic-2027 (7-8 dic según una sola fuente) | [D]; la web del BCB no devolvió fechas | Comunicado BCB 45.452 de 23-jun-2026 (vía prensa) |
| PBoC | LPR lunes 21-dic-2026 (el día 20 cae en domingo; regla: día 20 o siguiente laborable) | 20-ene-2027 (por la misma regla) | [S]; NO es 22-dic. En 2025 se publicó el 22-dic porque el 20 era sábado | financecalendar.com (secundaria) |
| Banxico | [VERIFICAR] | [VERIFICAR] | calendario de difusión no legible (PDF binario); solo consta que el último anuncio de 2025 fue el 18-dic y el de 5-feb-2026 | banxico.org.mx |
| Banco de Corea | [VERIFICAR] (hay 8 reuniones/año) | [VERIFICAR] | página oficial Meeting Dates no se pudo leer | bok.or.kr/eng/main/contents.do?menuNo=400242 |
| MAS | [VERIFICAR] (política cambiaria semestral, abril y octubre; no es reunión fechada) | | no verificado | |
| HKMA | Sin reunión propia: sigue a la Fed (FOMC 8-9 dic) | | [S] | |
| CBUAE | Sin reunión fechada: ajusta el Base Rate tras el FOMC (decisión del 28-oct-2026 siguió a la Fed) | | [D] Khaleej Times / CBUAE | |

Correcciones al calendario de la ficha: PBoC 2026-12-21 sigue sin fuente primaria (el encargo decía 22-dic: dato descartado); RBA, BoC, BoE, BoJ y Rusia coinciden con la ficha. BoJ 2027-01-21 y 2027-03-17 coinciden. Observación BoJ: la página muestra «Jan. 27, 2027» solo como fecha de publicación de las minutas de la reunión de dic-2026.

## 2. BoE: cifras «30 %» y «40.000 M£» (stablecoins sistémicas)

Nota: en la ficha `boe` no aparece literalmente «30 %» ni «40.000» (la entrada de leyes dice solo «salvaguarda temporal de emisión en lugar de límites de tenencia»). Hechos de la fuente primaria (nota de prensa del BoE, 22-jun-2026) [P]:
- Tope de emisión temporal: 40.000 M£ (£40 bn) por stablecoin sistémica, inicial, revisable y retirable. Es un tope AGREGADO de emisión, no un tope de tenencia individual.
- Límites de tenencia (20.000 £ por persona, 10 M£ por empresa, de la consulta de nov-2025): ELIMINADOS en la declaración de junio de 2026.
- Respaldo: máximo 70 % en deuda pública británica a corto plazo, resto en depósitos en el banco central (antes 60 %); es decir, «30 %» solo es válido como MÍNIMO en depósitos en el BoE, no como tope de tenencia ni de deuda. Emisores sistémicos desde el lanzamiento: hasta 95 % en deuda pública y 5 % en depósitos al principio, con paso al reparto estable 70/30 al crecer [D] (resumen de buscador; la cifra 95/5 no la leí en texto primario).
Si alguna ficha dice «tope de tenencia 30 %», es incorrecto: debería decir «máx. 70 % en deuda; mín. 30 % en depósitos BoE».

## 3. BCE: nombramiento de Hernández de Cos

Hechos [P] (nota de prensa del Consejo Europeo, 26-nov-2026, leída en Chrome):
- El Consejo Europeo ha «propuesto» a Hernández de Cos (no nombrado formalmente). Lagarde sale el 7-feb-2027; mandato de 8 años, no renovable. Se consultará al Parlamento Europeo y al Consejo de Gobierno del BCE antes de la decisión formal (art. 283.2 TFUE).
- Propone además a Laurence Boone y Markus Brunnermeier para el Comité Ejecutivo, en sustitución de Schnabel (anunció que se va el 3-ene-2027) y de Lane (mandato hasta 31-may-2027).
- Fecha de audiencia en ECON: no hallada [VERIFICAR]. Reportes: finalización «en diciembre» según Costa (vía CNN, [D]).
- Toma de posesión: la fecha oficial de fin de Lagarde es 7-feb-2027 [P]. La fecha de inicio del sucesor no consta: [VERIFICAR] (8-feb sería el supuesto lógico, sin fuente).

## 4. Comité Ejecutivo del BCE: fin de mandato [P] (ecb.europa.eu, página de mandatos)

| Miembro | Inicio | Fin |
|---|---|---|
| Lagarde | 2019-11-01 | 2027-02-07 |
| Vujčić (VP) | 2026-06-01 | 2034-05-31 |
| Lane | 2019-06-01 | 2027-05-31 |
| Schnabel | 2020-01-01 | 2027-01-03 (la ficha dice 2027-12-31: ERROR) |
| Elderson | 2020-12-15 | 2028-12-14 |
| Cipollone | 2023-11-01 | 2031-10-31 (la ficha dice 2025-01-01 / 2031-12-31: ERROR) |

## 5. Fed: gobernadores

[P] federalreserve.gov: composición actual: Warsh (presidente), Jefferson (vicepresidente), Bowman (vicepresidenta de supervisión), Barr, Cook, Powell, Waller. Powell: mandato de gobernador hasta 2028-01-31 (reelegido 16-jun-2014); presidente 5-feb-2018 a 22-may-2026 [P]. Reglas: mandato de 14 años, uno cada 2 años el 1-feb de años pares; presidente y vicepresidentes 4 años. Las demás fechas de la ficha (Barr 2032, Waller 2030, Cook 2038, Warsh gobernador a 2040, Jefferson/Bowman cargos) no se leyeron en biografías individuales: [VERIFICAR]/[S].

## 6. Trílogo del euro digital (3 y 16-dic)

- [P] Legislative Train del PE (versión 25-oct-2026, leída en Chrome): pleno del 9-jul-2026 confirmó el mandato por 416-169-22; negociaciones interinstitucionales en curso; los equipos «ya se reunieron cinco veces»; ponente Navarrete. No lista fechas de diciembre. Consilium timeline: 403 / sin texto.
- [D] Un análisis jurídico fecha el primer trílogo político el 13-jul y hay referencia a otro en septiembre. Las fechas del 3 y 16-dic NO están confirmadas: [VERIFICAR]. Objetivo político de cerrar en 2026 (presidencia irlandesa) [D].

## Pendientes
Banxico, Banco de Corea, MAS, HKMA (Yue), CBUAE (Balama), Bundesbank (Nagel), Nabiullina (fin 2027-06), Schlegel (fin de mandato: Reuters/prensa dicen «hasta 2027» resto del mandato de Jordan, [D]), audiencia ECON, fecha exacta de toma de posesión.

```json
{"calendario":[
{"banco_id":"boe","fecha":"2026-12-17","que":"Decisión MPC","nivel":"P","fuente":"Banco de Inglaterra","url":"https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates"},
{"banco_id":"boe","fecha":"2027-04-29","que":"Decisión MPC","nivel":"P","fuente":"Banco de Inglaterra","url":"https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates"},
{"banco_id":"boj","fecha":"2027-04-27","que":"Reunión de política monetaria (27-28 abr)","nivel":"P","fuente":"BoJ","url":"https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm"},
{"banco_id":"boc","fecha":"2027-04-28","que":"Decisión de tipos con Informe de Política Monetaria","nivel":"P","fuente":"Banco de Canadá","url":"https://www.bankofcanada.ca/core-functions/monetary-policy/key-interest-rate/"},
{"banco_id":"rba","fecha":"2027-05-04","que":"Monetary Policy Board (3-4 may)","nivel":"P","fuente":"RBA","url":"https://www.rba.gov.au/schedules-events/board-meeting-schedules.html"},
{"banco_id":"cbr","fecha":"2027-04-30","que":"Junta del tipo clave","nivel":"P","fuente":"Banco de Rusia","url":"https://www.cbr.ru/eng/dkp/cal_mp/"},
{"banco_id":"snb","fecha":"2026-12-10","que":"Evaluación de política monetaria","nivel":"D","fuente":"SNB (agenda de medios, vía buscador)","url":"https://www.snb.ch/en/ifor/media/id/media_events"},
{"banco_id":"snb","fecha":"2027-03-18","que":"Evaluación de política monetaria","nivel":"D","fuente":"SNB (agenda de medios, vía buscador)","url":"https://www.snb.ch/en/ifor/media/id/media_events"},
{"banco_id":"rbi","fecha":"2026-12-04","que":"Decisión del MPC (reunión 2-4 dic)","nivel":"D","fuente":"RBI, calendario FY27 vía prensa","url":"https://www.rbi.org.in/Scripts/Annualpolicy.aspx"},
{"banco_id":"rbi","fecha":"2027-02-05","que":"Decisión del MPC (reunión 3-5 feb)","nivel":"D","fuente":"RBI, calendario FY27 vía prensa","url":"https://www.rbi.org.in/Scripts/Annualpolicy.aspx"},
{"banco_id":"bcb","fecha":"2026-12-09","que":"Decisión Copom (8-9 dic)","nivel":"D","fuente":"BCB, Comunicado 45.452 vía prensa","url":"https://www.bcb.gov.br/en/monetarypolicy/copomcalendar"},
{"banco_id":"bcb","fecha":"2027-01-27","que":"Decisión Copom (26-27 ene)","nivel":"D","fuente":"BCB, Comunicado 45.452 vía prensa","url":"https://www.bcb.gov.br/en/monetarypolicy/copomcalendar"},
{"banco_id":"pboc","fecha":"2026-12-21","que":"Publicación del LPR (día 20 cae en domingo, siguiente laborable); no es el 22","nivel":"S","fuente":"financecalendar.com (secundaria)","url":"https://www.financecalendar.com/?p=2495"},
{"banco_id":"bce-eurosistema-y-fed","fecha":"2026-11-26","que":"El Consejo Europeo propone a Hernández de Cos (presidente) y a Boone y Brunnermeier (Comité Ejecutivo); falta consulta al PE y al Consejo de Gobierno y decisión formal","nivel":"P","fuente":"Consejo Europeo","url":"https://www.consilium.europa.eu/en/press/press-releases/2026/11/26/european-council-puts-forward-pablo-hernandez-de-cos-as-next-president-of-the-european-central-bank/"},
{"banco_id":"bce-eurosistema-y-fed","fecha":"2027-01-03","que":"Salida anunciada de Schnabel del Comité Ejecutivo","nivel":"P","fuente":"BCE (mandatos) y Consejo Europeo","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","fecha":"2027-02-07","que":"Fin del mandato de Lagarde (fecha oficial); fecha de toma de posesión del sucesor [VERIFICAR]","nivel":"P","fuente":"BCE / Consejo Europeo","url":"https://www.consilium.europa.eu/en/press/press-releases/2026/11/26/european-council-puts-forward-pablo-hernandez-de-cos-as-next-president-of-the-european-central-bank/"}
],
"correcciones":[
{"banco_id":"bce-eurosistema-y-fed","campo":"dirigentes","que_decia":"Schnabel hasta 2027-12-31","correccion":"Fin 2027-01-03 (ha anunciado que se va; mandato oficial en la página del BCE), sustituida en la propuesta por Boone","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","campo":"dirigentes","que_decia":"Cipollone desde 2025-01-01 hasta 2031-12-31","correccion":"Desde 2023-11-01 hasta 2031-10-31","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","campo":"dirigentes","que_decia":"Lagarde fin de mandato (implícito 2027-10-31)","correccion":"Fin oficial 2027-02-07 (ya figura así en cumbres); mandato original acababa 2027-10-31","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","campo":"dirigentes","que_decia":"Hernández de Cos: «Elegido por líderes de la eurozona 26-nov»; Lane: «Brunnermeier propuesto por Alemania»","correccion":"El Consejo Europeo lo ha propuesto el 26-nov (no es nombramiento formal) y propone también a Boone (sustituye a Schnabel) y a Brunnermeier (sustituye a Lane, fin 2027-05-31)","nivel":"P","url":"https://www.consilium.europa.eu/en/press/press-releases/2026/11/26/european-council-puts-forward-pablo-hernandez-de-cos-as-next-president-of-the-european-central-bank/"},
{"banco_id":"bce-eurosistema-y-fed","campo":"dirigentes","que_decia":"Vujčić 2026-06-01 a 2034-05-31 [VERIFICAR]; Elderson 2020-12-15 a 2028-12-14; Lane 2019-06-01 a 2027-05-31","correccion":"Confirmados sin cambios","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","campo":"dirigentes","que_decia":"Powell gobernador hasta 2028-01-31","correccion":"Confirmado; presidente 2018-02-05 a 2026-05-22","nivel":"P","url":"https://www.federalreserve.gov/aboutthefed/bios/board/powell.htm"},
{"banco_id":"bce-eurosistema-y-fed","campo":"calendario","que_decia":"Trílogo del euro digital 3-dic y 16-dic (previsto)","correccion":"No confirmado: el Legislative Train del PE (25-oct-2026) no lista esas fechas; solo dice que los equipos se reunieron cinco veces. Mantener [VERIFICAR]","nivel":"P","url":"https://www.europarl.europa.eu/legislative-train/theme-an-economy-that-works-for-people/file-digital-euro"},
{"banco_id":"boe","campo":"leyes","que_decia":"Cifras «30 %» y «40.000 M£» citadas como tope de tenencia y respaldo","correccion":"40.000 M£ es tope de EMISIÓN por stablecoin; los límites de tenencia se eliminaron; respaldo máx. 70 % en deuda (mín. 30 % en depósitos BoE), antes 60 %","nivel":"P","url":"https://www.bankofengland.co.uk/news/2026/june/boe-launches-policy-statement-and-draft-rules-on-regulating-systemic-stablecoins"},
{"banco_id":"pboc","campo":"calendario","que_decia":"LPR 2026-12-22 (encargo) / 2026-12-21 (ficha)","correccion":"2026-12-21 por la regla del día 20 (domingo); sigue sin fuente primaria","nivel":"S","url":"https://www.financecalendar.com/?p=2495"}
],
"dirigentes":[
{"banco_id":"bce-eurosistema-y-fed","nombre":"Isabel Schnabel","cargo":"Miembro del Comité Ejecutivo (operaciones de mercado)","desde":"2020-01-01","hasta":"2027-01-03","nota":"Ha anunciado que deja el cargo el 3-ene-2027; propuesta Boone","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","nombre":"Piero Cipollone","cargo":"Miembro del Comité Ejecutivo (euro digital, pagos)","desde":"2023-11-01","hasta":"2031-10-31","nota":"Corrige fechas anteriores","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","nombre":"Christine Lagarde","cargo":"Presidenta del BCE","desde":"2019-11-01","hasta":"2027-02-07","nota":"Sale nueve meses antes del fin de su mandato","nivel":"P","url":"https://www.ecb.europa.eu/ecb/decisions/eb/html/executive-board-terms-of-office.en.html"},
{"banco_id":"bce-eurosistema-y-fed","nombre":"Laurence Boone","cargo":"Propuesta para el Comité Ejecutivo (sustituye a Schnabel)","desde":"2027-01-03","hasta":"","nota":"Propuesta del Consejo Europeo el 26-nov-2026; pendiente de consulta y decisión formal; mandato de 8 años no renovable; fecha de inicio [VERIFICAR]","nivel":"P","url":"https://www.consilium.europa.eu/en/press/press-releases/2026/11/26/european-council-puts-forward-pablo-hernandez-de-cos-as-next-president-of-the-european-central-bank/"},
{"banco_id":"bce-eurosistema-y-fed","nombre":"Markus Brunnermeier","cargo":"Propuesto para el Comité Ejecutivo (sustituye a Lane)","desde":"2027-06-01","hasta":"","nota":"Propuesta del 26-nov-2026; fecha de inicio [VERIFICAR] (Lane acaba el 2027-05-31)","nivel":"P","url":"https://www.consilium.europa.eu/en/press/press-releases/2026/11/26/european-council-puts-forward-pablo-hernandez-de-cos-as-next-president-of-the-european-central-bank/"},
{"banco_id":"bce-eurosistema-y-fed","nombre":"Jerome Powell","cargo":"Gobernador de la Fed (ex presidente)","desde":"2012-05-25","hasta":"2028-01-31","nota":"Presidente 2018-02-05 a 2026-05-22; reelegido gobernador 2014-06-16","nivel":"P","url":"https://www.federalreserve.gov/aboutthefed/bios/board/powell.htm"}
]}
```
