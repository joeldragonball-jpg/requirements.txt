# Accesos que fallan con curl o con el navegador integrado y se prueban con la extensión de Chrome (Claude in Chrome)

Regla de Joel (29-oct-2026): lo bloqueado para APIs o webs se intenta con la extensión de Chrome (navegador real, sin saltar controles anti-bots ni captchas). Descargar un archivo pide su OK. Estado de la prueba entre paréntesis.

| Tarea | Qué falta | Dónde probar con Chrome | Estado |
|---|---|---|---|
| D03 Francia | Curva OAT 2, 5 y 30 a | aft.gouv.fr: «OATs key figures» (`/en/principaux-chiffres-oat`) solo da histórico de subastas en XLS; TEC 10 en portada (4,94 % el 28-oct) | HECHO 29-oct: XLS descargado con OK de Joel (quedó como .tmp en Descargas) y volcado a `explorador/bonos-manual.json` (3, 5, 10 y 30 a de subasta). Falta curva secundaria diaria |
| D05 Francia 30 a | Subasta o secundario a 30 a | Mismo XLS de la AFT | HECHO 29-oct: 4,55 % (subasta 4-jun-2026, OAT 2057) |
| D02 Alemania | Serie Bund 2, 5, 10, 30 a (Svensson) | `api.statistiken.bundesbank.de` (clave `BBSIS.D.I.ZAR.ZI.EUR.S1311.B.A604.R10XX…`), Finanzagentur | Chrome no cargó (la navegación no salió de la página anterior); curl y navegador integrado: ECONNRESET. Repetir a mano en Chrome o desde otra red |
| D01 Italia | Serie diaria BTP 2/5/10/30 a | Banca d'Italia infostat/BDS y Borsa Italiana (consulta interactiva) | Sin probar |
| D06 Bancos | Cortes recientes de exposición soberana y alcance de «soberano» | `edap-public.eba.europa.eu` (Pillar 3 Data Hub) | Sin probar |
| C56 | PIB 3T y PCE sept. (BEA 29-oct) | bea.gov (release del 29-oct) | Sin probar (no indexado a las 10:00) |
| C56 | Moody's A2 a RLUSD | moodys.com | Sin probar |
| C56 | Documento OCC del banco de Ripple | occ.gov (decisiones corporativas) | Sin probar |
| W05/W08 | Sección 404 CLARITY, cloture, MEI y escala del ahorro en BOE | congress.gov, senate.gov, boe.es | BOE HECHO 31-oct (MEI y art. 66); congress.gov y senate.gov bloquean Chrome |

Resuelto por navegador: D04 China (ChinaBond, navegador integrado, 29-oct).

## 31-oct-2026 (W03 bloques A-C)
- **bcb.gov.br (normativos de Brasil): FUNCIONA con Chrome.** Abrir `exibenormativo?tipo=Resolução%20BCB&numero=NNN`, esperar 4 s y leer `document.body.innerText` con `javascript_tool` en trozos (la salida se corta a ~1.500 caracteres; buscar por `indexOf('Art. N')`). Leída la Res. 589.
- **PDF de finma.ch en Chrome: NO funciona** (el visor de PDF es una extensión de Chrome: `get_page_text` y las capturas fallan). Probar la página HTML de FINMA o descargar el PDF con el OK de Joel.
- **31-oct (verificaciones atrasadas), para probar con Chrome:** senate.gov (roll call del cloture 49-50) y congress.gov (sección 404 de CLARITY) dan 403 al lector; tse.jus.br (resultado de la 2.ª vuelta) y moodys.com (A2 de RLUSD) no cargan; BOE: art. 66 LIRPF (el texto se corta; abrirlo por su ancla en boe.es) y calendario del MEI (art. 127 bis LGSS dice 1,2 puntos sin año: buscar la disposición transitoria). Whitehouse.gov no recoge la frase de Trump del 9-oct.

## 31-oct-2026 (resultado de la prueba con Chrome)
- **boe.es: FUNCIONA.** `boe.es/buscar/act.php?id=BOE-A-...&tn=1` y leer `document.body.innerText` con `javascript_tool` (buscar con `lastIndexOf('Artículo N.')`; la salida se corta, pedir trozos). Última actualización del texto consolidado de la LIRPF: 07/10/2026.
  - **Art. 66 LIRPF (escala estatal del ahorro, 66.1): 9,5 % hasta 6.000 € · 10,5 % hasta 50.000 € · 11,5 % hasta 200.000 € · 13,5 % hasta 300.000 € · 15 % en adelante.** Para no residentes (66.2): 19/21/23/27/30 %. Última modificación: Ley 7/2024 (DF 7.1), con efectos desde 1-ene-2025. Sumada la parte autonómica de escala supletoria da 19-30 %. Cerrado (la parte autonómica depende de cada comunidad).
  - **MEI (LGSS, disp. transitoria 43.ª): 2026 = 0,90 puntos (0,75 empresa + 0,15 trabajador)**; 2027: 1,00; 2028: 1,10; 2029: 1,20; 2030-2050: 1,20. El art. 127 bis solo dice 1,2 (régimen final). Cerrado.
- **congress.gov: BLOQUEADO** (Cloudflare «Sorry, you have been blocked», Chrome también). Sección 404 de CLARITY sigue [VERIFICAR].
- **senate.gov: BLOQUEADO** («Unauthorized», alerta de seguridad al webmaster). Cloture 49-50 sigue [VERIFICAR]. No insistir ni saltar el control.
- **moodys.com: no encontró la página** (URL genérica); la calificación de RLUSD no está en la web pública sin cuenta. Sigue [VERIFICAR]; buscar nota de prensa de Ripple/Moody's.
- **resultados.tse.jus.br:** carga pero es una app que exige elegir elección a mano; no leída. Pendiente: probar con clic o fuente alternativa (g1/Agência Brasil como [S]).

## 4-nov-2026 (C120: Interior, DGT, Trabajo y EFFIS con Chrome)
- **EFFIS (incendios): FUNCIONA.** `forest-fire.emergency.copernicus.eu/apps/effis.statistics/estimates`; elegir país en la lista y leer con `get_page_text`: sale la tabla anual completa (ha quemadas y nº de incendios 2006-2026). España: 2025 = 393.079 ha / 350 incendios; 2026 (hasta el 4-nov) = 301.651 ha / 470. Volcado a `espana-manual.json` (`incendios_effis`).
- **dgt.es: FUNCIONA.** La portada (`/inicio/`) trae «Datos de la siniestralidad vial 2025»: 1.775 fallecidos (-1 %), 9.888 hospitalizados (+3 %), 478,6 M desplazamientos largo recorrido; datos consolidados urbano + interurbano. Volcado a `siniestralidad_vial_dgt`. Un acceso directo a `/menusecundario/dgt-en-cifras/` se quedó sin leer (la página cambió de dominio durante la lectura y el control de seguridad de la herramienta lo cortó); no insistir.
- **Trabajo (accidentes laborales): FUNCIONA.** La URL antigua `mites.gob.es/estadisticas/eat/welcome.htm` ya no sirve; la nueva es `mites.gob.es/es/estadisticas/condiciones_trabajo_relac_laborales/EAT/welcome.htm`. Último avance: enero-agosto 2026. XLSX descargado con OK de Joel el 4-nov (407 KB, `curl` funciona sin Chrome) y leído con zipfile + XML (no hay openpyxl): hojas ATR-R1 (accidentes con baja: 413.708, +2,5 %) y ATR-R2 (mortales: 498, +1,8 %). Volcado a `siniestralidad_laboral_trabajo`.
- **Interior (criminalidad): CARGA, datos sin leer.** `estadisticasdecriminalidad.ses.mir.es/publico/portalestadistico/balances` lista hasta el 2.º trimestre de 2026, pero los datos están en una app interactiva PC-Axis (JAXI, `datos.html?type=jaxi&path=/DatosBalanceAnt/20262/`) que no devolvió texto. Opciones: clicar a mano o pedir el PDF/Excel de «Series anuales» con tu OK.
- **Interior, 2.º intento (6-nov): sigue SIN LEER (sin datos volcados).** La app JAXI va en un iframe de otro origen: `get_page_text` solo devuelve el marco («Estadisticas de: Segundo trimestre»), la captura de pantalla se colgó y `javascript_tool` bloquea la URL del iframe. Si se entra por URL directa (`datos.html?...`) o por `/jaxi/menu.do`, redirige a la portada; hay que llegar por clic desde `/balances` y aceptar/rechazar cookies (se rechazaron). `interior.gob.es/opencms/es/prensa/...` muestra «Verificación de seguridad en curso» (anti-bot): no se saltó. Hay PDF oficial de cada balance en `/publico/portalestadistico/publicaciones.html` (2.º trim. 2026 y 4.º trim. 2025, entre otros), pero al abrirlo en Chrome vuelve a la página de publicaciones (descarga forzada): no se descargó sin OK. Siguiente paso: Joel abre `https://estadisticasdecriminalidad.ses.mir.es/publico/portalestadistico/publicaciones.html` y descarga los PDF «Balance de Criminalidad Cuarto Trimestre 2025» y «Segundo Trimestre 2026» (o da el OK para bajarlos con `curl` y leerlos con pdf); el 4.º trimestre da el año 2025 cerrado y el 2.º trim. 2026 el acumulado a junio.
- Ninguna fuente pidió captcha ni mostró bloqueo anti-bots (salvo interior.gob.es, 6-nov, con verificación de seguridad).

- **5-nov (W05D):** sec.gov OK en Chrome: el texto completo de EDGAR (efts.sec.gov/LATEST/search-index?q=...&dateRange=custom&startdt=..&enddt=..) devuelve JSON legible y los documentos de /Archives/ cargan. eia.gov carga, pero la tabla histórica del Brent (RBRTED) es enorme: no usar get_page_text. senate.gov sigue bloqueado.

- **5-nov (C140, mandatos):** thepresidency.gov.za abre en Chrome (portada: investidura de Ramaphosa el 19-jun-2024; las URL /former-presidents y /president-cyril-ramaphosa dan 404). presidencia.gob.sv: bloqueo Cloudflare. presidenri.go.id: verificación anti-bots (no se salta). presidency.eg: carga sin texto útil. presidencia.gob.cu: sin texto. boletinoficial.gob.ar: cambia de dominio al leer, sin leer. Sin Chrome ni web-fetch: sis.gov.eg (certificado), asamblea.gob.sv (certificado), tsj.gob.ve y state.gov (403).

- **6-nov (C140, con VPN de EE. UU. de Joel):** presidencia.gob.sv ya abre en Chrome (pagina /presidente-de-la-republica/ con la toma de posesion del 1-jun-2019). casarosada.gob.ar cambia de dominio y deja la pestana colgada; boletinoficial.gob.ar cambia de dominio y la herramienta lo corta: sin leer.
- **6-nov (VPN de EE. UU.):** presidenri.go.id abre en Chrome (sin captcha) pero no tiene pagina de perfil ni fecha de investidura; solo noticias (cabinet de dos anos, 21-oct-2026). presidency.eg/en carga solo el pie de pagina (JS); presidencia.gob.cu sin texto.
- **6-nov (VPN en Argentina):** boletinoficial.gob.ar ya abre en Chrome. Edicion por dia: /seccion/primera/AAAAMMDD; detalle: /detalleAviso/primera/<id>/AAAAMMDD. Decreto 2/2023 (10-12-2023, publicado 11-12) leido. casarosada.gob.ar no se reintento.
- **6-nov (Cuba):** la raiz https://www.presidencia.gob.cu/ sale en blanco, pero https://www.presidencia.gob.cu/es/ abre (menu Presidencia/Gobierno/Noticias). No hay biografia con fecha: solo la Ley 136/2020 y noticias. Usar siempre la ruta /es/.
- **6-nov (Egipto):** https://www.presidency.eg/en/ abre en Chrome si se espera ~6 s (la primera vez salia solo el pie). Paginas utiles: /en/الرئاسة/الرئيس/ (Sisi, octavo presidente) y /en/الرئاسة/الرؤساء-السابقون/ (fechas de Mubarak, SCAF, Morsi y Mansour; se despliegan al leer el texto).
- **6-nov (Egipto):** https://www.presidency.eg/en/ abre en Chrome si se espera ~6 s (la primera vez salia solo el pie). Paginas utiles: /en/ + "The President" y "Former Presidents" (fechas de Mubarak, SCAF, Morsi y Mansour; se despliegan al leer el texto).

- Interior (criminalidad), 6-nov-2026: la vía que funciona es que Joel descargue los PDF de publicaciones.html (Balance de Criminalidad 4T 2025 y 2T 2026) a Descargas; el texto se extrae del PDF (Word, texto plano, ~519 bloques) sin Chrome. La app JAXI y interior.gob.es siguen sin servir.

## 6-nov-2026 (C79: Tesoro, AIReF, IGAE, BDNS, Transportes/Adif con Chrome)
- **Tesoro (403 a curl): FUNCIONA en Chrome.** `tesoro.es/deuda-publica/estad%C3%ADsticas-mensuales` lista los PDF/XLSX (rutas `/documents/d/tesoro/01-pdf` nominal, `02-pdf` vida media, `03-pdf` tipo medio, `10-pdf` tipos efectivos, `11-pdf` subastas). Los PDF/XLSX no se leen con `get_page_text` (visor sin texto; no descargar): para esas cifras, Joel debe descargarlos. Las HTML sí se leen: `.../valores-del-tesoro/valores-en-circulacion` (saldo por ISIN, letras a 6-nov-2026 y bonos a 31-oct-2026).
- **AIReF: FUNCIONA.** Usar la home `airef.es/es/` y entrar por el enlace (la ruta `/es/informes-y-documentos/` da 404 pero muestra la home). Para leer el cuerpo de una nota usar `javascript_tool` con `document.body.innerText` (get_page_text solo da el titular).
- **IGAE: FUNCIONA** (`igae.pap.hacienda.gob.es/sitios/igae/es-ES/Paginas/inicio.aspx`); las rutas inventadas dan error. Planes de control = PDF (no legibles aqui): menu Control > Control financiero permanente/CFPyAP.
- **BDNS (infosubvenciones.es): FUNCIONA, con matiz.** La pagina es SPA sin texto, pero `fetch('/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=5&beneficiario=<ID>')` desde la pestaña responde JSON (solo lectura). Falta saber el formato del parametro `beneficiario` (no vale NIF ni nombre; probablemente id interno): hacerlo por la interfaz de busqueda o ver Network.
- **Transportes y Adif: abren sin bloqueo** (sin captcha). `adif.es/sobre-adif/transparencia/economica` redirige a la home; rutas de presupuestos inventadas = 404. Capitulo 6 no localizado: probable origen es el tomo de Presupuestos en sepg.pap.hacienda.gob.es (PDF).

- cnmv.es (11-nov-2026): funciona en Chrome. Buscador de entidades: /portal/Consultas/BusquedaPorEntidad; advertencias: /portal/BusquedaAdvertencias. La lista «Otras entidades» es PDF y Chrome no la lee. Las URL inventadas dan error.

## 2-dic-2026 (auditoría de bloqueos con Chrome)
- Resultado y prioridades en `research/BLOQUEOS-PRIORIDAD.md`. Funcionan con Chrome: opec.org (`/press-releases.html` y enlaces READ MORE con JS), g20.org/events, aft.gouv.fr (TEC 10 en la portada /en), cftc.gov, sec.gov, livenet.xrpl.org. No funcionan: congress.gov (Cloudflare) y consilium.europa.eu (verificación de navegador).

## 6-dic-2026 (auditoría global: script frente a navegador integrado)
- **Se leen en el navegador integrado de la app (no hace falta Chrome)** aunque den 403 a script: consilium.europa.eu (hoy SÍ abrió; el 2-dic falló en Chrome), rba.gov.au, cisa.gov, enb.iisd.org, swift.com, theblock.co. Leer con `javascript_tool` y `document.body.innerText`.
- **Se leen por script (200, sin navegador):** api.nasdaq.com (histórico del Nasdaq Composite en JSON), api.coingecko.com (market_chart/range), farside.co.uk (tabla de flujos de ETF en HTML), federalreserve.gov (calendario FOMC y H.4.1), xrpl.org/blog, esma.europa.eu (PDF; extraer con `pdftotext`), data.consilium.europa.eu (PDF), api.fiscaldata.treasury.gov, data-api.ecb.europa.eu, stats.bis.org/api/v2, api.imf.org (SDMX), home.treasury.gov (XML de curvas), api.alternative.me, stablecoins.llama.fi, csrc.nist.gov, eur-lex.europa.eu.
- **No se pudo hoy:** fred.stlouisfed.org (el script se queda sin respuesta en 30 s y el navegador integrado no navegó: pendiente probar en Chrome); stooq.com (verificación de navegador con prueba de trabajo en JS: NO evadir; usar api.nasdaq.com o Yahoo en su lugar).

## 8-dic-2026 (repaso de bloqueos con Chrome)
- **senate.gov: YA FUNCIONA** (`/legislative/votes_new.htm` y `/legislative/LIS/roll_call_votes/vote1192/vote_119_2_00NNN.htm`). Cloture de CLARITY, voto 234 del 15-sep: rechazado 49-50, 1 sin votar [P].
- **sec.gov, swift.com, rbi.org.in, juntaelectoralcentral.es, resultados.29neleccionesgenerales.es, cftc.gov, federalregister.gov, rules.house.gov: FUNCIONAN.**
- **congress.gov: sigue con verificación anti-bots de Cloudflare.** No se salta. Alternativa: govinfo.gov.
- **cnmv.es/portal/inicio: página de error (ruta mala, no consta bloqueo).** canaryfunds.com/xrpc: no carga.
- **X (x.com): legible con la sesión de Joel**; búsquedas `from:cuenta` con `javascript_tool`. Es nivel [S].

- 16-dic-2026 (Chrome con sesión de Joel): FinCEN news-room y FDIC press-releases se leen bien (FinCEN con último 10-dic; FDIC con último 27-nov). IOSCO/news da «Access denied» (zona de miembros). Axios Pro crypto-deals da 404. congress.gov muestra «Verificación de seguridad» (detección de bots): no se esquiva; vía = clave api.data.gov o abrirlo Joel a mano.

## 27-dic-2026 (prueba de tres bloqueos con Chrome)
- **consilium.europa.eu: cargó**, tras una pantalla de verificación que en un momento pidió marcar «soy humano» (no la marcó Claude). Conclusiones del Consejo Europeo del 16-dic: la página solo anuncia Ucrania, Moldavia y ampliación.
- **congreso.es (votaciones): cargó.** Ya figura la XVI Legislatura (2026-Actualidad), sin votaciones.
- **CME FedWatch: cargó** (bajar hasta el recuadro). Reunión del 27-ene-2027: subida 85,0 %, sin cambio 15,0 %, bajada 0,0 %; tipo actual 4,00-4,25 % (leído 27-dic, mercado cerrado).
- **Segunda tanda (27-dic), sin que saliera ninguna casilla de verificación:**
  - congress.gov H.R. 3633: último paso 15-sep-2026, moción de Tillis para reconsiderar la votación de cloture no superada (votación nº 234). Estado: aprobada en la Cámara.
  - ir.nasdaq.com, nota del 10-dic-2026: https://ir.nasdaq.com/news-releases/news-release-details/nasdaq-launch-issuer-centric-venue-tokenized-equities (Latitude ATS, BNY y Payward, previsto 2T 2027, sujeto a aprobación).
  - bitvavo.com/en/earn: XRP 0,01 %, XLM 0,04 %, ETH hasta 2,00 % anual anunciado. El blog (22-sep-2025) sigue diciendo «la mayoría» en frío, no 95 %.
  - coinbase.com/prime/custody: más de 420 activos; la página no nombra XRP ni XLM (su lista de staking no los incluye).
