# A2 (C327): fuentes sin URL en cadenas.json y aporta-redes.json (3-dic-2026)

Alcance: solo explorador/cadenas.json y explorador/aporta-redes.json. Con el comprobador ya corregido (acepta la clave «url»).

## Recuento «fuente sin URL» (solo estos dos archivos)
| | antes | después |
|---|---|---|
| aporta-redes | P 178, S 35, V 1 = 214 | S 140, V 1 = 141 |
| cadenas | P 7, S 9, V 9 = 25 | P 1, S 10, V 9 = 20 |

Se añadieron 78 URL nuevas; 122 celdas pasaron P a S con la nota « (sin URL localizada 3-dic)» (el nivel S sigue contando como «sin URL»: por eso el recuento baja menos de lo que se resolvió). 37 celdas V quedan en V con la misma nota. No se ha usado el nivel R en ninguna celda (el «nivel R» no ha cambiado por esta tarea).

## Grupos resueltos con URL (abierta hoy; curl 200 con título comprobado, o navegador integrado cuando curl daba 403)
- XRPL: documentación oficial de los métodos ledger, fee y feature, known-amendments, entradas de xrpl.org/blog (rippled 3.1.0, xrpld 3.4.1, informe de vulnerabilidades 9-oct), vl.ripple.com, nota de Ripple sobre CSD BR/BTG, EVM sidechain, ODL.
- DefiLlama (stablecoinchains, v2/chains, hacks, dexs/fees por red) y RWA.xyz por red.
- Stellar (SDF, fee_stats, SCP, lumens, DTCC), Hedera (tarifas, staking, council, RBA, blog), Ethereum (staking, EIP-3643, BEI, JSON-RPC, go-ethereum), BNB, Avalanche, Polygon, Canton, Chainlink (CCIP directory, DTCC, blogs), Ondo, Algorand, XDC, IOTA, Plume y Quant (páginas oficiales, notas de prensa, releases de GitHub).
- Nota SEC 2026-30 y página de la interpretación 33-11412 (abiertas en el navegador). Importante: ni la nota ni la página nombran XRP ni XLM; las celdas de regulación de XRP, XLM y SOL pasan a S con esa aclaración. El PDF de la interpretación dio 403 por curl y no se leyó.
- Cotejo en navegador (curl 403): Visa (nota 29-abr-2026), The Block (Ripple/MAS), quant.network (tres páginas).

## Grupos bajados a S (no se localizó URL abierta hoy)
- Solana: solana.com devuelve el control de seguridad de Vercel (429) también en el navegador; no se evadió. Afecta a getRecentPerformanceSamples, getVoteAccounts, commitment y Alpenglow.
- Dossier ETF y Dossier panorama (recuentos de ETF, Mastercard en Solana, etc.): sin fuente primaria localizada.
- Swift (17 bancos), MAS (la página devuelve «Maintenance»), Mayer Brown, sgforge.com/stellar, Blockworks, DefiLlama protocolo Chainlink, The Defiant, Stablecon, The Block (Grayscale y Ondo Network): 403 o sin lectura.
- Celdas que citan archivos internos (cadenas.json «tipo» y «sin_dato», pruebas-bancos.json, comparativa-liquidacion.json, profundidad-multidivisa.json): son derivaciones del repo, no fuente externa; quedan en S con nota, siguiendo la regla de bajar a S y no a R.

## Pendientes y hallazgos
- Las celdas captura/regla/inmovilizado de cadenas.json (Ethereum y Polygon) NO se tocaron: las genera calcular_captura.py y el comprobador exige que coincidan. Su fuente (validatorqueue.com, staking.polygon.technology) debe añadirse en ese script.
- Faltan por red (aprox.): XRPL 10, Stellar 8, Ethereum 10, Solana 14, resto de redes y matriz de regulación de cadenas.json (ETF), más 9 celdas V «Búsqueda 14-nov» (ausencias, sin URL posible).
- Primer intento: se aplicó con el comprobador antiguo y se revirtió por completo (ese comprobador contaba como «sin URL» las celdas con clave «url»). El «nivel R» de ~11 a ~120 que viste fue de ese primer intento, descartado: en la versión final no hay ninguna celda nueva en R.
- Niveles distintos por URL (3 avisos): se igualaron a P las celdas de aporta-redes con docs.hedera.com fees, blog.iota ADAPT y hedera BoE.
- Aviso de método: la edición se hizo cargando y reescribiendo el JSON entero, pero el formato se reproduce byte a byte (comprobado antes), así que el diff solo toca las celdas editadas.

## Corrección de la sesión principal (3-dic)
- Las 3 celdas de regulación de XRP, XLM y SOL en cadenas.json NO se quedan en S: el texto de la interpretación SEC Rel. 33-11412 se releyó hoy en el Federal Register (documento 2026-05635, 23-mar-2026, texto completo con curl, 200), que dice literalmente «Examples of digital commodities include … Solana (SOL); Stellar (XLM); Tezos (XTZ); and XRP (XRP)». Vuelven a P con esa URL; el recuento de ETF sigue [S]. Ya estaba confirmado en informes/research/2026-10-17-R23-verificacion-sec.md (PDF, pág. 14).
