# Fuentes propias y novedades de XRPL, Stellar y Solana (3 a 10-dic-2026)
[P] fuente propia leída o consultada hoy · [S] prensa, agregador o resumen de buscador · [VERIFICAR]. Sin recomendaciones. Fuentes a vigilar: [research/FUENTES-CADENAS.md](../../research/FUENTES-CADENAS.md). No repite los otros informes del 10-dic.

## Novedades (HECHOS)
- XRPL, 4-dic [S]: Axelar anuncia PAXG (oro de Paxos) en XRPL. Es una copia puenteada, no emisión de Paxos; sin cifra de saldo ni volumen. https://247wallst.com/investing/cryptocurrency/2026/12/07/gold-is-now-available-on-the-xrp-ledger-could-it-create-demand-for-xrp/
- XRPL, 8-dic: SODAX conecta 47 acciones tokenizadas para intercambio y mercados monetarios vía su API [P] https://www.sodax.com/news/sodax-brings-tokenized-stocks-to-xrp-ledger . Según prensa [S], son tokens de Robinhood Assets (Jersey) puenteados, sin derechos de accionista, vetados a EE. UU.; sin volumen. https://thecryptobasic.com/2026/12/09/apple-nvidia-and-tesla-stock-tokens-go-live-for-swaps-on-the-xrp-ledger/
- XRPL, 10-dic [P, s1.ripple.com `feature`]: ninguna enmienda con mayoría. Activas: AMM, PermissionedDEX, Credentials, Clawback, DeepFreeze, TokenEscrow. No activas: Sponsor (pagar comisiones/reservas por otro) y MPTokensV2 (negociar MPT en el DEX).
- Stellar [P]: sin anuncio de pagos o tokenización en blog ni prensa en la ventana (solo plan poscuántico, 4-dic). Protocolo 30; comisión base 100 stroops y reserva 0,5 XLM (ledger 65.923.131). https://stellar.org/blog · https://horizon.stellar.org/fee_stats
- Solana, 3-dic [S]: la Fundación fija el 31-mar-2027 como objetivo de protección poscuántica de activos. https://solana.com/news/solana-is-going-post-quantum (429 al leerla).
- Solana [P]: Agave v4.5.0 (8-dic) y Firedancer v26.11.3 (8-dic). Anza (3-dic): el v4.5 trae puertas nuevas aún inactivas; sin fecha por función; en trámite, bajar el depósito por cuenta (SIMD-0437). https://www.anza.xyz/blog/solana-mainnet-activation-update-agave-v4-5
- Solana, 1-dic (justo antes) [S]: DFlow anuncia API de acciones tokenizadas (emisor Backpack Securities; el token es un derecho sobre un vehículo, no la acción; fuera de EE. UU.; «próximamente»). Cita ~23.000 M$ negociados en 2026, sin fuente clara. https://www.theblock.co/news/web3/2026-12-01-moonpays-dflow-api-tokenized-stock-trading-solana-448231
- Solana, 9-dic [S][VERIFICAR]: BOXABL anuncia versión tokenizada de sus acciones (vía Sunrise), solo para no estadounidenses. Solo visto en resumen de buscador; la nota dio 403.
- Interoperabilidad y mensajería en Solana: no hallé hito nuevo de CCIP, Wormhole o LayerZero en la ventana (búsqueda limitada). Allfunds-Solana (4-dic) ya está recogido.
- Pagos transfronterizos: no hallé acuerdo nuevo con volumen en ninguna de las tres redes en la ventana.

## Uso medido: volumen DEX [S, DefiLlama, consulta 10-dic, 7 días móviles]
| Red | Últimos 7 días | 7 días anteriores | 30 días |
|---|---|---|---|
| XRPL | 56,3 M$ | 26,6 M$ | 211,6 M$ |
| Stellar | 50,6 M$ | 16,7 M$ | 140,5 M$ |
| Solana | 12.112 M$ | 7.386 M$ | 44.398 M$ |
- URL: https://api.llama.fi/overview/dexs/XRPL (igual para Stellar y Solana). Es negociación, no pagos ni remesas; causa del salto semanal no analizada. Incluye operativa que puede ser de bots [VERIFICAR].

## Idea 1: «solo dos redes tienen DEX en el protocolo». Falso tal cual
- XRPL: libro de órdenes desde 2012 y AMM, en el protocolo [P] https://xrpl.org/docs/concepts/tokens/decentralized-exchange
- Stellar: libro de órdenes y fondos de liquidez en el protocolo [P] https://developers.stellar.org/docs/learn/fundamentals/liquidity-on-stellar-sdex-liquidity-pools
- Hyperliquid: HyperCore guarda un libro por activo y el consenso lo trata [P] https://hyperliquid.gitbook.io/hyperliquid-docs/hypercore/order-book
- Injective: módulo `exchange` de la cadena, casado y liquidación en cadena [P] https://docs.injective.network/developers-native/injective/exchange
- dYdX Chain: parte del protocolo, pero las órdenes viven en memoria de los validadores, fuera del consenso [P] https://docs.dydx.xyz/concepts/architecture/overview
- Sui DeepBook: se llama «capa de liquidez nativa», pero es un paquete Move (contrato) [P] https://docs.sui.io/onchain-finance/deepbook
- Canton: en su documentación general no vi DEX de protocolo [VERIFICAR] https://docs.canton.network/ . Ethereum y Solana: DEX como contratos o programas.
- Formulación defendible [RAZONADO]: XRPL y Stellar están entre las pocas redes de uso general con libro de órdenes y AMM en el protocolo, y de las más antiguas. No son las únicas.
- Límites: los MPT de XRPL aún no se negocian en el DEX [P] https://xrpl.org/docs/concepts/tokens/fungible-tokens/multi-purpose-tokens ; los tokens de contrato puros de Stellar no usan el DEX clásico [RAZONADO].

## Idea 2: mover un activo tokenizado a otro país. Mismo libro: se envía el propio token
- El país no existe para el protocolo; no hay conversión a XRP/XLM si el receptor quiere el mismo activo (en XRPL pasa «a través» del emisor, sin que este firme) [P] https://xrpl.org/docs/concepts/tokens/fungible-tokens/trust-line-tokens
- Comisión: XRPL 10 drops (0,00001 XRP), se destruye [P] https://xrpl.org/docs/concepts/transactions/transaction-cost . Stellar 100 stroops (0,00001 XLM) por operación como mínimo; sube con congestión [P].
- Reserva XRPL: 1 XRP por cuenta y 0,2 por línea de confianza (las 2 primeras de una cuenta nueva pueden ir solo con la base) [P] https://xrpl.org/docs/concepts/accounts/reserves
- Reserva Stellar: mínimo 1 XLM más 0,5 por línea. Un tercero puede patrocinar reservas y pagar la comisión (fee-bump): el usuario puede no tocar XLM [P] https://developers.stellar.org/docs/build/guides/transactions/sponsored-reserves . En XRPL esto (Sponsor) no está activo.
- El receptor necesita línea de confianza; el emisor puede exigir autorización, congelar o recuperar si lo configuró [P] https://xrpl.org/docs/concepts/tokens/fungible-tokens/authorized-trust-lines · https://developers.stellar.org/docs/tokens/control-asset-access
- XRPL además: el emisor puede cobrar comisión de transferencia y el receptor puede bloquear ingresos (DepositAuth) [P] https://xrpl.org/docs/concepts/tokens/fungible-tokens/transfer-fees · https://xrpl.org/docs/concepts/accounts/depositauth
- Si recibe otra moneda: Stellar `path payment`, rutas de hasta 5 saltos, XLM opcional [P] https://developers.stellar.org/docs/build/guides/transactions/path-payments . XRPL: pago entre monedas por el DEX; usa XRP como puente solo si sale más barato. Matiz: la página de auto-bridging dice que en pagos no es por defecto (se logra por rutas) [P] https://xrpl.org/docs/concepts/tokens/decentralized-exchange/autobridging . Sin liquidez, falla.
- Legal (fuera del protocolo): poder enviar no da derecho a poseer. Mandan términos del emisor, KYC, sanciones y país del receptor (p. ej. acciones tokenizadas vetadas a EE. UU.).

## Entre dos cadenas distintas
- El token no «viaja». Vías: (a) emisor o su protocolo quema y emite (USDC con CCTP: Stellar y Solana figuran, XRPL no) [P] https://developers.circle.com/cctp/concepts/supported-chains-and-domains ; (b) puente de terceros que bloquea y emite una copia (PAXG y acciones en XRPL), que es otro activo, con otro emisor y otra línea de confianza; (c) redimir o vender y comprar en destino.
- No exige pasar por XRP/XLM como valor; sí pagar comisiones y reservas en la parte XRPL/Stellar (o que las pague un intermediario) [RAZONADO].
- En Solana: comisiones en SOL y el receptor necesita cuenta de token, que puede crear y pagar el remitente [P] https://www.solana-program.com/docs/associated-token-account

## A favor, en contra y sesgos
- A favor: más activos accesibles en XRPL (oro, acciones) y DEX de las tres redes con más volumen esta semana.
- En contra: lo nuevo son copias puenteadas sin volumen publicado; riesgo de puente y de emisor; sin pagos nuevos medidos; lending de XRPL sigue sin fecha.
- Sesgos: Axelar, SODAX, DFlow y BOXABL anuncian su propio producto; medios cripto mezclan «disponible» con «usado»; DefiLlama es un tercero.

## Sin verificar
- Nota primaria de Axelar sobre PAXG y dirección del emisor en XRPL (hay riesgo de tokens falsos): no la localicé.
- Osmosis u otras cadenas con AMM nativo: página no legible; no incluidas.
