# Liquidez y mercado a 1-dic-2026 (cifras para Órbita)

Fecha de consulta: 1-dic-2026 (mañana UTC). Niveles: P = leído en la fuente primaria o API directa; D = dato derivado/agregador; S = secundario o resumido por un lector intermedio. Las APIs se leyeron con WebFetch, cuyo lector resume la página: cotejar antes de publicar cifras clave [VERIFICAR].

## Resumen

HECHOS
- Stablecoins por emisor (DefiLlama, 1-dic): USDT 173.130 M$, USDC 69.220 M$, RLUSD 2.730 M$, PYUSD 2.320 M$, USD1 2.440 M$. Semana previa: USDT 174.680, USDC 69.360, RLUSD 2.820, PYUSD 2.310, USD1 2.840 M$. Caen USDT (-0,9 %), RLUSD (-3,2 %) y USD1 (-14,1 %).
- Por red (DefiLlama stablecoinchains): Ethereum 126.725 M$, Tron 92.596 M$, Solana 12.473 M$, XRPL 701,9 M$, Stellar 421,8 M$. El total global no se obtuvo; la suma de emisores sugiere unos 250 mil M$ solo con esos cinco [VERIFICAR] (el explorador citaba ≈292 mil M$ el 7-nov y ≈306 mil M$ el 17-oct: la definición del total no es comparable sin comprobar).
- RLUSD en XRPL: 624,4 M$ (semana previa 756,2 M$: -17,4 % en 7 días). En Ethereum 2.080 M$. Era 885,2 M$ el 12-nov (cadenas.json), así que la caída continúa [VERIFICAR la causa].
- TVL por cadena (DefiLlama, 1-dic): Ethereum 36.947 M$, Solana 4.704 M$, Stellar 184,2 M$, XRPL 30,2 M$ (serie histórica: 29,9 M$ el 29-nov, 30,0 M$ el 30-nov, 30,1 M$ el 1-dic), Canton 13,9 M$.
- RWA distribuidos (rwa.xyz, página pública): total 41,52 mil M$ (-1,45 % en 30 días); Stellar 5,0 mil M$ (61 activos, 4.º); XRP Ledger 3,2 mil M$ (25 activos, 5.º). La página no aclara si la tabla es de valor «distribuido».
- Precios a 30-nov (cierre diario UTC, CoinGecko): BTC 59.962,54 $; ETH 1.654,84 $; XRP 0,9387 $; XLM 0,12206 $. SOL: no se pudo obtener (429); precio actual 73,56 $ el 1-dic.
- Cierres 30-nov (Yahoo Finance): S&P 500 7.344,73 puntos; Brent 95,66 $/barril (27-nov: 95,44; 1-dic: 89,43, caída de -6,5 % en un día, que hay que verificar: puede ser cambio de contrato o dato intradía [VERIFICAR]); EUR/USD 1,0933; DXY 104,39; bono EE. UU. 10 años (^TNX) 4,923 %.

NO CONSEGUIDO
- Flujos diarios y semanales de ETF spot de BTC, ETH, SOL y XRP de los últimos 7 días: Farside devolvió 403 (no se evadió) y las búsquedas solo dieron datos de otras semanas. Único dato 2026 hallado: semana del 9 al 13-nov, ETF spot de XRP -19,13 M$ (SoSoValue vía resumen de prensa, nivel S), activos netos de 1.340 a 1.150 M$, acumulado ≈1.790 M$. Una nota dice +4,26 M$ la semana siguiente (sin segunda fuente). Hay que abrir SoSoValue/Farside a mano.
- CME FedWatch diciembre: cmegroup.com dio 403. Sin dato actual [VERIFICAR].
- Rendimiento del bund 10 años: sin dato (Yahoo 404). Pendiente de Bundesbank/Bloomberg.
- Dato 28-nov exacto: 28 y 29-nov son fin de semana (solo cripto): BTC 59.871,67 $, ETH 1.661,11 $, XRP 0,9479 $, XLM 0,12686 $ el 28-nov (UTC).

## Qué está desactualizado en el repo (explorador/cadenas.json y datos.json)

- Stablecoins XRPL ≈ 963 M$ y Stellar ≈ 366 M$ al 7-nov: ahora 701,9 M$ (-27 %) y 421,8 M$ (+15 %).
- Mercado total ≈ 292 mil M$ (7-nov) / ≈ 306 mil M$ (17-oct): no cotejado; falta el total global actual.
- RLUSD "supera 2.400 M$" (9-oct): ahora 2.730 M$ (total); en XRPL 885,2 M$ (12-nov) frente a 624,4 M$ (1-dic).
- TVL: cadenas.json cita Ethereum 37.143 M$, Solana 4.790 M$, Stellar 196,9 M$, XRPL 31,3 M$, otra cadena 544,2 M$ y 11,2 M$: ahora Ethereum 36.947, Solana 4.704, Stellar 184,2, XRPL 30,2 M$. Variaciones pequeñas (-0,5 % a -6 %).
- Canton: TVL 13,9 M$ ahora; contrastar con el valor ya guardado antes de sustituir.

## Sesgos y cautelas
- DefiLlama agrega y cambia metodología; el TVL del XRPL es un dato de pocas decenas de M$, muy pequeño para sacar conclusiones.
- rwa.xyz mezcla definiciones (distribuido vs. representado); no sumar con DefiLlama.
- Caso alcista: Stellar sube en stablecoins y RWA es 5 mil M$. Caso bajista: salidas de RLUSD del XRPL y de USD1 en una semana.

```json
[
{"metrica":"Oferta stablecoin USDT","valor":173130,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"todas"},
{"metrica":"Oferta stablecoin USDC","valor":69220,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"todas"},
{"metrica":"Oferta stablecoin RLUSD","valor":2730,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"todas"},
{"metrica":"Oferta stablecoin PYUSD","valor":2320,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"todas"},
{"metrica":"Oferta stablecoin USD1","valor":2440,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"todas"},
{"metrica":"Stablecoins en la red","valor":126725,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoinchains","url":"https://stablecoins.llama.fi/stablecoinchains","nivel":"P","red":"Ethereum"},
{"metrica":"Stablecoins en la red","valor":12473,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoinchains","url":"https://stablecoins.llama.fi/stablecoinchains","nivel":"P","red":"Solana"},
{"metrica":"Stablecoins en la red","valor":701.9,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoinchains","url":"https://stablecoins.llama.fi/stablecoinchains","nivel":"P","red":"XRPL"},
{"metrica":"Stablecoins en la red","valor":421.8,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoinchains","url":"https://stablecoins.llama.fi/stablecoinchains","nivel":"P","red":"Stellar"},
{"metrica":"RLUSD en la red","valor":624.4,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"XRPL"},
{"metrica":"RLUSD en la red","valor":2080,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"Ethereum"},
{"metrica":"USDC en la red","valor":334.7,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama stablecoins","url":"https://stablecoins.llama.fi/stablecoins","nivel":"P","red":"Stellar"},
{"metrica":"TVL","valor":30.2,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama","url":"https://api.llama.fi/v2/chains","nivel":"P","red":"XRPL"},
{"metrica":"TVL","valor":184.2,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama","url":"https://api.llama.fi/v2/chains","nivel":"P","red":"Stellar"},
{"metrica":"TVL","valor":4704,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama","url":"https://api.llama.fi/v2/chains","nivel":"P","red":"Solana"},
{"metrica":"TVL","valor":36947,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama","url":"https://api.llama.fi/v2/chains","nivel":"P","red":"Ethereum"},
{"metrica":"TVL","valor":13.9,"unidad":"M$","fecha":"2026-12-01","fuente":"DefiLlama","url":"https://api.llama.fi/v2/chains","nivel":"P","red":"Canton"},
{"metrica":"RWA distribuidos total","valor":41520,"unidad":"M$","fecha":"2026-12-01","fuente":"rwa.xyz","url":"https://app.rwa.xyz/","nivel":"D","red":"todas"},
{"metrica":"RWA total","valor":5000,"unidad":"M$","fecha":"2026-12-01","fuente":"rwa.xyz","url":"https://app.rwa.xyz/","nivel":"D","red":"Stellar"},
{"metrica":"RWA total","valor":3200,"unidad":"M$","fecha":"2026-12-01","fuente":"rwa.xyz","url":"https://app.rwa.xyz/","nivel":"D","red":"XRPL"},
{"metrica":"Precio BTC cierre","valor":59962.54,"unidad":"$","fecha":"2026-11-30","fuente":"CoinGecko","url":"https://api.coingecko.com/api/v3/coins/bitcoin/market_chart","nivel":"D","red":"Bitcoin"},
{"metrica":"Precio ETH cierre","valor":1654.84,"unidad":"$","fecha":"2026-11-30","fuente":"CoinGecko","url":"https://api.coingecko.com/api/v3/coins/ethereum/market_chart","nivel":"D","red":"Ethereum"},
{"metrica":"Precio XRP cierre","valor":0.9387,"unidad":"$","fecha":"2026-11-30","fuente":"CoinGecko","url":"https://api.coingecko.com/api/v3/coins/ripple/market_chart","nivel":"D","red":"XRPL"},
{"metrica":"Precio XLM cierre","valor":0.12206,"unidad":"$","fecha":"2026-11-30","fuente":"CoinGecko","url":"https://api.coingecko.com/api/v3/coins/stellar/market_chart","nivel":"D","red":"Stellar"},
{"metrica":"Precio SOL (instantáneo)","valor":73.56,"unidad":"$","fecha":"2026-12-01","fuente":"CoinGecko simple/price","url":"https://api.coingecko.com/api/v3/simple/price","nivel":"D","red":"Solana"},
{"metrica":"S&P 500 cierre","valor":7344.73,"unidad":"puntos","fecha":"2026-11-30","fuente":"Yahoo Finance ^GSPC","url":"https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC","nivel":"D","red":"macro"},
{"metrica":"Brent cierre","valor":95.66,"unidad":"$/barril","fecha":"2026-11-30","fuente":"Yahoo Finance BZ=F","url":"https://query1.finance.yahoo.com/v8/finance/chart/BZ=F","nivel":"D","red":"macro"},
{"metrica":"EUR/USD cierre","valor":1.0933,"unidad":"$ por €","fecha":"2026-11-30","fuente":"Yahoo Finance","url":"https://query1.finance.yahoo.com/v8/finance/chart/EURUSD=X","nivel":"D","red":"macro"},
{"metrica":"DXY cierre","valor":104.39,"unidad":"índice","fecha":"2026-11-30","fuente":"Yahoo Finance DX-Y.NYB","url":"https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB","nivel":"D","red":"macro"},
{"metrica":"Rendimiento bono EE. UU. 10 años","valor":4.923,"unidad":"%","fecha":"2026-11-30","fuente":"Yahoo Finance ^TNX","url":"https://query1.finance.yahoo.com/v8/finance/chart/%5ETNX","nivel":"D","red":"macro"},
{"metrica":"Flujo semanal ETF spot XRP (9-13 nov)","valor":-19.13,"unidad":"M$","fecha":"2026-11-13","fuente":"SoSoValue vía KuCoin blog","url":"https://www.kucoin.com/blog/xrp-etf-outflows-8-month-high-2026","nivel":"S","red":"XRPL"}
]
```
