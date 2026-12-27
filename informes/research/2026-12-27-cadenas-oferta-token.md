# Cadenas: emisión, liquidez disponible y qué bloquea el uso (27-dic-2026)

Complementa la pestaña Cadenas: allí se dice si cada capa usa el token; aquí, cuánto hay, cuánto está retenido y qué hace falta para cambiar una moneda por otra. Datos en `explorador/cadenas-oferta.json`. Sin recomendaciones ni previsiones de precio.

**Niveles:** [P] fuente primaria leída · [S] secundaria o agregador · [V] = [VERIFICAR] · [R] deducción.

## En corto

- Ninguno de los protocolos revisados obliga a usar el token de la red como moneda puente entre dos monedas [R]. Sí obliga a tenerlo (o a que alguien lo ponga) para comisiones, gas o reservas.
- XRPL y Stellar traen el mercado dentro del protocolo; en las demás cadenas lo ponen contratos de terceros. Canton no tiene DEX público; Chainlink, Ondo y Quant no son cadenas.
- XRPL no bloquea los fondos ofrecidos en una orden; Stellar sí los compromete mientras la orden está abierta; en un AMM de contrato el cambio es atómico y quien queda retenido es el proveedor de liquidez.
- La oferta total dice poco para un pago: importa la profundidad en ese momento, y en la moneda poco negociada.
- Quedan muchos huecos [V]: desbloqueos de fundaciones, market makers y plazos de staking de varias redes.

## 1. Oferta

| Token | Circulante [S] | Total [S] | Máximo [S] | Volumen 24 h [S] |
|---|---|---|---|---|
| XRP | 63.747 M XRP | 99.986 M XRP | 100.000 M XRP | 623,7 M$ |
| XLM | 35.780 M XLM | 50.002 M XLM | no declarado | 61,1 M$ |
| HBAR | 44.348 M HBAR | 50.000 M HBAR | 50.000 M HBAR | 23,4 M$ |
| ETH | 122 M ETH | 122 M ETH | no declarado | 5.045,0 M$ |
| SOL | 597 M SOL | 640 M SOL | no declarado | 1.163,3 M$ |
| BNB | 132 M BNB | 132 M BNB | 200 M BNB | 294,6 M$ |
| AVAX | 447 M AVAX | 472 M AVAX | 720 M AVAX | 109,4 M$ |
| POL | 10.589 M POL | 10.589 M POL | no declarado | 25,1 M$ |
| CC | 40.288 M CC | 40.288 M CC | no declarado | 13,6 M$ |
| LINK | 778 M LINK | 1.000 M LINK | 1.000 M LINK | 91,4 M$ |
| ONDO | 4.869 M ONDO | 10.000 M ONDO | 10.000 M ONDO | 49,4 M$ |
| ALGO | 9.088 M ALGO | 9.090 M ALGO | 10.000 M ALGO | 41,5 M$ |
| XDC | 22.570 M XDC | 38.115 M XDC | no declarado | 2,2 M$ |
| QNT | 14,56 M QNT | 14,61 M QNT | 14,61 M QNT | 24,6 M$ |
| IOTA | 4.813 M IOTA | 5.060 M IOTA | no declarado | 3,7 M$ |
| PLUME | 7.242 M PLUME | 10.000 M PLUME | 10.000 M PLUME | 4,7 M$ |

Fuente de la tabla: CoinGecko `/coins/markets`, leída el 2026-12-27. El volumen es declarado por las plazas y puede estar inflado.

## 2. Profundidad en plazas centralizadas (±2 %) [P]

| Token | Coinbase compra / venta | Kraken compra / venta | Binance (USDT) compra / venta |
|---|---|---|---|
| XRP | 7,56 M$ / 3,67 M$ | 3,24 M$ / 3,10 M$ | 1,37 M$ / 1,21 M$ |
| XLM | 0,65 M$ / 0,20 M$ | 0,41 M$ / 0,35 M$ | 0,41 M$ / 0,41 M$ |
| HBAR | 0,62 M$ / 0,28 M$ | 0,29 M$ / 0,15 M$ | 0,40 M$ / 0,39 M$ |
| ETH | 10,48 M$ / 8,69 M$ | 11,40 M$ / 10,30 M$ | 11,72 M$ / 13,81 M$ |
| SOL | 7,10 M$ / 4,20 M$ | 3,48 M$ / 3,13 M$ | 2,67 M$ / 2,27 M$ |
| BNB | 0,29 M$ / 0,24 M$ | 0,35 M$ / 0,24 M$ | 3,13 M$ / 3,31 M$ |
| AVAX | 0,41 M$ / 0,23 M$ | 0,59 M$ / 0,47 M$ | 0,21 M$ / 0,11 M$ |
| POL | 0,11 M$ / 0,10 M$ | 0,24 M$ / 0,15 M$ | 0,07 M$ / 0,09 M$ |
| CC | sin lectura | 0,31 M$ / 0,24 M$ | sin lectura |
| LINK | 0,65 M$ / 0,49 M$ | 0,57 M$ / 0,56 M$ | 0,28 M$ / 0,29 M$ |
| ONDO | 0,40 M$ / 0,21 M$ | 0,31 M$ / 0,22 M$ | 0,18 M$ / 0,14 M$ |
| ALGO | 0,29 M$ / 0,15 M$ | 0,79 M$ / 0,77 M$ | 0,19 M$ / 0,25 M$ |
| XDC | sin lectura | 0,23 M$ / 0,22 M$ | sin lectura |
| QNT | 0,42 M$ / 0,22 M$ | 0,59 M$ / 0,50 M$ | 0,18 M$ / 0,20 M$ |
| IOTA | sin lectura | sin lectura | 0,05 M$ / 0,02 M$ |
| PLUME | 0,08 M$ / 0,06 M$ | 0,04 M$ / 0,03 M$ | 0,15 M$ / 0,12 M$ |

Lectura de las API públicas (Coinbase `/products/X-USD/book`, Kraken `/0/public/Depth`, Binance `data-api.binance.vision/api/v3/depth`), domingo 27-dic ≈00:44 UTC. Instantánea en festivos; no es un promedio. «Sin lectura» no prueba que no cotice. Kraken limita a 500 niveles por lado.

## 3. Emisión, reservas, quema y bloqueos por token

### XRP Ledger (XRP)

- **Emisión:** No hay emisión: los 100.000 M XRP se crearon al inicio. Libro mayor 109262180: 99.985,505 M XRP existentes. Inflación 0 %. [P] ([fuente](https://xrpl.org/docs/introduction/what-is-xrp), 2026-12-27)
- **Reservas y desbloqueos:** Ripple declara 36.809.481.946 XRP en su poder y 31.700.000.000 XRP colocados en escrow (custodia en el propio libro con liberación por fechas), a 30-sep-2026 (parte interesada). Lo que se libera del escrow puede volver a bloquearse; el calendario neto futuro no lo fija el protocolo [R]. [P] ([fuente](https://ripple.com/xrp/), 2026-09-30)
- **Quema:** Cada transacción destruye su comisión (mínimo de referencia 10 gotas = 0,00001 XRP). Acumulado desde el inicio: 14,5 M XRP (cálculo propio: 100.000 M menos existentes). [P] ([fuente](https://xrpl.org/docs/concepts/transactions/transaction-cost), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** 1 XRP por cuenta y 0,2 XRP por cada objeto (línea de confianza, oferta, etc.). No se gastan; se recuperan en parte al borrar el objeto o la cuenta. Las dos primeras líneas de confianza de una cuenta nueva no exigen incremento. [P] ([fuente](https://xrpl.org/docs/concepts/accounts/reserves), 2026-12-27)
- **Staking u otro bloqueo:** Sin staking: el consenso no usa depósito del token. [P] ([fuente](https://ripple.com/xrp/), 2026-12-27)
- **Market makers:** Arf (liquidez de corto plazo en RLUSD sobre XRPL, anunciado 22-oct-2026): presta stablecoin, no es un market maker de XRP. Nota primaria no localizada. [S] ([fuente](https://crypto.news/ripple-arf-rlusd-settlement-liquidity-xrpl/), 2026-10-22) Market makers del libro XRPL con nombre y cuota: sin fuente pública (búsquedas del 17-nov y 27-dic). [V] (sin enlace, 2026-12-27)

### Stellar (XLM)

- **Emisión:** Sin emisión desde octubre de 2019. La cabecera del libro 66208161 marca 105.444 M XLM, pero 55.442 M están en una cuenta sin firmas posibles (peso maestro 0): existentes utilizables = 50.002 M XLM (cálculo propio). Inflación 0 %. [P] ([fuente](https://horizon.stellar.org/accounts/GALAXYVOIDAOPZTDLHILAJQKCVVFMD4IKLXLSZV5YHO7VY74IWZILUTO), 2026-12-27)
- **Reservas y desbloqueos:** La Stellar Development Foundation conserva una parte según su mandato; la página de divulgación dice «unos 30.000 M» de 50.000 M (cifra antigua frente a unos 35.780 M en circulación que da el agregador). Saldo actual de SDF: sin cotejar. No hay escrow de protocolo con calendario. [V] ([fuente](https://stellar.org/learn/lumens), 2026-12-27)
- **Quema:** Las comisiones van a una bolsa («fee pool») que nadie usa: fuera de circulación pero no destruidas. Saldo: 11,3 M XLM. [P] ([fuente](https://developers.stellar.org/docs/learn/fundamentals/fees-resource-limits-metering), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Saldo mínimo de 1 XLM por cuenta y 0,5 XLM por cada subentrada (línea de confianza, oferta, firmante, dato). Se libera al borrar la subentrada. [P] ([fuente](https://developers.stellar.org/docs/learn/fundamentals/lumens), 2026-12-27)
- **Staking u otro bloqueo:** Sin staking. Los depósitos en fondos de liquidez quedan en el fondo hasta retirarlos. [P] ([fuente](https://developers.stellar.org/docs/learn/fundamentals/liquidity-on-stellar-sdex-liquidity-pools), 2026-12-27)
- **Market makers:** Sin market maker con nombre y cuota publicados (búsqueda del 17-nov). [V] (sin enlace, 2026-12-27)

### Hedera (HBAR)

- **Emisión:** Suministro fijo de 50.000 M HBAR; liberados 44.348 M HBAR. Sin acuñación nueva. [P] ([fuente](https://mainnet-public.mirrornode.hedera.com/api/v1/network/supply), 2026-12-27)
- **Reservas y desbloqueos:** No liberados: 5.652 M HBAR (cálculo propio). Calendario de liberación: sin leer. [R] ([fuente](https://mainnet-public.mirrornode.hedera.com/api/v1/network/supply), 2026-12-27)
- **Quema:** Quema de comisiones: no consta en lo leído. [V] (sin enlace, 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo recuperable documentado en lo leído. Se pagan tarifas fijadas en dólares y cobradas en HBAR: alta de cuenta 0,05 $, asociar un token 0,05 $, autorizar un gasto 0,05 $, transferencia de HBAR 0,0001 $. Una cuenta debe estar asociada a un token para recibirlo. [P] ([fuente](https://docs.hedera.com/hedera/networks/mainnet/fees), 2026-12-27)
- **Staking u otro bloqueo:** Staking sin bloqueo (el saldo sigue disponible). En staking: 13.561 M HBAR. [P] ([fuente](https://mainnet-public.mirrornode.hedera.com/api/v1/network/stake), 2026-12-27)
- **Market makers:** Una divulgación de Blockworks (19-ago-2026) indica que Hedera no ha publicado acuerdos con market makers (visto en extracto de búsqueda, no leída). [V] ([fuente](https://blockworks.com/token-transparency/filing/hedera/hedera-2026-h2-b1-initial), 2026-08-19)

### Ethereum (ETH)

- **Emisión:** Sin tope. Se emite ETH a los validadores; la emisión crece con la cantidad en staking. [P] ([fuente](https://ethereum.org/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/), 2026-12-27)
- **Inflación:** ≈ +0,88 % al año (emisión menos quema, calculado sobre 7 días). [S] ([fuente](https://ultrasound.money/), 2026-11-16)
- **Reservas y desbloqueos:** No hay emisor con reserva de protocolo. Tenencias de la Ethereum Foundation: sin leer. [V] (sin enlace, 2026-12-27)
- **Quema:** La comisión base de cada transacción se destruye; la propina va al validador. [P] ([fuente](https://ethereum.org/developers/docs/gas/), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo por cuenta; hace falta ETH para pagar el gas de cada operación [R]. Las redes de capa 2 pueden tener otras condiciones. [R] ([fuente](https://ethereum.org/developers/docs/gas/), 2026-12-27)
- **Staking u otro bloqueo:** Staking ≈ 44 M ETH (≈36 % del suministro). Salir exige pasar una cola que depende de la demanda. [S] ([fuente](https://ultrasound.money/), 2026-11-16)
- **Market makers:** Sin market maker del token con anuncio leído. [V] (sin enlace, 2026-12-27)

### Solana (SOL)

- **Emisión:** Sin tope. Suministro 639,9 M SOL, circulante 596,6 M SOL. [P] ([fuente](https://api.mainnet-beta.solana.com), 2026-12-27)
- **Inflación:** 3,50 % anual (época 1125), antes de descontar la quema. [P] ([fuente](https://api.mainnet-beta.solana.com), 2026-12-27)
- **Reservas y desbloqueos:** No circulante: 43,3 M SOL según el nodo (incluye cuentas bloqueadas; desglose y calendario sin leer). [P] ([fuente](https://api.mainnet-beta.solana.com), 2026-12-27)
- **Quema:** 50 % de la comisión base (5.000 lamports por firma) se destruye; la propina de prioridad va al validador. Visto en extracto de búsqueda de la documentación (la página respondió 429). [V] ([fuente](https://solana.com/docs/core/fees/fee-structure), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Depósito mínimo por cuenta («rent»): una cuenta de token (165 bytes) exige 0,000754 SOL. Recuperable al cerrar la cuenta [VERIFICAR]. [P] ([fuente](https://api.mainnet-beta.solana.com), 2026-12-27)
- **Staking u otro bloqueo:** Staking: 416,8 M SOL (65 % del suministro). Retirarlo exige un periodo de enfriamiento medido en épocas. [P] ([fuente](https://docs.anza.xyz/consensus/stake-delegation-and-rewards), 2026-12-27)
- **Market makers:** Los AMM propietarios operados por market makers movieron parte mayoritaria del volumen DEX a comienzos de 2026 (cifra de Syndica, parte interesada); no son anuncios con nombre por token. [S] ([fuente](https://blog.syndica.io/deep-dive-solana-defi-march-2026/), 2026-11-17)

### BNB Chain (BNB)

- **Emisión:** No se ha leído ningún mecanismo de emisión nueva. Máximo declarado por el agregador 200 M BNB; circulante 131,5 M BNB. [V] ([fuente](https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin), 2026-12-27)
- **Reservas y desbloqueos:** Tenencias de Binance y de la fundación: sin fuente leída. [V] (sin enlace, 2026-12-27)
- **Quema:** Dos quemas: parte de la comisión de gas en cada bloque (BEP-95) y una quema trimestral por fórmula según precio medio y bloques. La dirección «dEaD» de BSC tiene 18,15 M BNB (no es el total histórico quemado). [P] ([fuente](https://raw.githubusercontent.com/bnb-chain/BEPs/master/BEPs/BEP95.md), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo; gas en BNB [R]. [R] ([fuente](https://docs.bnbchain.org/bnb-smart-chain/introduction/), 2026-12-27)
- **Staking u otro bloqueo:** Staking delegado a validadores; cantidad bloqueada y plazo de salida sin leer. [V] ([fuente](https://docs.bnbchain.org/bnb-smart-chain/staking/overview/), 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### Avalanche (AVAX)

- **Emisión:** Tope 720 M AVAX; 360 M acuñados al inicio y el resto como recompensa a validadores. Suministro actual de la cadena P: 477,3 M AVAX (metodología distinta a la del agregador). [P] ([fuente](https://build.avax.network/docs/primary-network/avax-token), 2026-12-27)
- **Inflación:** La doc dice que seguirá siendo casi siempre inflacionario; tasa neta anual actual sin calcular. [V] ([fuente](https://build.avax.network/docs/primary-network/avax-token), 2026-12-27)
- **Reservas y desbloqueos:** Desbloqueos y tenencias de la fundación: sin leer. [V] (sin enlace, 2026-12-27)
- **Quema:** Las comisiones se destruyen. [P] ([fuente](https://build.avax.network/docs/primary-network/avax-token), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo en la C-Chain; gas en AVAX [R]. Las L1 propias pueden usar otro token de gas. [R] ([fuente](https://build.avax.network/docs/primary-network/avax-token), 2026-12-27)
- **Staking u otro bloqueo:** En staking: 219,1 M AVAX, bloqueados por el plazo elegido (de 48 h a 1 año), sin recorte («slashing»). [P] ([fuente](https://build.avax.network/docs/primary-network/avax-token), 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### Polygon (POL)

- **Emisión:** Sin tope fijo: 10.000 M iniciales y emisión anual efectiva del 2 % desde junio de 2025 (1 % validadores, 1 % tesorería), modificable por gobernanza. Contrato en Ethereum: 10.775 M POL. [P] ([fuente](https://docs.polygon.technology/pos/concepts/tokens/pol/), 2026-12-27)
- **Reservas y desbloqueos:** Tesorería comunitaria alimentada por la emisión; saldo sin leer. [V] (sin enlace, 2026-12-27)
- **Quema:** La comisión base se destruye (EIP-1559). [V] ([fuente](https://docs.polygon.technology/pos/concepts/tokens/pol/), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo; gas en POL [R]. [R] (sin enlace, 2026-12-27)
- **Staking u otro bloqueo:** Staking en validadores; cantidad y plazo de salida sin leer. [V] (sin enlace, 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### Canton (CC)

- **Emisión:** Canton Coin se acuña por rondas como recompensa a validadores, super validadores y aplicaciones, y se destruye al comprar tráfico (modelo quema-acuñación). Sin tope en el agregador; cifras de emisión anual no publicadas en lo leído. [V] ([fuente](https://docs.canton.network/overview/understand/canton-coin), 2026-12-27)
- **Reservas y desbloqueos:** Reparto y desbloqueos: sin leer. El agregador da circulante = total. [V] (sin enlace, 2026-12-27)
- **Quema:** Para operar en el sincronizador global se convierte CC en créditos de tráfico no transferibles; precio fijado en dólares por voto de los super validadores; hay una franja gratuita que se recarga. Cantidad total quemada: el Scan oficial deniega el acceso (16 y 18-nov). [P] ([fuente](https://docs.canton.network/overview/understand/canton-coin), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin reserva por cuenta documentada en lo leído; lo que se precisa son créditos de tráfico. [V] ([fuente](https://docs.canton.network/overview/understand/canton-coin), 2026-12-27)
- **Staking u otro bloqueo:** Bloqueos exigidos a validadores: sin leer. [V] (sin enlace, 2026-12-27)
- **Market makers:** Sin anuncio localizado (una búsqueda, 27-dic). [V] (sin enlace, 2026-12-27)

### Chainlink (LINK)

- **Emisión:** Contrato ERC-20 con 1.000 M LINK de suministro total. [P] ([fuente](https://ethereum-rpc.publicnode.com), 2026-12-27)
- **Reservas y desbloqueos:** Fuera de circulación según el agregador: ≈221,9 M LINK (cálculo propio); titularidad y calendario sin leer. [V] ([fuente](https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=chainlink), 2026-12-27)
- **Quema:** No consta quema. [V] (sin enlace, 2026-12-27)
- **Reserva o coste por cuenta/objeto:** No es una cadena: no hay reserva por cuenta. Usar CCIP permite pagar en LINK o en otros activos con recargo (ejemplo de la tabla: 0,45 $ en LINK frente a 0,50 $ en otro activo). [P] ([fuente](https://docs.chain.link/ccip/billing), 2026-12-27)
- **Staking u otro bloqueo:** Staking v0.2: las recompensas bloqueadas maduran en 90 días; retirar reinicia el plazo. Reserva de LINK: 6,68 M LINK al 15-nov-2026 (metrics.chain.link/reserve). [P] ([fuente](https://chain.link/economics/staking), 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### Ondo (ONDO)

- **Emisión:** Suministro inicial 10.000 M ONDO, sin inflación programada. [P] ([fuente](https://docs.ondo.foundation/ondo-token), 2026-12-27)
- **Reservas y desbloqueos:** Circulan ≈4.869 M ONDO de 10.000 M. Próximo desbloqueo en torno al 17-18 de enero de 2027: entre ≈1.710 M y ≈1.940 M ONDO según el rastreador (no coinciden). [V] ([fuente](https://defillama.com/unlocks/ondo-finance), 2026-12-27)
- **Quema:** No consta quema. [V] (sin enlace, 2026-12-27)
- **Reserva o coste por cuenta/objeto:** No es una cadena: no hay reserva por cuenta. Los productos (USDY) se emiten y reembolsan sin exigir ONDO. [R] ([fuente](https://docs.ondo.finance/general-access-products/usdy/basics), 2026-12-27)
- **Staking u otro bloqueo:** Token de gobernanza; bloqueo obligatorio: no consta. [V] ([fuente](https://docs.ondo.foundation/ondo-token), 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### Algorand (ALGO)

- **Emisión:** Tope 10.000 M ALGO. El nodo da un total de 9.846 M ALGO. [P] ([fuente](https://algorand.co/algo-dynamics), 2026-12-27)
- **Reservas y desbloqueos:** Parte no distribuida y calendario: sin leer (circulante según agregador ≈9.088 M ALGO). [V] ([fuente](https://algorand.co/algo-dynamics), 2026-12-27)
- **Quema:** Destino de las comisiones (no consta que se destruyan). [V] (sin enlace, 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Saldo mínimo 0,1 ALGO por cuenta y 0,1 ALGO más por cada activo aceptado (opt-in) o creado. Comisión mínima 0,001 ALGO. [P] ([fuente](https://dev.algorand.co/concepts/protocol/protocol-parameters/), 2026-12-27)
- **Staking u otro bloqueo:** Participación en consenso en línea: 1.863 M ALGO (19 %). Si queda bloqueada: sin leer. [P] ([fuente](https://mainnet-api.algonode.cloud/v2/ledger/supply), 2026-12-27)
- **Market makers:** XBTO anunciado como market maker de Algorand (parte interesada; fecha de la nota no leída). [P] ([fuente](https://www.xbto.com/resources/xbto-selected-as-market-maker-for-algorand-strengthening-liquidity-for-leading-layer-1-blockchain), 2026-12-27)

### XDC (XDC)

- **Emisión:** Sin tope según el agregador (total ≈38.115 M XDC, circulante ≈22.570 M XDC). Tasa de emisión sin leer. [V] ([fuente](https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=xdce-crowd-sale), 2026-12-27)
- **Reservas y desbloqueos:** No circulante ≈15.545 M XDC (cálculo propio con el agregador); titularidad y desbloqueos sin leer. [R] ([fuente](https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=xdce-crowd-sale), 2026-12-27)
- **Quema:** Sin leer. [V] (sin enlace, 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo documentado en lo leído; gas en XDC [R]. [R] (sin enlace, 2026-12-27)
- **Staking u otro bloqueo:** Ser masternode exige 10 M XDC bloqueados (visto en extracto de búsqueda de la documentación y de xinfin.org, no en la página leída). [V] ([fuente](https://docs.xdc.network/xdcchain/rewards/), 2026-12-27)
- **Market makers:** Sin anuncio localizado (una búsqueda, 27-dic). [V] (sin enlace, 2026-12-27)

### Quant (QNT)

- **Emisión:** Suministro declarado 14,61 M QNT, sin emisión. Aviso: el contrato ERC-20 devuelve totalSupply de 45,47 M QNT; la diferencia no está explicada con fuente primaria. [V] ([fuente](https://ethereum-rpc.publicnode.com), 2026-12-27)
- **Reservas y desbloqueos:** Fuentes secundarias no coinciden sobre el circulante (12,07 a 14,56 M QNT). [V] ([fuente](https://phemex.com/academy/what-is-quant-qnt), 2026-12-27)
- **Quema:** Sin quema recurrente conocida (una quema en 2018, según ficha de Blockworks). [V] (sin enlace, 2026-12-27)
- **Reserva o coste por cuenta/objeto:** No es una cadena: no hay reserva por cuenta. [R] (sin enlace, 2026-12-27)
- **Staking u otro bloqueo:** Fuentes secundarias: las licencias de Overledger se pagan en QNT o en dinero y se bloquea QNT durante el contrato; no hay cifra ni documento primario. [V] ([fuente](https://www.capmad.com/post/qnt-a-100-overledger-licence-on-a-token-capped-at-1488-million-units), 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### IOTA (IOTA)

- **Emisión:** Sin tope. Suministro 5.060 M IOTA. Se acuñan 767.000 IOTA por época para validadores. [P] ([fuente](https://docs.iota.org/about-iota/tokenomics/proof-of-stake), 2026-12-27)
- **Inflación:** ≈5,5 % bruto al año si la época dura un día (cálculo propio), antes de descontar la quema. [R] ([fuente](https://docs.iota.org/about-iota/tokenomics/proof-of-stake), 2026-12-27)
- **Reservas y desbloqueos:** Desbloqueos de fundación y asignaciones: sin leer. [V] (sin enlace, 2026-12-27)
- **Quema:** Parte de la comisión de cómputo se destruye. [P] ([fuente](https://docs.iota.org/about-iota/tokenomics/), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Depósito de almacenamiento por cada objeto creado, recuperable al borrarlo. [P] ([fuente](https://docs.iota.org/about-iota/tokenomics/), 2026-12-27)
- **Staking u otro bloqueo:** En staking: 2.442 M IOTA (48 %). Plazo de salida sin leer. [P] ([fuente](https://api.mainnet.iota.cafe), 2026-12-27)
- **Market makers:** Sin anuncio leído. [V] (sin enlace, 2026-12-27)

### Plume (PLUME)

- **Emisión:** Suministro total 10.000 M PLUME; 20 % circulante al lanzamiento; 59 % comunidad y fundación. [P] ([fuente](https://docs.plume.org/plume/tokens/plume-usdplume.md), 2026-12-27)
- **Reservas y desbloqueos:** Circulante ≈7.242 M PLUME según agregador; calendario de desbloqueos sin leer. [V] ([fuente](https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=plume), 2026-12-27)
- **Quema:** No consta quema. [V] ([fuente](https://docs.plume.org/plume/tokens/plume-usdplume.md), 2026-12-27)
- **Reserva o coste por cuenta/objeto:** Sin saldo mínimo documentado; gas en PLUME. [R] ([fuente](https://docs.plume.org/plume/tokens/plume-usdplume.md), 2026-12-27)
- **Staking u otro bloqueo:** Staking; cantidad y plazo sin leer. [V] (sin enlace, 2026-12-27)
- **Market makers:** Sin anuncio localizado (una búsqueda, 27-dic). [V] (sin enlace, 2026-12-27)

## 4. Cambiar una moneda por otra: lo que dice el protocolo y lo que se usa

### XRP Ledger: DEX dentro del protocolo (libro y AMM)

- **Consume o exige:** Comisión destruida (0,00001 XRP de referencia); cuenta con reserva de 1 XRP; 0,2 XRP por línea de confianza y por oferta abierta. Cada moneda se recibe solo si hay línea de confianza. [P] ([fuente](https://xrpl.org/docs/concepts/accounts/reserves), 2026-12-27)
- **¿Token como puente?:** No es obligatorio. Con auto-bridging una oferta entre dos tokens usa XRP de intermediario cuando sale más barato que el cruce directo; los pagos entre divisas pueden seguir otras rutas. [P] ([fuente](https://xrpl.org/docs/concepts/tokens/decentralized-exchange/autobridging), 2026-12-27)
- **Fondos retenidos:** Colocar una oferta no bloquea los fondos que ofrece (puede quedar sin saldo y no ejecutarse). Lo retenido es la reserva de 0,2 XRP. Los depósitos en un AMM sí quedan en el fondo. [P] ([fuente](https://xrpl.org/docs/concepts/tokens/decentralized-exchange/offers), 2026-12-27)
- **Tiempo:** ≈4,1 s hasta que es definitivo (medida puntual del 26-dic); el pago entre divisas es atómico (todo o nada). [P] (explorador/comparativa-liquidacion.json, 2026-12-26)
- **Qué puede impedirlo:** El emisor de la moneda puede congelar una línea o todas, o exigir autorización; sin liquidez en el libro o en la ruta el pago falla. [P] ([fuente](https://xrpl.org/docs/concepts/tokens/fungible-tokens/freezes), 2026-12-27)
- **Uso real:** Libro XRP/RLUSD el 26-dic: diferencial 0,045 %; a ±1 % hay 0,135 M$ de compra y 0,049 M$ de venta (sin AMM). Stablecoins en la red ≈768 M$. Volumen liquidado usando XRP como puente: no se publica. [P] ([fuente](https://s1.ripple.com:51234), 2026-12-26)

### Stellar: DEX dentro del protocolo (libro y fondos de liquidez)

- **Consume o exige:** Comisión en XLM a la bolsa de comisiones; saldo mínimo 1 XLM + 0,5 XLM por línea de confianza u oferta. [P] ([fuente](https://developers.stellar.org/docs/learn/fundamentals/lumens), 2026-12-27)
- **¿Token como puente?:** No es obligatorio: el «path payment» busca ruta por ofertas y fondos, con varios saltos; XLM es un salto posible entre otros. [P] ([fuente](https://developers.stellar.org/docs/build/guides/transactions/path-payments), 2026-12-27)
- **Fondos retenidos:** Una oferta abierta genera un «pasivo de venta»: ese importe sigue en la cuenta pero no puede gastarse en otra cosa mientras la oferta exista. [P] ([fuente](https://developers.stellar.org/docs/learn/fundamentals/stellar-data-structures/accounts), 2026-12-27)
- **Tiempo:** ≈5,0 s hasta que es definitivo (medida puntual del 26-dic); el path payment es una sola operación. [P] (explorador/comparativa-liquidacion.json, 2026-12-26)
- **Qué puede impedirlo:** El emisor puede exigir autorización, revocarla (congela y cancela ofertas) o recuperar el activo (clawback) si activó esas marcas; sin ruta con liquidez el pago falla. [P] ([fuente](https://developers.stellar.org/docs/tokens/control-asset-access), 2026-12-27)
- **Uso real:** Libro XLM/USDC el 26-dic: diferencial 0,053 %; a ±1 % hay 0,009 M$ de compra y 0,084 M$ de venta (sin fondos). Stablecoins en la red ≈619 M$. Cuánto pasa por XLM como salto: sin dato. [P] ([fuente](https://horizon.stellar.org), 2026-12-26)

### Hedera: DEX por contratos (p. ej. SaucerSwap) sobre tokens nativos HTS

- **Consume o exige:** Tarifas en HBAR fijadas en dólares; asociar cada token (0,05 $) y autorizar el gasto (0,05 $); gas del contrato. [P] ([fuente](https://docs.hedera.com/hedera/networks/mainnet/fees), 2026-12-27)
- **¿Token como puente?:** No obligatorio; los contratos usan HBAR envuelto (WHBAR) donde piden token. [S] ([fuente](https://docs.saucerswap.finance/), 2026-11-16)
- **Fondos retenidos:** Cambio directo en AMM: atómico, nada queda retenido después. Quien aporta liquidez deja sus fondos en el contrato hasta retirarlos. Las órdenes límite dependen del contrato concreto: algunas custodian los fondos [VERIFICAR por protocolo]. [R] ([fuente](https://docs.uniswap.org/contracts/v4/guides/swap-routing), 2026-12-27)
- **Tiempo:** ≈2,1 s hasta que es definitivo (medida puntual del 26-dic). [P] (explorador/comparativa-liquidacion.json, 2026-12-26)
- **Qué puede impedirlo:** El emisor de un token HTS puede tener claves de congelación o KYC [VERIFICAR por token]; falta de liquidez. [V] (sin enlace, 2026-12-27)
- **Uso real:** Volumen DEX de la red en 30 días: 43 M$ (todos los pares). Parte que usa el token como salto: sin dato. [S] ([fuente](https://api.llama.fi/overview/dexs/), 2026-12-26)

### Solana: DEX por programas

- **Consume o exige:** Comisión en SOL y depósito mínimo por cada cuenta de token que reciba la moneda (≈0,000754 SOL). [P] ([fuente](https://api.mainnet-beta.solana.com), 2026-12-27)
- **¿Token como puente?:** No lo exige el protocolo; depende de los fondos y programas de cada par. [R] (sin enlace, 2026-12-27)
- **Fondos retenidos:** Cambio atómico; la liquidez aportada queda en el programa hasta retirarla; órdenes límite según el programa. [R] (sin enlace, 2026-12-27)
- **Tiempo:** Bajo Alpenglow, «confirmado» y «finalizado» equivalen; sin medida propia. [P] ([fuente](https://docs.anza.xyz/consensus/commitments), 2026-12-27)
- **Qué puede impedirlo:** El emisor puede congelar cuentas de token si conserva esa facultad; falta de liquidez revierte la operación. [R] (sin enlace, 2026-12-27)
- **Uso real:** Volumen DEX de la red en 30 días: 36.105 M$ (todos los pares). Parte que usa el token como salto: sin dato. [S] ([fuente](https://api.llama.fi/overview/dexs/), 2026-12-26)

### Algorand: DEX por contratos sobre activos nativos (ASA)

- **Consume o exige:** 0,001 ALGO mínimo por transacción; saldo mínimo 0,1 ALGO + 0,1 ALGO por cada activo aceptado. [P] ([fuente](https://dev.algorand.co/concepts/protocol/protocol-parameters/), 2026-12-27)
- **¿Token como puente?:** No lo exige el protocolo; grupos atómicos de hasta 16 transacciones permiten encadenar pares. [R] ([fuente](https://dev.algorand.co/concepts/protocol/protocol-parameters/), 2026-12-27)
- **Fondos retenidos:** Cambio directo en AMM: atómico, nada queda retenido después. Quien aporta liquidez deja sus fondos en el contrato hasta retirarlos. Las órdenes límite dependen del contrato concreto: algunas custodian los fondos [VERIFICAR por protocolo]. [R] ([fuente](https://docs.uniswap.org/contracts/v4/guides/swap-routing), 2026-12-27)
- **Tiempo:** ≈2,8 s hasta que es definitivo (medida puntual del 26-dic). [P] (explorador/comparativa-liquidacion.json, 2026-12-26)
- **Qué puede impedirlo:** El activo puede congelarse o venir congelado por defecto si tiene dirección de congelación. [P] ([fuente](https://dev.algorand.co/concepts/assets/overview/), 2026-12-27)
- **Uso real:** Volumen DEX de la red en 30 días: 29 M$ (todos los pares). Parte que usa el token como salto: sin dato. [S] ([fuente](https://api.llama.fi/overview/dexs/), 2026-12-26)

### IOTA: DEX por contratos (Move)

- **Consume o exige:** Gas en IOTA y depósito de almacenamiento recuperable. [P] ([fuente](https://docs.iota.org/about-iota/tokenomics/), 2026-12-27)
- **¿Token como puente?:** No lo exige el protocolo. [R] (sin enlace, 2026-12-27)
- **Fondos retenidos:** Según contrato [VERIFICAR]. [V] (sin enlace, 2026-12-27)
- **Tiempo:** Sin medida propia. [V] (sin enlace, 2026-12-27)
- **Qué puede impedirlo:** Falta de liquidez; controles del emisor según el contrato. [R] (sin enlace, 2026-12-27)
- **Uso real:** Volumen DEX: sin dato en el agregador. [V] (sin enlace, 2026-12-27)

### Canton: Sin DEX público; intercambios entre partes mediante aplicaciones (entrega contra pago)

- **Consume o exige:** Créditos de tráfico comprados quemando Canton Coin (o franja gratuita). [P] ([fuente](https://docs.canton.network/overview/understand/canton-coin), 2026-12-27)
- **¿Token como puente?:** Canton Coin paga el tráfico; no hace de moneda puente en el intercambio [R]. [R] ([fuente](https://docs.canton.network/overview/understand/canton-coin), 2026-12-27)
- **Fondos retenidos:** Depende de la aplicación [VERIFICAR]. [V] (sin enlace, 2026-12-27)
- **Tiempo:** Sin medida ni acceso público [VERIFICAR]. [V] (sin enlace, 2026-12-27)
- **Qué puede impedirlo:** Red con permisos por activo: el emisor decide quién puede tenerlo [R]. [R] (sin enlace, 2026-12-27)
- **Uso real:** Volumen público: sin dato. [V] (sin enlace, 2026-12-27)

### Redes EVM: Ethereum, BNB Chain, Avalanche, Polygon, Plume, XDC

Mecánica común [R]; cambia el token de gas y el volumen.

- **¿Token como puente?:** No lo exige el protocolo: el contrato puede tener pares directos entre dos tokens. Si la ruta pasa por el ETH envuelto depende de dónde haya liquidez. [R] ([fuente](https://docs.uniswap.org/contracts/v4/guides/swap-routing), 2026-12-27)
- **Fondos retenidos:** Cambio directo en AMM: atómico, nada queda retenido después. Quien aporta liquidez deja sus fondos en el contrato hasta retirarlos. Las órdenes límite dependen del contrato concreto: algunas custodian los fondos [VERIFICAR por protocolo]. [R] ([fuente](https://docs.uniswap.org/contracts/v4/guides/swap-routing), 2026-12-27)
- **Tiempo:** ≈1.092,0 s hasta que es definitivo (medida puntual del 26-dic); son unos 18 minutos, aunque el bloque que incluye la operación sale en unos 12 s. [P] (explorador/comparativa-liquidacion.json, 2026-12-26)
- **Qué puede impedirlo:** El contrato de la stablecoin o del token puede bloquear direcciones o pausar; sin fondo con liquidez suficiente el precio empeora o la operación se revierte. [R] (sin enlace, 2026-12-27)

| Red | Gas | Volumen DEX 30 días [S] |
|---|---|---|
| Ethereum | ETH | 44.431,5 M$ |
| BNB Chain | BNB | 22.975,1 M$ |
| Avalanche | AVAX | 1.331,9 M$ |
| Polygon | POL | 4.325,1 M$ |
| Plume | PLUME | 0,1 M$ |
| XDC | XDC | 16,6 M$ |

Fuente: DefiLlama, 26-dic-2026. Una cifra de volumen no mide cuánto pasa por el token de gas.

- **Chainlink:** No es una cadena: CCIP mueve mensajes y tokens entre redes; el cambio de moneda se hace en los DEX o bancos de cada red. Pago de CCIP en LINK u otro activo. [R] ([fuente](https://docs.chain.link/ccip/billing), 2026-12-27)
- **Ondo:** No es una cadena: sus tokens viven en Ethereum y otras redes; el cambio usa los DEX y reembolsos de esas redes, sin exigir ONDO. [R] (sin enlace, 2026-12-27)
- **Quant:** No es una cadena: Overledger conecta sistemas; no tiene DEX. Su modelo de licencias no es un requisito de las redes que conecta. [R] (sin enlace, 2026-12-27)

## 5. ¿Importa un bloqueo o una falta de oferta en un pago transfronterizo?

### Stablecoin A → stablecoin B en la misma red
- **Token de la red:** Para comisiones y reservas (XRPL, Stellar, Algorand, Solana, IOTA) o gas (EVM, Hedera); como moneda puente, no lo exige ningún protocolo de los revisados [R]. [R]
- **¿Puede importar la oferta?** Escasez para comisiones: poco probable con las cantidades actuales (milésimas de dólar), salvo que una app no patrocine comisiones ni reservas y el usuario no tenga el token. Lo que decide el cambio es la profundidad del par A/B. [R]

### CBDC o depósito tokenizado A → B
- **Token de la red:** Si la moneda se emite en una red pública, igual que arriba. En redes privadas o con permisos (incluidas las EVM privadas) no interviene el token público. [R]
- **¿Puede importar la oferta?** El freno habitual es el permiso del emisor (quién puede tener la moneda), no la oferta del token. No se ha leído ningún caso en producción que cambie dos CBDC en estas redes públicas [VERIFICAR]. [R]

### Fiat tokenizado de moneda con poco mercado
- **Token de la red:** Solo si la ruta más barata pasa por él (XRPL auto-bridging, rutas de Stellar o de un agregador EVM). [R]
- **¿Puede importar la oferta?** Aquí sí puede: si el par directo no existe, hace falta que haya en el momento compradores y vendedores de ambas monedas contra el intermediario (sea el token o una stablecoin). Cuenta la profundidad y la velocidad de rotación, no el suministro total. [R]

### Banco que mantiene inventario del token para pagar a demanda
- **Token de la red:** Solo si decide usarlo como puente. [R]
- **¿Puede importar la oferta?** A favor de que importe: un importe grande frente a la profundidad visible movería el precio de ejecución; staking, reservas y escrow reducen lo disponible. En contra: el mismo token puede usarse muchas veces al día, existen mercados fuera de la cadena y acuerdos OTC que los libros no muestran, y el banco puede usar una stablecoin. [R]

## 6. Contraste

**Argumentos de que el bloqueo importa:** reservas, escrow y staking reducen lo que está a la venta; la profundidad visible a ±2 % de la mayoría de los tokens es de cientos de miles de dólares por plaza, pequeña frente a un pago interbancario grande; una reserva por objeto escala con millones de cuentas.

**Argumentos de que importa poco:** las reservas son recuperables y pequeñas (en XRPL, un millón de cuentas con tres objetos cada una sumarían 1,6 M XRP [R]); un token puede rotar muchas veces al día; hay liquidez fuera de los libros (OTC) que no se ve; las stablecoins permiten evitar el token como puente; en redes privadas no interviene.

Ninguna de las dos cosas permite deducir un precio.

## 7. Pendiente [VERIFICAR]

- Saldo actual de SDF, calendario de HBAR no liberado y desbloqueos de SOL, AVAX, POL, CC, ALGO, XDC, IOTA y PLUME.
- Cifra quemada de Canton Coin (acceso al Scan denegado; no se ha rodeado).
- Quema y rent en la documentación de Solana (429); staking y salida en BNB, Polygon, IOTA, Plume.
- QNT: el contrato devuelve un totalSupply muy superior al declarado.
- ONDO: fecha y cantidad exactas del desbloqueo de enero de 2027.
- Profundidad en DEX por contrato (solo medida en XRPL y Stellar) y en día laborable.
