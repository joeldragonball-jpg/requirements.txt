# Auditoría de automatización de datos de la Órbita — 2-dic-2026

Solo lectura. Base: `explorador/frescura.json` (generado 2-dic; 57 verde, 25 amarillo, 7 rojo), mtimes y fechas máximas leídas dentro de cada JSON, `.github/workflows/*.yml`, `mcp scheduled-tasks` (19 rutinas) y docstrings de `scripts/leer_*.py`. Etiquetas: **[H]** hecho comprobado hoy · **[P]** propuesta · **[V]** a verificar.

## Resumen ejecutivo (10 líneas)
1. [H] Ya hay un motor sin IA y gratis: `paneles.yml` (L-V 21:30 UTC) ejecuta ~25 lectores `leer_*` y hace commit solo; 19 commits automáticos desde el 25-nov. Lo diario/semanal de mercado, cadenas, OCDE/BIS, calendario oficial, ESMA y Congreso ya está cubierto.
2. [H] La **frescura real del 83 % de los 89 JSON está en verde o amarillo**; los 7 rojos son series con cadencia lenta (anual/trimestral) o de fuente manual: `bancos-eba` (520 d), `seguridad-eurostat` (cierre 2024, 701 d), `espana-empleados` (305 d), `etf-13f-2T-edgar` (155 d), `mandatos` (135 d), `espana-votaciones` (61 d, receso/ritmo del Congreso), `swift-liquidacion` (41 d).
3. [H] Hay 5 lectores con API pública que **no están en ningún workflow ni rutina** y se lanzan a mano: `leer_fiscal_eeuu` (Treasury+CFTC), `leer_gdelt`, `leer_edgar` (solo lo toca el vigilante a su manera), `leer_bdns`, `leer_contratacion`/`encargos` (mensual PLACSP). Es el primer hueco barato.
4. [H] La rutina de la app solo corre con la app abierta; lo que **depende solo de ella** (voces, cumbres, regulación, datos, en-curso, bancos-centrales, informes) no tiene red de seguridad si el PC está apagado.
5. [H] ETF de XRP: `etf-flujos-diarios.csv` llega a 1-dic (1 día); el bloqueo es SoSoValue (Cloudflare) y W13 lo hace semanal por Chrome. Los emisores son SPA: sin API gratuita estable. [P] Aceptarlo como semanal.
6. [H] Riesgo real de degradación: `espana-empresas.json` (se regeneró con `leer_espana_empresas.py` y mezcla parte manual); hay `validar_manuales.py` y `validar_ids.py` pero **ningún diff de seguridad antes de commit** en `paneles.yml`.
7. [P] Plan: (A) mover 5-6 lectores sin IA a un workflow semanal/mensual nuevo con *guarda de diff*; (B) añadir 3 APIs gratis ya probadas en el repo (FRED, Riksbank, Treasury) a más series; (C) no crear rutinas IA nuevas: cubrir los huecos de `mandatos`, `bancos-eba`, `swift`, `13F-2T` con W16/W19 (existentes).
8. [P] Calendario: los workflows gratis a diario/semana no gastan cuota; solo las rutinas IA ya existentes consumen. Coste adicional estimado de las propuestas: 0 % (A,B) y ~1-2 %/semana si se añade una pasada de W16 trimestral.
9. [P] Alerta de «dato podrido» ya existe en Frescura; falta que avise por Telegram/`bots` cuando un JSON pase de amarillo a rojo en un archivo que debería ser automático.
10. [P] Prioridad inmediata: workflow `lecturas-lentas.yml` (cron semanal, sin IA) + guarda de diff genérica (`scripts/guarda_diff.py`).

---

## 1. Inventario: cómo se actualiza hoy

Leyenda de la columna «Cómo»: **WF-P** = `paneles.yml` (L-V 21:30 UTC, sin IA) · **WF-x** = otro workflow · **RUT-Wn** = rutina de la app (IA, solo con la app abierta) · **SCR** = script local `leer_*` lanzado a mano · **MAN** = manual/Chrome. «Dato» = fecha máxima ≤ hoy leída dentro del archivo o `fecha_dato` de frescura. Cadencia necesaria = D diaria · S semanal · M mensual · T trimestral · A anual · E evento. Hueco = ⚠ si cómo ≠ cadencia.

### 1.1 Mercado, precios, tipos
| Archivo | Contiene | Cómo | Dato (días) | Cad. | Hueco |
|---|---|---|---|---|---|
| precios_vivos.json / precios_r00.json | Precios horarios (cripto, índices) | WF-x `precios.yml` (cada hora, rama `datos`) | 2-dic (0) | D | no |
| precios_historico.json | Histórico de precios | WF-P | 2-dic (0) | D | no |
| paneles.json | Tipos, deuda, FX, estables (grande) | WF-P `actualizar_paneles.py` | 2-dic (0) | D | no |
| indicadores-historia.json | Series macro históricas | WF-P | 2-dic (0) | D/M | no |
| indicadores-manual.json | IPC/paro/PIB EE. UU. (FRED) y resto a mano | WF-P `automatizar_manuales.py` (FRED) + RUT-W01 | 21-nov (11) | M | ⚠ solo EE. UU. automático; RBA, RBNZ, Japón, China, India, Rusia a mano |
| tipos-manual.json | Tipos de bancos centrales | WF-P (Riksbank) + RUT-W01 lunes | 1-dic (1) | E (reuniones) | no |
| bonos-manual.json, calificaciones.json | Subastas, ratings | RUT-W02 (martes) | 1-dic (1) | S | no |
| bolsas.json | Índices bursátiles | WF-P `leer_bolsas.py` | 2-dic (0) | D | no |
| valoracion.json | Valoración sectorial | WF-P | 2-dic (0) | D | no |
| hitos_petroleo.json | Hitos Brent/Ormuz | RUT-W10 sábado | 6-nov (26) | S/E | ⚠ amarillo: lleva 4 sábados sin tocarse |
| ormuz-portwatch.json | Tráfico de Ormuz (IMF PortWatch) | WF-P | 2-dic (0) | S | no |
| ocde-bis.json | OCDE/BIS por país | WF-P | 2-dic (0) | M | no (sobreactualizado) |
| conflictos-gdelt.json | Intensidad de prensa de conflictos | SCR `leer_gdelt.py` | 15-nov (17) | S | ⚠ API sin clave, falta engancharlo |
| eeuu-fiscal.json | Deuda diaria, MTS, COT (CFTC) | SCR `leer_fiscal_eeuu.py` (actualizado 2-dic a mano/rutina) | 2-dic (0) | D/S | ⚠ no está en workflow; hoy depende de que alguien lo lance |
| deuda-fmi.json | Deuda FMI | SCR (`indicadores.py`) | 25-nov (7) | M | ⚠ |
| indicadores-historia-fmi.json / -manual.json | FMI WEO + parte manual | WF-P (parte FMI) / MAN | 5-nov (27) / 31-dic-2025 (19) | T/A | menor |
| fertilizantes-agua.json | Insumos agrícolas | MAN (W10/W16) | 18-nov (14) | M | menor |
| chips-manual.json | Panel chips/IA | MAN | 10-nov (22) | M | ⚠ amarillo, sin dueño |
| liquidez-manual.json | Liquidez (nombre engañoso: lo escribe `leer_liquidez.py`) | WF-P | 2-dic (0) | D | no |

### 1.2 Cripto, cadenas, tokenización
| Archivo | Contiene | Cómo | Dato (días) | Cad. | Hueco |
|---|---|---|---|---|---|
| cadenas.json | Matriz de cadenas/redes (394 KB, mucho manual) | RUT-W22 + W16 + `calcular_captura.py`/`etiquetar_cadenas.py` | 2-dic (0) | S | no (mixto) |
| cadenas-onchain.json | TVL, volumen, RWA on-chain (DefiLlama/XRPL…) | WF-P `leer_onchain.py` | 2-dic (0) | D | no |
| cadenas-token.json | Liquidez de tokens | WF-P | 2-dic (0) | D | no |
| cadenas-validadores.json / .jsonl | Validadores XRPL/Stellar | WF-P `leer_validadores.py` | 2-dic (0) | D | no |
| cadenas-incidentes.json | Caídas e incidentes | WF-P `leer_incidentes.py` | 29-nov (3) | D | no |
| cadenas-gobernanza.json | Votos/enmiendas | WF-P `leer_gobernanza.py` | 2-dic (0) | D | no |
| cadenas-pistas.json | Pistas/señales | RUT-W22 | 29-nov (3) | D | no |
| tokenizado.json | RWA tokenizado (RWA.xyz o similar) | WF-P `leer_tokenizado.py` | 2-dic (0) | D | no |
| rendimientos-defillama.json | Rendimientos DeFi | WF-P | 2-dic (0) | D | no |
| rendimientos.json | Rendimientos (versión manual/IA) | RUT-W16 | 19-nov (13) | M | ⚠ solapado con el anterior |
| rwa-por-cadena-manual.json | RWA por cadena | MAN/W16 | 14-nov (18) | M | ⚠ amarillo |
| profundidad-multidivisa.json / -historial.jsonl | Profundidad de libros | WF-P `leer_profundidad.py` | 2-dic (0) | D | no |
| comparativa-liquidacion.json | Comparativa de liquidación | WF-P | 2-dic (0) | M | no |
| corredores-liquidez.json, pais-corredores.json, empresas-redes.json, aporta-redes.json, escenarios-redes.json, interconexion.json | Capa de análisis «Cadenas» (corredores, empresas, escenarios) | MAN (tareas C264+, W16) | 15–22-nov (10–17) | M/E | ⚠ sin cadencia fija; amarillo, normal para análisis |
| cbdc-blockchains.json, swift-liquidacion.json, tokenizacion-instituciones.json | CBDC, SWIFT, instituciones | RUT-W16 (día 10) | 1-dic / 22-oct / 21-nov | M | swift rojo (41 d) |
| mica-registro.json | Registro MiCA (ESMA CSV) | WF-P `leer_esma_mica.py` | 2-dic (0); mtime 2-dic | S | no |
| reservas.json | Reservas stablecoins/oficiales | MAN/W16 | 25-nov (7) | M | menor |
| etf-flujos-diarios.csv | Flujos diarios ETF XRP (5 fondos) | RUT-W13 lunes (Chrome, SoSoValue) | 1-dic (1) | S | ⚠ bloqueo Cloudflare; ver §4 |
| etf-flujos.json / etf-historial.jsonl | Instantáneas de emisores (flujo = Δ acciones × NAV) | SCR `leer_etf_flujos.py` (args por Chrome) + `etf_historial.py` | 25-nov (7) | S | ⚠ manual |
| etf-13f.json, gestoras-13f.json, etf-13f-2T-edgar.json | 13F de ETF y gestoras | MAN/RUT trimestral (EDGAR) | 30-sep / 22-nov / 30-jun (11/10/155) | T | etf-13f-2T rojo: nadie lo regenera |
| edgar.json | Filings SEC sobre XRP/XLM/Ripple (30 d) | WF-x `edgar.yml` (vigilante) + SCR `leer_edgar.py` | 2-dic (0) | D | no |

### 1.3 Regulación, voces, cumbres, noticias
| Archivo | Contiene | Cómo | Dato (días) | Cad. | Hueco |
|---|---|---|---|---|---|
| regulacion.json (341 KB) | Matriz regulatoria por país | RUT-W03 (mié) + W13 + W22 | 2-dic (0) | S | no |
| ley-eeuu.json | GENIUS/CLARITY etc. | RUT-W22 + vigilantes BOE/Federal Register (alertas) | 30-nov (2) | E | no |
| datos.json (467 KB) | Hechos [P] de la Órbita | RUT-W12 diaria + R00 + `noticias_a_orbita.py` (WF-P) | 2-dic (0) | D | no |
| noticias-archivo.json | Archivo de noticias del bot | WF-P `noticias_a_orbita.py` (bot de noticias usa IA en `noticias.yml`, decisión de Joel de mantenerlo) | 2-dic (0) | D | no |
| voces.json (478 KB) | Voces, predicciones, desmentidos | RUT-W20/W20b diarias + W06 + W18 | 2-dic (0) | D | no |
| cumbres.json (661 KB) | Cumbres y declaraciones | RUT-W21 diaria + W14 | 2-dic (0) | D/E | no |
| bancos-centrales.json | Dirigentes, calendario, postura | RUT-W21 | 1-dic (1) | D/E | no |
| en-curso.json | Qué está en producción o por entrar en vigor | RUT-W22 diaria (23:03) | 2-dic (0) | D | no |
| elecciones.json, mandatos.json | Elecciones y mandatos | RUT-W14/W18 | 29-nov / 20-jul (3/135) | E/T | mandatos rojo |
| calendario-oficial.json (+ .ics BLS) | Fechas oficiales (BLS, Fed, BCE…) | WF-P `leer_calendario_oficial.py` | 2-dic (0) | S | no |
| fichas-activos.json, paises.json, centro.json, enlaces.json, mapa/paneles .html | Fichas, países, enlaces | MAN + `leer_ocde_bis.py` (paises) | 19-nov (13) / 29-nov / 28-oct / 29-nov | M/T | centro.json 35 d (sin dueño); fichas 13 d |
| prueba-datos.json | Exportación de prueba de la Órbita | `exportar_prueba_orbita.py` | n/a | — | prueba, ignorar |

### 1.4 España
| Archivo | Contiene | Cómo | Dato (días) | Cad. | Hueco |
|---|---|---|---|---|---|
| espana.json | Fiscal Eurostat + manual | SCR `espana_fiscal.py` (mtime 2-dic) | 2-dic (0) | T/A | no |
| espana-manual.json (100 KB) | Cifras sin API (AEAT, SEPE…) | MAN/Chrome | 22-nov (10) | M | ⚠ a mano |
| espana-macro.json | PIB, paro, IPC, deuda | MAN/Chrome (BdE/INE) | 19-nov (13) | M | ⚠ INE tiene API (Tempus) |
| espana-energia.json / espana-energia-vivienda.json | Energía, vivienda | MAN / WF-P `leer_espana_energia.py` | 19-nov (13) / 2-dic (0) | M/D | energia.json manual |
| espana-pensiones.json | Pensiones | MAN (mensual, SS) | 18-nov (14) | M | ⚠ |
| espana-recaudacion.json | AEAT mensual | MAN (`espana_recaudacion.py` sin red) | dic-2025 «periodo»; lectura 14-nov (18) | M | ⚠ cierre mensual publicado cada ~mes |
| espana-presupuesto.json (390 KB) | IGAE/PGE | MAN (C64+; no sincronizar a ciegas) | 19-nov (13) | A | normal |
| espana-subvenciones.json | BDNS concesiones | SCR `leer_bdns.py` | 16-nov (16) | M | ⚠ sin workflow |
| espana-contratacion.json | PLACSP adjudicaciones y encargos | SCR `leer_contratacion.py`/`leer_encargos.py` (zip mensual) | 22-nov (10) | M | ⚠ sin workflow |
| espana-mortalidad.json | INE defunciones | WF-P `leer_mortalidad_ine.py` | 2-dic (0) | S | no |
| espana-pagos.json | Pagos y cuentas (BdE) | WF-P | 2-dic (0) | M | no |
| espana-politica.json, espana-votaciones.json | Congreso, votaciones | WF-P `leer_congreso.py` / `leer_votaciones_congreso.py` | 26-nov (6) / 2-oct (61) | S/E | votaciones rojo por falta de votaciones nuevas [V]: comprobar si es receso o fallo del lector |
| espana-judicial.json | Poder Judicial | WF-x `poder-judicial.yml` **con cron comentado** (Joel decidió) | 13-nov (19) | S | ⚠ desactivado a propósito |
| espana-leyes.json | BOE leyes | RUT + `vigilante_boe.py` (alertas) | 21-nov (11) | S | ⚠ el vigilante avisa por Telegram, no escribe el JSON |
| espana-investigaciones.json | Investigaciones | MAN/IA | 18-nov (14) | E | normal |
| espana-vivienda.json | Vivienda (INE/MIVAU) | MAN | 21-nov (11) | T | normal |
| espana-empresas.json | Empresas públicas + comparador CCAA | SCR `leer_espana_empresas.py` (parte manual dentro del script) | 13-nov (19) | T | riesgo de degradación (§5) |
| espana-empleados.json | Empleados públicos | MAN | 31-ene-2026 (305) | A/T | rojo; no hay fuente periódica asignada |
| espana-subvenciones / seguridad-eurostat.json | Eurostat seguridad | WF-P `leer_seguridad_eurostat.py` | cierre 2024 (701 d) | A | rojo normal: Eurostat no ha publicado 2025 [V] |
| estabilidad.json / estabilidad-manual.json | Banco Mundial + Eurostat + lecturas | SCR `estabilidad.py` | 11-nov (21) | T/A | amarillo |
| bancos-eba.json, pruebas-bancos.json | Transparencia EBA / pruebas de estrés | `preparar_bancos_eba.py` (manual) | jun-2025 (520) / 12-nov | A | EBA: comprobar edición 2026 (se publica normalmente en dic) |

### 1.5 Paneles/vistas dependientes
| Vista | Datos de los que depende | Riesgo |
|---|---|---|
| `explorador/vistas.html` (Órbita PC, se construye con `construir_orbita.py` a `docs/orbita/index.html`) | casi todos los JSON arriba; `espana.json`, `cadenas.json`, `precios_historico.json`, `indicadores-historia.json`, `fichas-activos.json` los cita varias veces | un JSON roto = pestaña vacía |
| `docs/movil/` (`data.json`, `seguimiento.json`, `index.html`) | resumen de la Órbita + tareas + `frescura` + `bots` + `cuota` | lo regeneran WF-P y las rutinas |
| `paneles.html` / `mapa.html` | `paneles.json`, `paises.json`, `ocde-bis.json` | — |
| Alertas Telegram | workflows alertas, onchain, escrow, edgar, federal-register, boe, despertador, eventos | independientes, sin IA (salvo noticias, verificar, cerebro, revisión) |

Workflows con IA (cuestan): `noticias.yml` (cada hora, decisión de Joel de mantener), `verificar.yml`, `cerebro.yml`, `revision.yml` (dom.). El resto es gratis. [H]

---

## 2. Huecos priorizados (resumen)
| # | Hueco | Gravedad |
|---|---|---|
| 1 | 5 lectores con API pública sin workflow: `leer_fiscal_eeuu`, `leer_gdelt`, `leer_bdns`, `leer_contratacion`, `leer_encargos` | media: datos 10-17 d viejos |
| 2 | España macro/pensiones/recaudación/energía a mano pese a que INE, SS, AEAT, BdE, REE tienen APIs/CSV | media |
| 3 | 13F trimestral y 13F-2T sin dueño (rojo 155 d) | media (trimestral: 15-feb/mayo/ago/nov) |
| 4 | ETF XRP depende de Chrome + Cloudflare | alta pero sin solución limpia |
| 5 | `espana-judicial.json` apagado (decisión de Joel) | baja |
| 6 | `mandatos.json`, `bancos-eba.json`, `swift-liquidacion.json`, `centro.json`, `chips-manual.json`: sin rutina clara | baja-media |
| 7 | No hay guarda de diff antes del commit automático | alta (riesgo de degradación) |
| 8 | Rutinas IA dependen de que la app esté abierta | media (un día sin PC = un día sin W20-W22) |

---

## 3. Plan de automatización

### 3.1 Pasar a script/API sin IA (coste de cuota 0 %)
Todo con GitHub Actions gratis (repo público = minutos ilimitados) y `permissions: contents: write`, mismo patrón que `paneles.yml`. [P]

| Prioridad | Dato | Endpoint público y gratuito (sin clave salvo indicación) | Enganche |
|---|---|---|---|
| A1 | EE. UU. fiscal (deuda diaria, MTS) + CFTC COT | Treasury Fiscal Data `api.fiscaldata.treasury.gov/services/api/fiscal_service/...`; CFTC publicreporting `publicreporting.cftc.gov` | añadir `leer_fiscal_eeuu.py` a `paneles.yml` (ya existe, solo falta el paso y el `git add`). COT sale viernes: diario basta |
| A2 | Prensa de conflicto GDELT | `api.gdeltproject.org/api/v2/doc/doc` (1 petición/5 s) | workflow semanal domingo; el script ya espera entre peticiones |
| A3 | Macro EE. UU. ampliada | FRED `fred.stlouisfed.org/graph/fredgraph.csv?id=...` (ya usa curl UA, funciona); añadir tipos Fed (DFF), 10 años (DGS10), M2, desempleo | ampliar `automatizar_manuales.py` (ya en WF-P) |
| A4 | Tipos BCE / curva euro / FX | BCE SDW `data-api.ecb.europa.eu/service/data/{flujo}/{serie}?format=csvdata` (p. ej. FM/D.U2.EUR.4F.KR.MRR_FR.LEV) | ampliar `automatizar_manuales.py` o `actualizar_paneles.py` |
| A5 | Eurostat (anuales y mensuales: deuda, déficit, HICP, seguridad) | `ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{código}?format=JSON` | `leer_seguridad_eurostat.py` ya existe; añadir comprobación mensual de «¿edición nueva?» para quitar el falso rojo |
| A6 | España macro (paro EPA, IPC, PIB, defunciones) | INE Tempus `servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{cod}?nult=N` (ya usado en `leer_espana_empresas`/`leer_mortalidad_ine`) | reutilizar para `espana-macro.json`, partes numéricas; la parte de lecturas sigue a mano |
| A7 | BdE (deuda, balanza, tipos) | `app.bde.es/bierest/resources/srdatosapp/datosSerie?...` / BIEST (ya usado vía `paneles.json`) | ampliar |
| A8 | Presupuestos/IGAE, recaudación AEAT | AEAT y IGAE publican PDF/XLS mensuales (no API): [P] comprobación automática de «¿hay informe nuevo?» por la URL de índice + aviso, el volcado sigue manual | script `avisa_nueva_edicion.py` (solo detecta, no escribe datos) |
| A9 | BDNS y PLACSP | BDNS `infosubvenciones.es/bdnstrans/api/...`; PLACSP zips mensuales (`contrataciondelestado.es`) | workflow mensual día 3-5 (`leer_bdns.py`, `leer_contratacion.py --mes AAAAMM`, `leer_encargos.py`) |
| A10 | BOE | BOE API `boe.es/datosabiertos/api/boe/sumario/AAAAMMDD` (sin clave) | `vigilante_boe.py` ya corre 2×/día: [P] que además escriba hits a `espana-leyes.json` en una rama de revisión, no directo |
| A11 | ESMA MiCA | CSV ESMA (ya en WF-P) | no hace falta |
| A12 | SEC EDGAR 13F | `data.sec.gov/submissions/CIK{...}.json` + `efts.sec.gov/LATEST/search-index?...` con User-Agent identificado | workflow trimestral (días 15-20 de feb/may/ago/nov); `leer_edgar.py` ya usa UA propio |
| A13 | DeFiLlama, XRPL, Stellar, CoinGecko | DeFiLlama `api.llama.fi` y `stablecoins.llama.fi`; XRPL JSON-RPC `s1.ripple.com:51234`; Stellar Horizon `horizon.stellar.org`; CoinGecko `api.coingecko.com/api/v3` (límite 10-30 req/min sin clave) | ya en WF-P (`leer_onchain`, `leer_validadores`, `leer_xrpl`); no falta |
| A14 | RWA.xyz | sin API gratuita estable [V]; `tokenizado.json` ya lo resuelve por otra vía | no tocar |
| A15 | EIA petróleo | `api.eia.gov/v2/...` **requiere clave gratuita** (secreto `EIA_API_KEY`, la crea Joel; yo no la veo) | alternativa sin clave: FRED `DCOILBRENTEU`, `DCOILWTICO` |
| A16 | ETF XRP | emisores = SPA, SoSoValue = Cloudflare. Sin endpoint gratuito fiable. [P] Probar CoinGlass/CryptoRank públicas solo como [S]; si no, semanal por Chrome (W13) | ver §3.3 |

Cómo enganchar: [P] crear `.github/workflows/lecturas-lentas.yml` con dos `schedule` (semanal domingo 06:00 UTC; mensual día 4) que ejecute A1/A2/A9 y haga commit con **la guarda del §5**. Alternativa local sin IA: tarea de Windows (`schtasks`) que ejecute `python scripts/...`; peor que Actions porque también necesita PC encendido.

### 3.2 Solo útil con IA (rutina nueva o existente, sin duplicar W20-W22)
| Contenido | Rutina | Propuesta |
|---|---|---|
| Voces, predicciones, desmentidos | W20/W20b/W06 (ya) | no tocar |
| Cumbres y bancos centrales | W21 (ya) | no tocar |
| En curso, regulación pendiente | W22 + W03 (ya) | no tocar |
| `mandatos.json` (rojo 135 d), `bancos-eba.json` (EBA), `swift-liquidacion.json`, `centro.json`, `chips-manual.json`, `fertilizantes-agua.json` | W16 mensual (día 10) | [P] **ampliar el checklist de W16** con estos 6 archivos (1 línea por archivo); sin crear rutina |
| Revisión de `espana-*` manuales (pensiones, macro, empleados, investigaciones, vivienda, empresas) | no existe | [P] **una sola rutina nueva mensual «W23 · España mensual» (día 12, tras AEAT/INE/SS)**; solo las partes sin API; ~3-4 % de cuota/mes. No semanal. |
| ETF 13F (trimestral) | W16 o W19 | [P] añadir al calendario: feb/may/ago/nov día 18 |
| Cierre anual EBA / Eurostat | W19 diciembre (día 10) | [P] añadir comprobar EBA 2026 y Eurostat 2025 |

### 3.3 Bloqueado (no evadir)
| Fuente | Bloqueo | Qué hacer |
|---|---|---|
| SoSoValue (ETF XRP) | Cloudflare | W13 lo intenta por Chrome; si sale la verificación, anotar «bloqueado» y buscar [S] en otra fuente |
| Emisores ETF (bitxrpetf.com, 21shares) | SPA, sin API | leer en Chrome; semanal |
| RBA, RBNZ | bloquean scripts | mensual a mano con Chrome (W01) |
| Poder Judicial | decisión de Joel: cron apagado | reactivar solo si Joel lo pide |
| RWA.xyz | sin API pública fiable [V] | no |
| ACLED | requiere cuenta | no |

### 3.4 Calendario semanal propuesto
Hora Madrid (invierno). Lo gratis no consume cuota. «≈%» = estimación de cuota semanal en las rutinas IA (orden de magnitud, [V] con `get_usage` real).

| Día | Hora | Qué | Tipo | ≈ % cuota |
|---|---|---|---|---|
| L–V | 22:30 | WF-P (ya) + paso nuevo `leer_fiscal_eeuu` | Actions | 0 |
| Cada hora | :07 | precios (ya) | Actions | 0 |
| Diario | 06:44 / 08:07 / 12:35 / 19:11 / 22:00 / 23:03 | W20, R00 apertura, W21, W20b, R00 cierre, W22 (ya) | rutinas app | ya contabilizado |
| Lun | 09:04–09:37 | W01 tipos, W13 cobertura + ETF XRP (ya) | app | ya |
| Mar | 09:10 | W02 deuda (ya) | app | ya |
| Mié | 09:04 | W03 países (ya) | app | ya |
| Jue | 09:08 | W05 verificación (ya) | app | ya |
| Vie | 09:14 | W06 voces/W09 resumen (ya) | app | ya |
| Sáb | 10:06 | W10 energía (ya) | app | ya |
| Dom | 07:00 | **nuevo** `lecturas-lentas.yml` semanal: GDELT, DeFiLlama extra, comprobador de «edición nueva» (A8) | Actions | 0 |
| Dom | 11:05 | W14 cierre calendario (ya) | app | ya |
| Día 3 | 10:00 | W15 parecido (ya) | app | ya |
| Día 4 | 07:00 | **nuevo** workflow mensual: BDNS, PLACSP, encargos | Actions | 0 |
| Día 10 | 10:00 | W16 capas lentas (ya) + checklist ampliado (§3.2) | app | +0,5-1 |
| Día 12 | 10:00 | **nuevo** W23 España mensual (solo si Joel lo aprueba) | app | +3-4 /mes |
| Trimestral | 15-20 ene/abr/jul/oct | W17, W18 (ya); 13F (A12) | app/Actions | 0 extra |

Resumen del coste: propuestas gratis = 0 %; W23 ≈ 3-4 % una vez al mes (≈ 1 %/semana en media). [P]

---

## 4. ETF de XRP: veredicto
[H] CSV hasta 2026-12-01 (1 día). W13 ya está reconfigurada para leerlo lunes. [P] Mantener semanal: no hay fuente gratuita sin bloqueo. Añadir a Frescura un umbral propio de «7 días» (ya añadido por commit 3866e2c5) y que el movil muestre el aviso. Si el lunes sale Cloudflare: [S] desde prensa/CoinGlass y anotarlo.

## 5. Riesgos de degradación y comprobaciones
[H] `paneles.yml` hace `git add` de ~30 JSON y commit sin comparar con la versión anterior; ya ocurrió con `espana-empresas.json` (regenerado por el script con la parte manual perdida/reescrita). [H] Existen `validar_manuales.py`, `validar_ids.py` y `comprobar_enlaces.py`, pero no se ejecutan antes del commit automático [V: confirmar leyendo el workflow completo].

Propuestas (todas sin IA):
1. **Guarda de diff genérica** `scripts/guarda_diff.py archivo.json`: antes de aceptar la salida de un lector, comparar con `git show HEAD:archivo` y abortar el cambio de ese archivo si: tamaño cae >30 %, desaparecen >10 % de las claves de primer nivel, una serie pierde puntos, o una fecha de dato retrocede. Aplicar por archivo (revertir con `git checkout -- archivo`) y anotar en `docs/movil/seguimiento.json` (clave `bots`) el aviso.
2. **No sobrescribir campos manuales:** los lectores con parte manual (`espana-empresas`, `espana-manual`, `estabilidad`, `indicadores-manual`) deben escribir solo los campos listados («si FRED trae periodo más NUEVO», como ya hace `automatizar_manuales.py`) y nunca el archivo entero. [P] Test: `validar_manuales.py` antes de commit.
3. **Un campo `lectura` y `fuente` por bloque** para que Frescura distinga «dato nuevo» de «solo se releyó» (ya hay `origen: lectura/dato`).
4. **Alerta de rojo en automáticos:** si un archivo con lector en WF-P pasa a amarillo (>7 d) avisar por Telegram desde `despertador/` (sin IA).
5. **Rama de revisión para lo delicado** (`espana-leyes`, `regulacion`): el script abre un PR/rama `datos` y Joel hace merge; no escribir directo en `main` desde el vigilante BOE.
6. **Rutinas de IA que tocan JSON:** conservar formato (indent, CRLF), no borrar filas; ya lo dice W13. Añadir a todas `python scripts/validar_manuales.py` antes de cerrar [P].
7. **Falsos rojos:** `seguridad-eurostat` (cierre anual 2024), `espana-recaudacion` (periodo dic-2025 vs lectura de 14-nov), `espana-votaciones` (recesos) deberían juzgarse por «fecha de lectura» o por periodicidad, no por el dato. Ya hay lógica en `frescura_explorador.py` (campo `periodico`): ampliarla a los 7 rojos.

## 6. Orden de trabajo sugerido
1. (30 min, 0 %) `leer_fiscal_eeuu.py` al `paneles.yml` + `git add` de `eeuu-fiscal.json`.
2. (1 h, 0 %) `guarda_diff.py` y engancharla a `paneles.yml`.
3. (1 h, 0 %) Workflows `lecturas-lentas.yml` (semanal: GDELT) y mensual (BDNS, PLACSP, encargos).
4. (1 h, 0 %) Ampliar `automatizar_manuales.py` con BCE SDW y FRED extra (A3, A4).
5. (30 min) Ampliar checklist de W16 y W19 con los 6 archivos sin dueño y EBA/Eurostat.
6. Decidir con Joel: ¿W23 España mensual? ¿reactivar poder judicial?
7. Comprobar [V]: por qué `espana-votaciones` marca 2-oct; si `paneles.yml` valida antes de commit; fecha de la edición EBA 2026.

*Limitaciones: no se leyó ningún JSON entero; las fechas salen de un barrido de patrones `AAAA-MM-DD` ≤ hoy y de `frescura.json`; el «≈ %» de cuota es orden de magnitud, no medido.*
