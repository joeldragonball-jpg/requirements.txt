# Auditoría de huecos del tablero · 2-dic-2026 (solo lectura)

Fuentes internas: `explorador/frescura.json` (generado 2026-12-02), `explorador/paneles.json`, `explorador/bancos-centrales.json`, `cbdc-blockchains.json`, `cumbres.json`, `mandatos.json`, `research/PLANNING.md`. Comprobaciones de URL hechas el 2-dic-2026 con curl por defecto (sin cambiar User-Agent).

## 1. Datos viejos o sin fuente (más antiguo primero)
| Fecha dato | Archivo | Problema |
|---|---|---|
| 2024-12-31 (701 d) | seguridad-eurostat.json | Cierre anual; comprobar edición nueva de Eurostat |
| 2025-06-30 (520 d) | bancos-eba.json | Transparencia EBA; comprobar edición posterior |
| 2026-01-31 (305 d) | espana-empleados.json | Rojo; sin refresco |
| 2026-06-30 (155 d) | etf-13f-2T-edgar.json | 13F 2T; ya hay 3T (etf-13f.json 2026-09-30) -> archivar o actualizar |
| 2026-07-20 (135 d) | mandatos.json | Mandatos de 23 países sin releer desde julio (ver «leido» 12-01 pero dato rojo) |
| 2026-10-02 (61 d) | espana-votaciones.json | Rojo |
| 2026-10-22 (41 d) | swift-liquidacion.json | Cuota RMB (Global Currency Tracker oct/sep) sin leer: «pendiente» abierto |
| 2026-11-04 | paneles.json > liquidez | Panel sin refrescar (28 d) |
| 2026-11-08 | paneles.json > spreads, estres, bis_deuda, banca, depeg | Paneles detenidos 24 d (el resto se lee a diario 12-02) |
| 2026-11-28 | paneles.json > divisas, energia_precios, alimentos, chips | 4 d, vigilar |
| 2026-11-29 | ormuz-portwatch.json | Última fecha del dato 11-29 (3 buques, 0 petroleros): rezago propio de PortWatch; [VERIFICAR] si el 0 es real o hueco |
| 2026-11-05/06 | indicadores-historia-fmi, hitos_petroleo | Amarillos (26-27 d) |

Sin fuente o con [S]/[VERIFICAR] relevantes: fechas de dirigentes en bancos-centrales.json (nota «[S] [VERIFICAR] fechas»), Arabia Saudí en mBridge y estado de Proyecto Agorá (pendiente en swift-liquidacion.json).

## 2. Huecos frente a lo que Joel quiere seguir
- **CBDC e infraestructura de pagos por potencia**: cbdc-blockchains.json tiene solo 17 filas y mezcla temas (Pontes, mBridge, Drex, e-HKD, e₹). Faltan filas normalizadas por potencia: e-CNY (volumen y cifras PBoC, CIPS), rublo digital (lanzamiento masivo 2026, SPFS, BRICS Bridge), Project Ubin/Orchid/Guardian de Singapur, Pontes/Appia del BCE, EE. UU. (prohibición de CBDC minorista vs. GENIUS). [VERIFICAR] cuáles ya están en cadenas.json.
- **Rusia/China/Singapur**: Rusia aparece en mandatos y regulación, pero sin serie viva de CBR (tipo clave, reservas, tipo RUB/CNY). China: sin CIPS ni reservas/oro PBoC como serie. Singapur: MAS en bancos-centrales pero sin datos vivos (MAS no ofrece RSS limpio; ver abajo).
- **Energía/Ormuz/guerras**: Ormuz con rezago de 3 días y conflictos-gdelt.json a 17 días; Brent sin serie oficial independiente (solo precios vivos). Falta cuadro de sanciones (OFAC/UE) como dato fechado.
- **Demócratas/Trump**: ley-eeuu.json y elecciones.json mencionan midterms, pero no hay seguimiento por partido (votos demócratas en CLARITY/GENIUS, agenda tras midterms). Cumbres tiene 31 cumbres y 15+ próximas, sin columna de «efecto en mercado» sistemática.
- **Ex-BIS en el BCE**: bancos-centrales.json tiene «dirigentes» con desde/hasta, pero sin campo de trayectoria (BIS -> BCE/BdE/Eurosistema) ni vínculo con quién influye en Pontes/Agorá. Hueco real; Hernández de Cos figura como DG del BIS desde 2025-07 con [VERIFICAR].
- **Stablecoins por país**: paneles.json > stablecoins solo da total global (283.468 M USD, 468 activos, DefiLlama) y MiCA registro (mica-registro.json, 13 d). Falta desglose por jurisdicción emisora (EE. UU. GENIUS, UE MiCA, HK licencias, Japón JPYC, Singapur MAS, Rusia A7A5 [VERIFICAR]) y por moneda de referencia no USD.

## 3. Diez fuentes nuevas (probadas 2-dic-2026)
| # | Fuente / URL | Resultado | Lectura sin IA | Periodicidad | Se vincula a |
|---|---|---|---|---|---|
| 1 | BCE Data Portal `https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A?lastNObservations=1&format=csvdata` | 200 CSV | API SDMX CSV | diaria | paneles.json > divisas |
| 2 | BCE notas de prensa `https://www.ecb.europa.eu/rss/press.html` | 200 RSS | RSS | diaria | bancos-centrales.json (bce) / cumbres |
| 3 | BIS Data Portal API `https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CBPOL/1.0/D.US?lastNObservations=1&format=csv` y bulk `https://data.bis.org/static/bulk/WS_CBPOL_csv_flat.zip` | 200 CSV/ZIP (EE. UU.: 3,875 % a 2026-11-24, BIS) | CSV | diaria | tipos_bis / bancos-centrales.json |
| 4 | Banco de Rusia XML divisas `https://www.cbr.ru/scripts/XML_daily.asp` | 200 XML | XML (cp1251) | diaria | bancos-centrales.json (cbr) / pais-corredores |
| 5 | Banco de Rusia RSS prensa `https://www.cbr.ru/rss/RssPress` | 200 RSS (50 KB) | RSS | diaria | bancos-centrales.json (cbr) |
| 6 | FRED Brent `https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU` y balance Fed `...?id=WALCL` | 200 CSV | CSV | diaria/semanal | hitos_petroleo / ormuz; liquidez |
| 7 | EIA Brent histórico `https://www.eia.gov/dnav/pet/hist_xls/RBRTEd.xls` | 200 XLS | pandas/openpyxl | diaria (rezago) | energia_precios (contraste del Brent) |
| 8 | Federal Register API `https://www.federalregister.gov/api/v1/documents.json?conditions%5Bterm%5D=stablecoin&order=newest` | 200 JSON (174 resultados «stablecoin») | JSON | diaria | ley-eeuu.json (hitos, plazos_norma_occ) |
| 9 | Tesoro EE. UU. FiscalData `https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny?sort=-record_date&page%5Bsize%5D=1` | 200 JSON (deuda total 40,906 B USD a 2026-11-30, Treasury) | JSON | diaria | eeuu-fiscal.json |
| 10 | ESMA registro CASP MiCA `https://www.esma.europa.eu/sites/default/files/2024-12/CASPS.csv` (y ficheros hermanos de emisores EMT/ART) | 200 CSV (200 KB) | CSV | semanal | mica-registro.json / stablecoins por país |
| + | OFAC SDN `https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN.CSV` | 200 CSV | CSV, diff entre días | diaria | regulacion.json / conflictos (sanciones) |
| + | IMF SDMX nuevo `https://api.imf.org/external/sdmx/2.1/dataflow/IMF.STA/COFER` | 200 XML (estructura COFER) | SDMX 2.1; pedir datos con `/data/IMF.STA,COFER/...` [VERIFICAR] clave | trimestral | swift-liquidacion.json (cuota monedas) / indicadores-historia-fmi |

No válidas (no se evadió nada): `consilium.europa.eu/en/rss/` 403, `cftc.gov/rss/PressRoom` 403, `ofac.treasury.gov/recent-actions/rss.xml` 404, HKMA RSS 404, `dataservices.imf.org` sin respuesta (000), `mas.gov.sg/rss/news` devuelve HTML (no RSS), Atlantic Council CBDC Tracker devuelve HTML JS (sin API; [VERIFICAR] si hay datos descargables).

## 4. Ocho tareas priorizadas (prompts cortos)
1. **Refrescar paneles parados** (liquidez, spreads, estres, bis_deuda, banca, depeg). Prompt: «Diagnostica por qué `paneles.json` no refresca liquidez/spreads/estres/bis_deuda/banca/depeg desde el 4 y 8-nov; arregla el script o marca la fuente caída; sin IA.»
2. **COFER + cuota RMB** (swift-liquidacion pendiente). Prompt: «Lee COFER por api.imf.org SDMX y la cuota RMB del Global Currency Tracker; vuelca a swift-liquidacion.json con fuente y fecha; lo no leíble [VERIFICAR].»
3. **CBDC por potencia**. Prompt: «Normaliza cbdc-blockchains.json en una fila por potencia (EE. UU., China, Rusia, Singapur, UE) con estado, cifra, fuente oficial y fecha; vincula a cadenas.json sin crear capas.»
4. **Rusia viva**. Prompt: «Añade a bancos-centrales.json (cbr) tipo clave, RUB/USD-CNY (XML_daily) y últimas notas del RSS del Banco de Rusia; contrasta con medios occidentales; separa HECHO/OPINIÓN.»
5. **Stablecoins por jurisdicción**. Prompt: «Desglosa paneles.json > stablecoins por emisor/jurisdicción (GENIUS, MiCA con CASPS.csv de ESMA, HK, Japón, Singapur) y por moneda de referencia; fuente y fecha por celda.»
6. **Ormuz y sanciones**. Prompt: «Contrasta ormuz-portwatch (3 buques, 11-29) con Brent de FRED/EIA y conflictos-gdelt; añade diff diario de SDN de OFAC; indica rezago y [VERIFICAR] si 0 petroleros es real.»
7. **EE. UU.: Trump y demócratas**. Prompt: «Añade a ley-eeuu.json el seguimiento de votos por partido en CLARITY/GENIUS y la agenda tras midterms (Federal Register API + congress.gov por Chrome si hace falta); caso alcista vs. bajista.»
8. **Trayectorias ex-BIS**. Prompt: «Añade a bancos-centrales.json el campo trayectoria (BIS -> BCE/BdE/Eurosistema) de dirigentes clave con fuente oficial (bios en ecb.europa.eu/bis.org), sin inferir intenciones; [VERIFICAR] fechas.»

Pendiente adicional de menor prioridad: archivar etf-13f-2T-edgar.json, EBA y Eurostat anual, mandatos de 23 países, espana-empleados/votaciones.
