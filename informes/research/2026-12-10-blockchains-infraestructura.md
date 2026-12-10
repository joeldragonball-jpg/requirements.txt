# Blockchains como infraestructura: 3-10 dic 2026 (consulta 10-dic)
[P] fuente propia · [S] prensa o agregador · [VERIFICAR]. Las páginas se leyeron con un lector que resume: cotejar antes de citar literal. Sin recomendaciones. No repite XRPL/Stellar, DTCC/Swift/Chainlink ni Glamsterdam Hoodi (informes del 8 al 10-dic).

## HECHOS: protocolo, con fecha
- Canton, 8-dic: adelanta la firma poscuántica ML-DSA-65. DevNet 14-dic, TestNet 15-dic, MainNet 19-dic; soporte completo en julio-2027. Actualizar el software es obligatorio (el nodo que no lo haga se para); usar las claves nuevas no. Cita el aviso de la NSA. [P] https://canton.foundation/accelerating-canton-networks-post-quantum-roadmap-ml-dsa-activation-in-december-2026/
- Polygon, 7-dic: Bor v2.13.0 mueve la bifurcación Salvador del 10 al 14-dic (bloque 99.034.200, ~14:00 UTC). [P] https://github.com/0xPolygon/bor/releases
- Salvador instala un contrato en 5 direcciones bloqueadas: sus claves dejan de servir y cualquiera puede llamar a `sweep()`, que envía el POL a una dirección fijada en el código. [P] https://docs.polygon.technology/changelog (su calendario, 8-dic, está superado)
- Cuantía: ~70,49 M POL ligados a incidentes de finales de octubre (Binance ~46,63 M; Polymarket ~23,86 M). [S, solo resumen de buscador] [VERIFICAR] https://cryptobriefing.com/polygon-hard-fork-recover-stolen-pol/
- Ethereum, 8-dic: la Fundación declara la seguridad poscuántica y post-IA su prioridad absoluta; objetivo Hegotá en red principal en 1T-2027. [P] https://blog.ethereum.org/2026/12/08/pqai-2
- Ethereum, 9-dic: «Ethereum Kernel», mapa de funciones críticas y su coste; primera revisión 2T-2027. [P] https://blog.ethereum.org/2026/12/09/introducing-kernel
- Hedera: sin incidencias del 2 al 10-dic en su página de estado; mantenimiento de un nodo el 16-dic. [P] https://status.hedera.com/

## HECHOS: adopción institucional
- Lloyds, 7-dic: cartera para depósitos tokenizados y fondos monetarios tokenizados sobre una cadena pública con privacidad que no nombra (antes usó Canton). Grupo reducido de clientes; ampliación en 2027. [S] https://ffnews.com/news/lloyds-becomes-first-uk-bank-to-launch-a-private-digital-asset-wallet-on-public--d299083a
- Allfunds y Solana Foundation, 4-dic: admiten 29 fondos de 22 gestoras en Project Harmonia; segunda ronda en 1T-2027. Admitido no significa emitido ni con dinero dentro. [S] https://ffnews.com/news/allfunds-blockchain-announces-first-funds-admitted-to-project-harmonia-2f72594e
- OpenZeppelin (S&P Global) y Bitmine, 7-dic: harán herramientas abiertas para depósitos y fondos monetarios tokenizados en Ethereum o sus L2. Sin fecha, importe ni cliente. [P] https://press.spglobal.com/2026-12-07-OpenZeppelin,-now-a-part-of-S-P-Global,-and-Bitmine-to-launch-open-source-solutions-for-tokenized-deposits-and-funds-on-Ethereum
- Tron, Avalanche, Arc, Tempo, Chainlink: no hallé hito institucional nuevo y fechado que supere lo ya recogido (búsqueda limitada, no prueba de ausencia).

## DATOS on-chain
Stablecoins en M$, 3-dic → 10-dic (dato del día sin cerrar) [S] https://stablecoins.llama.fi/stablecoincharts/all
| Red | 3-dic | 10-dic | Red | 3-dic | 10-dic |
|---|---|---|---|---|---|
| Total | 282.046 M$ | 282.542 M$ | Arc | 1.729 M$ | 1.928 M$ |
| Ethereum | 128.905 M$ | 129.852 M$ | Tempo | 1.056 M$ | 1.095 M$ |
| Tron | 93.277 M$ | 92.693 M$ | Avalanche | 967 M$ | 1.044 M$ |
| Solana | 12.799 M$ | 13.717 M$ | XRPL | 876 M$ | 912 M$ |
| Base | 4.742 M$ | 4.874 M$ | Stellar | 486 M$ | 518 M$ |
| Arbitrum | 3.809 M$ | 3.587 M$ | Polygon | 3.349 M$ | 3.246 M$ |
- Total frente al 10-nov (290.898 M$): -2,9 %.
- TVL DeFi 3→10-dic: Ethereum 36.107→32.302 M$; Base 4.612→3.745 M$; Solana 4.665→4.183 M$; Tron 4.238→3.810 M$. Se mide en dólares: mezcla precio y salidas. [S] https://api.llama.fi/v2/historicalChainTvl/Base
- RWA.xyz a 10-dic, distribuido / representado, M$: Ethereum 14.690 / 105; BNB 6.593 / sin dato; Solana 6.213 / 126; Stellar 4.871 / 77; XRPL 3.212 / 3.835; Avalanche 1.325 / 11.403; Canton 1 / 408.528; Hedera 57 / 69. [S] https://app.rwa.xyz/networks
- Frente al 27-nov: Solana distribuido 5.117→6.213 M$; XRPL representado 2.978→3.835 M$. Causa no vista (emisión, precio o reclasificación) [VERIFICAR].
- Incoherencia interna: `explorador/cadenas-onchain.json` cita 643 M$ distribuidos en XRPL (14-nov), frente a 3.008 M$ del 19-nov. Revisar.

## Incidentes (aplicaciones, no caídas de red)
- DefiLlama [S] https://api.llama.fi/hacks: Bebop 5,3 M$ (5-dic); Dory 2,3 M$ y Hegic 1,9 M$ en Arbitrum (6-dic); MSTFinance 2,6 M$ en BSC (7-dic); IOTA EVM (6-dic, sin cuantía). Preliminares.
- No hallé parada de red principal en Ethereum, Solana, Tron, Polygon o Hedera; el historial de Solana no se pudo leer [VERIFICAR].

## Contexto económico (solo lo que afecta)
- Fed, 9-dic: sube a 4,00-4,25 % y apunta dos subidas en 2027; el 10-dic Asia sube (Kospi ~+2 %, lectura de madrugada). [S] https://fxstreet.com/news/asian-stock-markets-capitalize-on-broadcoms-upgraded-guidance-ignore-hawkish-fed-policy-202612100404
- BoJ, 17-18 dic: los 70 economistas encuestados por Reuters (1-9 dic) esperan subida a 1,50 %. [S] https://www.fxstreet.com/news/japanese-yen-gains-as-reuters-poll-indicates-december-boj-rate-hike-further-tightening-202612100103
- Cambia poco la lectura de infraestructura; sí pesa sobre precios y por tanto sobre el TVL en dólares.

## OPINIONES Y LECTURA
- La criptografía poscuántica pasa de hoja de ruta a calendario (Canton, Ethereum; Stellar ya la tiene en contratos). Lectura propia.
- Salvador muestra que una red pública puede reasignar fondos por bifurcación: útil para víctimas, y a la vez precedente de intervención. [ESPECULACIÓN] sobre cómo lo valorarán instituciones.

## A FAVOR Y EN CONTRA
- A favor: un banco abre servicio a clientes; stablecoins estables en la semana pese a la caída del TVL; fechas poscuánticas concretas.
- En contra: Harmonia y OpenZeppelin son admisión o intención sin volumen; Lloyds es piloto restringido de facto; TVL a la baja; actualizaciones aceleradas añaden riesgo operativo.

## SESGOS
- Fundaciones, bancos y proveedores comunican su propio producto. Bitmine tiene interés directo en ETH; Canton Strategic Holdings (cotizada, no afiliada a Digital Asset según medios) aplaude la actualización.
- DefiLlama y RWA.xyz son terceros sin auditoría; «representado» no es dinero que circule en la cadena.

## SIN VERIFICAR
- Fecha de Glamsterdam en red principal (26-ene-2027 provisional, solo prensa).
- Cadena exacta de Lloyds; cuantías finales de Polygon y confirmación de las carteras de destino.
- Plan poscuántico de Tron «antes de fin de año» (Justin Sun, 27-ago): sin novedad vista.
