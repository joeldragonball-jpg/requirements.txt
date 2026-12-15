---
tema: Auditoría de fuentes, OSINT y voces (ampliación «al máximo»)
fecha: 2026-12-15
etiquetas: [fuentes, osint, voces, x, youtube, truth-social, bloqueos, mica, ripple, plazos]
catalogo: informes/auditoria/2026-12-15-catalogo-fuentes.json
---

# Auditoría de fuentes, OSINT y voces (15-dic-2026)

> Informativo: no es recomendación de compra ni de venta. Etiquetas: **[P]** leído hoy en fuente primaria · **[S]** solo medios, agregador u OSINT sin triangular · **[VERIFICAR]** no se pudo leer · **[ESPECULACIÓN]** predicción u opinión. Graduación: confirmada / compatible con matiz / en parte / sin confirmar.

## Resumen en 8 líneas

1. **Se probaron hoy 159 URL** con un script (curl, User-Agent identificado, sin fingir navegador) y unas 25 en el Chrome de Joel en **solo lectura**. El catálogo deja **107 fuentes** y **99 cuentas de voces** (X, YouTube, Truth Social) en `2026-12-15-catalogo-fuentes.json`.
2. **Cambia poco en lo oficial:** de 52 primarias oficiales, 33 se leen por script y 17 piden navegador. Quedan 2 bloqueadas: **congress.gov**, que sigue con Cloudflare incluso en Chrome, y NFRA (China), que no respondió y está sin probar en Chrome. La forma legítima de desbloquearlo es la **API oficial con clave gratuita de api.data.gov** (la guarda Joel; nunca en el repo).
3. **Prensa:** Bloomberg, FT, WSJ y Politico **bloquean la web pero dan RSS** de titulares (200). Reuters, AP y AFP rechazan el script (401/403); Reuters y AP abren en Chrome. Los muros de pago no se tocan: titular por RSS y cuerpo solo si Joel tiene suscripción.
4. **Cuentas verificadas en X: 63.** También hay **trampas** que el tablero debe evitar: @SenAlsobrooks es **parodia**, @PaulAtkinsSEC **no es** el presidente de la SEC (es @SECPaulSAtkins), @SenJohnThune y @SenBillHagerty aparecen **suspendidas** (las buenas son @LeaderJohnThune y @SenatorHagerty) y @PatrickWitt es otra persona. Además, el auténtico @patrickjwitt ya se presenta como **«Former @WhiteHouse»**.
5. **YouTube:** se confirman 20 canales. Hay dos trampas: **@BloombergTelevision es una cuenta coreana ajena** (la buena es @markets) y **@DespejaLaX es otra persona** (el canal de David Martínez es @DavidMartinezX88).
6. **Truth Social sí abre en el Chrome de Joel** (sin Cloudflare) y su API pública de estados responde 200 desde la pestaña. Para el script se mantiene el RSS del archivo no oficial `trumpstruth.org`, que hoy da 200.
7. **Plazos de las voces:** de 689 voces, solo 47 tienen un plazo con fecha. Se propone la columna **«Plazos: a tiempo / vencidos · retraso mediano»**, con tres familias separadas (calendario institucional, promesa de producto, predicción de precio).
8. **Hipótesis «Ripple y MiCA»:** que Ripple está autorizada como CASP y como entidad de dinero electrónico en la UE queda **confirmado [P]** (registros de ESMA y de la CSSF). Que sea «plenamente MiCA para todo» se cumple **solo en parte**, porque no tiene custodia ni ejecución de órdenes. Que RLUSD sea una stablecoin MiCA está **sin confirmar** (no figura en el registro de EMT). Y que la licencia suba la demanda de XRP es **[ESPECULACIÓN]**.

## Método

- **Script:** curl con `-L`, 20 s de espera máxima y User-Agent propio que no finge ser un navegador. Un 200 de pocos KB suele ser una **carcasa JavaScript** y se anota como tal. Se probaron 131 URL en el primer lote y 28 RSS/API en el segundo.
- **Chrome de Joel (Claude in Chrome), solo lectura:** abrir perfiles y páginas, leer el texto y, en YouTube y Truth Social, hacer `fetch` de solo lectura dentro de la propia pestaña. No se siguió, publicó ni dio «me gusta» a nada. No se tocó la VPN. No se saltó ningún control anti-bot ni muro de pago.
- **Privacidad:** el informe no recoge datos de la cuenta de Joel (ni a quién sigue ni su usuario).
- **Límite de ritmo de X:** tras unos 60 perfiles en unos 10 minutos, X devolvió «Algo salió mal». Se paró ahí sin insistir y las cuentas restantes quedan [VERIFICAR]. Regla práctica: **lotes de 40 perfiles como máximo cada 15 minutos**.
- **Ya en el repo:** `research/ACCESOS-CHROME.md`, `research/OSINT-ARSENAL.md`, `research/BLOQUEOS-PRIORIDAD.md`, `cerebro/documentos/fuentes-fiables-y-dudosas.md` y los dominios que ya citan `explorador/voces.json` (689 voces) y `datos.json`. Este informe **amplía** esas notas; no las sustituye.

---

## 1. Primarias oficiales

**HECHOS (prueba del 15-dic).** «Script» = curl; «Chrome» = navegador real.

### Estados Unidos

| Fuente | Script | Chrome | Cómo leerla | Nota |
|---|---|---|---|---|
| Casa Blanca (`/presidential-actions/`, `/briefings-statements/`) | 200 | — | directo | `/feed/` da 404. Lo que anuncia es intención (D) hasta que haya orden firmada o publicación en el Federal Register |
| Federal Register API | 200 JSON | — | API | Es la mejor vía para leer el texto de órdenes y normas, con sus fechas |
| SEC (web y comunicados) | **403** | OK (8-dic) | Chrome | La SEC pide un User-Agent con correo de contacto; **no usar el correo personal de Joel** en un repo público |
| SEC EDGAR: `data.sec.gov`, `efts.sec.gov` | 200 | — | API | Folletos, 8-K y 13F. El Atom de `browse-edgar` da 403 |
| CFTC (web y RSS) | 200 | OK | directo | COT por API Socrata (ya en el repo) |
| Fed (web y RSS) y Fed de Nueva York | 200 | — | directo | |
| OCC | RSS 200 | — | directo | La ruta de notas probada dio 404: se usa el RSS `occ_news.xml` |
| Tesoro y OFAC | 200 | — | directo | |
| FinCEN | 200 (311 bytes) | sin probar | Chrome [VERIFICAR] | Es una página de comprobación o redirección; `/press-releases` da 404 |
| FDIC | **403** | sin probar | Chrome [VERIFICAR] | |
| **NSA** | **403** | **OK 15-dic** | Chrome | Avisos conjuntos con CISA y CNSA 2.0 (criptografía postcuántica) |
| **congress.gov** | **403** | **Cloudflare 15-dic** | **bloqueada** → API | `api.congress.gov` responde 403 sin clave: hace falta la clave gratuita |
| GovInfo | carcasa JS; API 401 | — | API con clave | Usa la misma clave de api.data.gov |
| senate.gov (votos) | **403** | OK desde el 8-dic | Chrome | |
| Comité de Banca del Senado | **403** | **OK 15-dic** | Chrome | |
| Comité de Agricultura del Senado | 403 | sin probar | Chrome [VERIFICAR] | |
| Cámara: Clerk (votos), Servicios Financieros, Agricultura | 200 | — | directo | |

### China, Singapur, Hong Kong y Japón

| Fuente | Script | Cómo leerla | Nota |
|---|---|---|---|
| Banco Popular de China | ruta probada 404 | directo con la ruta buena | El repo ya lo lee con curl (21-oct); falló la ruta, no el acceso |
| CSRC, SAFE, english.gov.cn | 200 | directo | Fuentes estatales: lo que no publican, no consta |
| NFRA (supervisor bancario chino) | sin respuesta | [VERIFICAR] Chrome o VPN | Puede ser bloqueo por país: candidata a probar con la VPN |
| MAS (Singapur) | 200 + RSS | directo | |
| HKMA | 200 + RSS | directo | |
| SFC (Hong Kong) | carcasa JS | Chrome | |
| FSA, Banco de Japón (+ RSS), Ministerio de Finanzas de Japón | 200 | directo | Los PDF en japonés se leen con pdf.js en el navegador |

### Unión Europea, España, Reino Unido e internacionales

| Fuente | Script | Cómo leerla | Nota |
|---|---|---|---|
| BCE (web + RSS + API de datos) | 200 | directo/API | |
| **ESMA**: registro interino MiCA en CSV | 200 | directo | CASPS 430 filas (última 10-dic), OTHER 1.104 (9-dic), EMTWP 51 (13-nov). Es **la primaria de MiCA** |
| EBA | 200 | directo | |
| EUR-Lex | 202 vacío | Chrome | |
| Consejo de la UE | 403 | navegador (integrado sí el 6-dic) | |
| Comisión (Press Corner) | 200 | directo/Chrome | |
| Parlamento Europeo (sala de prensa) | 403 | Chrome; OEIL legible | |
| **CSSF (Luxemburgo), buscador eDesk** | web 200; eDesk es una app | **Chrome** | Da la ficha con fecha y servicios (ver §8) |
| Banco Central de Irlanda, CNMV, Banco de España | 200 | directo | |
| Banco de Inglaterra (+ RSS), FCA, HM Treasury | 200 | directo | La FCA daba 403 en octubre: es **intermitente** |
| BIS | RSS 200 | directo | La ruta de índice probada dio 404 (ruta mala) |
| FSB | 200 + feed | directo | |
| **FMI** | **403** (web, RSS y hoy también DataMapper) | **Chrome OK 15-dic** | El DataMapper funcionaba por script el 2-nov: ahora bloquea |
| Swift | 403 (web y RSS) | navegador | Es parte interesada: primaria de lo que Swift dice |
| GAFI, IOSCO | 403 | navegador | |

**OPINIÓN / criterio.** Para Órbita, el orden de lectura recomendado de las primarias es: **Federal Register + EDGAR + RSS (Fed, CFTC, OCC, BCE, ESMA, BoE, BoJ, HKMA, MAS) por script**; Chrome solo para SEC web, NSA, Senado, FMI, Swift y CSSF; congress.gov por su API en cuanto exista la clave.

---

## 2. Prensa y agencias: cuáles abren

| Medio | Web (script) | RSS / alternativa | Chrome 15-dic | Cuerpo del artículo | Sesgo |
|---|---|---|---|---|---|
| Reuters | **401** (anti-bot) | sin RSS público abierto | portada OK | puede pedir registro [VERIFICAR] | bajo |
| Bloomberg | 403 | **RSS 200** | portada OK | **muro de pago** | bajo |
| Financial Times | 403 | **RSS 200** | — | muro de pago | bajo |
| WSJ / Dow Jones | 401 | **RSS 200** (y MarketWatch 200) | — | muro de pago | bajo |
| CNBC | 200 | RSS 200 | — | abierto | entrevistas sin contrapunto |
| Fox Business | 200 | RSS 200 | — | abierto | afín a la Administración |
| CNN | sin respuesta | RSS 200 pero 1,6 KB [VERIFICAR si sigue vivo] | — | abierto | crítico con la Administración |
| AP | 403 (web y RSS) | — | **portada OK** | abierto | bajo |
| AFP | 403 | a través de medios que la publican (France 24…) | — | — | bajo |
| Nikkei Asia | 200 | — | — | límite de artículos gratis [VERIFICAR] | bajo |
| SCMP | 200 | RSS 200 | — | límite de artículos gratis | dueño Alibaba |
| Caixin Global | 200 | RSS 403 | — | casi todo de pago | independiente dentro de la censura |
| Politico / Axios | 403 | Politico: RSS del Congreso 200 | — | — | bajo |
| Punchbowl | 200 | — | — | parte de pago | bajo |

**Regla:** un titular de RSS sirve para **fechar y localizar**; el hecho se confirma en la primaria. **Nunca** se evade un muro de pago. Si Joel tiene suscripción, puede pegar el texto en `research/fuentes/`.

---

## 3. Medios especializados y datos duros

| Fuente | Script | Qué aporta | Peso y sesgo |
|---|---|---|---|
| Nodo XRPL (`xrplcluster.com`, `s1.ripple.com`) | 200 | Enmiendas, RLUSD emitido, escrow | **A**: dato de la red |
| Stellar Horizon | 200 | Libro mayor de Stellar | **A** (servidor de la SDF) |
| XRPSCAN API | 200 | Enmiendas y etiquetas | B; las etiquetas son de la comunidad |
| Stellar Expert | carcasa JS | Activos de Stellar | B; ojo con las unidades (÷10^7) |
| DefiLlama (stablecoins, protocolos) | 200 | Stablecoins por cadena, TVL | B; categorías discutibles |
| RWA.xyz | 200 (portada) | RWA por red y gestor | B/C; el detalle pide «Login to Unlock» |
| Farside | `/xrp/` 404 | Flujos de ETF | B; **[VERIFICAR] si tiene página de XRP** |
| SoSoValue | **403** | Flujos de ETF por fondo, incluido XRP | B/C; **Chrome** |
| Dune | carcasa | Paneles de terceros | C; depende de quién mantiene cada panel |
| CoinGecko API | 200 | Precios | B; **no usar la capitalización como argumento** |
| CFTC COT (Socrata) | API | Futuros de XRP y XLM | **A** |
| Artemis, Token Terminal, The Block Data | 200 (portada) | Uso por cadena e ingresos | B/C; parte de pago |
| CoinShares, 21Shares | 200 | Flujos semanales o mensuales | **C**: son emisores de ETP |
| CoinDesk, The Block, Decrypt, DL News, Ledger Insights | 200 / RSS | Noticias | B. CoinDesk es propiedad de Bullish (un exchange) |
| Cointelegraph | RSS 200 | Noticias | **C**: mezcla contenido patrocinado |
| Notas de Ripple y de la SDF | 200 (sus `/feed` dan 404) | Lo que **afirma** la empresa | **C** como dato; primaria solo de lo que la empresa dice |

---

## 4. OSINT para pagos, sanciones, energía y geopolítica

**HECHOS (15-dic).** Abren por script: PortWatch (web), UKMTO, OpenSanctions (JSON), OpenSky (JSON), FIRMS, ACLED, ENTSO-E, AGSI+, EIA, Bellingcat, Elliptic, TRM y el CBDC Tracker del Atlantic Council. **No responden:** ISW (403, se lee en Chrome), GDELT y Chainalysis (sin respuesta hoy) [VERIFICAR]. La API de PortWatch cambió el 4-nov (`OSINT-ARSENAL.md`).

**Añadidos al arsenal para pagos y sanciones** (en el catálogo):
- **OFAC recent-actions + OpenSanctions:** para saber si una entidad, un buque o una dirección cripto está sancionada.
- **Elliptic, TRM y Chainalysis:** cripto ilícito (A7A5, Garantex). **Venden análisis**, así que cuentan como B/C.
- **Registros oficiales como OSINT «duro»:** CSV de ESMA, eDesk de la CSSF, EDGAR y nodos XRPL/Stellar. Son la mejor arma contra los titulares exagerados.

### Regla de triangulación propuesta (para todo OSINT)

1. **Una pista no es un hecho.** Todo OSINT entra como **[S]**.
2. **Para subir a «compatible»** hacen falta **dos fuentes independientes por método**: por ejemplo, AIS (PortWatch) más un aviso naval (UKMTO), o un foco de calor (FIRMS) más una agencia (AP/Reuters). Si dos fuentes citan el mismo origen, cuentan como **una**. Si dos firmas de análisis de cadena coinciden, siguen siendo C.
3. **Para pasar a [P]** hace falta un documento oficial (OFAC, Federal Register, Consejo de la UE, banco central) o el propio dato de la red (nodo XRPL/Stellar).
4. **Ventana temporal:** las fuentes deben referirse a la misma fecha y lugar. Si no, se anota «distinto momento».
5. **Se anotan siempre** la hora de lectura, la ventana del dato y el retraso propio de cada fuente (PortWatch va 2-3 días por detrás; el BIS, 1-5 días).
6. **Línea roja ética:** no se geolocalizan personas ni objetivos y no se difunden imágenes sin verificar.

---

## 5. Voces: lista ampliada con cuenta exacta

**HECHOS:** cuentas comprobadas hoy en el Chrome de Joel en solo lectura. Para cada una se comprobó nombre, bio e insignia, y se anotan las trampas. La lista completa, con partido, país y notas, está en el JSON (`voces`).

### Ripple, XRPL y Stellar (CEOs y CTOs)

| Cuenta | Quién (según su bio) | Comprobada |
|---|---|---|
| @Ripple · @RippleXDev · @XRPLF | Empresa · desarrollo XRPL · fundación sin ánimo de lucro | sí |
| @bgarlinghouse | Brad Garlinghouse, CEO de Ripple | sí |
| @JoelKatz | David Schwartz, **CTO emérito** de Ripple | sí: **ya no es CTO en activo**, citarlo así |
| @MonicaLongSF | Monica Long, presidenta de Ripple | sí |
| @s_alderoty | Stuart Alderoty, director jurídico de Ripple y presidente de la National Cryptocurrency Association | sí |
| @StellarOrg · @DenelleDixon · @tomerweller · @jedmccaleb | Stellar · CEO de la SDF · producto de la SDF · fundador | sí |

### Reguladores, Casa Blanca y NSA

| Cuenta | Quién | Nota |
|---|---|---|
| @SECGov · **@SECPaulSAtkins** · @HesterPeirce | SEC · presidente Atkins · comisionada (cuenta personal) | **Trampas:** @PAtkinsSEC y @SECChairAtkins no existen; **@PaulAtkinsSEC no es él** |
| @CFTC · @ChairmanSelig | CFTC · presidente Mike Selig | sí |
| @federalreserve · @USTreasury · @SecScottBessent · @USOCC · @FinCENnews | | sí |
| @NSAGov · @NSACyber | NSA y su rama de ciberseguridad | sí |
| @WhiteHouse · @POTUS · @realDonaldTrump · @davidsacks | Casa Blanca · presidente · cuenta personal · David Sacks (cargo e inversor: **doble papel**) | sí |
| @patrickjwitt | Patrick Witt, **«Former @WhiteHouse»** según su bio | Sus plazos dejan de ser de un cargo público. **@PatrickWitt es otra persona** |

### Senado (legislan cripto en Banca y Agricultura)

| Partido | Cuenta comprobada | Trampa detectada |
|---|---|---|
| R | @SenatorTimScott (Scott) · @SenLummis (Lummis) · **@SenatorHagerty** (Hagerty, GENIUS) · @SenThomTillis (Tillis) · @JohnBoozman (presidente de Agricultura) · **@LeaderJohnThune** (líder de la mayoría, controla el pleno) · @BernieMoreno (cuenta personal de Moreno) | @SenBillHagerty y @SenJohnThune: **suspendidas**; @SenHagerty: protegida, no oficial; @SenTillis: no existe; @SenBernieMoreno: suspendida; @SenMoreno: otra persona |
| D | @SenWarren · @SenGillibrand · @SenRubenGallego · **@Sen_Alsobrooks** · @MarkWarner · @SenatorWarnock · @SenatorSlotkin · @SenatorLujan · @SenSchumer | **@SenAlsobrooks es PARODIA** |
| Comités | @BankingGOP (mayoría de Banca) · @SenateBanking (**minoría demócrata** de Banca) · @SenateAgGOP | @SenateBanking no es la cuenta neutral del comité: es la de los demócratas |

**Cámara:** @RepFrenchHill, @RepMaxineWaters, @RepBryanSteil, @GOPMajorityWhip (Tom Emmer), @FinancialCmte (republicanos) y @FSCDems (dudosa: sin bio legible [VERIFICAR]). Los cargos en comités a dic-2026 quedan **[VERIFICAR]** en la web del comité.

### Bancos centrales y reguladores fuera de EE. UU.

Comprobadas: @ecb, @Lagarde, @ESMAComms, @EBA_News y @bankofengland. **Sin comprobar por el límite de ritmo:** @TheFCA, @BIS_org, @IMFNews, @swiftcommunity (ya se usa en `voces.json`), @MAS_sg y @FSB_Updates.

### Periodistas, analistas y bancos

- **Comprobadas:** @EleanorTerrett (exclusivas de «fuentes»: nivel S hasta que haya documento), @nikhileshde (CoinDesk; remite a Bluesky), @EricBalchunas y @JSeyff (Bloomberg ETF), @NateGeraci (parte interesada en ETF) y @DavidMartinezX8 (comunicador habitual de Joel, tenedor declarado).
- **Sin comprobar hoy [VERIFICAR]:** @brian_armstrong (Coinbase), @jerallaire (Circle), @paoloardoino (Tether), @SergeyNazarov (Chainlink), @Matt_Hougan (Bitwise, emisor de ETF de XRP), @laurashin y @CryptoAmerica_.
- **Bancos:** sus CEOs (Dimon, Fink, Moynihan, Vince) **no publican de forma útil en X**. Su voz primaria está en las cartas anuales, las llamadas de resultados (transcripción en la web de relación con inversores) y las entrevistas en CNBC o Bloomberg TV. Para Kinexys (JPMorgan), BNY, State Street, Citi (Sandy Kaul), Standard Chartered (Geoff Kendrick) y SBI se recomienda la **nota de prensa del banco** como fuente y la entrevista en vídeo como nivel D.

### YouTube (canal comprobado; transcripción con subtítulos automáticos)

| Canal | Qué aporta | Nota |
|---|---|---|
| **@cspan** | Audiencias del Congreso íntegras | **Primaria en vídeo**: es lo más útil para «lo que dijo exactamente» |
| @federalreserve · @ecbeuro · @IMF · @WhiteHouse · @SenateBanking | Ruedas de prensa y audiencias oficiales | **@europeancentralbank no existe** |
| @CNBCtelevision · **@markets** (Bloomberg TV) · @YahooFinance · @FoxBusiness · @Reuters | Entrevistas a CEOs y reguladores | **@BloombergTelevision es una cuenta coreana ajena** |
| @Ripple · @StellarDevelopmentFoundation | Swell, Meridian y entrevistas | Parte interesada |
| **@DavidMartinezX88** (Despeja La X) | Comunicador en español, 18,2 K suscriptores | **@DespejaLaX es otra persona** |
| @CoinDesk · @Bankless · @ForwardGuidanceBW · @RealVisionFinance · @CoinBureau · @paulbarronnetwork | Entrevistas y macro | Bankless: sesgo pro-Ethereum. Paul Barron: tono de entusiasta |
| @USSEC | «U.S SEC» sin suscriptores ni vídeos | **No usar**: no consta como oficial [VERIFICAR] |

**Transcripción:** el repo ya usa `yt-dlp` con el cliente «android» (subtítulos automáticos). Regla de Joel (11-dic): si el vídeo dice «ahora os enseño…», hay que sacar **fotogramas**, porque la transcripción no basta.

### Truth Social (prueba de hoy)

- **HECHO:** `truthsocial.com/@realDonaldTrump` **abre en el Chrome de Joel** sin verificación de Cloudflare, con 13,2 M de seguidores. Por script da una carcasa de 8 KB y la API da 403.
- **HECHO:** desde la propia pestaña, `GET /api/v1/accounts/<id>/statuses` (lectura) devolvió **200 con 20 publicaciones**, la última del 14-dic. La consulta de cuenta (`/accounts/<id>`) dio 401.
- **Recomendación:** mantener el **RSS de `trumpstruth.org`** (archivo no oficial, 200 por curl hoy) en `scripts/leer_truth.py` y **cotejar en el original con Chrome** cuando un post vaya a la Órbita. **No** se debe automatizar con la sesión de Joel: las cookies son un secreto y el repo es público.

---

## 6. Fuentes bloqueadas: por qué y qué las desbloquea

| Fuente | Por qué falla | Qué la desbloquea (sin saltar controles) | Prioridad |
|---|---|---|---|
| **congress.gov** | Anti-bot de Cloudflare, también en Chrome | **API oficial `api.congress.gov` con clave gratuita (api.data.gov)**. La misma clave sirve para la API de GovInfo. Joel la registra y la guarda como secreto local o de GitHub | **ALTA** (CLARITY) |
| sec.gov (web) | Política de acceso justo: exige User-Agent con contacto | APIs `data.sec.gov` y `efts.sec.gov` (200), o Chrome. Si se quiere el script en la web, hace falta un **correo de proyecto** (no el personal): decisión de Joel | MEDIA |
| senate.gov y comités | Akamai: 403 a script | Chrome (funciona desde el 8-dic) | MEDIA |
| imf.org (incluido DataMapper) | 403 a script desde dic. | Chrome; datos SDMX (`api.imf.org`), que tienen su propia trampa de años proyectados | MEDIA |
| swift.com, fatf-gafi.org, iosco.org, consilium, europarl (prensa) | Anti-bot | Navegador (integrado o Chrome) | MEDIA/BAJA |
| Reuters, AP, AFP | Anti-bot (401/403) | Chrome para la portada; AFP a través de medios que la publican | MEDIA |
| Bloomberg, FT, WSJ, Nikkei, Caixin | **Muro de pago** | **Nada que desbloquear**: RSS de titulares y, si Joel tiene suscripción, que pegue el texto | — |
| SoSoValue, ISW | 403 a script | Chrome | MEDIA |
| Truth Social (API por script) | 403 | Chrome o RSS del archivo | BAJA (ya cubierto) |
| X | Pide sesión y tiene **límite de ritmo** (~60 perfiles en 10 min) | Chrome con la sesión de Joel, lotes de 40 cada 15 min | — |
| NFRA (China), GDELT, Chainalysis | Sin respuesta hoy | Repetir. NFRA es candidata a **probar con la VPN** (posible bloqueo por país) | BAJA |

**¿VPN?** Solo ayuda con **bloqueos geográficos**: ya pasó con presidencia.gob.sv y boletinoficial.gob.ar (6-nov). Casi todo lo de esta tabla es **anti-bot**, y ahí una VPN no sirve o empeora las cosas. Hoy no se probó ninguna VPN.

---

## 7. Cumplimiento de plazos de cada voz (dicho → hecho)

**HECHOS (del propio `voces.json`, 15-dic):**
- De **689** voces, **47** tienen `plazo` con fecha prometida: 36 pendientes, 6 cumplidas, 4 incumplidas y 1 retrasada.
- Además existe otro campo, `aplicacion` (53 cumplido, 37 en_plazo, 11 distinto, 1 vencido, 112 sin_plazo). **Los dos campos se solapan.**
- Ejemplos reales del cálculo:

| Voz | Dicho | Prometido | Hecho | Retraso |
|---|---|---|---|---|
| DTCC (v002) | 4-may-2026 | oct-2026 | 28-oct-2026 | **−3 días** (a tiempo) |
| OPEP+ (v060), EIA (v061), Citi (v289) | — | fecha exacta | ese día | 0 |
| Yi He, Binance (v062) | 30-oct | 1-nov | 1-nov | 0, pero **solo en parte** (está marcado «cumplido») |
| DTCC y Chainlink (v003) | 12-may | dic-2026 | — | **retrasado** (prensa [S]: 1T-2027) |
| Despeja La X (v270) | 27-nov | 9-dic | — | **incumplido**, +6 días a hoy |
| SDF (v451, v452) | 2025 | 31-dic-2025 | — | incumplido, +349 días |
| Jake Claver (v008) | ene-2025 | ene-2026 | — | incumplido; **plazo movido varias veces** |

### Problemas detectados

1. El plazo con mes y sin día (`2026-10`) no dice qué día vence. **Regla:** vence el **último día de la ventana** (mes, trimestre o año).
2. «Cumplido en parte» se guarda como «cumplido» (v062), lo que **infla la tasa**.
3. Faltan fechas del hecho: v027 está «cumplido» sin `fecha_hecho`.
4. Se mezclan **calendarios institucionales** (OPEP, EIA y Fed cumplen casi por construcción), **promesas de producto** (DTCC, SDF) y **predicciones de precio** (Claver). Medirlos juntos es injusto con unos y premia a otros.
5. Las **reprogramaciones** no se guardan: Claver cambió el plazo varias veces y solo queda en el texto.

### Propuesta (campos y cálculo)

- `plazo.precision`: día / mes / trimestre / año. `plazo.fin_ventana` se calcula a partir de él.
- `plazo.familia`: `calendario` (agenda oficial), `producto` (lanzamiento o hito de empresa o gobierno) o `precio` (predicción de mercado, siempre [ESPECULACIÓN]).
- `plazo.estado`: pendiente / cumplido / **parcial** / retrasado / incumplido / **reprogramado**.
- `plazo.reprogramaciones`: lista de `{dicho_el, nuevo_plazo, fuente}`.
- `retraso_dias` = `fecha_hecho − fin_ventana` si se cumplió, o `hoy − fin_ventana` si venció sin cumplirse (lo calcula un script, no se escribe a mano).
- Se propone **unificar** `aplicacion` dentro de `plazo` (o derivar uno del otro) para que no haya dos verdades.

### Columna propuesta para el tablero

**«Plazos»**, con el formato `a tiempo / vencidos · retraso mediano · reprogramaciones`. Por ejemplo:
- **DTCC:** `1/2 · −3 d · 0` (el v003 cuenta como vencido y retrasado cuando pase el 31-dic).
- **Jake Claver:** `0/1 · +318 d · varias`.

Reglas de presentación:
- Una cifra por **familia**: «producto» y «precio» nunca se suman.
- Con **menos de 3 plazos vencidos** se muestra «muestra insuficiente», no un porcentaje.
- El color sigue la mediana de retraso: verde ≤ 0 días, ámbar hasta 90 días y rojo por encima, o si hay incumplido sin fecha nueva.
- Al pasar el ratón: «Dicho el … · prometido … · hecho el … (fuente)», que encaja con la regla «lo último analizado arriba».

Esto **mide la fiabilidad de calendario, no si la voz tiene razón**. Una voz puntual puede estar equivocada y una impuntual puede acertar en el fondo.

---

## 8. Hipótesis «Ripple y MiCA»: verificada en primarias

**Fuentes leídas hoy:**
- **ESMA**, registro interino MiCA: `CASPS.csv` (430 filas, última actualización 10-dic), `EMTWP.csv` (51 filas y 26 emisores, 13-nov) y `OTHER.csv` (white papers, 9-dic).
- **CSSF**, eDesk (fichas de Ripple Payments Europe S.A.), leído en Chrome.
- **Ripple**, notas del 23-jun-2026 (aprobación preliminar, «Green Light Letter») y del 6-jul-2026 (autorización completa). Ripple es parte interesada.

| Afirmación | Veredicto | Prueba |
|---|---|---|
| **H1.** Ripple tiene licencia MiCA (CASP) en la UE | **Confirmada [P]** | ESMA: *Ripple Payments Europe S.A.*, LEI 2549000KEHDV2LWRRZ45, CSSF, **autorización 29/06/2026, art. 63**. CSSF eDesk: **CASP N00000014**. Ripple lo anunció el 6-jul (la decisión es del 29-jun: cuadra) |
| **H2.** Vale en los 30 países del EEE | **Compatible con matiz [P]** | ESMA lista 29 países de acogida (incluida **España**) más Luxemburgo como origen = 30. «Pasaporte» quiere decir que puede prestar esos servicios; no que los preste ya en cada país |
| **H3.** Ripple es «fully MiCA-compliant» para servicios cripto | **En parte** | ESMA solo lista **c)** canje de cripto por fondos, **d)** canje entre criptos y **j)** transferencias por cuenta de clientes. **No** incluye custodia (a), plataforma (b), ejecución de órdenes (e) ni asesoramiento (h). «Fully compliant» es lenguaje de la empresa. Aparte, *Hidden Road Partners CIV NL B.V. / Ripple Prime* figura en la AFM (Países Bajos) por **notificación del art. 60** (no es licencia CASP nueva) para c, d y **e** (30-dic-2024; ficha actualizada el 17-nov-2026) |
| **H4.** Ripple tiene licencia de dinero electrónico (EMI) en la UE | **Confirmada [P]** | CSSF eDesk: **EME W00000021**, Ripple Payments Europe S.A., constituida el 26-mar-2025, **autorizada el 29-ene-2026**: transferencias, envío de dinero y **emisión de dinero electrónico**, con libre prestación en el EEE. (En la nota del 6-jul, el enlace «EU EMI license» apunta a la propia nota) |
| **H5.** RLUSD es una stablecoin MiCA o se puede ofrecer como tal en la UE | **Sin confirmar** | **RLUSD no figura** en `EMTWP.csv` (51 filas, 26 emisores; sí están Circle, Paxos EU, SG-Forge…). Ser EMI permite emitir dinero electrónico, pero una EMT de MiCA exige además el white paper notificado y figurar en el registro. A 15-dic no consta |
| **H6.** XRP (y XLM) tienen white paper MiCA | **Compatible con matiz [P]** | `OTHER.csv`: white paper de XRP de **LCX AG** (FMA de Liechtenstein, «Admission to trading of Ripple (XRP)», 18-mar-2025) y de **Crypto Risk Metrics GmbH** (BaFin, publicación 4-feb-2026); de XLM, también de Crypto Risk Metrics (13-feb-2026). **No los presentó Ripple ni la SDF.** En MiCA un white paper de «otros criptoactivos» **se notifica, no se aprueba**: decir que «la UE aprueba XRP» es falso |
| **H7.** La licencia MiCA aumentará la demanda de XRP | **[ESPECULACIÓN]** | Las dos notas de Ripple citan XRP solo en el párrafo «About». No hay dato de volumen de XRP en Europa vinculado a la licencia (ya anotado en `patrones-de-bulos.md`) |
| Contexto: hay stablecoins MiCA en el XRPL y en Stellar | **Confirmada [P]** | `EMTWP.csv`: el white paper de **EURCV (SG-Forge)** cubre Ethereum, Solana, **XRPL y Stellar** (actualizado 30-sep-2026). Es un hecho a favor del uso de las redes, no de XRP o XLM como activo |

**Caso alcista (lo que sostienen los registros):** Ripple tiene en la UE las dos piezas reguladas que necesita su producto de pagos: EMI para mover dinero y CASP para canjear y transferir cripto, con pasaporte al EEE. Además, XRP y XLM tienen white papers notificados, lo que facilita que los CASP europeos los admitan a negociación.

**Caso bajista o prudente:** la autorización no incluye custodia ni ejecución. RLUSD no consta como EMT de MiCA. Los white papers de XRP y XLM son de terceros y no suponen aprobación. Y nada de esto mide uso real. Sesgos: Ripple es parte interesada («fully compliant», «more than 75 licenses» es un recuento propio sin lista). El registro de ESMA es **interino** y ha tenido errores de fecha.

**Veredicto global:** **compatible con matiz.** La licencia es real y está en los registros oficiales. Lo que no se sostiene son las lecturas amplias: «todo MiCA», «RLUSD aprobado en Europa» y «más demanda de XRP».

---

## Errores y trampas a vigilar (lecciones, máx. 5)

1. **Antes de citar una cuenta, comprobar el handle**: hay parodias (@SenAlsobrooks), cuentas suspendidas con el nombre esperado y homónimos (@PatrickWitt, @BloombergTelevision, @DespejaLaX).
2. **Los cargos cambian**: Schwartz es «CTO emérito» y Witt es «ex Casa Blanca». Hay que releer la bio antes de dar peso a un plazo.
3. **Un 200 pequeño es una carcasa JavaScript**, no contenido (FinCEN, GovInfo, SFC, Stellar Expert).
4. **Una API puede dejar de responder** (DataMapper del FMI, PortWatch): se anota la fecha de la prueba.
5. **Primaria de MiCA = CSV de ESMA + eDesk de la CSSF**, no la nota de la empresa.

## Pendientes [VERIFICAR] (para Seguimiento)

- Clave de api.data.gov para congress.gov y GovInfo (decisión de Joel; se guarda como secreto).
- Terminar las cuentas de X que quedaron sin comprobar por el límite de ritmo: FCA, BIS, FMI, Swift, MAS, FSB, Armstrong, Allaire, Ardoino, Nazarov, Hougan, Shin, Crypto America y FSCDems.
- Probar en Chrome FinCEN, FDIC, el Comité de Agricultura del Senado, IOSCO y Axios; repetir NFRA (con VPN si Joel quiere), GDELT y Chainalysis.
- Comprobar si Farside tiene tabla de XRP y si el RSS de CNN sigue vivo.
- Volver a mirar `EMTWP.csv` con cada actualización de ESMA para ver si entra RLUSD.
