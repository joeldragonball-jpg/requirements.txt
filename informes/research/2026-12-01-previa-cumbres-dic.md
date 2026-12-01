# Previa de citas de diciembre de 2026 (blockchain, stablecoins, liquidez)

Fecha de elaboración: 1-dic-2026. Nivel: [P] leído en fuente oficial por mí; [S] solo prensa o resumen; [VERIFICAR] no comprobado.
Duplicados evitados: en `explorador/cumbres.json` ya existen `consejo-europeo-2026-12`, `g20-miami-2026-12-14` y `fomc-2026-12-09` (FedWatch 98,4 % leído el 29-nov). Aquí solo se añade lo nuevo o lo que corrige.

## 1. G20 Doral (Miami), 14-15 dic
- Fecha y lugar: lunes 14 y martes 15 dic en Trump National Doral [S: Rio Times, 30-oct-2026, que cita g20.org; City of Doral]. g20.org devolvió 403 a mi lector [VERIFICAR en Chrome].
- Lista de EE. UU. (según Rio Times, 30-oct) [S]: 19 países participantes (incluye Brasil, China, India, Polonia y Rusia), más UE y Unión Africana, y 12 invitados (entre ellos España, Noruega, Catar y Singapur). Sudáfrica fuera. Novedad frente al JSON: **España figura entre los invitados** y Polonia como participante; el JSON dice «Polonia invitada» y no menciona España [VERIFICAR con g20.org].
- Asistencia confirmada de Xi y Putin: ninguna fuente oficial ni de prensa la confirma hoy (el JSON ya recoge «sin decisión» del Kremlin el 24-nov).
- Agenda: programa corto de EE. UU.; sin borrador de comunicado público (CFR, PIIE). No hay nada oficial sobre stablecoins.

## 2. Consejo Europeo 17-18 dic
- consilium.europa.eu devuelve 403 a mi lector (páginas de reunión y de calendario) [VERIFICAR en Chrome; el JSON ya anota que el 25-nov la página no tenía contenido].
- Presupuesto 2028-2034: el especial del 26-27 nov cerró sin acuerdo (ya en el JSON, leído el 29-nov). No hay orden del día publicado hoy.
- Euro digital: el Consejo Europeo del 19-mar-2026 fijó la meta de aprobar la ley antes de acabar 2026 [S: Freshfields vía búsqueda]; no hay indicio de que esté en el orden del día de diciembre [VERIFICAR cuando se publique].

## 3. SEC, Comité Asesor de Inversores, 3-dic [P]
Fuente: agenda oficial sec.gov (iac120326-agenda), leída hoy.
- 9:30 apertura (Georgiev; Atkins 9:45).
- 10:00-11:30 panel «Tokenizing U.S. Public Company Shares (SEC's Innovation Exemption)». La exención, publicada en septiembre, permite a los «Tokenized Securities Venues» operar sin registrarse como bolsa o dealer y a minoristas operar sin bróker; tope por TSV del 0,25 % del volumen diario medio para S&P 500 y Russell 1000 y del 2,5 % para el resto; las empresas pueden excluirse. Panelistas: Amanda Fischer (Better Markets), Andree Goldsmith (OKX), Timothy Massad (Harvard, ex-CFTC), Brett Redfearn (Securitize, ex-SEC). Sesgo a señalar: dos de cuatro tienen interés comercial o regulatorio directo (OKX, Securitize).
- 11:30-12:00 votación de recomendación sobre derogar la Regla 611 (trade-through); 4:20 pm recomendación sobre estudio de inversores minoristas y activos privados; paneles de quiebras y contabilidad.
- Es un comité asesor: sus recomendaciones no obligan a la SEC. El 12-mar-2026 ya aprobó una recomendación sobre tokenización de acciones [S].

## 4. Enmiendas XRPL «9 y 11-dic»
- Ninguna fuente respalda esas dos fechas: xrpl.org (known-amendments, copia de 16-sep) solo daba BatchV1_1 con fecha esperada (29-sep) y búsquedas no encuentran nada para el 9 ni el 11-dic [VERIFICAR el origen de esas fechas].
- Consulta directa hoy al servidor público s1.ripple.com (método `feature`) [P]: PermissionDelegationV1_1 figura **habilitada**; LendingProtocol, LendingProtocolV1_1, SingleAssetVault, ConfidentialTransfer, DynamicMPT, Sponsor y XChainBridge figuran **no habilitadas**. Esa llamada no devuelve el recuento de votos.
- Prensa [S]: votación de LendingProtocolV1_1 abierta desde ~1-oct (22 de 35 validadores en un recuento sin fecha); hace falta más del 80 % sostenido 14 días. Una corrección de seguridad se habría activado el 4-nov [S, sin fuente primaria].
- Conclusión: una activación el 9 u 11-dic es posible solo si alguna llegó al 80 % hacia el 25-26 nov (14 días antes); no verificable hoy. Mirar el panel de votos en xrpl.org/livenet.

## 5. Euro digital, trílogo de diciembre
- No hay fecha publicada de trílogo en diciembre [VERIFICAR en Parlamento (ECON) o Consejo; ambos bloquean mi lector o no la publican].
- Cronología [S, Freshfields y otros]: mandato del Consejo 19-dic-2025; Parlamento 9-jul-2026; primer trílogo político 13-jul; más trílogos desde septiembre; objetivo de acuerdo político antes de fin de 2026 (presidencia irlandesa). El BCE apunta a una primera emisión en 2029 si la ley se adopta en 2026.
- Hay fuentes que discrepan en la secuencia del Parlamento (comisión 23-jun frente a pleno 9-jul).

## 6. FOMC 8-9 dic y BCE 16-17 dic
- Calendario: FOMC decide el 9-dic con proyecciones; BCE decide el **17-dic** (el calendario del repo y Morningstar lo sitúan el 17; no es un 16-17 de dos días con fecha propia: la reunión de política es el jueves 17) [P para BCE vía catalizadores-xrp-xlm.md, R22].
- Fed: CME FedWatch leído por Joel/agente el 29-nov: subida 98,4 % el 9-dic [P, ya en JSON]. Prensa contrastable: InvestingLive (29-oct) daba ~88 % antes y ~82 % después de la rueda de prensa de Warsh; Benzinga ~71 % tras el 10-2 del 28-oct [S]. La cifra ha subido de ~80 % a ~98 %: lo ya descontado mueve poco; mueven el tono, los votos y el SEP.
- BCE: Irish Times (15-nov-2026) [S]: los mercados descuentan al menos dos subidas más; se espera +25 pb a 2,75 % (depósito actual 2,50 %) en la última reunión de 2026; la inflación es ~el doble del objetivo y el PIB del 3T creció 0,4 %. Knot: «puede hacer falta algo más de endurecimiento». Segundo medio con cifra de diciembre: no encontrado hoy [VERIFICAR; ESTR/OIS sin leer, la fuente oficial del BCE no se consultó]. Lagarde se va el 7-feb-2027 (ya en repo).
- Caso alcista (liquidez/cripto) frente a bajista: sorpresa dovish de Warsh o BCE más moderado aliviaría; endurecimiento con SEP más duro es el riesgo [ESPECULACIÓN].

```json
[
  {"cumbre_id_o_nueva": "g20-miami-2026-12-14", "fecha": "2026-11-30", "texto": "La lista de la presidencia de EE. UU. leída por Rio Times el 30-oct (cita g20.org): 19 países participantes (incluye Brasil, China, India, Polonia, Rusia), UE y Unión Africana, y 12 invitados (entre ellos España, Noruega, Catar y Singapur); Sudáfrica fuera. Xi y Putin sin asistencia confirmada por fuente oficial. g20.org da 403 a mi lector.", "nivel": "S", "fuente": "Rio Times, 30-oct-2026 (cita g20.org); City of Doral", "url": "https://www.riotimesonline.com/us-drops-south-africa-from-g20-invites/", "tipo": "seguimiento"},
  {"cumbre_id_o_nueva": "sec-iac-2026-12-03", "fecha": "2026-12-03", "texto": "Comité Asesor de Inversores de la SEC: panel 10:00-11:30 sobre acciones tokenizadas y la exención de innovación (tope 0,25 % del volumen diario en S&P 500/Russell 1000 y 2,5 % en el resto; las empresas pueden excluirse); panelistas de Better Markets, OKX, Harvard (Massad) y Securitize. Votación sobre derogar la Regla 611. Recomendaciones no vinculantes.", "nivel": "P", "fuente": "SEC, agenda del Investor Advisory Committee 3-dic-2026 (leída 1-dic)", "url": "https://www.sec.gov/about/advisory-committees/investor-advisory-committee/iac120326-agenda", "tipo": "proxima"},
  {"cumbre_id_o_nueva": "xrpl-enmiendas-2026-12", "fecha": "2026-12-09", "texto": "Las fechas 9 y 11-dic no constan en ninguna fuente leída. Hoy el servidor público s1.ripple.com da PermissionDelegationV1_1 habilitada y LendingProtocol, LendingProtocolV1_1 y SingleAssetVault sin habilitar. Prensa: LendingProtocolV1_1 en votación desde ~1-oct (22/35 en un recuento sin fecha); hace falta más del 80 % durante 14 días. Mirar el panel de votos antes de dar una fecha.", "nivel": "VERIFICAR", "fuente": "XRPL s1.ripple.com método feature (1-dic-2026); xrpl.org known-amendments; prensa", "url": "https://xrpl.org/resources/known-amendments", "tipo": "proxima"},
  {"cumbre_id_o_nueva": "consejo-europeo-2026-12", "fecha": "2026-12-17", "texto": "Sin orden del día publicado y consilium.europa.eu da 403 a mi lector. Euro digital: el Consejo Europeo del 19-mar fijó la meta de ley aprobada antes de fin de 2026, pero no hay indicio de que figure en diciembre. Presupuesto 2028-2034 sin acuerdo tras el 26-27 nov.", "nivel": "VERIFICAR", "fuente": "Freshfields (resumen del calendario del euro digital); consilium.europa.eu (403)", "url": "https://www.consilium.europa.eu/en/meetings/european-council/2026/12/", "tipo": "seguimiento"},
  {"cumbre_id_o_nueva": "euro-digital-trilogo-2026-12", "fecha": "2026-12-31", "texto": "No hay fecha pública de trílogo en diciembre. Cronología: mandato del Consejo 19-dic-2025, Parlamento 9-jul-2026, primer trílogo político 13-jul; objetivo de acuerdo político antes de fin de 2026 (presidencia irlandesa); el BCE aspira a emitir en 2029 si la ley se adopta en 2026.", "nivel": "S", "fuente": "Freshfields; Consejo de la UE (línea temporal, 403 a mi lector)", "url": "https://www.consilium.europa.eu/en/policies/digital-euro/timeline/", "tipo": "proxima"},
  {"cumbre_id_o_nueva": "bce-2026-12-17", "fecha": "2026-12-17", "texto": "Decisión del BCE el 17-dic con proyecciones que incluyen 2028. Irish Times (15-nov): los mercados descuentan al menos dos subidas más y +25 pb a 2,75 % en diciembre (depósito actual 2,50 %). Segundo medio y ESTR/OIS sin comprobar.", "nivel": "S", "fuente": "Irish Times, 15-nov-2026; Morningstar (calendario)", "url": "https://www.irishtimes.com/business/2026/11/15/markets-still-pricing-in-two-more-ecb-rate-hikes/", "tipo": "proxima"},
  {"cumbre_id_o_nueva": "fomc-2026-12-09", "fecha": "2026-12-09", "texto": "Con CME FedWatch en 98,4 % de subida (29-nov), lo ya descontado mueve poco; antes la prensa daba ~82-88 % (InvestingLive, 29-oct) y ~71 % (Benzinga tras el 10-2). Pendiente: releer FedWatch el 8-dic.", "nivel": "S", "fuente": "InvestingLive, 29-oct-2026; CME FedWatch ya recogido en cumbres.json", "url": "https://investinglive.com/central-banks/much-ado-about-nothing-fed-chair-warsh-talks-up-a-storm-but-december-rate-hike-bets-barely-budge/", "tipo": "seguimiento"}
]
```
