# Mensajería, puentes y raíles: propuestas (14-dic-2026)

Sin aplicar. Datos en `2026-12-14-mensajeria-propuestas.json` (12 movimientos, 3 voces, 7 notas de cadenas). No se han tocado `explorador/` ni git. Fuentes: P = oficial o emisor leído (parte interesada cuando lo es), S = secundaria. Sin recomendaciones.

Varios hallazgos son de junio a noviembre: entran porque no se han localizado en el repo, no porque sean de esta semana.

## Hallazgos y qué prueban

| # | Fecha | Hallazgo | Estado | Evidencia de uso |
|---|---|---|---|---|
| 1 | 3-dic | Broadridge DLR: 397.000 M$ al día en noviembre, 7,7 billones en el mes [P] | producción | **Fuerte** (cifra del operador, sin auditoría externa) |
| 2 | 14-dic | RLUSD en el XRPL: 764,1 M (609,9 M el 1-dic) [P, ledger] | producción | **Emisión**, no pagos |
| 3 | 28-sep | Libro de Swift: la mayoría de 17 bancos ya lo ha usado, 5 divisas [P] | piloto | Hay operaciones reales; **sin volumen** |
| 4 | 28-sep | Conectores de Chainlink, Cosmos, Taurus, Kaleido [P, proveedores] | anuncio | Ninguna de Swift |
| 5 | 12-nov | Swift: 50 % llega al banco receptor en 40 s; último tramo = 80 % del tiempo [P] | producción | Velocidad medida, no volumen |
| 6 | 18-nov | ZelleUSD sobre Solana, demo de 1,25 M$ [P] | anuncio | **Solo demo** |
| 7 | 30-nov | BCE: enlace TIPS-UPI, piloto 1S-2027 [P] | plan | Ninguna |
| 8 | 22-jun | Fondo BAGEY nativo en Ethereum y Solana [S] | producción | Lanzado; sin patrimonio |
| 9 | 28-oct | Securitize planea integrar Stellar [P] | plan | Ninguna |
| 10 | 28-oct | Movantis: USDC en Stellar, EE. UU.→El Salvador [P] | plan | Ninguna |
| 11 | 29-oct | SDF invierte en Marketnode [P] | anuncio | Inversión, sin importe |
| 12 | 13-nov | Kinexys + MIT DCI: requisitos para cadenas públicas [P] | anuncio | Documento de debate |

## Para decidir tú (dos lecturas)

- **A favor de la tesis de convergencia:** hay volumen real en repo sobre libro distribuido (Broadridge), Swift ya mueve depósitos tokenizados en piloto y hay más RLUSD emitido en el XRPL.
- **En contra o con matiz:** lo que mueve volumen (Broadridge, Swift, TIPS-UPI) no usa XLM ni XRP como activo puente; el AMM XRP/RLUSD sigue en ≈2,08 M XRP y 1,61 M RLUSD; lo de Stellar de esta tanda son planes. Tokenizado ≠ movido.

## Ya cubierto (no duplicado)
Retraso de XLS-65/66 (en-curso.json: 9-10 votos de 35, umbral 28; sin mayoría a 14-dic), DTCC con Canton, Stellar y Solana, HQLAx/HSBC, Kinexys en Ethereum, Citi y HSBC depósitos, Agorá fase II, CCIP (bajas de 11 cadenas), CCTP, MGUSD, Alpenglow.

## Huecos (buscado sin resultado)
- mBridge y Nexus: nada nuevo de nov-dic localizado. «Pacific»: no identifiqué qué proyecto es; dímelo si lo buscas.
- HSBC Orion y Citi: nada de diciembre localizado.
- Swift Go: no hay recuento actual de bancos; la última cifra hallada es de 2021.
- Anclas de Stellar (SEP-24/31): sin cifras oficiales de uso. Falta medirlo en el ledger o en informes de las anclas.
- Visa en Solana: solo cifras secundarias contradictorias; no propuestas.
- Permissioned DEX de XRPL: activo desde el 18-feb, sin dato de volumen.
- Wormhole y Axelar: nada de diciembre.
