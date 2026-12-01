# Mercado para manuales, 1-dic-2026

Leído el 1-dic-2026. Agregadores sin acceso a fuente primaria: nivel [S] salvo donde se indica. Bloqueos anotados, no evadidos.

## Bloqueos / no obtenido
- AFT (aft.gouv.fr, TEC10): 403.
- coingecko.com (web): 403. La API pública `api.coingecko.com/api/v3/simple/price` sí respondió.
- researchblog.coinshares.com: 403. coinshares.com/us/insights/research-data/: solo muestra la tarjeta del 1-jun-2026. URLs fund-flows-30-11-26 y 24-11-26: 404.
- stooq.com: contenido vacío.
- WebSearch no devuelve nada reciente de CoinShares (lo más nuevo, vol. 288 del 1-jun-2026).

## (a) Francia 10 años y spread con el Bund
- Hoy en el repo: `explorador/bonos-manual.json` > `francia.serie10` termina en 2026-10-22 = 5,13 (TEC10, AFT, [P]); `francia.leido` = 2026-10-22. No hay campo del Bund en bonos-manual.json.
- Nuevo: OAT 10 años 4,74 % (4,735 en tabla), Bund 10 años 3,33 % (3,3321/3,3322), spread ≈ 140 pb, todo a 1-dic-2026 (intradía) [S].
  Fuente: Trading Economics, https://tradingeconomics.com/france/government-bond-yield y https://tradingeconomics.com/germany/government-bond-yield. Agregador, no es TEC10 oficial: [VERIFICAR] con AFT (403 hoy).
- Cambio sugerido: añadir a `francia.serie10` el par ["2026-12-01", 4.74] solo si se acepta [S]; mejor dejar la serie en [P] y poner el dato en un campo aparte `francia.oat10_agregador` {valor 4.74, fecha 2026-12-01, nivel S}. Bund y spread: campo nuevo (p. ej. `francia.bund10` 3.33 y `francia.spread_bund_pb` 140, nivel S). Caída de 5,13 (22-oct) a 4,74 (1-dic): -39 pb, [S].

## (b) Euríbor 12 meses
- Hoy en el repo: `explorador/espana-macro.json` > `tipos.euribor_12m` = 3,239 % (media oct-2026, [P], BdE BE_19) y `tipos.euribor_12m_diario` = 3,351 % (18-nov, [S]; serie_diaria 11-18 nov).
- Nuevo diario: 3,331 % el 30-nov-2026 [S]. Serie: 24-nov 3,376; 25-nov 3,351; 26-nov 3,328; 27-nov 3,341; 30-nov 3,331.
  Fuente: https://www.euribor-rates.eu/en/current-euribor-rates/ (reproduce EMMI; no contrastado con EMMI).
- Media de noviembre-2026: NO publicada aún (EMMI/BdE la sacan en los primeros días de diciembre; BdE BE_19 hacia el 3-4 dic). Calculable provisional con diarios solo si se obtienen los del 19-23 nov (no los tengo): [VERIFICAR]. Dejar `euribor_12m` en oct-2026 hasta que salga el CSV del BdE.
- Cambio: `tipos.euribor_12m_diario.valor` 3.351 -> 3.331, `periodo` "30-nov-2026", añadir a `serie_diaria` 24-27 y 30-nov (faltan 19-23 nov; la serie queda con hueco, anótalo).

## (c) CoinShares, flujos semanales (informe del 30-nov)
- NO localizado: no está indexado ni accesible (403/404). Nivel: sin dato. No inventar.
- Lo que sí hay (otro tipo de dato, ETF de EE. UU. vía SoSoValue, prensa, [S], no es CoinShares): semana 23-27 nov: ETF spot XRP +6,98 M$ (primera semana positiva de noviembre tras 3 negativas); ETF spot BTC -1.640 M$; ETF spot Solana -3,95 M$ (otra fuente -3,83 el 23-nov). Semana 16-20 nov: Solana +4,38 M$, BTC > -1.000 M$. Fuentes: https://coincentral.com/xrp-spot-etfs-record-6-98m-inflows-as-bitcoin-ethereum-and-solana-funds-see-outflows ; https://en.coinotag.com/xrp-etfs-first-green-week-november-7m-inflows ; https://www.hokanews.com/2026/11/solana-etfs-record-438-million-weekly.html. Sesgo: prensa de cripto, cifras no cotejadas con SoSoValue.
- Campo: el repo no tiene campo CoinShares en bonos/indicadores-manual (solo menciones en cumbres.json/voces.json). Sin cambio hasta leerlo en el navegador (Chrome) en coinshares.com. Pendiente.

## (d) Cierres de bolsa
- Ibex 35: en `explorador/bolsas.json` el valor es 19.462,8 con fecha 2026-12-01 y leído 10:09 UTC, es decir intradía; la serie previa termina en 19.394,1 (30-nov). Trading Economics: 1-dic 19.469,5 (+77,8, +0,40 %) => cierre 30-nov ≈ 19.391,7 (coincide con 19.394,1 de Yahoo salvo ~2 pts) [S]. Cierre 28-nov: 28-nov fue sábado; el 27-nov no tengo cifra. Fuente: https://tradingeconomics.com/spain/stock-market. Cambio: no hay nada que cambiar salvo marcar que 19.462,8 es intradía del 1-dic; el último cierre es 19.394,1 (30-nov) [S].
- S&P 500: `bolsas.json` ^GSPC 7.344,73 fecha 2026-11-30 ya es el cierre del 30-nov (+0,65 %). Trading Economics ("US Top 500", CFD, no oficial) da previo 7.344,73 y 1-dic 7.402,45 (+0,79 %), intradía [S]. Confirmación de que 7.344,73 es el cierre oficial 30-nov: coincide por dos fuentes agregadoras, nivel [S]. https://tradingeconomics.com/united-states/stock-market. Sin cambio.

## (e) XRP y XLM, 1-dic-2026
- Hoy en el repo (`explorador/precios_vivos.json`, leído 2026-12-01 07:07 UTC, nivel S): XRP 0,950317 USD (Coinbase 0,95025), XLM 0,124333 USD (Coinbase 0,124229); BTC 60.496; ETH 1.696,06.
- Nuevo (CoinGecko API, last_updated_at 1796148764 = 2026-12-01 ~18:12 UTC): XRP 0,950461 USD / 0,874966 EUR; XLM 0,126111 USD / 0,116094 EUR [S]. Fuente: https://api.coingecko.com/api/v3/simple/price?ids=ripple,stellar&vs_currencies=usd,eur&include_last_updated_at=true
- XRP prácticamente igual (+0,015 %). XLM +1,43 % (0,124333 -> 0,126111) desde las 07:07 UTC. precios_vivos.json se regenera con el script; no tocar a mano.

## Resumen de cambios sugeridos
- Euríbor 12M diario (espana-macro.json): sí.
- OAT/Bund/spread (bonos-manual.json): añadir con nivel S, TEC10 oficial sigue en 22-oct.
- Bolsas, XRP/XLM: sin cambios necesarios (se regeneran por script).
- CoinShares: pendiente, no obtenido.

```json
[
 {"archivo":"explorador/espana-macro.json","campo":"tipos.euribor_12m_diario.valor","valor_antiguo":"3.351","valor_nuevo":"3.331","fecha_dato":"2026-11-30","nivel":"S","fuente":"euribor-rates.eu (reproduce EMMI, no contrastado)","url":"https://www.euribor-rates.eu/en/current-euribor-rates/"},
 {"archivo":"explorador/espana-macro.json","campo":"tipos.euribor_12m_diario.serie_diaria (añadir 24, 25, 26, 27 y 30-nov)","valor_antiguo":"termina en 2026-11-18 = 3.351","valor_nuevo":"2026-11-24 3.376; 2026-11-25 3.351; 2026-11-26 3.328; 2026-11-27 3.341; 2026-11-30 3.331","fecha_dato":"2026-11-30","nivel":"S","fuente":"euribor-rates.eu","url":"https://www.euribor-rates.eu/en/current-euribor-rates/"},
 {"archivo":"explorador/espana-macro.json","campo":"tipos.euribor_12m (media nov-2026)","valor_antiguo":"3.239 (oct-2026)","valor_nuevo":"no publicada aún","fecha_dato":"2026-12-01","nivel":"VERIFICAR","fuente":"BdE BE_19 / EMMI, salen hacia el 3-4 dic","url":"https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be1901.csv"},
 {"archivo":"explorador/bonos-manual.json","campo":"francia.oat10_agregador (campo nuevo; serie10 TEC10 oficial queda en 2026-10-22 = 5.13)","valor_antiguo":"5.13 (TEC10, 22-oct)","valor_nuevo":"4.74","fecha_dato":"2026-12-01","nivel":"S","fuente":"Trading Economics (OAT 10 años, intradía; TEC10 oficial AFT dio 403)","url":"https://tradingeconomics.com/france/government-bond-yield"},
 {"archivo":"explorador/bonos-manual.json","campo":"francia.bund10 (campo nuevo)","valor_antiguo":"(no existe)","valor_nuevo":"3.33","fecha_dato":"2026-12-01","nivel":"S","fuente":"Trading Economics (Bund 10 años)","url":"https://tradingeconomics.com/germany/government-bond-yield"},
 {"archivo":"explorador/bonos-manual.json","campo":"francia.spread_bund_pb (campo nuevo, cálculo propio 4.735-3.332)","valor_antiguo":"(no existe)","valor_nuevo":"140","fecha_dato":"2026-12-01","nivel":"S","fuente":"Trading Economics, cálculo propio","url":"https://tradingeconomics.com/france/government-bond-yield"},
 {"archivo":"explorador/bolsas.json","campo":"^IBEX.valor (19462.8 es intradía del 1-dic; último cierre 30-nov)","valor_antiguo":"19462.8 (fecha 2026-12-01)","valor_nuevo":"19394.1 (cierre 30-nov, serie Yahoo; TE implica ≈19391.7)","fecha_dato":"2026-11-30","nivel":"S","fuente":"Trading Economics / Yahoo vía bolsas.json","url":"https://tradingeconomics.com/spain/stock-market"},
 {"archivo":"explorador/bolsas.json","campo":"^GSPC.valor","valor_antiguo":"7344.73","valor_nuevo":"7344.73 (sin cambio; confirmado por previo de TE)","fecha_dato":"2026-11-30","nivel":"S","fuente":"Trading Economics (US Top 500, CFD)","url":"https://tradingeconomics.com/united-states/stock-market"},
 {"archivo":"explorador/precios_vivos.json","campo":"cripto[XRP].precio","valor_antiguo":"0.950317 (07:07 UTC)","valor_nuevo":"0.950461 (~18:12 UTC)","fecha_dato":"2026-12-01","nivel":"S","fuente":"CoinGecko API simple/price","url":"https://api.coingecko.com/api/v3/simple/price?ids=ripple,stellar&vs_currencies=usd,eur&include_last_updated_at=true"},
 {"archivo":"explorador/precios_vivos.json","campo":"cripto[XLM].precio","valor_antiguo":"0.124333 (07:07 UTC)","valor_nuevo":"0.126111 (~18:12 UTC)","fecha_dato":"2026-12-01","nivel":"S","fuente":"CoinGecko API simple/price","url":"https://api.coingecko.com/api/v3/simple/price?ids=ripple,stellar&vs_currencies=usd,eur&include_last_updated_at=true"},
 {"archivo":"(sin campo en bonos/indicadores-manual)","campo":"CoinShares flujos semanales 30-nov-2026 (total, XRP, SOL, BTC, ETH)","valor_antiguo":"(sin campo)","valor_nuevo":"no obtenido (403/404/no indexado)","fecha_dato":"2026-11-30","nivel":"VERIFICAR","fuente":"coinshares.com (leer en Chrome)","url":"https://coinshares.com/us/insights/research-data/"}
]
```
