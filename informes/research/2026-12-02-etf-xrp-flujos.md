# ETF spot de XRP (EE. UU.): flujos diarios 21-nov a 2-dic-2026

Fecha de la consulta: 2-dic-2026. Solo lectura, sin descargas.

## 1. Tabla (flujo neto en M$, patrimonio neto total en M$)

Fuente principal: panel SoSoValue (https://sosovalue.com/assets/etf/us-xrp-spot), leído con la extensión de Chrome (WebFetch daba 403). El panel muestra el patrimonio redondeado a 0,01 B$ (centésimas de miles de millones), salvo el 1-dic, donde se pueden sumar los cinco fondos por separado (389,58 + 305,52 + 227,04 + 102,53 + 49,41 = 1.074,08 M$).

| Fecha | Flujo neto M$ | Patrimonio M$ | Fuente | Nivel |
|---|---|---|---|---|
| 2026-11-20 (referencia, ya en nuestra serie) | -4,97 | 989,61 | SoSoValue | S |
| 2026-11-21 y 22 | sábado y domingo, no hay sesión | | | |
| 2026-11-23 | -2,49 | ~1.040 (1,04 B$) | SoSoValue; flujo coincide con PANews/TokenPost (-2,49, todo de XRPC) | D (flujo) / S (patrimonio) |
| 2026-11-24 | 0,00 | ~1.020 (1,02 B$) | SoSoValue; flujo 0 coincide con TokenPost y CoinGlass (vía buscador) | D (flujo) / S (patrimonio) |
| 2026-11-25 | 4,07 | ~1.040 (1,04 B$) | SoSoValue; flujo y patrimonio coinciden con BitcoinWorld (4,07 M$, 1,04 B$) | D |
| 2026-11-26 | sin dato: Acción de Gracias, mercado EE. UU. cerrado; SoSoValue no tiene fila | | | |
| 2026-11-27 | 5,40 | ~1.060 (1,06 B$) | SoSoValue; TradingView/CryptoBriefing cita 5,4 M$ y 1,06 B$ | D |
| 2026-11-30 | 2,25 | ~1.040 (1,04 B$) | SoSoValue; PANews: 2,2544 M$ (todo XRPC), 1,037 B$ | D (el patrimonio exacto, 1.037, viene de PANews) |
| 2026-12-01 | 0,00 | 1.074,08 (suma por fondo; el panel dice 1,07 B$) | SoSoValue; TokenPost: sin flujos, 1,07 B$ | D |
| 2026-12-02 | NO DISPONIBLE: la sesión no ha cerrado/publicado a la hora de la consulta | | | |

Notas:
- Comprobación de coherencia: suma de flujos 23-nov a 1-dic = -2,49 + 0 + 4,07 + 5,40 + 2,25 + 0 = 9,23 M$.
- El patrimonio con tres cifras significativas (por ejemplo 1.040) es un redondeo de 1,04 B$: la incertidumbre es de ±5 M$.
- Hay fila de 20-nov con 989,61 M$ y 23-nov con 1,04 B$: el salto (~+50 M$) se debe a precio de XRP (el flujo fue -2,49), no a entradas. Es el dato de SoSoValue, no lo he reconstruido.
- Desglose por fondo del 1-dic (patrimonio M$): XRP/Bitwise 389,58; XRPZ/Franklin 305,52; XRPC/Canary 227,04; TOXR/21Shares 102,53; GXRP/Grayscale 49,41.
- Desglose por fondo por día: solo conocido el de flujos puntuales por prensa (23-nov y 30-nov todo XRPC; 25-nov todo XRPZ y 27-nov todo Bitwise, según CoinGlass vía buscador, [VERIFICAR]).

## 2. Fuentes que bloquearon o no sirvieron

- SoSoValue por WebFetch: 403. Por Chrome: SÍ cargó con tabla completa.
- farside.co.uk/xrp: 403.
- CryptoRank (cryptorank.io/etf/xrp): 403.
- CoinGlass (coinglass.com/etf/xrp): WebFetch y Chrome devuelven página sin datos (se pintan por JavaScript; sin cifras). Un resumen del buscador atribuye a su tabla +4,40 (25-nov, XRPZ), +5,72 (27-nov) y +2,40 (30-nov), que NO coinciden con SoSoValue (4,07 / 5,40 / 2,25) y el propio buscador lo marcó como poco fiable: no usado.
- xrp-insights.com: da flujos en unidades de XRP y AUM de un conjunto distinto (708-755 M$, excluye GXRP): no comparable con SoSoValue, no usado.
- No probadas por prescindible: páginas de emisores (acciones en circulación/NAV), The Block data, Bitbo, etfdb.
- Aviso: varios resultados del buscador (PANews 21,81 M$ del 26-nov, Cointelegraph 29 días de entradas, 89,65 M$ del 1-dic) son de 2025, no de 2026. Ignorados.

## 3. Lo que no se puede reconstruir

- 2-dic-2026: sin dato (aún no publicado).
- 26-nov: no hubo sesión.
- Patrimonio de 23, 24, 25, 27 y 30-nov con precisión de millones: solo en B$ con dos decimales (excepto 30-nov, 1.037 por PANews). No interpolo.

## 4. JSON para volcar

```json
[
{"fecha":"2026-11-23","flujo_musd":-2.49,"patrimonio_musd":1040,"nivel":"S","fuente":"https://sosovalue.com/assets/etf/us-xrp-spot"},
{"fecha":"2026-11-24","flujo_musd":0,"patrimonio_musd":1020,"nivel":"S","fuente":"https://sosovalue.com/assets/etf/us-xrp-spot"},
{"fecha":"2026-11-25","flujo_musd":4.07,"patrimonio_musd":1040,"nivel":"S","fuente":"https://sosovalue.com/assets/etf/us-xrp-spot"},
{"fecha":"2026-11-27","flujo_musd":5.4,"patrimonio_musd":1060,"nivel":"S","fuente":"https://sosovalue.com/assets/etf/us-xrp-spot"},
{"fecha":"2026-11-30","flujo_musd":2.25,"patrimonio_musd":1037,"nivel":"S","fuente":"https://sosovalue.com/assets/etf/us-xrp-spot"},
{"fecha":"2026-12-01","flujo_musd":0,"patrimonio_musd":1074.08,"nivel":"S","fuente":"https://sosovalue.com/assets/etf/us-xrp-spot"}
]
```
