# Auditoría de estructura y huecos de la Órbita (1-dic-2026)

Alcance: lectura de `research/PLANNING.md`, los 91 `explorador/*.json` (campo de fecha y tamaño), `explorador/frescura.json` y nombres de pestañas/funciones de `explorador/vistas.html` (solo Grep). Sin recomendaciones de compra/venta. Nivel de las cifras citadas: las del propio archivo; lo no contrastado, [VERIFICAR].

## 1. Qué existe y su frescura

**Pestañas (14, `TABS` en vistas.html l. 501):** Resumen · Capas · Fondos y bolsa · Línea de tiempo · Calendario · Matriz país × tema · Noticias · Voces · Cumbres · Países · España · Paneles de datos · Fichas por activo · Cadenas (esta con 7 subpestañas). Funciones: pResumen, pCapas, pFondos, pTiempo, pCalendario, pMatriz, pNoticias, pVoces, pCumbres, pPaises, pEspana, pPaneles, pActivos, pCadenas, pPistas.

**Tamaños mayores:** cumbres 640 KB, datos 471 KB, voces 406 KB (330 voces), cadenas 404 KB, espana-presupuesto 400 KB, regulacion 350 KB, espana-votaciones 292 KB, paneles 288 KB.

**Frescura (frescura.json de hoy: 49 verde, 28 amarillo, 10 rojo; umbrales 7/30 días).** Archivos con más de 7 días (de más a menos):

| Días | Archivo | Fecha del dato | Comentario |
|---|---|---|---|
| 700 | seguridad-eurostat | 2024-12-31 | anual; comprobar edición nueva de Eurostat |
| 519 | bancos-eba | 2025-06-30 | transparencia EBA anual; ver si hay edición posterior |
| 304 | espana-empleados | 2026-01-31 | revisión enero; SEPE/AEAT trimestral |
| 154 | etf-13f-2T-edgar | 2026-06-30 | sustituido por etf-13f (3T); archivar |
| 134 | mandatos | 2026-07-20 | lectura 18-nov, pero fecha de dato vieja (C140 pendiente) |
| 60 | espana-votaciones | 2026-10-02 | lee Congreso; automatizable (leer_votaciones_congreso.py) |
| 40 | swift-liquidacion | 2026-10-22 | |
| 34 | bonos-manual | 2026-10-28 | manual |
| 33 | cbdc-blockchains | 2026-10-29 | |
| 31 | espana-pensiones | 2026-10-31 | |
| 20-26 | indicadores-historia-fmi, hitos_petroleo, edgar, chips-manual, estabilidad (+manual) | 5-11 nov | |
| 12-19 | espana-investigaciones, espana-judicial, pruebas-bancos, espana-empresas, rwa-por-cadena-manual, aporta-redes, conflictos-gdelt, eeuu-fiscal, pais-corredores, espana-subvenciones, fertilizantes-agua, espana-macro, fichas-activos, mica-registro (fecha dato), rendimientos, espana-vivienda | | |
| 8-10 | espana-leyes, etf-13f, gestoras-13f, ormuz-portwatch | | |

Además, `reservas.json` (leído 25-nov), `liquidez-manual.json` (Fed 25-nov, Eurosistema semana 16-nov) y `etf-flujos.json` (25-nov) llevan 6-15 días: el semáforo los puede dar amarillo o verde según el umbral, pero para liquidez diaria ya son viejos.

**Sin campo de fecha propio** (frescura.json los infiere por otras vías): cumbres, datos, voces, regulacion, noticias-archivo, centro, corredores-liquidez, enlaces, pais-corredores, prueba-datos, precios_r00, bonos-manual, tipos-manual, hitos_petroleo, estabilidad-manual, indicadores-historia-manual. Es un hueco de trazabilidad en sí: 16 archivos sin `leido` explícito.

**Se actualizan solos hoy (1-dic):** bolsas, paneles, precios_vivos, precios_historico, indicadores-historia, tokenizado, cadenas-onchain/-gobernanza/-incidentes/-validadores/-token, calendario-oficial, comparativa-liquidacion, profundidad-multidivisa, rendimientos-defillama, ocde-bis, valoracion, mica-registro, espana-energia-vivienda, espana-mortalidad, espana-pagos, seguridad-eurostat (lectura, no dato).

## 2. Huecos de información

**Liquidez**
- Fed, Eurosistema, Japón y China existen en `liquidez-manual.json` pero con el nombre «manual» y solo 4 bloques. China: `balance_pboc` = null (web en inglés del PBoC sin hoja posterior a 2025); Japón: falla `pdftotext` en el lector (campo `fallos`). Falta el balance del BoE, SNB, Banco de Canadá y la liquidez neta del Eurosistema (que tiene depósitos, no solo activo total).
- En `paneles.json > liquidez > manual` siguen valores antiguos de Japón y China (septiembre: M2 JP 2,0 %, CN 7,2 % por prensa, nivel S) mientras `liquidez-manual.json` tiene octubre (JP 1,7 %, CN 7,1 %, nivel P). Mismo dato, dos valores (ver sección 4).
- Stablecoins: hay total (DefiLlama en paneles: 282.645 M$; RWA.xyz en tokenizado: 271.928 M$), top emisores y depeg, pero faltan: emisión/amortización neta semanal (flujo, no stock), reservas por emisor (Tether/Circle: composición e informe de atestación), y stablecoins en euros (EURC, etc.) y por red con serie temporal.
- ETF cripto: `etf-flujos.json` (25-nov) y `etf-13f.json` (3T) existen; no hay serie diaria continua de flujos y patrimonio de XRP/XLM/BTC automática (tarea C280 pendiente, y C210 «capas nuevas: flujos ETF XRP/XLM, stablecoins»).
- RWA: tokenizado.json (RWA.xyz, distribuido/representado) y paneles.rwa (DefiLlama, solo 2.864 M$, 91 protocolos, nivel S) conviven sin explicación común. Falta desglose por tipo de activo y red (C268 pendiente).
- Balance de bancos centrales y reservas: `reservas.json` solo tiene China (SAFE, ago), Japón; falta oro del BCE/EE. UU. y tenencias extranjeras de bonos de EE. UU. por país con serie (el propio archivo avisa que la tabla TIC mide custodia).

**Números con unidad:** C240 está «en parte». Se mezclan formatos en textos de cadenas.json («41.840 M$», «40.931.2 M$», «272.780 M$»: punto de miles y decimal con el mismo punto; ver sección 4). Las cifras de tokenizado.json llevan `_musd`, bien; las de cadenas-onchain.json van en `stablecoins_usd` sin escala legible (701868614,5 vs 126725064952,8).

**Cadenas:** 40 redes en RWA.xyz y solo una parte con on-chain propio. cadenas.json y cadenas-pistas.json tienen fecha 29-nov (2 días), pero sus textos citan cifras del 14-nov al 25-nov. Faltan: tipos de activo tokenizado por red (C268), plazo de liquidación citado por fuente, tarifas medias por red con serie, y estado de CBDC por país (cbdc-blockchains.json, 33 días).

**Países:** `paises.json` leído 18-nov (13 días), `mandatos.json` con fechas de dato de julio (C140: Chrome no conectado), y los indicadores con fecha reciente (C260) no son solo la media anual del Banco Mundial. Faltan bloques por país: deuda/PIB reciente trimestral, tipos de interés oficiales con serie, calificaciones (calificaciones.json se lee hoy, ok) y reservas.

**Voces/cumbres:** voces.json 330 entradas, cumbres 26 reuniones y 64 próximas; ambos sin campo `leido` del archivo entero. Cumbres: la cita del 29-nov (elecciones en España) sigue en estado «provisional, no oficial [D]»; escrutinio general el 4-dic. Hueco: voces de bancos centrales, energía y política (C235 bloqueada: Joel pasa podcasts y personas), y voces sin enlace a hecho verificable posterior (no hay columna «cumplido/no cumplido» sistemática, solo C108 en parte con 58 predicciones).

## 3. Diez mejoras ordenadas por valor/esfuerzo

1. **Panel único de liquidez global con semáforo propio.** Archivos: `explorador/liquidez-manual.json` (renombrar o dejar y añadir `liquidez.json`), `scripts/leer_liquidez.py`, función en vistas.html (pPaneles). Fuentes: FRED `https://fred.stlouisfed.org/graph/fredgraph.csv?id=WALCL` (también RRPONTSYD, WTREGEN, RRPONTSYD); BCE `https://data-api.ecb.europa.eu/service/data/ILM/W.U2.C.T000000.Z5.Z01?format=csvdata`. Automatizable sin IA: sí (ya existe el script; falta ejecutarlo en el bot diario, hoy está en 25-nov). Valor alto, esfuerzo bajo.
2. **Arreglar Japón (falta `pdftotext`) y sustituir el PDF por la API del BoJ.** Archivo: `scripts/leer_liquidez.py`. Fuente: `https://www.stat-search.boj.or.jp/ssi/cgi-bin/famecgi2?cgi=$nme_a000_en` (BoJ Time-Series Data Search) o el CSV de Money Stock. Sin IA: sí. Valor medio-alto, esfuerzo bajo.
3. **Unificar stablecoins y RWA en una sola cifra con dos fuentes explícitas.** Archivos: `paneles.json` (leer_stablecoins en actualizar_paneles.py), `tokenizado.json`, vistas.html. Fuentes: `https://stablecoins.llama.fi/stablecoins?includePrices=true`, `https://stablecoins.llama.fi/stablecoincharts/all`, `https://api.llama.fi/protocols`, y RWA.xyz (ya leído por leer_tokenizado.py). Sin IA: sí. Valor alto, esfuerzo bajo.
4. **Serie diaria de flujos y patrimonio de ETF cripto (C280).** Archivo: nuevo `scripts/leer_etf_flujos.py`, `explorador/etf-flujos.json`. Fuentes: webs de emisores (CSV de participaciones) y, como contraste [S], Farside `https://farside.co.uk/btc/` y SoSoValue (SPA, puede requerir Chrome). Sin IA: sí para emisores con CSV; manual donde sea SPA. Valor alto, esfuerzo medio.
5. **Campo `leido` y fuente en los 16 archivos sin fecha** (cumbres, voces, datos, regulacion, etc.) y que `frescura.json` los lea. Archivos: esos JSON y `scripts/revisar_explorador.py`. Fuente: la propia fecha de lectura que anota el bot. Sin IA: sí. Valor medio, esfuerzo bajo.
6. **Refrescar lo español que lee Congreso/INE solo.** `espana-votaciones.json` (60 días), `espana-pensiones.json` (31), `espana-empleados.json` (304). Fuentes: `https://www.congreso.es/opendata` (votaciones), INE `https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{COD}?nult=12`, Seguridad Social `https://www.seg-social.es/wps/portal/wss/internet/EstadisticasPresupuestosEstudios`. Sin IA: sí (INE y Congreso tienen API/CSV). Valor medio-alto, esfuerzo medio.
7. **Balance de otros bancos centrales y reservas de oro.** Archivos: `reservas.json`, `liquidez-manual.json`. Fuentes: BoE `https://www.bankofengland.co.uk/boeapps/database/` (CSV), SNB `https://data.snb.ch/api/` (cubes), FMI IFS/COFER `https://data.imf.org/` (SDMX 2.1), World Gold Council `https://www.gold.org/goldhub/data/gold-reserves-by-country` (Excel mensual). Sin IA: sí donde hay CSV. Valor medio, esfuerzo medio.
8. **Tipos de activo tokenizado por red (C268).** Archivo: `explorador/cadenas.json` (bloque `tipos_activo`), vistas.html (tabla bajo la matriz). Fuente: RWA.xyz (ya se lee; la API pública solo da totales, desglose por tipo requiere su página SPA) y `https://api.llama.fi/protocols` filtrando categoría RWA. Sin IA: parcial (totales sí; productos y estándar a mano). Valor medio-alto, esfuerzo alto.
9. **Reserva de emisores de stablecoins y flujo neto semanal.** Archivos: `explorador/paneles.json` (depeg y stablecoins), nuevo bloque en vistas.html. Fuentes: `https://stablecoins.llama.fi/stablecoin/{id}` (histórico por emisor y red) para el flujo; atestaciones de Tether `https://tether.io/transparency/` y Circle `https://www.circle.com/transparency` (PDF/HTML, lectura manual). Sin IA: flujo sí; reservas no. Valor medio, esfuerzo medio.
10. **Mini-series bajo cada cifra de países (C135/C260) con fecha más reciente.** Archivos: `explorador/paises.json`, `indicadores-historia.json`, `scripts/indicadores_historia.py`, pPaises (spark()). Fuentes: Banco Mundial `https://api.worldbank.org/v2/country/{ISO}/indicator/{IND}?format=json&mrv=10`, OCDE SDMX `https://sdmx.oecd.org/public/rest/data/`, FMI DataMapper `https://www.imf.org/external/datamapper/api/v1/{IND}`. Sin IA: sí (ya hay bot de historia). Valor medio, esfuerzo medio.

## 4. Inconsistencias detectadas

1. **Total de stablecoins con cuatro valores:** `paneles.json > stablecoins.total` = 282.645 M$ (DefiLlama, 463 activos, nivel S); `tokenizado.json > totales_rwaxyz.stablecoins_musd` = 271.928 M$ (RWA.xyz); textos de `cadenas.json` citan 275.800, 273.234,8 y 272.780 M$ en fechas distintas (y 277,5 en otra línea). Diferencia de ~10.700 M$ (≈4 %) entre las dos fuentes de hoy; no es error, es metodología, pero el tablero no lo explica en una línea común.
2. **«Representado» RWA con sentidos opuestos:** `tokenizado.json` (1-dic) dice representado 304.965 M$ (-23,0 % en 30 d); `cadenas.json` (texto de 14-nov y 22-nov) cita 430.960 → 451.364 → 451.860 M$ (+22 %). Cifra que baja 23 % en 30 días frente a otra que sube 22 %: [VERIFICAR] si RWA.xyz cambió la definición de «representado» (la fila C264 ya avisa de trampas de esta métrica). Recomendable fecha y definición en la misma celda.
3. **M2 de Japón y China por duplicado:** `paneles.json > liquidez.manual` = sept (JP 2,0 %; CN 7,2 % por prensa, nivel S); `liquidez-manual.json` = oct (JP 1,7 %; CN 7,1 %, nivel P). El panel y la fuente manual deberían leer del mismo archivo.
4. **Formato numérico mezclado:** en textos de cadenas.json aparecen «41.840 M$», «40.931.2 M$», «273.234.8 M$» (el punto hace de miles y de decimal a la vez) frente a «41.280 M$» y «-4,09 %» (coma decimal). Afecta a C240.
5. **Escalas distintas para lo mismo:** `cadenas-onchain.json` y `comparativa-liquidacion.json` dan stablecoins en USD sin escala (126.725.064.952 USD para una red), `tokenizado.json` en M$ y `paneles.json` en dólares. Todo correcto pero sin convención única.
6. **Dos ETF 13F:** `etf-13f.json` (3T, dato 30-sep) y `etf-13f-2T-edgar.json` (2T, dato 30-jun, 154 días rojo) conviven; el segundo debería archivarse o marcarse histórico.
7. **Fecha de lectura vs. fecha del dato:** `cadenas.json` y `cadenas-pistas.json` llevan `_actualizado` 29-nov, pero el texto cita cifras de 14-nov a 25-nov; `mica-registro.json` tiene `fecha_lectura` 1-dic y fecha del dato 19-nov; `mandatos.json` leído 18-nov con dato de 20-jul. El semáforo mide dato, no lectura: conviene mostrar las dos.
8. **Cumbres:** entrada del 29-nov (elecciones en España) con cifras provisionales (PP 132, PSOE 116, Vox 52) etiquetadas [S]/[D, prensa; Interior inaccesible]; el escrutinio oficial es el 4-dic [VERIFICAR]. No es contradicción, pero debe pasar a P cuando salga y no quedarse como «provisional».
9. **Liquidez Fed:** liquidez neta 5.829,7 mil M$ con fecha 25-nov (6 días), mientras `paneles.json` y precios se actualizan hoy: en la misma pantalla, datos de ayer junto a datos de hace una semana sin etiqueta de hora común.

## Qué falta comprobar antes de actuar
- Si la definición de «representado» en RWA.xyz cambió entre el 22-nov y el 1-dic [VERIFICAR].
- Que `scripts/leer_liquidez.py` esté en el flujo del bot diario (los valores manuales sugieren que no).
- Dónde exactamente pinta vistas.html el bloque de liquidez de paneles (solo se comprobaron nombres de función, no el HTML interno).
