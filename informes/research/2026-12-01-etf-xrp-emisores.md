# ETF spot de XRP y XLM: emisores y SEC (1-dic-2026)

Nivel: [P] fuente primaria (emisor o SEC; el emisor es parte interesada), [D] dato derivado, [S] secundaria, [VERIFICAR] no contrastado. Sin recomendaciones. Lectura del 1-dic-2026 con WebFetch/WebSearch; Grayscale devolvió 429 (no se evadió) y Canary un error TLS; la página de Franklin no cargó (solo "Loading"). Esos tres usan el último dato ya en el repo (explorador/etf-flujos.json, lecturas del 17-25 nov y 10-Q).

## 1. Ya cubierto en el repo (no duplicado)
- Bitwise a 24-nov (368,17 M$), 21shares, Franklin, Canary, GXLM y GXRP: explorador/etf-flujos.json. REX-Osprey XRPR en el 13F de Goldman: eventos/verificados.json.
- Novedad de esta pasada: lecturas del 27 y 30-nov de Bitwise y 21shares, y estado de WisdomTree en EDGAR.

## 2. Tabla por producto

| Ticker | Emisor | Comisión | AUM | XRP custodiado | Lanzamiento | Fuente y fecha | Nivel |
|---|---|---|---|---|---|---|---|
| XRP (NYSE Arca) | Bitwise | 0,34 % anual (sponsor fee 0,34 %, otros 0,00 %) | 385,77 M$ a 27-nov-2026; 36.450.000 acciones a 27-nov | 406.753.409,80 XRP (holdings a 30-nov) | 19-nov-2025 (inception, web) | bitwiseetfs.com/single-asset/xrp, leída 1-dic | [P] (parte interesada) |
| TOXR (Cboe BZX) | 21shares | 0,30 % anual | 99.019.479,52 $ a 30-nov; 11.000.000 acciones | No publicado en la web (tabla vacía); 107.073.960,56 XRP a 23-nov (repo) | 11-dic-2025 | 21shares.com/en-us/products-us/toxr, 1-dic | [P] |
| GXRP | Grayscale | 0,35 % desde 24-nov-2025 (antes 2,5 %) | 48.441.685 $ (no GAAP) a 25-nov; 2.660.100 acciones | 51.474.456,63 XRP [D] (acciones x 19,35 XRP/acción) | 24-nov-2025 | etfs.grayscale.com/gxrp (lectura de 25-nov en repo; hoy 429) | [P] [D] |
| XRPC | Canary | 0,50 % anual | NAV 15,79, 368,66 M$ a 30-sep-2026; 22.920.000 acciones a 9-nov | inversión en XRP 368,80 M$ a 30-sep (10-Q) | 13-nov-2025 | SEC 10-Q 30-sep, CIK 2039505 | [P] |
| XRPZ | Franklin | 0,19 % del NAV | 439,61 M$ a 30-sep-2026; 28.600.000 acciones a 2-nov | 439,67 M$ en XRP a valor razonable (10-Q) | 24-nov-2025 | SEC 10-Q presentado 13-nov, CIK 2059438 | [P] |
| XRPR (Cboe BZX) | REX-Osprey | 0,75 % total | 29,77 M$ a 24-nov; 3.975.000 acciones | no publicada | 18-sep-2025 | rexshares.com/xrpr (repo) | [P]; estructura distinta, no fideicomiso puro |
| WisdomTree (EE. UU.) | WisdomTree XRP Fund | n/a | n/a | n/a | No lanzado | SEC EDGAR | ver sección 3 |

Observaciones:
- Bitwise: las XRP del fideicomiso pasan de 401.190.506,82 (24-nov, repo) a 406.753.409,80 (30-nov): +5,56 M XRP (+1,4 %) [D]. La fecha de holdings (30-nov) y la del AUM (27-nov) no coinciden: no sumar. Las acciones pasan de 35,94 M (24-nov) a 36,45 M (27-nov): +510.000 [D].
- 21shares: el dato de custodios es inconsistente en su propia web (Coinbase Custody International frente a Coinbase Custody Trust Company) [VERIFICAR]. AUM 100,61 M$ (23-nov) a 99,02 M$ (30-nov): variación de precio, acciones sin cambio.
- Comisiones de Canary y Franklin: ver notas de exención en etf-flujos.json; vigencia actual de la exención de Franklin [VERIFICAR].

## 3. Solicitudes y estado en SEC
- WisdomTree XRP Fund (CIK 2046791), EDGAR: S-1 el 2-dic-2024; S-1/A el 22-ago-2025 y 10-oct-2025; RW (solicitud de retirada del registro) el 6-ene-2026 [P]. Sin lanzamiento en EE. UU. Motivo de la retirada no leído [VERIFICAR]. En Europa sigue el ETP WisdomTree Physical XRP (XRPW/WXRP, ISIN GB00BRXHQ425; Borsa Italiana desde 9-feb-2026) [P, WisdomTree], producto distinto y no es ETF de la SEC.
- 19b-4 de XRP: no localizado en esta pasada [VERIFICAR] (los ETF ya cotizan; el listado genérico de bolsa hace innecesario el 19b-4 [S, sin contrastar aquí]).
- Otras solicitudes pendientes de XRP: no se encontraron en fuentes abiertas hoy; no se pudo consultar el índice completo de EDGAR [VERIFICAR].

## 4. XLM / Stellar
- No hay ETF spot de XLM en bolsa con S-1/19b-4 pendiente localizado [VERIFICAR; búsqueda abierta sin resultados, 1-dic].
- GXLM, Grayscale Stellar Lumens Trust (CIK 1761325): OTC, no ETF. 30-sep-2026: 1.440.900 acciones, NAV 18,63 $, activos netos 26,848 M$, 118.504.621,5 XLM; comisión 2,50 % anual; custodio Coinbase Custody [P, 10-Q presentado 10-nov, en repo]. El 10-Q del 30-jun mostraba 1.419.000 acciones a 30-jul [P].
- STLR (Volatility Shares Stellar ETF, Cboe): basado en futuros de XLM, no spot; lanzado el 1-abr-2026 [S, resultado de búsqueda; no verificado en la página del emisor] [VERIFICAR].

## 5. Sesgos
Las cifras de emisores son de parte interesada; AUM y XRP custodiado se publican con fechas distintas. Los agregadores (Gokhshtein, xrp-insights) ya figuran como no cuadrados en verificados.json.

```json
[
{"fecha":"2026-11-30","contiene":"Bitwise XRP ETF (ticker XRP, NYSE Arca): comisión 0,34 %, AUM 385,77 M$ y 36.450.000 acciones a 27-nov, 406.753.409,80 XRP a 30-nov, inicio 19-nov-2025","estado":"confirmado","con":"Web de Bitwise [P, parte interesada]; XRP custodiado sube +1,4 % frente a 24-nov (401,19 M XRP); fechas de AUM y holdings distintas","url":"https://www.bitwiseetfs.com/single-asset/xrp"},
{"fecha":"2026-11-30","contiene":"21shares TOXR: comisión 0,30 %, 99.019.479,52 $ y 11.000.000 acciones a 30-nov, lanzamiento 11-dic-2025","estado":"matizado","con":"Web de 21shares [P]; no publica XRP custodiado y nombra dos entidades de Coinbase distintas [VERIFICAR]","url":"https://www.21shares.com/en-us/products-us/toxr"},
{"fecha":"2026-01-06","contiene":"WisdomTree solicitó retirar su S-1 de XRP en EE. UU. (RW); S-1 de 2-dic-2024 y S-1/A de 22-ago y 10-oct-2025","estado":"confirmado","con":"Listado de filings en SEC EDGAR, CIK 2046791 [P]; motivo no leído","url":"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=2046791&type=&dateb=&owner=include&count=40"},
{"fecha":"2026-12-01","contiene":"No hay ETF spot de XLM en bolsa con S-1 o 19b-4 localizado; solo GXLM (OTC, 2,50 %, 26,848 M$ a 30-sep)","estado":"dudoso","con":"Ausencia en búsqueda abierta; 10-Q de GXLM [P]; no se consultó el índice completo de EDGAR","url":"https://www.sec.gov/Archives/edgar/data/1761325/000176132526000010/gxlm-20260930.htm"},
{"fecha":"2026-04-01","contiene":"STLR (Volatility Shares) es un ETF de futuros de XLM lanzado el 1-abr-2026, no spot","estado":"dudoso","con":"Solo un resultado de búsqueda; sin página del emisor","url":"https://www.theblock.co/etfs/other/stlr"}
]
```
