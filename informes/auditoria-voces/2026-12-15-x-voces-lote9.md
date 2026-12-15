# Lote 9 de voces nuevas (X, discursos y comunicados) — 12 al 15-dic-2026

Hecho el 15-dic-2026 hacia las 12:00 (hora de España). Sesión de recogida, sin tocar `explorador/`. Lista para `voces_add`: `2026-12-15-x-voces-lote9-lote.json` (9 voces; sin `id`, sin `sesgo`).

## Qué se hizo
- Comprobado antes en `explorador/voces.json` (Grep por quien y tema desde el 12-dic): no hay duplicados de (quien, cuando, capas) con tipo declaración. Ya constaban Kashkari (v670), Denis Angell (v673), Hillier/Tesoro británico (v663), Solana 3 y 9-dic (v610, v648) y Stellar 11-dic (v649).
- Fuentes primarias leídas: testimonio de Bowman en federalreserve.gov, hilos oficiales de @USOCC, @CFTC, @StellarOrg, @solana, @SecScottBessent en X, artículo de solana.com, inicio del informe del Atlantic Council, páginas de SEC, CFTC, Fed y OCC. Chrome funcionó para X.
- Marca de hora: la hora de X se calculó con el identificador del tuit (UTC) y se pasó a hora de España (UTC+1).

## Voces del lote (9)
| # | Quién | Cuándo (España) | Nivel / conf | Capas |
|---|---|---|---|---|
| 1 | Bowman (Fed): dos propuestas GENIUS | 15-dic (texto 14-dic ~22:00) | P / confirmada | reg, stable |
| 2 | Bowman: capital y recargo GSIB cerrados | 15-dic | P / confirmada | reg, deposit |
| 3 | Gould (OCC): ventana de solicitudes abierta | 14-dic 22:06 | P / confirmada | reg, stable |
| 4 | OCC: 18-ene-2027 y exenciones | 14-dic 21:00 | P / confirmada | reg, stable |
| 5 | CFTC: mesa 24/7 y tokenización (15-dic) | 14-dic 20:00 | P / confirmada | reg, token |
| 6 | SDF: sigue en el grupo de activos digitales del G20 | 14-dic 19:48 | P / confirmada | reg, puente |
| 7 | Atlantic Council: hoja de ruta G20 no llegará a 2027 | 10-dic (difundido 14-dic) | P / confirmada | puente, stable, reg |
| 8 | Solana: actualización poscuántica 14-dic | 14-dic 18:52 | P / confirmada | token, riesgos |
| 9 | Bessent: petróleo del Golfo e Irán | 15-dic 01:30 | D / compatible | politica |

## Matices clave
- **Fed y OCC:** la ley de stablecoins GENIUS entra en vigor el 18-ene-2027 y los reguladores abren plazos (OCC) o piden comentarios (Fed). La OCC espera que los emisores actuales pidan **exención**, no que cumplan todo desde el primer día. Es procedimiento, no una decisión sobre XRP ni RLUSD.
- **Solana y poscuántico:** objetivos de 31-mar-2027 (activos) y fin de 2027 (consenso); los 18k TPS son de un clúster prototipo. Comparable con v673 (XRPL, AlphaNet) y v649 (Stellar, fase 1 en red principal). Nadie ha entregado todavía en red principal una migración completa.
- **Voz 7 y v678:** el informe del Atlantic Council dice que la hoja de ruta de pagos transfronterizos del G20 «unlikely to meet» sus metas a fin de 2027. No habla de un «70 % lanzado» en blockchain: apoya la nota de v678 (sin confirmar).
- **Sesgos:** OCC, CFTC y Fed hablan de su propia agenda; SDF y Solana son partes interesadas; Bessent es política de parte (traducido, sin cotejar con AIE/OPEP).

## Candidatos revisados y NO incluidos
- **Garlinghouse:** su perfil en X no tiene nada del 12 al 15-dic (último tuit relevante, 4-dic, sobre cuántica: fuera de ventana y ya recogido). Un titular de U.Today lo sitúa en Miami el 14-dic, sin texto de lo dicho: sin cita no se anota.
- **Schwartz (@JoelKatz):** 15-dic solo bromas («Satoshi son tres personas y una cabra») y discusión sobre responsabilidad legal de la IA; sin relevancia para la cartera.
- **Dixon (SDF):** 12-dic, 02:03, respuesta de dos palabras a Tomer Weller («That's more like it»); sin contenido útil.
- **Lagarde:** el 14-dic presentó el diseño de los nuevos billetes (no antes de 2030, «if 2030 is not feasible, then it will be 2031», NL Times); no tiene relación directa con la cartera. Una cuenta pequeña de X atribuye hoy a Lagarde «mechanism where for small amounts such as 300/400 digital euros we would not control that» (tuit de @1ens, 15-dic 08:40): **sin fuente primaria ni vídeo localizados** [VERIFICAR] — la cifra no encaja con el límite de ~3.000 € que Lagarde citó el 9-dic (coinalertnews, secundaria); posible error de transcripción. No se anota hasta ver el vídeo del BCE.
- **SEC (Atkins, Peirce, Uyeda):** del 12 al 15-dic solo declaraciones sobre presupuesto del PCAOB (14-dic). Lo cripto de Atkins es del 8-dic (Blockchain Association; fuera de ventana, ya cubierto antes en el repo).
- **Kashkari (Fed Minneapolis):** una fuente da «no actual use case» el 15-dic; ya consta v670 (13-dic) con la misma línea: no se duplica.
- **Waller (Fed):** remarks en Atlantic Council el 11-dic (sobre «DeFi crypto bros» y confianza en tokenización): fuera de ventana; no se localizó el texto en federalreserve.gov: [VERIFICAR] si se quiere añadir.
- **BIS, MAS, HKMA, Swift, BNY, JPMorgan, BlackRock/Fink, Circle/Allaire, Lutnick:** sin declaraciones nuevas localizadas del 12 al 15-dic. Una recapitulación de GSG (Substack, 14-dic) cita alianzas de Circle con BNY, Standard Chartered y DBS para emitir y rescatar USDC: secundaria, sin fecha de anuncio, no anotada.
- **24 estados contra la CFTC (15-dic, CoinDesk):** demanda por la norma de contratos de eventos; es hecho judicial, no declaración de una voz de la lista; sin cripto directa.
- **BCE (Cipollone, Lane):** no se encontraron intervenciones fechadas del 12 al 15-dic; la web del BCE no cargó el listado de discursos (404/vacío): [VERIFICAR] antes de la reunión del 17-dic.

## Límites de este lote
- No se vieron las preguntas y respuestas de la audiencia de Bowman ni lo dicho en la mesa 24/7 de la CFTC (ambas del 15-dic).
- La traducción de X (español) se usó para los tuits de Bessent y SDF; el entrecomillado inglés de SDF está reconstruido.
- Solo 9 de las 25 posibles: en la ventana hubo poco movimiento de las voces de XRP/XLM; no se rellena con material de segunda mano.
