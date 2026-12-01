# Refresco de datos manuales (1-dic-2026)

Alcance: bonos-manual.json, rwa-por-cadena-manual.json, cbdc-blockchains.json. No se ha editado ningún otro archivo. Sin recomendaciones de compra/venta.

## Resumen (8 líneas)
1. RWA.xyz releído en Chrome el 1-dic (as of 12/01/2026): Ethereum 14.151 M$ (-6,6 % vs 14-nov), Solana 5.165 M$ (+0,4 %), Stellar 4.963 M$ (+6,4 %), XRPL 3.233 M$ distribuido (+403 %, ver aviso).
2. AVISO XRPL: el «distribuido» de 14-nov (642,8 M$) coincide casi exacto con la capitalización de stablecoins de XRPL de hoy (642,7 M$). Probable lectura de columna equivocada el 14-nov [VERIFICAR]; no es un salto real de 5x.
3. XRPL representado cae de 5.207 a 3.126 M$ y el distribuido sube a 3.233 M$ (50,8 % distribuido): también puede ser reclasificación de RWA.xyz. Total sin stablecoins XRPL: 6.360 M$.
4. Stellar: no hay prueba de que «duplicara» en noviembre. Lo que existe es el informe Q2 de la Stellar Development Foundation (3-ago): ~3.050 M$, +100 % trimestral [S]. En RWA.xyz el aumento 14-nov a 1-dic es +6,4 %.
5. China (ChinaBond, leída 1-dic): 10A 1,5626 %, 30A 2,0471 %; 10A baja unos 7 pb vs 28-oct.
6. Francia TEC10: la web de AFT da 403 (WebFetch) y verificación anti-bot en Chrome; NO se evadió. [VERIFICAR]. Sin dato nuevo.
7. España 30A e Italia 30A: no hubo subasta/sindicación a 30 años en noviembre; el dato del archivo sigue siendo el último disponible (julio / junio).
8. CBDC: sin CBDC real en blockchain pública. Novedad primaria: HKMA 2-nov-2026, EnsembleTX pasa a liquidación 24/7 en dinero de banco central tokenizado. Pontes: sin noticias nuevas desde el lanzamiento del 21-sep.

## 1. bonos-manual.json

**China (ChinaBond, [P], leído 2026-12-01)**. Fuente: https://yield.chinabond.com.cn/cbweb-mn/yield_main?locale=en_US, curva de bonos del Estado, YTM, plazos estándar. La página muestra el campo de fecha 2026-12-01 (la curva cargada por defecto; la fecha exacta de cierre del dato no aparece en el texto, se asume 2026-12-01 o el último día hábil anterior [VERIFICAR]).
- 1A 1,1713 % (antes 1,1693)
- 2A 1,176 % (antes 1,233)
- 5A 1,3075 % (antes 1,3407)
- 10A 1,5626 % (antes 1,6345)
- 30A 2,0471 % (antes 2,0489)

**Francia TEC10 ([VERIFICAR])**. https://www.aft.gouv.fr/en/today-tec-10-index: 403 por WebFetch; en Chrome, pantalla «Verificación de seguridad en curso» (anti-bot) tras 10 s. No se evadió. Sin dato nuevo. Subastas OAT: no consultadas (misma web).

**España 30A ([P], sin cambio)**. Búsqueda de BOE de noviembre: subastas del 5-nov (5A y 10A; 10A al 3,40 % vto. 2036: 3,802 %, BOE-A-2026-24268, https://www.boe.es/boe/dias/2026/11/19/pdfs/BOE-A-2026-24268.pdf) y del 19-nov (5A y 7A). No hubo Obligación a 30 años. Se mantiene 4,286 % del 16-jul-2026. Referencia adicional 10A: 3,802 % (5-nov-2026) [S, extracto de buscador; leer el BOE antes de volcarlo].

**Italia 30A ([S], sin cambio)**. En noviembre solo hay subastas de 3A (12-nov: 3,58 % bruto, BTP sept-2029) y BTP Green 2046 (20 años: 4,73 %, 12-nov) [S, Teleborsa/Banca d'Italia vía buscador]. Ningún BTP a 30 años nuevo. Se mantiene 4,663 % del 9-jun.

## 2. rwa-por-cadena-manual.json

Fuente: https://app.rwa.xyz/networks, columnas RWA Value (Distributed) y (Represented), «as of 12/01/2026», leída en Chrome el 2026-12-01. Nivel [S] (agregador). Cifras en M$.

| Cadena | Distribuido 1-dic | Distribuido 14-nov | Cambio | Representado 1-dic | Representado 14-nov |
|---|---|---|---|---|---|
| Ethereum | 14.151,0 | 15.153,5 | -6,6 % | 110,6 | 99,8 |
| Solana | 5.165,2 | 5.144,6 | +0,4 % | 125,9 | 125,9 |
| Stellar | 4.962,6 | 4.662,8 | +6,4 % | 77,5 | 77,4 |
| XRP Ledger | 3.233,4 | 642,8 | +403 % (ver aviso) | 3.126,2 | 5.207,0 |

Otras cadenas (distribuido, M$): BNB Chain 6.481,3; Avalanche 1.339,1 (representado 11.403,5); Liquid Network 1.245,3; Arbitrum 987,2; ZKsync Era 937,1; Base 758,8; Polygon 429,4; Monad 378,0; Robinhood 352,1. Totales de la web: distribuido 41,54 mil M$ (-1,46 % en 30 d); representado 304,97 mil M$; 40 redes. Nota: Canton 257.957 M$ y Provenance 27.460 M$ son representado, no distribuido.

**Aviso XRPL [VERIFICAR]**: el distribuido de 14-nov (642.830.593) y la capitalización de stablecoins de XRPL hoy (642.710.339) son casi iguales; lo más probable es que el 14-nov se leyera la columna equivocada o con el interruptor «Include Stablecoins» distinto. Además RWA.xyz muestra XRPL 50,8 % distribuido, así que parte del cambio puede ser reclasificación. Recomiendo no calcular un «+403 %» como crecimiento real hasta contrastar con otra lectura. Otras cifras de XRPL hoy: 458 activos, 2.953 holders, 7 stablecoins.

**Stellar**: 84 activos, 27.422 holders, 17 stablecoins con 399,9 M$. Distribuido 4.962,6 M$ (+6,4 % vs 14-nov). Prensa: cripto briefing/Cointelegraph (finales de agosto) 3.996 M$ el 29-ago (Dune de Stellar), +360 % en 2026 [S]; informe Q2 de SDF del 3-ago: ~3.050 M$, +100 % trimestral [S]; cryptobriefing 13-nov: ~4,67 mil M$ según RWA.xyz [S]. No se encontró la noticia concreta de «duplicó posiciones en stablecoins/tokenizados» en noviembre; puede referirse al +100 % trimestral del Q2 [ESPECULACIÓN]. Las stablecoins de Stellar en RWA.xyz (399,9 M$) en realidad han bajado respecto a otras lecturas (421,6 M$ sin fecha).

## 3. cbdc-blockchains.json (solo novedades desde 29-oct)

- **HKMA, 2-nov-2026 [P, título leído vía buscador; leer la nota antes de volcar]**: Project Ensemble, el piloto EnsembleTX pasa a liquidar depósitos tokenizados en dinero de banco central tokenizado 24/7. https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-5/. El archivo decía «24/7 gradual».
- **Pontes (BCE)**: sin novedades de noviembre; la página del BCE sigue diciendo lanzamiento inicial el 21-sep-2026 con mejoras escalonadas [P]. Volúmenes siguen sin publicar.
- **Agorá (BIS)**: sin novedades desde el informe del 27-may; la fase de prueba con valor real (RVT) movió ~800.000 CHF entre 28 instituciones y bancos centrales [S, buscador; fecha del RVT ambigua: julio-2026]. https://www.bis.org/press/p260527.htm
- **mBridge**: sin cifra nueva; sigue ~55.500 M$ (Atlantic Council, datos a nov-2025) [S]. Dato secundario de LinkedIn: Standard Chartered cita ~11.000 M$/mes de depósitos tokenizados en parte por e-CNY en mBridge (Q2-2026) [VERIFICAR].
- **Hangang (Banco de Corea)**: fase 2 con 9 bancos y desembolso real de subsidios públicos; objetivo de pagar 25 % de un presupuesto de 700 billones de wones en depósitos tokenizados en 2030; bonos tokenizados públicos en 2027 [S, The Block jun-2026; sedaily 1-jul-2026]. No hay resultados de fase 2. Es CBDC mayorista/depósito tokenizado en red permisionada.
- **e-HKD**: HKMA cerró el piloto en oct-2025 y prioriza uso mayorista [P, nota del 28-oct-2025, anterior al corte del archivo pero no estaba en él].
- **Conclusión**: sigue sin haber CBDC real sobre XRPL, Stellar, Ethereum ni Solana. Nada nuevo en ese sentido.

## JSON para volcar

```json
{"bonos":{"francia":{"serie10":null,"leido":null},"espana_30a":null,"italia_30a":null,"china":{"fecha":"2026-12-01","leido":"2026-12-01","plazos":{"1A":1.1713,"2A":1.176,"5A":1.3075,"10A":1.5626,"30A":2.0471}}},"rwa":[{"cadena":"Ethereum","distribuido_musd":14151.03,"leido":"2026-12-01","nivel":"S"},{"cadena":"Solana","distribuido_musd":5165.17,"leido":"2026-12-01","nivel":"S"},{"cadena":"Stellar","distribuido_musd":4962.64,"leido":"2026-12-01","nivel":"S"},{"cadena":"XRPL","distribuido_musd":3233.35,"leido":"2026-12-01","nivel":"S"}],"cbdc":[{"fecha":"2026-11-02","texto":"HKMA: el piloto EnsembleTX (Project Ensemble) liquida depósitos tokenizados en dinero de banco central tokenizado 24/7 (antes, ampliación gradual).","nivel":"P","fuente":"HKMA, nota de prensa 2-nov-2026 (título leído vía buscador)","url":"https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-5/"}]}
```
