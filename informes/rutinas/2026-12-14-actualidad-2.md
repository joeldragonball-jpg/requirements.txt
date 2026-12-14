# Segundo barrido de actualidad · 12 a 14-dic-2026

Cerrado el 14-dic hacia las 13:45 (hora de España). EE. UU. aún no había abierto y el 12 y 13 fueron fin de semana. Complementa `2026-12-14-actualidad.md`; no repite el G20.

Grados: **[P]** fuente primaria leída · **[S]** secundaria · **[VERIFICAR]** sin comprobar · **[ESPECULACIÓN]** predicción u opinión. Los posts de X se leyeron con la traducción automática de X (el informe de Ultra Stellar, con su texto largo en inglés).

**Lo principal:** pocas novedades. Lo nuevo y sólido es un estudio parlamentario en Reino Unido, un enlace de pagos en Hong Kong, un acuerdo exploratorio Corea–Japón y el informe completo del ataque a Aquarius.

## Hallazgos

1. **Reino Unido abre una investigación sobre stablecoins, tokenización y libra digital (14-dic)** [P]. La comisión del Tesoro de los Comunes pide aportaciones hasta el 25-ene-2027, 22:00. Pregunta, entre otras cosas, por los beneficios para el público, el papel de la libra en los pagos internacionales y los riesgos de la tokenización. La presidenta, Meg Hillier, dice que entran «con la mente abierta». Es una consulta, no una norma. https://committees.parliament.uk/committee/158/treasury-committee/news/219771/stablecoins-tokenisation-and-the-digital-pound-new-inquiry-on-digital-assets-in-financial-services-launches/

2. **Hong Kong: FPS × UnionPay QR, en marcha el 14-dic** [P, anunciado el 11]. Pago con QR desde la cuenta en más de 40 mercados y más de 100 millones de comercios, con nueve entidades al inicio. Enlaza dos redes existentes; el comunicado no menciona blockchain. La activación de hoy se anuncia como prevista; no la vi confirmada después. https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/12/20261211-3/

3. **Kbank (Corea) y SBI Holdings (Japón): memorando para explorar remesas con stablecoins (14-dic)** [S, Korea Times; no leí comunicado de las partes]. Estudiarán una estructura con JPYSC, stablecoin en yenes de SBI Shinsei Trust Bank. No hay servicio ni fecha. La nota no nombra ninguna cadena. Añade que Kbank también «busca cooperar» con Ripple en remesas: eso no convierte este acuerdo en uso de XRPL. https://www.koreatimes.co.kr/business/banking-finance/20261214/kbank-partners-with-japans-sbi-holdings-for-stablecoin-remittance

4. **Aquarius (DEX de Stellar): informe completo del ataque del 6-dic** [P, Ultra Stellar, 10-dic]. Mejora la ficha cargada como [S].
   - Vaciaron 6 pools con tokens de rendimiento de Ultra Token: unos 119.600 $. Unos 59.900 $ quedaron congelados (Ultra Token y NEAR) y faltan unos 59.700 $.
   - Las pérdidas fueron de Ultra Stellar, no de usuarios ni de otros proveedores de liquidez.
   - Causa: dos fallos de contrato combinados (Aquarius no validaba un importe máximo; los tokens de Ultra aceptaban transferencias negativas). No describe un fallo de la red Stellar ni de su contrato de activos nativo.
   - A fecha del informe seguían en pausa los puentes y transferencias de BTC, ETH, SOL y tokens de rendimiento de Ultra Token; su XRP no se vio afectado. Si ya se reactivó: [VERIFICAR].
   - https://x.com/ultrastellar/status/2131078621083419090 · Aquarius lo confirma el 11-dic (post visto en X).
   - Sesgo: lo escribe la parte afectada y responsable de uno de los dos fallos.

## Ya cargado: mejora de fuente
- **EFG Bank en Solana:** está en `datos.json`. Hay fuentes de las partes: Fireblocks (11-dic) https://x.com/FireblocksHQ/status/2131313086615208422 y Solana (13-dic) https://x.com/solana/status/2132019262202208347. Sigue siendo un piloto de dos operaciones.
- **Veto a la CBDC en la ley de Defensa** y **salidas de ETF de XRP de la semana al 11-dic:** ya estaban; sin cambios que haya verificado.

## Sin novedad en lo mirado (no prueba que no haya nada)
- **Ripple / XRPL:** en X solo un panel de Swell sobre criptografía poscuántica (XRPLF, 12-dic). El blog de XRPL sigue en la versión 3.5.0 (4-dic).
- **SDF:** nada posterior al hilo poscuántico del 10-11 dic (el Protocolo 30 con CAP-87 ya estaba anotado).
- **DTCC, JPM, BNY, Franklin Templeton, BlackRock, Ondo, Swift:** nada del 12-14 en las búsquedas en X y web.
- **SEC y CFTC:** sin notas posteriores al 11-dic y 7-dic respectivamente en sus páginas. **CLARITY:** sin movimiento localizado.
- **BCE, Fed, BoE, BIS:** nada sobre stablecoins o CBDC con fecha 12-14 en sus canales mirados. El Quarterly Review del BIS salió el 7-dic (fuera de ventana).
- El RSS de Swift dio 403, y los de Ripple y XRPL, 404; el de MAS no devolvió entradas.

## Qué cambia y qué no
Nada de esto da o quita un papel a XRP o XLM.

| Caso alcista [ESPECULACIÓN] | Caso bajista [ESPECULACIÓN] |
|---|---|
| Reino Unido y Corea–Japón siguen abriendo espacio a stablecoins y remesas sobre blockchain. | Son consulta y memorando; Hong Kong amplía pagos transfronterizos sin blockchain. |
| Aquarius respondió en horas y no hubo pérdidas de usuarios. | Un DEX y un emisor con fallos de contrato a la vez: el riesgo de código en DeFi es real. |
