# Verificación de datos cripto, 29-nov-2026

Niveles: [P] leído en origen/API, [D] dos fuentes coinciden, [S] una fuente secundaria, [VERIFICAR]. Consultas hechas el 29-nov-2026 ~14:50 UTC.

## 1. DefiLlama: TVL, stablecoins y suministro

TVL actual (https://api.llama.fi/v2/chains) y serie diaria (https://api.llama.fi/v2/historicalChainTvl/<Cadena>). Cambio: último punto (29-nov) frente al de hace 30 puntos (30-oct). Cifras en M$.

| Cadena | TVL M$ (v2/chains) | TVL M$ (serie, 29-nov) | TVL M$ (30-oct) | Cambio 30 d | Nivel |
|---|---|---|---|---|---|
| Ethereum | 36.014 | 35.921 | 42.656 | -15,8 % | [P] |
| Base | 4.609 | 4.609 | 5.782 | -20,3 % | [P] |
| Solana | 4.574 | 4.547 | 5.344 | -14,9 % | [P] |
| Avalanche | 422,6 | 422,6 | 519,5 | -18,7 % | [P] |
| Stellar | 183,2 | 176,9 | 214,8 | -17,7 % | [P] |
| XRPL | 29,6 | 29,6 | 36,5 | -19,0 % | [P] |
| Hedera | 19,6 | 19,6 | 28,5 | -31,3 % | [P] |

Nota: el TVL de todas baja 15-31 % en 30 días; parte del movimiento es de precio de los activos (el TVL se mide en USD). DefiLlama es un agregador; los TVL de XRPL, Stellar y Hedera son muy pequeños y dependen de qué protocolos liste.

Stablecoins por cadena (https://stablecoins.llama.fi/stablecoinchains, 29-nov-2026), M$:

| Cadena | Stablecoins M$ | Nivel |
|---|---|---|
| Ethereum | 127.145 | [P] |
| Solana | 12.630 | [P] |
| Base | 4.770 | [P] |
| Avalanche | 1.005 | [P] |
| XRPL | 808,7 | [P] |
| Stellar | 418,8 | [P] |
| Hedera | 26,7 | [P] |

Suministro (https://stablecoins.llama.fi/stablecoins, 29-nov-2026, todas las cadenas):

| Activo | Circulante | Nivel |
|---|---|---|
| USDT | 173.514 M$ | [P] |
| USDC | 69.469 M$ | [P] |
| RLUSD | 2.807 M$ | [P] |
| EURC | 500,4 M EUR (cifra en euros, no en dólares) | [P] |

No cotejado con página del emisor (Tether, Circle, Ripple); por eso queda [P] de agregador, no [D].

## 2. Hackeos de noviembre de 2026

Fuente: https://api.llama.fi/hacks, filtrado a fecha >= 1-nov-2026 (45 registros; último, 27-nov). Descripciones del propio registro de DefiLlama. No he podido leer el post-mortem oficial de cada uno (el campo «source» viene vacío). Todo lo de esta tabla es [S] (agregador) salvo lo indicado.

| Fecha | Protocolo | Cadena | Importe M$ | Causa (según DefiLlama) | Nivel |
|---|---|---|---|---|---|
| 2-nov | Mercado Bitcoin (exchange, Brasil) | multi-cadena (incl. Stellar, XDC) | >40 | Sistema comprometido; depósitos y retiradas suspendidos; Tether congeló >4,5 M$ USDT; el exchange dice que no habrá pérdida para clientes | [S] |
| 20-nov | Wagyu (XMR1) | Hyperliquid L1 | 13,5 | Clave de despliegue obtenida por brecha de hosting de terceros; token cae ~99,8 % | [S] |
| 21-nov | Chainflip | Ethereum, Bitcoin | ~12,0 | Firma de validadores; retiradas no autorizadas de 122,86 BTC, 520 ETH, 3,25 M USDC, 758 k USDT; fondos a Tornado Cash. Causa raíz no detallada públicamente | [S] |
| 16-nov | Lighter Perps | zkLighter | 10,4 | Frontend/infraestructura | [S] |
| 14-nov | Kava Lend | Kava | 3,7 | Contabilidad de tokens/participaciones | [S] |
| 18-nov | K3 Capital | Ethereum | 3,4 | Validación de entradas | [S] |
| 24-nov | Bullpen | Solana | 2,6 | Lógica del protocolo | [S] |
| 10-nov | Arcus Perps | Robinhood Chain | 2,2 (devuelto 2,2) | Lógica; fondos devueltos | [S] |

Total de los 45 registros con importe: orden de 100 M$ (suma no calculada con rigor; varios sin importe). Incongruencia: la descripción de Chainflip en el registro 3853 recoge dos mecanismos distintos (firma de validadores y doble pago TRON), lo que sugiere fusión de textos: [VERIFICAR] con el post-mortem de Chainflip. Todos los registros son de 2026 (fechas de la API), no de 2025.

## 3. ETF al contado XRP / SOL / XLM (EE. UU.)

| Dato | Valor | Fecha | URL | Nivel |
|---|---|---|---|---|
| Flujos semana 23-27-nov XRP | NO ENCONTRADO | | | [VERIFICAR] |
| Flujos semana 23-27-nov SOL | NO ENCONTRADO | | | [VERIFICAR] |
| ETF XLM spot EE. UU. | No localizado; sin dato | | | [VERIFICAR] |
| XRP semana del 2-nov | +4,32 M$ (Cointelegraph, citado en búsqueda) | 2-nov | cointelegraph.com | [S] |
| XRP semana ~9-13-nov | +4,26 M$; SOL -17,30 M$ (3.ª semana negativa) | ~13-nov | cointelegraph.com (vía búsqueda) | [S] |
| SOL semana del 2-nov | -71,47 M$ | 2-nov | cointelegraph.com | [S] |

SoSoValue devolvió 403 a curl (https://sosovalue.com/assets/etf/us-xrp-spot); no lo evadí. No consulté las páginas de los emisores. Las cifras de noviembre vienen de resúmenes de búsqueda, no leídas en el artículo; hay un conflicto de años en esos resultados (algunos son de nov-2025). Acumulado de noviembre: no calculable.

## 4. Escrow de Ripple

| Dato | Valor | Fecha | URL | Nivel |
|---|---|---|---|---|
| Liberación | 1.000 M XRP, dos transacciones de 500 M | 1-nov-2026 | https://coinpaper.com/38261/ripple-re-locks-700-million-xrp-after-1-25-billion-escrow-release-leaving-300-million-unlocked | [S] (cita XRPL Insights) |
| Re-bloqueo | 700 M XRP en 3 contratos (100 M, 500 M, 100 M), creados 17:38-17:42 UTC | 1-nov-2026 | misma | [S] |
| Neto fuera del escrow | ~300 M XRP | 1-nov | misma | [S] |
| Otras fuentes | cifras de re-bloqueo entre 700 y 800 M | nov | coinotag.com, tapbit.com (título: 700 M) | [S] |
| Saldo total en escrow | ~31.100 M XRP (~99 objetos), informe del 8-nov | 8-nov | coinotag.com | [S] |
| Próxima liberación | 1-dic-2026, 1.000 M XRP, última mensual de 2026 | 1-dic | kucoin.com (nota del 14-nov) | [S] |

Varias fuentes (TipRanks, U.Today, Coinfomania) hablan de «2,4-2,5 mil M$», lo que apunta a nov-2025: ignoradas. Intenté consultar el XRPL directamente (xrplcluster.com respondió, pero no tengo verificadas las direcciones de las cuentas de escrow de Ripple y no quise inventarlas), así que no hay lectura [P] del ledger. Sesgo: los medios cripto repiten la misma cifra y la presentan como «presión vendedora», sin que el re-bloqueo pruebe ventas. Opinión, no hecho: el 300 M neto «no es una venta» (lo dicen los propios medios sin prueba on-chain).

## Qué no pude verificar
- Flujos ETF XRP/SOL/XLM de la semana 23-27-nov y acumulado de noviembre (SoSoValue 403; sin cifra en buscador).
- Si existe un ETF spot de XLM en EE. UU.
- Post-mortems oficiales de los hackeos (solo texto de DefiLlama); causa real de Chainflip.
- Lectura directa del XRPL del escrow de Ripple (direcciones de cuentas sin confirmar); cifra exacta del re-bloqueo (700 M según la mayoría, 800 M según alguna).
- Contraste de los suministros de stablecoins con los emisores.
