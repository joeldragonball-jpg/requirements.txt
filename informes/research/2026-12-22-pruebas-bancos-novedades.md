# Pruebas de bancos por red: novedades desde el 15-nov-2026 y verificaciones atrasadas (22-dic-2026)

Neutral: inventario con fuente, sin recomendación ni ranking. Un piloto no es adopción. Niveles: P = página de la entidad o de una parte, leída; S = prensa o página no abierta; [VERIFICAR] = sin confirmar.

## Inventario (`explorador/pruebas-bancos.json`): 10 filas nuevas

| Red | Entidad | Qué | Fecha | Nivel | Liquidación |
|---|---|---|---|---|---|
| Stellar | U.S. Bank | Pago transfronterizo piloto con USBDC entre sus propias entidades | 9-sep | P | sí |
| Ethereum | Qivalis (37 bancos europeos) | Empieza a emitir EURqi a socios seleccionados | 8-dic | P | no |
| Polygon | Cassa Depositi e Prestiti | Bono verde de 100 M€; efectivo por Pontes, fuera de la cadena | 9-dic | S | sí |
| Solana | EFG Bank | Piloto con nota estructurada y fondo monetario tokenizados | 11-dic | S | no consta |
| Solana | J.P. Morgan AM | MONY y JLTXX disponibles en Solana | 22-oct | S | no |
| Ethereum | BlackRock (Standard Chartered) | Fondo monetario en HKD tokenizado, ~100 M$ | 24-nov | S | no |
| Stellar | Franklin Templeton | Fondo en euros tokenizado [VERIFICAR cadena: solo un medio nombra Stellar] | 23-nov | S | no |
| Canton | HSBC (en HQLAx) | Primer préstamo de valores de HQLAx en Canton | 10-dic | S | sí |
| Canton | BNY (Nasdaq, Payward) | Plan para 2.º trimestre de 2027 | 10-dic | S | no |
| Canton | CCIL (India) | Intención; no se cuenta (contraparte central) | 10-dic | S | no |

U.S. Bank (9-sep) y J.P. Morgan en Solana (22-oct) son anteriores al 15-nov y faltaban.

Sin cadena pública, fuera del recuento: bono del ESM por Pontes sobre la plataforma D7 de Clearstream (2-nov) y el estudio Swiss Financial Ledger del SNB (24-nov).

## Recuento de liquidación (filas que cuentan)

| Red | P | S |
|---|---|---|
| XRPL | 1 | 1 |
| Stellar | 1 | 0 |
| Ethereum | 3 | 0 |
| Solana | 2 | 0 |

Cambio frente al 15-nov: Stellar pasa de 0 a 1 en P (piloto interno de U.S. Bank). El recuento mide lo que comunican las entidades y lo que se pudo leer, no volumen ni calidad.

No se halló en la búsqueda (no exhaustiva) ningún piloto bancario nuevo en XRPL fechado en nov-dic 2026, ni de banco central o depositaria en Hedera, Avalanche o Algorand.

## Verificaciones atrasadas (B4)

`eventos/verificados.json`: de 182 pendientes a 122. Se anotaron las 33 noticias de prensa sin revisar (la de prioridad alta incluida) y se cerraron 27 dudosas con fuente (FRED, OMIE, Farside, sec.gov, Horizon, XRPScan, DefiLlama). No se borró ninguna entrada. Ninguna de prioridad media superaba los 60 días.

- Otra sesión subió después CLARITY, la licencia de Ripple y DAC8 con veredicto y dejó de contar las desmentidas: a 22-dic quedan **101 pendientes**, todas dudosas.
- Sin confirmar entre las nuevas: el TVL de Blend (el histórico de DefiLlama no reproduce la cifra del 15-dic).
- No se evadió el aviso anti-bots de congress.gov.

## Pendiente de leer

Nota oficial de Franklin (la página no carga sin navegador); comunicados propios de CDP, EFG, HQLAx/HSBC, BNY/Nasdaq, BlackRock HKD y J.P. Morgan; piloto de VersaBank en Algorand (oct-2026, solo prensa, no añadido). DefiLlama muestra el 22-dic 713 M de EUR en EURCV frente a 168 M el 14-dic: salto sin explicar [VERIFICAR].

Actualización 22-dic (tarde): la serie de DefiLlama da 168,5 M€ el 14-dic y 665,9 M€ el 22-dic (CoinGecko: 668 M de tokens, 668 M€ o 715 M$). El salto está en Ethereum (141 → 639 M€ entre el 15 y el 21-dic); Stellar (15 M€) y XRPL (10 M€) no cambian. La causa sigue sin explicar [VERIFICAR]; los «713 M» no deben leerse como euros.
