# Cadenas, lote 9 (15-dic-2026): XRPL, Stellar, puentes, Canton, Polygon

Propuestas: `2026-12-15-cadenas-lote9-propuestas.json` (22 movimientos, 5 próximas). Todo leído en la fuente primaria el 15-dic (las lecturas largas las hizo un lector web; las cifras de enmiendas las comprobé yo con la API de XRPScan). No toqué `explorador/` ni git.

## Lo más útil
- **XRPL, votos a 15-dic [D]:** LendingProtocol y V1_1 tienen 9 de 35, SingleAssetVault 10, Sponsor 12, DynamicMPT 17, ConfidentialTransfer 21, fixCleanup3_5_0 8; umbral 28. Ninguna activada. A 25-29 nov subieron a 25-30 de 35 y perdieron la mayoría el 1-dic (ya en datos.json). Sigo sin ver fecha de activación. Ripple en Swell (16-nov) las llama «propuestas».
- **Ya activadas (confirmado en XRPScan):** BatchV1_1 y fixBatchV1_2 (9-oct), fixCleanup3_4_0 (4-nov), PermissionedDEX (18-feb), PermissionedDomains (4-feb), MPTokensV1 (1-oct-2025), Credentials (4-sep-2025). Ya estaban casi todas en el repo; no las repito.
- **xrpld 3.5.0 (4-dic):** una enmienda nueva, XChainBridge marcada obsoleta (nunca se activó: el puente nativo del XRPL no existe; la conexión con EVM depende de terceros como Axelar).
- **Stellar P30 «Bell»:** votación de mainnet el 23-nov a las 17:00 UTC según la guía oficial. Repo recoge 1-dic (lectura de Horizon). Protocolo 31: sin menciones.
- **Puentes:** Axelar poda 23 cadenas (votación cerrada 6-dic, resultado no leído; plazo 14-ene-2027); Wormhole retira Linea, Moca y Plume (2-dic) y cambia su bug bounty; LayerZero lleva Canton Coin a BSC, Solana y HyperEVM; Chainlink 24/7, CustodySync y CCIP 2.0 (cifras del propio emisor). Lectura matizada: la interconexión crece donde hay volumen y se recorta donde no; XRPL no es el único con puentes (Axelar lo nombra junto a Ethereum, Solana y 50 más).
- **Canton, Polygon, Avalanche:** cifras de Canton y Chainlink son de promoción [P de emisor, sin auditar]. Polygon: confirmaciones de ~200 ms (señal, no finalidad), poscuántico en devnet, OMS con Base.

## Sesgos y salvedades
- Chainlink, LayerZero, Canton y Stellar publican sus propias métricas sin auditor: marcadas «cifras del emisor».
- «Valor movido entre cadenas» no es dinero que entra ni liquidez neta; no usé capitalización como argumento.
- La pieza de Ripple (900 M$ de ingresos) es proyección [ESPECULACIÓN] de la empresa.

## Lo que NO conseguí [VERIFICAR]
- **Tokenización en XRPL (Ondo, Archax, OpenEden, Securitize, Franklin):** solo hallé resúmenes de prensa sin fecha de 2026 y cifras contradictorias (BENJI ~193 M$ en una lectura; OUSG 185-323 M$). No las propongo; hay que leer RWA.xyz/app.rwa.xyz en el navegador. Compromiso de Archax de 1.000 M$ a mediados de 2026: sin confirmar.
- **RLUSD:** el repo ya tiene 764,1 M en el XRPL (14-dic). La prensa habla de ~1.750 M$ en total y ~80 % en Ethereum (sin fecha fiable; DefiLlama). Wormhole: RLUSD multi-cadena desde el 4-jun-2026 [P] (blog), ya fuera de ventana.
- **Axelar/EVM sidechain del XRPL:** sin entrada de nov-dic en blogs de Axelar ni Ripple; última, 30-jun-2025.
- **Solana (Mainnet 1.0, Firedancer, stablecoins):** solana.com/news dio 429; solo Agave v4.5.0 (8-dic). Alpenglow, DTCC, JPM, EFG ya estaban en datos.json.
- **Blend, USDC/PYUSD, WisdomTree en Stellar:** no aparecen en los blogs oficiales leídos (Blend ya en el repo, 11-dic).
- Chainlink y LayerZero no muestran fechas en los listados; usé las de cada post (Oct 21/26/29 y Dic 3).

## Fuentes principales
api.xrpscan.com/api/v1/amendments · xrpl.org/blog · github.com/XRPLF/rippled/releases · stellar.org/blog · github.com/stellar/stellar-core/releases · axelar.network/blog · wormhole.com/blog · layerzero.network/blog · chain.link/blog · canton.network · polygon.technology/blog · avalanche.com/about/blog · github.com/anza-xyz/agave/releases
