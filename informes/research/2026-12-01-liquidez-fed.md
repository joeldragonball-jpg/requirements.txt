# Liquidez Fed y stablecoins: cifras más recientes (1-dic-2026)

Solo datos, sin recomendaciones. Consultado el 2026-12-01.

## Fed (FRED, que replica H.4.1 y Tesoro) [P]
| Serie | Fecha | Valor | Unidad |
|---|---|---|---|
| WALCL balance Fed | 2026-11-25 | 6.732,0 (6.732.044 M$) | mil M$ |
| WALCL | 2026-11-18 / 11-11 / 11-04 | 6.741,5 / 6.758,9 / 6.748,1 | mil M$ |
| WTREGEN TGA | 2026-11-25 | 902,0 (902.038 M$) | mil M$ |
| TGA | 2026-11-18 / 11-11 / 11-04 | 916,6 / 914,4 / 957,2 | mil M$ |
| WRESBAL reservas bancarias | 2026-11-25 | 2.963,7 (2.963.667 M$) | mil M$ |
| Reservas | 2026-11-18 / 11-11 / 11-04 | 2.979,7 / 2.960,6 / 2.930,1 | mil M$ |
| RRPONTSYD repo inverso (diario) | 2026-11-30 | 0,242 | mil M$ (242 M$) |
| RRP | 2026-11-27 / 11-25 | 0,350 / 0,300 | mil M$ |

Fuente: https://fred.stlouisfed.org/graph/fredgraph.csv?id=WALCL (y WTREGEN, WRESBAL, RRPONTSYD). Coincide con explorador/liquidez-manual.json (fecha 25-nov, liquidez neta 5.829,7 mil M$); lo nuevo es el RRP del 30-nov y las reservas. Nota: WALCL y reservas son valores semanales del miércoles; el dato del 2-dic aún no existe. Los valores H.4.1 son semanales; no se abrió federalreserve.gov directamente [VERIFICAR contra H.4.1 si se quiere fuente primaria literal].

## Stablecoins (DefiLlama, API pública) [D]
| Serie | Fecha | Valor | Unidad |
|---|---|---|---|
| Oferta total stablecoins ligadas a USD (peggedUSD, gráfico) | 2026-12-01 (corte 00:00 UTC) | 279,76 | mil M$ |
| Mismo gráfico | 11-30 / 11-29 | 280,39 / 280,75 | mil M$ |
| Suma de 470 activos en /stablecoins (todas las divisas, en USD) | consulta 2026-12-01 | 280,98 | mil M$ |
| USDT (Tether) | consulta 2026-12-01 | 173,12 | mil M$ |
| USDT día previo / semana previa | | 173,48 / 174,67 | mil M$ |
| USDC | consulta 2026-12-01 | 69,19 | mil M$ |
| USDC día previo / semana previa | | 69,36 / 69,35 | mil M$ |

Lectura de hechos: la oferta USD baja unos 1,0 mil M$ en 3 días y USDT baja ~1,5 mil M$ en una semana. Matiz: el total del gráfico (279,76) y la suma de la lista (280,98) difieren por la divisa/metodología y la hora; son de DefiLlama, agregador no oficial [D]. Los valores se mueven a diario.
URLs: https://stablecoins.llama.fi/stablecoins, https://stablecoins.llama.fi/stablecoincharts/all

## Sesgos y límites
- DefiLlama agrega datos de emisores; no es auditoría. Tether y Circle publican atestaciones propias [VERIFICAR si se necesita cifra de emisor].
- Reservas y TGA semanales (miércoles); RRP diario. Fechas distintas: no sumar sin alinear.
- Cualquier lectura sobre qué implica para mercados = [ESPECULACIÓN]; no se hace aquí.

```json
[
 {"fecha":"2026-11-25","contiene":"balance de la Fed 6,73 billones","estado":"confirmado","con":"FRED WALCL 6.732.044 M$ (H.4.1) y liquidez-manual.json","url":"https://fred.stlouisfed.org/graph/fredgraph.csv?id=WALCL"},
 {"fecha":"2026-11-25","contiene":"TGA del Tesoro","estado":"confirmado","con":"FRED WTREGEN 902.038 M$ del 25-nov","url":"https://fred.stlouisfed.org/graph/fredgraph.csv?id=WTREGEN"},
 {"fecha":"2026-11-30","contiene":"repo inverso overnight de la Fed","estado":"confirmado","con":"FRED RRPONTSYD 0,242 mil M$ el 30-nov (0,3 el 25-nov)","url":"https://fred.stlouisfed.org/graph/fredgraph.csv?id=RRPONTSYD"},
 {"fecha":"2026-11-25","contiene":"reservas bancarias","estado":"confirmado","con":"FRED WRESBAL 2.963.667 M$ del 25-nov","url":"https://fred.stlouisfed.org/graph/fredgraph.csv?id=WRESBAL"},
 {"fecha":"2026-12-01","contiene":"oferta total de stablecoins","estado":"matizado","con":"DefiLlama: 279,76 mil M$ (gráfico USD) vs 280,98 mil M$ (suma de la lista); agregador no oficial","url":"https://stablecoins.llama.fi/stablecoincharts/all"},
 {"fecha":"2026-12-01","contiene":"USDT y USDC en circulación","estado":"matizado","con":"DefiLlama: USDT 173,12 y USDC 69,19 mil M$; sin atestación del emisor contrastada","url":"https://stablecoins.llama.fi/stablecoins"}
]
```
