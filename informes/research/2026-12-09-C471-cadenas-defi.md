# C471 Cadenas DeFi: Compound, Blend, Bitvavo (lectura 9-dic-2026)

Etiquetas: [S] = agregador DefiLlama (tercero comercial, sin auditoría). Cifras leídas por la API pública el 9-dic-2026.

| Campo del repo | Valor actual | Valor nuevo (9-dic) | Dif. | URL | Etiqueta |
|---|---|---|---|---|---|
| cadenas.json > Stellar > Blend `tvl` | 104,4 M$ (19-nov) | 106,7 M$ (106.657.740 $, 11:04 UTC) | +2,2 % (sin cambio material) | https://api.llama.fi/tvl/blend | S |
| cadenas.json > Blend `prestado` | 32,5 M$ | no leído (serie truncada) | ? | https://defillama.com/protocol/blend | VERIFICAR |
| rendimientos.json > Blend (nota 8-dic) | TVL 107,19 M$, prestado 15,33 M$ | TVL 106,7 M$; prestado sin releer | TVL -0,5 % | idem | S |
| cadenas.json texto Stellar (línea 1151) | Blend ~88-90 M$ TVL (buscador, no leído) | 106,7 M$ | +19 a +21 % | https://api.llama.fi/tvl/blend | S (sustituye VERIFICAR) |
| rendimientos.json > Compound III USDC Ethereum, oferta | 3,22 % (panel oficial 19-nov) | 2,21 % (DefiLlama, pool compound-v3 USDC Ethereum) | -31 % | https://yields.llama.fi/pools | S |
| Compound III TVL (no está en el repo) | sin cifra | 949,3 M$ (949.259.175 $, todas las cadenas); pool USDC Ethereum 127,5 M$ | nuevo | https://api.llama.fi/tvl/compound-v3 | S |
| Bitvavo (rendimientos.json) | tasas no publicadas; 403 el 8-dic | sin cambio, no releído | n/a | https://bitvavo.com/en | VERIFICAR |

## Notas
- Prestado de Blend: el repo da 32,5 M$ (19-nov) y rendimientos.json 15,33 M$ (8-dic); son incompatibles entre sí (-53 %). No pude releerlo. Mantener [VERIFICAR] hasta leer la serie "borrowed" de Blend.
- Compound 3,22 %: ese mismo número aparece como USDC de Aave en DefiLlama el 8-dic; posible confusión de celdas. La diferencia con 2,21 % también puede ser de definición (tasa neta del panel frente a APY base de DefiLlama). El panel app.compound.xyz usa JavaScript y no lo releí; para fijar la tasa oficial, leerlo en Chrome.
- Activos aceptados (colaterales de Compound III USDC) no releídos en docs.compound.finance; se mantiene la lista del 19-nov [VERIFICAR]. Compound V3 está en Ethereum, Arbitrum, Base, Polygon, Optimism, Scroll, Linea, Mantle, Unichain, Ronin (API DefiLlama, 9-dic).
- No leído: blend.capital / stellar.expert (no intentado por límite de tiempo), Coinbase Earn (no hay ficha con ese nombre en cadenas.json), Bitvavo (403 previo).
- Sin recomendaciones de compra/venta.
