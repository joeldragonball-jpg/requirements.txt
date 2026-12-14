# RLUSD y stablecoins en XRPL: ¿por qué bajan? (1-dic-2026)

Fuente de datos: DefiLlama, API pública `https://stablecoins.llama.fi/stablecoin/250` (RLUSD) y `/stablecoincharts/XRPL` (total XRPL), leídas el 1-dic-2026. Cifras en M$ (millones de dólares). Serie diaria con corte UTC; el dato del 1-dic es PARCIAL (día en curso).

## Conclusión corta
- HECHO: la bajada coincide con el patrón de quema de fin de mes del emisor en XRPL y la reposición a principios del mes siguiente. Ya ocurrió igual el 31-oct (-284 M$ en XRPL) y se recuperó el 3-nov (+141 M$).
- HECHO: RLUSD total entre cadenas NO se hundió: 2.687 M$ (7-nov) -> 2.807 M$ (30-nov) -> 2.730 M$ (1-dic), según la suma de cadenas de DefiLlama. Entre el 7-nov y el 1-dic el total casi no cambia (XRPL −263, Ethereum +305); del 30-nov al 1-dic, en cambio, sí es sobre todo oferta neta que desaparece (XRPL −108, Ethereum +31, total −77 M$). [corregido 14-dic] Las cifras anteriores (3.761 / 4.068 / 3.991) sumaban por error el punto de un año antes (1-dic-2025: 1.261 M$). Cotejado en cadena: `gateway_balances` de la cuenta emisora en XRPL (rMxCKbEDwqr76QuheSUMdEGf4B9xJ8m5De) y mints/burns del contrato de Ethereum (0x8292Bb45bf1Ee4d140127049757C2E0fF06317eD, Blockscout) dan lo mismo que DefiLlama.
- [RAZONADO] Es sobre todo gestión de oferta del emisor (quemar/acuñar entre cadenas) más una rotación gradual hacia Ethereum, no una fuga del producto. No es concluyente hasta ver si el 2-4-dic hay reposición.

## Serie diaria RLUSD (M$, DefiLlama)
| Fecha | XRPL | Ethereum | Total RLUSD (todas las cadenas) | Total stablecoins en XRPL |
|---|---|---|---|---|
| 18-oct | 1.029 | 1.403 | - | 1.108 |
| 30-oct | 992 | 1.617 | 2.609 | 1.070 |
| 31-oct | 707 | 1.710 | 2.417 | 786 |
| 3-nov | 852 | 1.694 | 2.547 | 930 |
| 7-nov | 885 | 1.787 | 2.687 | 963 |
| 12-nov | 874 | 1.812 | 2.701 | 952 |
| 13-nov | 819 | 1.855 | - | 896 |
| 14-nov | 764 | 2.001 | 2.781 | 841 |
| 17-nov | 717 | 2.045 | - | 793 |
| 20-nov | 746 | 2.063 | - | 824 |
| 24-nov | 756 | 2.044 | 2.816 | 833 |
| 28-nov | 734 | 2.072 | - | 813 |
| 30-nov | 729 | 2.062 | 2.807 | 809 |
| 1-dic (parcial) | 622 | 2.092 | 2.730 | 700 |

[corregido 14-dic] Columna «Total» recalculada con la API DefiLlama `stablecoin/250` (suma de todas las cadenas, leída el 14-dic). Cada fecha es el saldo a las 00:00 UTC de ese día.

Base (aprox. 16 M$) y otras (OP, Ink, Unichain, ~0) irrelevantes. Nota: la serie completa diaria (45 días) se obtuvo; arriba se muestran los puntos clave. Aviso: las cifras de total RLUSD que da DefiLlama y las que cita el encargo (624 M$ XRPL) coinciden con el 1-dic parcial.

Otras stablecoins en XRPL (DefiLlama, 1-dic): USDV 72,8 M$ (constante), EURCV ~10,9 M€, USDB 0,9 M$. Es decir, la caída de stablecoins en XRPL (963 -> 700 M$ = -263 M$) se explica casi entera por RLUSD (885 -> 622 M$ = -263 M$). El resto no se ha movido.

## Explicaciones evaluadas
1. Quemas de fin de mes del emisor [HECHO documentado]. Blockonomi (publicado 1-may-2026, https://blockonomi.com/rlusd-supply-drops-after-ripple-executes-120m-end-month-burn/) recoge que la cuenta emisora de RLUSD quemó cerca de fin de mes y reacuñó a principios del siguiente: 31-dic-2025 quema 58 M$ / mint 67,6 M$ el 2-ene; finales de enero quema 93,2 M$ / mint 102 M$; finales de febrero 88,7 M$ / mint 88,7 M$ el 2-mar; 31-mar 179 M$; 30-abr 119,25 M$ solo en XRPL (oferta XRPL a ~253 M$). El artículo no explica el motivo. Que el 31-oct y el 1-dic repitan el patrón es coherente [RAZONADO]; no he verificado la transacción concreta de hoy en el explorador (no consultado).
2. Movimiento entre cadenas por mint/burn, no puente [HECHO en un caso]. KuCoin News (20-may-2026, https://www.kucoin.com/news/flash/ripple-mints-200m-rlusd-on-xrpl-burns-100m-on-ethereum), citando el Ripple Stablecoin Tracker (@RL_Tracker) y Etherscan: acuñación de 200 M$ en XRPL y quema de 100 M$ en Ethereum el mismo día. Es decir, Ripple traslada oferta entre cadenas quemando en una y acuñando en otra. Mismo mecanismo posible ahora en sentido inverso (XRPL -> Ethereum): Ethereum +62 M$ del 7 al 12-nov, +145 M$ el 14-nov mientras XRPL -55 M$ [RAZONADO, no confirmado transacción a transacción].
3. Rotación a Ethereum. Hecho: Ethereum pasa de 1.787 a 2.092 M$ (+305 M$) del 7-nov al 1-dic, XRPL de 885 a 622 (-263 M$). El reparto XRPL pasó del 32,9 % al 22,8 % del total (cálculo propio: 885/2.687 y 622/2.730). [corregido 14-dic, DefiLlama] [RAZONADO] La demanda institucional y de DeFi parece concentrarse en Ethereum; la causa precisa no está en fuentes.
4. ETF: no encontré evidencia de relación con ETF de RLUSD. No respaldado.
5. Cambio de metodología de DefiLlama: no encontré aviso; la caída coincide fechas con el patrón de quemas y con Ethereum al alza, lo que apunta a movimiento real. No descartado al 100 % [VERIFICAR] (habría que mirar el changelog de DefiLlama).
6. Puentes a Solana: DefiLlama no lista RLUSD en Solana (cadenas: Ethereum, XRPL, Base, OP Mainnet, Ink, Unichain). No respaldado.
7. data.xrpl.org: el endpoint `/v1/iou/issuers` no devolvió datos útiles (solo el índice de la API). No se pudo contrastar con el libro mayor directamente.

## Qué observar
- Si entre el 2 y el 4-dic XRPL vuelve a ~700-850 M$, es el ciclo mensual (hipótesis 1) y la caída es ruido de gestión. Si no, es migración real a Ethereum.
- Verificar la quema del 30-nov/1-dic en el rastreador de la comunidad o en el explorador XRPL.

## Sesgos de las fuentes
KuCoin News/Blockonomi/BeInCrypto son medios cripto con interés en narrativa alcista; los datos on-chain subyacentes (Etherscan, DefiLlama) pesan más que los titulares. El rastreador @RL_Tracker es de la comunidad, no oficial. Fecha de lectura: 1-dic-2026.

```json
[
  {"tipo": "dato", "quien": "DefiLlama", "cuando": "2026-12-01", "texto": "RLUSD en XRPL cae a ~622 M$ (729 M$ el 30-nov, 885 M$ el 7-nov) mientras Ethereum sube a ~2.092 M$; el total RLUSD en todas las cadenas ~2.730 M$ (2.807 M$ el 30-nov): en ese día bajan 77 M$ netos; desde el 7-nov el total casi no cambia. [corregido 14-dic: antes decía 3.991 / 4.068; fuente DefiLlama stablecoin/250, cotejada en XRPL y Ethereum]", "nivel": "P", "capas": ["stablecoins", "cadenas"], "redes": ["XRPL", "Ethereum"], "tokens": ["RLUSD"], "fuente_n": 1, "fuente_url": "https://stablecoins.llama.fi/stablecoin/250", "nota": "Dato del 1-dic parcial; ver si hay reposición el 2-4-dic."},
  {"tipo": "patron", "quien": "Ripple (emisor RLUSD)", "cuando": "2026-05-01", "texto": "El emisor de RLUSD quema oferta en XRPL cerca de fin de mes y la reacuña a principios del siguiente (p. ej. 119,25 M$ quemados el 30-abr; oferta XRPL ~253 M$); el 31-oct-2026 DefiLlama muestra -284 M$ en XRPL y +141 M$ el 3-nov.", "nivel": "D", "capas": ["stablecoins"], "redes": ["XRPL"], "tokens": ["RLUSD"], "fuente_n": 2, "fuente_url": "https://blockonomi.com/rlusd-supply-drops-after-ripple-executes-120m-end-month-burn/", "nota": "El artículo no explica el motivo; relación con 31-oct y 1-dic es inferencia."},
  {"tipo": "dato", "quien": "Ripple Stablecoin Tracker / Etherscan vía KuCoin News", "cuando": "2026-05-20", "texto": "Ripple acuñó 200 M$ RLUSD en XRPL y quemó 100 M$ en Ethereum el mismo día: la oferta se traslada entre cadenas con mint/burn, no necesariamente con puente.", "nivel": "D", "capas": ["stablecoins", "cadenas"], "redes": ["XRPL", "Ethereum"], "tokens": ["RLUSD"], "fuente_n": 3, "fuente_url": "https://www.kucoin.com/news/flash/ripple-mints-200m-rlusd-on-xrpl-burns-100m-on-ethereum", "nota": "Fuente secundaria cripto; tracker comunitario."}
]
```
