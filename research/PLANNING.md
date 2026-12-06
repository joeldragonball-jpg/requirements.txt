# PLANNING (autogenerado, no editar a mano) · 2026-12-06 15:02 UTC

Lo regenera `python scripts/construir_seguimiento.py` (el mismo que alimenta el Seguimiento del móvil y del PC), así que **Seguimiento y planning no pueden diverger**. `/research` sin argumento lee SOLO este archivo; con un ID, lee la fila de `research/COLA.md` y el prompt indicado aquí. Cuota: se mide con get_usage, no está aquí.

## Vista en 5 grupos (C131)
**Hoy (máx. 3):** Gemini Noticias XRP / XLM de las últimas 24 h
**Periódicas (próxima):** W01 12-07 · W02 12-08 · W03 12-09 · W04 12-10 · W05 12-10 · W06 12-11⚠ · W09 12-11 · W10 12-12 · W08 12-23 · W07 01-02
**Bloqueadas (6):** C79 (4-nov: AEAT OK. IGAE BOE y MENSUAL 12-24 OK con Ch) · C80B (Chrome no conectado; senate.gov y congress.gov blo) · C137 (Chrome para leer fechas oficiales) · C139 (Decidir con Joel si se añaden como países nuevos a) · C140 (Chrome conectado) · C235 (Joel pasa podcasts, canales y personas que sigue)
**Parciales (72):** C30 falta: Leer en ine.mx, eci.gov.in, CNE y gov.uk; confirma · C39 falta: 17-nov: 20 movimientos volcados a datos.json (305) · C42 falta: 18-nov 3.ª: ESMA, SFC y MAS leídos; VARA parcial.  · C58 falta: 18-nov: Rusia a P (Duma 450), India Lok Sabha 540/ · C59 falta: 17-nov: salario mínimo y fichas añadidos a indicad · C68 falta: Resolver por qué el Portal paga a SE/Subsecretario · …
**Vigiladas (11, sin cerrar; las revisa W05 o W08):** C261 (12-10) · C340 (12-10) · C341 (12-10) · C342 (12-10) · C68B (12-10) · C230 (12-25) · C245 (12-25) · C267 (12-25)
**Hechas en 7 días (0):** ninguna

## Hoy (dom 2026-12-06): solo lo casi obligatorio
- R00 apertura ✓ · cierre ⏳ pendiente (desde las 22:00, cierre de EE. UU.) · racha 29 días
- Sin rutina fija hoy: elige por prioridad en las secciones de abajo.

## 🟣 Gemini del día (gratis, 1 consulta ligera de ~15 fuentes; Claude da el prompt, tú lo pegas en Gemini)
- Gemini del día: toca **Noticias XRP / XLM de las últimas 24 h** · prompt `research/gemini/NOTICIAS-DIA.md` · ⏳ pendiente
- Norma: 1 consulta ligera al día (unas 15 fuentes), sin repetirla. Rutina G (C20): una rotación por día; si Gemini avisa de límite o llegas al 80 %, se para por hoy y se anota en «parada». La cuota se comparte con NotebookLM.
- Aviso de límite (antes del 2026-10-27): Una consulta de ~47 fuentes lanzada 2-3 veces agotó el límite; la cuota ya estaba gastada en NotebookLM.
- Aviso de límite (2026-10-27): Tras W03 Sudáfrica+Indonesia, Deep Research queda desactivado hasta las 04:00 (hora de Madrid) del 27-oct, con el uso general en ~4 %. Hizo 200+ búsquedas web aunque el prompt pedía máx. 15 fuentes: el tope del prompt no se respeta. Límite oficial de Deep Research sin confirmar; de momento, 1 Deep Research por ventana (reinicio 04:00).
- Aviso de límite (2026-10-31): Joel propone probar 2 Deep Research al dia (lleva ~7 % semanal con Pro alto). Se prueba unos dias; si Gemini avisa de limite, vuelta a 1. Anotar en sesiones cada lanzamiento y si hubo aviso.

## Rutinas W: lo que falta este periodo (sin día fijo; se hacen cuando haya hueco, de más atrasada a menos)
- W06 · Voces y predicciones · ~3 % · cada viernes · último 2026-11-25 · ATRASADA · `research/prompts/W06-*.md`
- W08 · Auditoría mensual · ~4 % · última semana del mes · último 2026-11-25 · `research/prompts/W08-*.md`
Hechas en este periodo: W01, W02, W03, W04, W05, W07, W09, W10

## Research nuevo pendiente (por sección)
**Centro y revisión del cerebro (C)**
- C101 ◐ en parte · Centro · Endurecer workflows: permisos mínimos, requirements con hashes, Actions · Sonnet S · ~~1 % · ``
- C102 · Centro · Inventario de secretos y tokens fuera del repo (plantilla en privado/;  · Sonnet S · ~~1 % · ``
- C103 · Centro · Auditar el Worker de votos (Joel pega el código sin secretos) · Sonnet S · ~~1 % · ``
- C105 · Centro · Copias y recuperación: git bundle semanal y ensayo de restauración · Sonnet S · ~~1 % · ``
- C106 · Centro · Bots frecuentes al Worker (requisito si el repo pasa a privado) · Sonnet M · ~~3 % · ``
- C107 · Centro · Qué NO construir: ver qué hacen ya gratis OpenBB, Koyfin, TradingView y · Sonnet M · ~~3 % · ``
- C108 ◐ en parte · Centro · Criterios de medición y relleno de las 58 predicciones · Sonnet M · ~~3 % · ``
- C111 · Nivel C · Electricidad Europa por zonas con ENTSO-E · Sonnet S · ~~2 % · `Tras recibir el token de ENTSO-E como secreto, añade las zonas ES/FR/DE/IT/PT a leer_electricidad() sin mostrar el token`
- C117 · Nivel C · RAM/DRAM y centros de datos: ficha manual con fuentes [S] y proxy MU · Sonnet M · ~~4 % · `Busca solo fuentes públicas sobre precios DRAM/NAND y consumo eléctrico de centros de datos (IEA, EIA, comunicados); guarda en explorador/chips-manual.json con nivel S y fecha; marca [ESPECULACIÓN] en ciclos`
- C135 ◐ en parte · Países · Refrescar la historia con el bot de paneles, mini-serie bajo las 4 cifr · Sonnet M · ~~3 % · `Lee informes/research/2026-11-05-C133-paises-historia-mandatos.md (sección Pendiente). Añade scripts/indicadores_historia.py al flujo de actualizar_paneles sin API de Anthropic; en pPaises pon spark() de la serie bajo cada cifra grande; verifica en webs oficiales las fechas de mandato marcadas S en explorador/mandatos.json y súbelas a P solo si las lees.`
- C137 ◐ en parte · Países · Mandatos anteriores en el resto de países (como España): presidentes o  · Sonnet M · ~~4 % · `research/prompts/C137-mandatos-anteriores-paises.md`
- C138 ◐ en parte · Países · Cómo va la zona euro, la UE, las potencias y los BRICS: panel de bloque · Sonnet M · ~~4 % · `research/prompts/C138-bloques-euro-potencias-brics.md`
- C139 ◐ en parte · Países · Vigilar El Salvador y Argentina (indicadores, historia, mandatos) y, co · Sonnet L · ~~6 % · `research/prompts/C139-latam-el-salvador-argentina-venezuela-cuba.md`
- C140 ◐ en parte · Países · Leer en fuente oficial las fechas de mandato [S] (9 países) y las de Az · Sonnet S · ~~2 % · ``
- C144 ◐ en parte · Centro · Research a fondo: APIs y datos gratis (GitHub, Reddit, documentación of · Sonnet L · ~~6 % · `research/prompts/C144-apis-gratis-automatizar.md`
- C162 ◐ en parte · Órbita · Niveles y fallos legibles: etiquetar los 8 k vacíos de capas[].xrp, exp · Sonnet M · ~~2 % · `Etiqueta los k vacíos de capas[].xrp en datos.json (con la fuente que lo sostiene, no a ojo), explica en una línea los fallos de paneles.json y unifica la leyenda de niveles en un pie común`
- C173 ◐ en parte · Centro · Verificar noticias pendientes de prioridad alta y de más de 14 días (7- · Sonnet S · ~~3 % · ``
- C176 ◐ en parte · Centro · Verificar prensa 4-6 nov (7 noticias) · Sonnet S · ~~1 % · ``
- C179 ◐ en parte · Países · W11 refresco de 6 fichas políticas (China, Brasil, Sudáfrica, Indonesia · Sonnet S · ~~2 % · ``
- C186 · Research con Gemini (manual): qué muestran los mejores paneles de inversor parti · Sonnet S · ~~2 % · ``
- C203 ◐ en parte · Fichas por activo (XRP, XLM, BTC, oro, ETF mundial) con fuente, nivel, hechos y  · Sonnet M · ~~2 % · ``
- C208 · Capa «Mi cartera» sin importes con el importador CSV · Opus L · ~~4 % · ``
- C209 · Modo familia: vista reducida sin racha ni IA · Opus L · ~~2 % · ``
- C210 · Capas nuevas: flujos de ETF de XRP/XLM, stablecoins, vivienda y combustibles UE · Opus L · ~~4 % · ``
- C217 · Órbita: comparador de países como vista (2-4 países, mismo periodo) · Opus L · ~~3 % · ``
- C218 · Órbita: comparador de capas lado a lado · Sonnet M · ~~2 % · ``
- C221 ◐ en parte · Órbita: glosario flotante y definición en cada cifra · Sonnet M · ~~1 % · ``
- C222 · Órbita: pestaña Mercado con divisas por tipo, hora real por dato y segunda fuent · Sonnet M · ~~3 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (apartado Mercados). Sección «Mercados» dentro de Fondos y bolsa (no capa nueva): índices, VIX, bono a 10 años, DXY, oro, Brent, BTC/ETH/XRP/XLM, flujos de ETF (Farside, ya legible por script), miedo y codicia (api.alternative.me) y stablecoins (stablecoins.llama.fi). Dato y lectura separados; cada cifra con fuente, hora (UTC y Madrid) y si es cierre oficial o intradía. Base: scripts/estudio_caidas.py (sin IA, sobre explorador/precios_historico.json) y api.nasdaq.com para el cierre oficial del índice. Cierre diario fijo a las 00:00 UTC para cripto (no la hora variable de R00). Enlazar cada caída ≥ umbral con noticias del día, voces de los 7 días previos y calendario (FOMC, BCE). Script en paneles.yml, sin IA. Valida en el navegador (8797) en tablet.`
- C223 · Órbita: rendimiento con muchos datos (carga por pestaña, listas virtualizadas) · Opus L · ~~3 % · ``
- C225 ◐ en parte · Research de noticias más fuerte: grandes potencias y España, conflictos y guerra · Sonnet L · ~~5 % · ``
- C229 ◐ en parte · Órbita · España: pack macro (IPC desglosado, EPA, afiliación, salarios/SMI y Eur · Sonnet L · ~~4 % · ``
- C233 ◐ en parte · Órbita · España: energía (precio eléctrico OMIE/REE, combustibles vs UE, gas y d · Sonnet M · ~~3 % · ``
- C235 · Voces de otros ámbitos (bancos centrales, energía, política, economía) fichadas  · Opus M · ~~3 % · ``
- C236 ◐ en parte · IPC de EE. UU.: etiquetar «desestacionalizado / sin desestacionalizar» en móvil  · Sonnet S · ~~0,5 % · ``
- C238 ◐ en parte · Órbita · España: leyes nuevas y modificaciones (BOE, Congreso): estado, vigor y  · Sonnet L · ~~5 % · `research/prompts/C238-espana-leyes-boe.md`
- C239 ◐ en parte · Órbita · España: investigaciones y fondos públicos (Adif, Ministerio de Transpor · Fable L · ~~5 % · `research/prompts/C239-espana-investigaciones-fondos.md`
- C24 · Centro · Fiscal y legal: confirmar que el vigilante del Federal Register manda u · Joel S · ~0 % · ``
- C240 ◐ en parte · Formato de cifras: unidad y escala explícitas (M€, mil M€), punto de miles y com · Sonnet M · ~~2 % · `research/prompts/C240-formato-cifras-unidades.md`
- C241 ◐ en parte · Órbita · España: «a dónde va el dinero» (contratación pública PLACSP y subvencio · Sonnet L · ~~6 % · `research/LANZAR-FABLE-ESPANA.md`
- C247 ◐ en parte · Centro · Verificar prensa pendiente (3.ª tanda 10-nov: Irak/Ormuz, Brent, UE, IP · Sonnet S · ~~3 % · ``
- C254 ◐ en parte · Centro · Verificar con fuente las dudas abiertas por C252 (STEO de noviembre, st · Fable M · ~~3 % · ``
- C260 ◐ en parte · Países · Indicadores con la fecha más reciente (no solo media anual del Banco Mu · Sonnet L · ~~5 % · ``
- C263 ◐ en parte · Cerrar huecos [VERIFICAR] del marco por cadenas: volumen de ODL, PDF del 3T-2026 · Sonnet M · ~~3 % · `Lee la lista «huecos» de privado/marco-iso20022.json (solo en el PC) y busca fuente primaria para cada uno: Ripple (volumen de ODL en XRP), PDF del informe del 3T-2026 de la SDF (stellar.org/quarterly-reports; la descarga abre un diálogo: pide a Joel que lo guarde en research/fuentes/), PDF del informe final de Project Acacia en rba.gov.au, docs de Ondo Chain, docs.canton.network (dominios privados y tráfico), documento primario de Quant, Swift sobre XDC, docs.hedera.com y Avalanche. Escribe los resultados SOLO en privado/marco-iso20022.json (con fuente, fecha y nivel) y regenera con python scripts/construir_tesis_privada.py; después python scripts/huellas_privado.py y python scripts/revisar_explorador.py. Nada de la tesis en el repo público.`
- C268 ◐ en parte · Órbita › Cadenas: qué se tokeniza en cada red por tipo de activo (deuda, accione · Sonnet L · ~~6 % · `Sigue CLAUDE.md y research/NORMAS-DETALLE.md. Repo PÚBLICO: solo hechos con fuente y fecha; nada de privado/ ni comparación con la tesis; sin «ganador». Contexto: la pestaña Cadenas (explorador/cadenas.json, vistas.html) ya responde «si la red se usa, ¿el token se demanda?» (columna Captura), pero NO dice qué tipos de activo se tokenizan en cada red. Joel lo ve así: cada red sirve más para deuda/bonos, acciones, materias primas (RWA), fondos o ETF, inmuebles, según los contratos que ofrece, el plazo de liquidación y el valor o la cantidad tokenizada. Tarea: añadir en cadenas.json un bloque «tipos_activo» por red con, para cada tipo (deuda y letras del Tesoro, fondos monetarios y ETF, acciones, materias primas/oro, crédito privado, inmuebles, otros), el valor tokenizado, nº de emisores o activos, los 2-3 productos principales, el estándar de contrato (p. ej. ERC-3643, permisos del XRPL, Stellar SEP) y el plazo de liquidación citado por la fuente. Fuentes: RWA.xyz (cuidado con las métricas «distribuido» y «representado»: ya hay trampas anotadas en la fila C264), páginas oficiales de los emisores (Franklin, BlackRock, Ondo, WisdomTree, Securitize, Superstate…), informes de las redes. Cada celda {t,f,u,d,n}; sin dato = null, nunca relleno; nivel P solo si lees la fuente. En vistas.html añade bajo la matriz una tabla «¿Qué se tokeniza en cada red?» con barras por tipo de activo, legible en tablet (≤1180 px; mira el semáforo cad-sm y el método de comprobar en el navegador, puerto 8797 de .claude/launch.json con la configuración «orbita» y construir_orbita.py antes de recargar). Cierre: python scripts/revisar_explorador.py (0 avisos), construir_orbita.py, construir_movil.py, construir_seguimiento.py, informe en informes/research/ y esta fila a hecha. Sin workflows ni API de Anthropic; commit y push solo con «sube».`
- C280 ◐ en parte · ETF de XRP, XLM y BTC: flujos y patrimonio diarios desde las webs de los emisore · Sonnet M · ~~4 % · `Sigue CLAUDE.md. Repo PÚBLICO; sin recomendaciones ni comparar con tesis. Tras el plazo del 13F (16-nov), usa scripts/leer_edgar.py (no lo reescribas: crea scripts/leer_etf_flujos.py) para listar quién declara ETF de XRP/XLM/BTC al 30-sep. Para cada ETF spot de XRP y XLM vivo, localiza en la web del emisor el CSV o la tabla de participaciones (acciones en circulación, NAV, tenencia en monedas) y calcula el flujo diario como variación de acciones × NAV; si la web es SPA, léela en Chrome y anótalo. Guarda explorador/etf-flujos.json con fuente, fecha y nivel por cifra (emisor = parte interesada). Agregadores (Farside, SoSoValue) solo como contraste [S]. Informe en informes/research/. NO commit ni push.`
- C30 ◐ en parte · Centro · Política y elecciones por país · Sonnet M · ~3 % · `research/prompts/C30-politica-elecciones.md`
- C320 ◐ en parte · Correcciones auditoría Opus 2 (datos y scripts) · Sonnet M · ~ · ``
- C321 ◐ en parte · Cadenas: mapa especulativo de escenarios (leyes MiCA/SEC/CFTC, mensajería SWIFT/ · Opus L · ~~6 % · `Sigue CLAUDE.md. Repo PÚBLICO: solo hechos con fuente en cada nodo y todo lo demás marcado [ESPECULACIÓN]; sin recomendaciones ni comparar con la tesis. Diseña (como el mapa de interconexión) un mapa de escenarios: por red, dónde encaja mejor (cantidad tokenizada, cómo se pagan los rewards y las comisiones), qué leyes le aplicarían (MiCA, SEC, CFTC), qué estándar de mensajería usaría (SWIFT, DTCC, BIS, ISO 20022), qué capa de seguridad, y cómo sería un pago transfronterizo (p. ej. USDC → XLM → euro por el DEX nativo) y una tokenización (banco → congelar o emitir contrato → permisos → sacar tokens). Cada flecha: hecho con fuente (P/S) o hipótesis [ESPECULACIÓN] con la razón. Incluye quién saldría beneficiado en el mercado financiero según lo que aporta cada red. Empieza por el diseño visual y deja la investigación de enlaces para sesiones aparte.`
- C322 ◐ en parte · Cadenas: ampliar el mapa de interconexión con enlaces con fuente de XRPL, Hedera · Sonnet M · ~~4 % · `Sigue CLAUDE.md. Repo PÚBLICO. Hoy el mapa (explorador/interconexion.json) no dibuja esas redes porque no hay enlace con fuente. Busca fuente PRIMARIA (docs, comunicados, SEC/EDGAR, BIS) de integraciones con CCIP, CCTP, DTCC, Swift, Canton, Partior, Fnality, Agorá o Nexus, y añade nodos y enlaces con estado (producción/piloto/anunciado/concepto), fecha y nivel. Revisa también por qué Canton se llama «red» y no «cadena». Cierre: revisar_explorador.py (0 avisos), construir_orbita/movil/seguimiento. Sin API de Anthropic; commit y push solo con «sube».`
- C333 ◐ en parte · Cadenas: escenarios ampliados sin stablecoin por defecto (CBDC, depósitos tokeni · Opus L · ~~8 % · `Sigue CLAUDE.md. Repo PÚBLICO: solo hechos con fuente y fecha; nada de privado/ ni comparar con la tesis de Joel; sin recomendaciones ni «ganador». Lo especulativo, [ESPECULACIÓN] con su razón y más crítico que optimista. Amplía Cadenas › Escenarios (el de «un país en Ethereum y otro en Stellar» era solo un ejemplo): (1) sin la stablecoin por defecto: muchos países no tienen stablecoin propia o no la aceptan (China lo ha dicho), así que modela rutas con CBDC (mBridge, Agorá, Nexus, e-CNY, e-rupia…), dinero de banco comercial tokenizado, depósitos tokenizados, fiat con corresponsal (nostro/vostro) y token/activo puente; (2) corredores concretos con monedas poco líquidas (p. ej. Kenia, Somalia, un país pequeño) y el problema de liquidez duplicada en cuentas nostro/vostro, con fuente de BIS/FMI/Banco Mundial sobre costes de remesas; (3) lo que ya preparan Ethereum y terceros (CCIP, CCTP, LayerZero, Canton, Partior, Fnality, Agorá) frente a lo que sería propio de un activo puente neutral; (4) riesgos de las stablecoins con fuente: GENIUS (reservas en deuda del Tesoro), BIS (informe anual sobre stablecoins y riesgo de salida de liquidez al tener más deuda que efectivo), concentración en USD; el argumento de Joel de que el comercio quiere dejar de depender del dólar es [J]/[ESPECULACIÓN] hasta contrastarlo con cifras (cuota del USD en pagos SWIFT y reservas del FMI COFER); (5) matriz país × tipo de dinero (CBDC / stablecoin / fiat / token) con cuántos países en cada estado y fuente (Atlantic Council CBDC tracker, BIS). Cierre: revisar_explorador.py (0 avisos), construir_orbita/movil/seguimiento, informe en informes/research/. Sin API de Anthropic; commit y push solo con «sube». Usa subagentes de lectura y cotejo en Chrome. AÑADIDO 15-nov (noche): (6) coste de la liquidez en cuentas nostro/vostro: el banco debe tener prefinanciada la moneda de destino además de la de origen (capital inmovilizado, casi doble) y la liquidación transfronteriza tarda hoy de horas a varios días; cuantifica con fuente (BIS/CPMI, FSB, Banco Mundial: coste, tiempo, % de pagos que superan 1 hora o 1 día, capital inmovilizado) y explica qué liberaría un activo puente entre bancos (XRP, XLM u otro: ODL de Ripple con cifras públicas y sus límites) y qué no (riesgo de precio, regulación, bancos que no lo usan); (7) bloques de países, no solo países: BRICS (India, Rusia, China, Brasil, Sudáfrica y nuevos miembros; no atribuir a Singapur lo que no sea suyo), Proyecto Agorá, mBridge, Nexus y los proyectos del BIS con calendario hacia 2027: qué mínimos técnicos y legales piden y en qué estado están, con fuente; (8) Stellar y XRPL comparados con hechos: origen (Stellar nace en 2014 del bifurcación de ideas de Jed McCaleb, cofundador de Ripple; cotejar), tiempo de cierre de ledger (≈3-5 s), DEX nativo, emisión de CBDC y stablecoins, y activos reales tokenizados (acciones, bonos, ETF, fondos del Tesoro) usables como colateral o medio de pago transfronterizo, con ejemplos reales y su nivel de producción; (9) opinión de analistas e instituciones (BIS, FMI, bancos centrales, Ripple, SDF, críticos) sobre la evolución, citando a cada uno, y una sección [ESPECULACIÓN] mía con escenarios y sus razones, más crítica que optimista y sin recomendar comprar ni vender. Presupuesto: no cabe en una ventana de 5 horas; reparte en subagentes y sesiones aparte.`
- C339 ◐ en parte · V01 profundo (19-nov): 3 vídeos de Despeja La X (13, 17 y 18-nov): DTCC-Solana,  · Sonnet L · ~~12 % · `19-nov`
- C343 ◐ en parte · ETF spot de XRP, XLM y Solana: emisor, comisión, custodio y flujos diarios desde · Sonnet M · ~~4 % · ``
- C354 ◐ en parte · Órbita · Tablet (Redmi Pad SE 11", uso en horizontal): arreglar la primera págin · Sonnet M · ~~3 % · ``
- C356 ◐ en parte · Voces → Línea de tiempo y capas: al abrir una capa (p. ej. Regulación) la línea  · Sonnet L · ~~5 % · ``
- C357 ◐ en parte · Cadenas · Aprovechar las voces: llevar a cada red lo que dicen las voces aunque  · Sonnet M · ~~4 % · ``
- C359 · Centro · Limpieza: verificar las noticias pendientes de prioridad alta y de más  · Sonnet M · ~~3 % · ``
- C36 · Centro · Rutina de noticias manuales (Claude y Gemini) · Sonnet M · ~3 % · `research/prompts/C36-rutina-noticias-manual.md`
- C363 ◐ en parte · Órbita · Ampliar Latinoamérica, EE. UU., China y potencias; más peso a las voces · Sonnet L · ~~6 % · ``
- C364 ◐ en parte · Cadenas: hoja de ruta oficial de DTCC por red (Canton, Besu, Stellar, Solana, Ar · Sonnet M · ~~4 % · ``
- C380 ◐ en parte · Auditoría 24-nov: unificar las dos fuentes 13F (xrpTotales vs etf13f) y marcar d · Sonnet S · ~~3 % · ``
- C382 ◐ en parte · Cumbres: verificar texto en whitehouse.gov y kremlin.ru, contenido de los bilate · Sonnet S · ~~3 % · ``
- C384 · Cumbres: leer texto del paquete 22 en la Comisión/Consejo (stablecoins y rublo d · Sonnet S · ~~3 % · ``
- C389 ◐ en parte · C384 pendientes de Cumbres: paquete 22 UE confirmado por prensa (texto oficial n · Sonnet S · ~~3 % · `Rutina`
- C39 ◐ en parte · Centro · Volcar al panel lo ya investigado sin movimiento (países T07-T16 y W03E · Sonnet S · ~2 % · `research/prompts/C39-volcado-orbita.md`
- C390 ◐ en parte · W03 países: Brasil (DeCripto, Drex) y Corea del Sur en regulacion.json; Etiopía  · Sonnet S · ~~3 % · `Rutina`
- C391 ◐ en parte · W04 ETF: Bitwise XRP a 23/24-nov, rescate de ~5 M$ derivado; 13F y XRPN pendient · Sonnet S · ~~3 % · `Rutina`
- C392 ◐ en parte · W01 tipos: Indonesia BI-Rate a [P]; PCE y PIB 3T de hoy sin incorporar; Corea 26 · Sonnet S · ~~3 % · `Rutina`
- C397 ◐ en parte · W10 energía: Brent ~88 $ (futuro), Ormuz 1 buque el 22-nov (PortWatch); falta sp · Sonnet S · ~~3 % · `Rutina`
- C398 ◐ en parte · C382 resto: lectura china Xi–Trump leída (cita Taiwán verificada en navegador);  · Sonnet S · ~~3 % · `Rutina`
- C402 ◐ en parte · EDGAR con Chrome: 13F-HR de Goldman, Susquehanna y Schonfeld presentados el 16-n · Sonnet S · ~~3 % · `Lectura con Chrome`
- C403 ◐ en parte · Chrome: statement_26_2563 (paquete 22) leída entera; Kremlin y AIE sin leer (err · Sonnet S · ~~3 % · `Lectura con Chrome`
- C407 ◐ en parte · W03b Etiopía y Egipto con Chrome: 11 celdas de regulacion.json; evidencia negati · Sonnet S · ~~3 % · `Cumbres y OSINT`
- C408 ◐ en parte · Cumbres histórica: visita de Trump a Pekín (14-15 may 2026); hoja de la Casa Bla · Sonnet S · ~~3 % · `Cumbres y OSINT`
- C42 ◐ en parte · Centro · Rendimientos y colateral: staking, lending CeFi/DeFi, AMM XRPL/Stellar, · Sonnet M · ~3 % · `research/prompts/C42-rendimientos-colateral.md`
- C431 ◐ en parte · Al empezar cada sesión autónoma: mirar «proximas» de cumbres.json con fecha ya p · Sonnet M · ~~3 % · `Cumbres y OSINT`
- C437 ◐ en parte · Al empezar sesión autónoma: resultados del Consejo Europeo 26-27 nov (presupuest · Sonnet M · ~~4 % · `Cumbres y OSINT`
- C439 ◐ en parte · OTAN y ONU: seguir lo que dicen sus informes y comunicados (OTAN: Rutte, gasto d · Sonnet L · ~~6 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Lee los textos oficiales (nato.int, un.org, press.un.org, iaea.org) y resume lo que cambia para mercados y geopolítica. Devuelve informe en informes/research/ y una propuesta de estructura de las pestañas (qué datos, qué fuentes, qué calendario) antes de tocar la Órbita.`
- C441 ◐ en parte · Vídeos de voces que pasará Joel: transcribir, extraer afirmaciones contrastables · Sonnet M · ~~4 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Espera a que Joel pase los enlaces. Para cada vídeo: afirmaciones con minuto, qué se puede verificar en origen, caso alcista y bajista, y conflicto de interés. No copies la tesis privada.`
- C442 ◐ en parte · EE. UU.: Senado y ley de estructura de mercado cripto (CLARITY u otra; confirmar · Sonnet M · ~~4 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Usa congress.gov, senate.gov y el calendario del Tesoro/CBO. Dime qué sesiones hay, qué votaciones, qué fecha límite exacta de financiación y qué pasó en shutdowns anteriores con mercados [D]. La probabilidad de cierre es [ESPECULACIÓN] salvo dato de mercado de predicción citado.`
- C443 ◐ en parte · Geopolítica global con foco UE y EE. UU. y Latinoamérica (Argentina, El Salvador · Sonnet L · ~~6 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Parte de research/prompts/C139-latam-el-salvador-argentin* si existe. Para cada país: hechos fechados, dato oficial (FMI, BCRA, Bukele/Bitcoin, banco central), calendario y vínculo a cumbres/cadenas.`
- C444 ◐ en parte · Stellar: tokenización o stablecoin de unos 80 M$ que menciona Joel (¿emisor, red · Sonnet S · ~~2 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Busca en Stellar Expert, stellar.org, el emisor y prensa; si no aparece, deja [VERIFICAR] y dilo. Revisa también Ondo USDY, Franklin y EURC en Stellar.`
- C445 ◐ en parte · ISO 20022 y cadenas: vincular cada cadena y corredor con fechas de migración (SW · Opus M · ~~5 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Lee privado/marco-iso20022.json solo como guía y NO copies su contenido al repo público; todo lo que añadas debe tener fuente oficial (swift.com, federalreserve.gov, ecb.europa.eu, bankofengland.co.uk).`
- C446 · Cumbres → research automático: cada cita de proximas[] con tarea ligada que se e · Sonnet M · ~~4 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Coteja en origen lo sensible (no te fíes del resumen de un agente); 403/CAPTCHA se anota, no se evade; descarta cifras de 2025 etiquetadas como 2026. Diseña el mecanismo mínimo sin inflar el planning: una fila por cumbre con la fecha de ejecución y qué se mira, reutilizando rutinas R00/W existentes. Propón primero y espera mi OK.`
- C447 ◐ en parte · Refresco grande de Voces: dicho frente a hecho. Para las ~136 voces «dicho, sin  · Sonnet G · ~~8 % · `Sigue CLAUDE.md (español, sin recomendaciones, fuente y fecha en cada dato, niveles P/D/S/RAZONADO/ESPECULACIÓN/VERIFICAR, sin API de Anthropic, sin commit sin «sube»). Para cada voz de explorador/voces.json tipo declaracion o vigilar sin plazo: busca en fuente oficial si lo anunciado se ha aplicado; rellena comprobado_el (fecha de hoy), aplicacion (cumplido/en_plazo/vencido/distinto/sin_plazo) y proxima_cita (reunión, comunicado o votación donde se confirmaría). Edita voces.json con json.dumps indent=2 y CRLF; valida con python scripts/revisar_explorador.py (0 avisos). Coteja en origen; 403/CAPTCHA se anota, no se evade. Un informe en informes/research/.`
- C448 ◐ en parte · Seguridad cuántica por red (Cadenas › Seguridad cuántica): cotejar en fuentes of · Sonnet M · ~~3 % · `Lee cadenas.json > cuantica. Para Algorand, Hedera, Solana, Bitcoin, XDC, Canton, Cardano, Avalanche, BNB y Polygon, busca la fuente oficial (blog, HIP, SIMD, BIP, foro) y sube el nivel a P o corrige. Revisa: anuncio de fin de año de Ripple, CAP de Stellar 2027, FIPS 206 (Falcon) y si el resultado de Anthropic sobre retículos afecta a Falcon. Actualiza grado y fecha, reconstruye y sube.`
- C449 ◐ en parte · Huecos de la auditoría de contenido de la Órbita (4-dic): cerrar citas vencidas, · Sonnet M · ~~3 % · `Lee informes/research/2026-12-04-auditoria-contenido-orbita.md. Por orden: (1) citas vencidas sin resultado: trílogo del euro digital 3-dic, Comité Asesor del Inversor de la SEC 3-dic, comentarios del Tesoro 30-nov, cumbres.json > proximas pasadas; (2) GENIUS por agencia: ¿norma final de la FDIC en reginfo.gov?; (3) UE: supervisión de CASP por ESMA (propuesta de la Comisión y posición del Consejo y del Parlamento) en leyes-pais.json > ue; (4) Japón (reforma de la FIEA de 15-jul-2026) y Singapur. Fuente oficial antes de escribir; actualiza filas existentes, no crees capas.`
- C450 · Rutinas W20-W24: comprobar si .claude/settings.json evita la espera de permiso,  · Joel S · ~~0,5 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (apartado Automatización). 1) Mira con list_task_runs las ejecuciones de W20b, W23, W22 y W12 de esta noche y del 7-dic: ¿terminan o se quedan ~48 min esperando? Con list_events localiza la herramienta que pedía permiso. 2) Propón a Joel (sin aplicarlo sin su OK) la lista mínima que falte en .claude/settings.json (por ejemplo Bash(PYTHONIOENCODING=utf8 python *), Bash(cd *), Bash(head *), Bash(tail *), Bash(mkdir *), herramientas mcp del navegador) y las denegaciones (Edit/Write en privado/**, Bash(git clean*), Bash(git config*), Bash(git remote*), Bash(git branch -D*)). Avisa de que Bash(python *) equivale a ejecutar cualquier código. 3) Compara en la app el modo de permisos de R00/W12/W14 (terminan en 2-4 min) con el de W20-W24. 4) Con OK de Joel, mueve W16 al día 11 y W19 al 12 para que no coincidan con W05 el 10-dic.`
- C451 · Revisar a mano los 6 git stash pendientes (dos autostash de rutinas con cambios  · Sonnet S · ~~1 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (hallazgo de los stash). git stash list: 6 entradas (29-oct a 5-dic). stash@{0} (W22, 5-dic) ya está en main (Gottheimer, Horsford, Barr). stash@{1} (R00 cierre, 1-dic) tiene 46 campos de voces (nota_verificacion, comprobado_el, plazo, aplicacion) que no están en main: compara cada uno con el valor actual y recupera solo lo que sea más nuevo o falte, respetando el formato de voces.json (indent=2, CRLF, sin salto final). Los 4 restantes (WIP 12-nov, 13-nov, 19-nov y autostash 29-oct): git stash show --stat y decide igual. No borres ningún stash sin OK de Joel. Cierre: revisar_explorador.py, construir_orbita/movil/seguimiento.`
- C452 · Capa IA dentro de lo que ya hay: AI Act de la UE (calendario de aplicación), EE. · Sonnet M · ~~3 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (Conexiones). Hoy «AI Act» sale 1 vez en todo explorador/ y la IA no tiene celda en la Matriz. Sin crear capa nueva: añade la IA como tema en la Matriz país × tema y en leyes-pais.json (ue, eeuu, cn) con calendario oficial: Reglamento (UE) 2024/1689 en eur-lex.europa.eu (fechas de aplicación por capítulos y cambios del ómnibus digital si los hay), órdenes ejecutivas de EE. UU. y normas de la CAC china; uso de IA en bancos y mercados (BIS, FSB, BCE, Fed, ESMA) con fuente primaria; enlaza con Cadenas › Seguridad cuántica (CISA 2-dic). Periodicidad trimestral (W17). Cada dato con fuente, fecha y nivel; nada de opinión como hecho.`
- C453 · Bancos centrales: la Fed como ficha propia (hoy va junto al BCE) y líneas swap d · Sonnet M · ~~2 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md. En bancos-centrales.json la Fed comparte entrada con el BCE («bce-eurosistema-y-fed»): sepárala con el mismo esquema (dirigentes, leyes, calendario, postura_tokenizacion) sin perder datos. Añade a la ficha de la Fed y del BCE las líneas swap: saldo semanal de «central bank liquidity swaps» del H.4.1 (federalreserve.gov/releases/h41, legible por script) y los acuerdos bilaterales del PBoC (pbc.gov.cn, quizá Chrome). Hoy «línea swap» no aparece en ningún JSON. Si se automatiza, script sin IA en paneles.yml. Cierre: revisar_explorador.py, construir_orbita/movil/seguimiento.`
- C454 · Refuerzo de verificación tras la muestra de 25 datos: 2 errores de atribución, 3 · Sonnet S · ~~1 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (Verificación). Corrige: (1) cadenas.json > cadenas[3].matriz.interop: la nota de Swift (30-mar-2026) solo dice que el MVP usa una arquitectura compatible con EVM sobre Hyperledger Besu; «estándar de facto (Avalanche, Polygon, L2)» no está en esa fuente: baja a R o busca fuente propia. (2) cumbres.json > cumbres[1].seguimiento[0] (COP31): el informe ENB del 18-nov no habla de «cover decision»: busca el día correcto o márcalo [VERIFICAR]. (3) URL de portada sin artículo: frbservices.org (Fedwire ISO 20022, cadenas.json contexto_iso[10]), consilium.europa.eu (bancos-centrales calendario BCE), theblock.co (en-curso RedCoin): pon la URL exacta. (4) Farside es agregador: nivel S, no P (cumbres[12].seguimiento[6]). (5) wisevoter.com usa ilustraciones de IA: sustituir por RWA.xyz o la fuente del emisor. (6) brecha_rwa.lectura_actual caducó el 5-dic: renuévala con explorador/tokenizado.json (leído el 6-dic) y asígnale rutina (W16). (7) Añade a revisar_explorador.py un aviso para URL que sean solo dominio (sin ruta).`
- C455 · Voces: sesgo como campo, fecha de alta en todas, cerrar citas pasadas y Voces pa · Sonnet M · ~~2 % · `Lee informes/auditoria/2026-12-06-auditoria-global.md (Voces). Datos del 6-dic: 423 voces; 0 con campo de sesgo (solo texto libre en 70); 419 sin «anadido» (el orden «lo último analizado» depende de él); 93 sin «comprobado_el»; 27 vídeos sin URL; 95 sin «tipo»; 57 de 423 (13 %) vienen de un solo canal (Despeja La X + Análisis V01). Haz: campo sesgo {tipo: promoción|parte interesada|canal|institucional|ninguno, nota} rellenado por regla (emisor, canal, cargo) y revisado a mano en los dudosos; «anadido» = fecha del primer commit que trae la voz (git log -S"vNNN"); cierra v360 y v362 (próxima cita 3 y 4-dic ya pasada). En vistas.html: paginar Voces (hoy ~100.000 px de alto en tablet) y agrupar los 8 desplegables en una fila de pestañas o un panel plegado. Valida en el navegador (config orbita, 8797) en tablet vertical y horizontal.`
- C58 ◐ en parte · Centro · Fichas políticas de 12 países (UE: España, Alemania, Francia, Italia, P · Sonnet M · ~3 % · `research/prompts/C58-fichas-politicas-paises.md`
- C59 ◐ en parte · Centro · Indicadores económicos por país (IPC, paro total y juvenil, PIB, deuda, · Sonnet M · ~3 % · `research/prompts/C59-indicadores-sociales-economicos.md`
- C68 ◐ en parte · Centro · España · Sueldos de cada cargo político (presidente, ministros, secreta · Sonnet L · ~~6 % · `research/prompts/C68-sueldos-por-persona-politicos.md`
- C69 ◐ en parte · Centro · España · España: cada partida con 2024 y 2025 y su variación (IGAE 2024 · Sonnet L · ~~6 % · `research/prompts/C69-espana-2024-vs-2025.md`
- C77 ◐ en parte · Centro · España: gasto público y deuda por ministerio, comunidad, municipio y co · Opus L · ~ · ``
- C79 · Centro · España: PDF del Tesoro, AIReF, IGAE y AEAT (requieren OK de descarga),  · Sonnet M · ~ · ``
- C80B ◐ en parte · Centro · Fuentes Fase 2: catálogo con estado (API/Chrome/bloqueada/manual) y cad · Sonnet M · ~ · ``
- C87 · Centro · Separar público/privado: auditoría del repo público y plan de repo priv · Opus M · ~~3 % · ``
- C88 · Centro · Endurecer el Worker de Cloudflare y los bots de pago: token fine-graine · Sonnet S · ~~1 % · ``
- C89 · Centro · Endurecer candado() de app.py: cerrado por defecto, cookie/sesión en ve · Sonnet S · ~~2 % · ``
- C92 ◐ en parte · Centro · Medición: normalizar predicciones (fecha límite, fuente_id), script de  · Sonnet M · ~~3 % · ``
- C95 · Centro · Plan de salida a producción para la familia: auth, hosting, copias, avi · Opus M · ~~3 % · ``
- C96 · Centro · Consulta regulatoria de monetización [VERIFICAR con asesor/CNMV]: pregu · Sonnet S · ~~1 % · ``
**Países y temas (T)** · detalle en `research/COLA-TEMAS-GEMINI.md`
- T25 · Tema libre
**Deuda y bonos (D)** · detalle en `research/COLA-DEUDA-BONOS.md`
- D06 · (parcial) Bancos y deuda: exposición soberana de 116 bancos europeos (
**Otros research (R)** · detalle en `research/COLA.md`
- R17 · Resumen semanal de 1 página (para imprimir)
- R36 · PROFUNDO: Segunda pasada con los PDFs que haya en research/fuentes/ (R
- R39 · Auditoría final corta (18-19 oct): solo lo escrito después de R31/R38 

## Auditorías abiertas
- B1 (Media): Buscar la URL vigente (InfoLEG / CNV); si no se lee, bajar a [VERIFICAR]. No se ha tocado: ambos archivos los 
- B2 (Media): Leer el PDF en el navegador, fijar moneda y fecha, y añadir url; si no cuadra, bajar a S. [VERIFICAR]
- B3 (Baja): Decidir si se añade campo estado; hoy lo cubre informes/predicciones.md.
- B4 (Baja): Mantener [VERIFICAR] o vaciar la celda.
- Auditoría mensual W08: última semana del mes (miércoles)

## Verificaciones abiertas ([VERIFICAR]; las cierra W05 o W08)
- ninguna anotada

## Verificaciones pendientes con antigüedad (noticias de prensa sin contrastar y [VERIFICAR]; se anotan en eventos/verificados.json)
- [alta] 2026-12-04 (2 d) · Se espera subida de la Fed la próxima semana y dos más en 2027.
- [alta] 2026-12-04 (2 d) · Explosión de petrolero cerca del Estrecho de Ormuz.
- [media] 2025-06-17 (537 d) · 130 compromisos
- [media] 2025-06-22 (532 d) · 2,1 %
- [media] 2025-08-15 (478 d) · La cumbre de Alaska duró cerca de tres horas
- [media] 2025-08-22 (471 d) · Reacción de mercado el 22-ago-2025
- [media] 2025-10-30 (402 d) · China se comprometió a comprar 25 millones de toneladas de soja al año
- [media] 2025-11-22 (379 d) · Contenido de deuda, minerales y clima del texto
- … y 203 más en el Seguimiento

## Qué se está quedando viejo (frescura)
- 🔴 Radar regulatorio: Celdas sin revisar en más de 30 días (75) → W03 · Se revisan con la rutina de países
- 🔴 Radar regulatorio: Fechas previstas ya pasadas sin actualizar (2) → W03 · EEUU/custodia; IN/politica
- 🔴 Voces: Voces sin confirmar (29) → W06 · 15 llevan más de 14 días
- 🔴 Predicciones: Vencidas sin resultado (4) → W06 · #80, #76, #24, #68
- 🔴 Explorador: JSON con dato viejo o sin fecha (más de 7 días) (36) → rutina de cada tema (ver explorador/frescura.json) · verdes 57, amarillos 28, rojos 8, grises 0. Rojos: bancos-eba, espana-empleados,
- 🟡 Radar regulatorio: Celdas sin dato (12) → W03 · Más huecos: IR 2, AR 2, SV 2, AE 1, BRICS 1
- 🟡 ETF de XRP: Serie diaria de flujos (último día) (5) → W21 · Último dato 2026-12-01; fuente SoSoValue (se lee con Chrome; si Cloudflare bloqu

## Bots con problema
- Verificación mensual

## Calendario: ya pasaron (10 días) y qué falta decidir
- 2026-11-26 · Corea: próxima reunión del Banco de Corea sobre el tipo base (hoy 3,00 (medio) → ✓ revisado (hecho)
- 2026-11-27 · Francia: revisión programada de la calificación de S&P (hoy A+, establ (medio) → ✓ revisado (hecho)
- 2026-11-27 · España: IPC adelantado de noviembre (INE) (medio) → ✓ revisado (hecho)
- 2026-11-29 · España: elecciones generales anticipadas (alto) → ✓ revisado (hecho)
- 2026-11-29 · OPEP+: reunión mensual (fecha según prensa) (medio) → ◐ rutina ejecutada (W10 del 2026-12-05); dato sin marcar como leído
- 2026-12-01 · Zona euro: IPCA adelantado de noviembre (Eurostat) (medio) → ✓ revisado (hecho)
- 2026-12-02 · Reunión del RBI (India) (medio) → ✓ revisado (hecho)
- 2026-12-04 · Empleo EE. UU. (informe de noviembre) (alto) → ✓ revisado (hecho)
«✓ cubierto» exige que el informe de la rutina tenga una línea `Eventos leídos: <fecha o título>`; sin ella solo consta que la rutina se ejecutó (C256).
Para los «SIN research»: pide `/research EV <fecha> <título>`; usa `research/prompts/EV-post-evento.md`. Descartar o marcar hecho: `eventos/revisados.json`.

## Calendario: próximos 14 días de impacto y qué los cubre
- 2026-12-07 · SEC: fin de comentarios a la propuesta de custodia (medio) → sin rutina: valorar research EV
- 2026-12-08 · EIA: perspectivas de energía a corto plazo (STEO de diciembr (medio) → cubre W10 (Energía y geopolítica)
- 2026-12-08 · Australia: decisión del RBA sobre el tipo de efectivo (4,85  (medio) → cubre W01 (Tipos de interés)
- 2026-12-08 · EE. UU.: subasta de notas del Tesoro a 10 años (reapertura) (medio) → cubre W02 (Deuda y subastas)
- 2026-12-09 · Reunión de la Fed (FOMC) con proyecciones económicas (alto) → cubre W01 (Tipos de interés)
- 2026-12-09 · Decisión del Banco de Canadá (tipo a un día) (medio) → cubre W01 (Tipos de interés)
- 2026-12-09 · Brasil: decisión del Copom sobre la Selic (medio) → cubre W01 (Tipos de interés)
- 2026-12-10 · Inflación EE. UU. (IPC de noviembre) (alto) → cubre W01 (Datos macro y tipos)
- 2026-12-10 · EE. UU.: entra en vigor la orden de FinCEN que veta las tran (medio) → sin rutina: valorar research EV
- 2026-12-10 · Suiza: evaluación de política monetaria del SNB (medio) → sin rutina: valorar research EV
- 2026-12-10 · EE. UU.: subasta de bonos del Tesoro a 30 años (reapertura) (medio) → cubre W02 (Deuda y subastas)
- 2026-12-14→12-15 · Cumbre del G20 en Miami (medio) → cubre W03 (Regulación por países)

## Predicciones que vencen en 14 días
- #80 · 2026-11-22 · Despeja La X (David Martínez), en vídeo
- #76 · 2026-11-27 · Despeja La X (David Martínez), en vídeo
- #24 · 2026-11-30 · Abbas Araqchi (ministro de Exteriores de Irán), vía Catar, según prensa
- #68 · 2026-11-30 · Richard Blumenthal (cartas del 5-nov), según Cointelegraph y Unchained
- #18 · 2026-12-09 · Minutas del FOMC (16-sep), federalreserve.gov

## Próximas fechas clave
- 2026-12-07 · SEC: fin de comentarios a la propuesta de custodia
- 2026-12-08 · EIA: perspectivas de energía a corto plazo (STEO de diciembre)
- 2026-12-08 · Australia: decisión del RBA sobre el tipo de efectivo (4,85 % vigente)
- 2026-12-08 · EE. UU.: subasta de notas del Tesoro a 10 años (reapertura)
- 2026-12-09 · Reunión de la Fed (FOMC) con proyecciones económicas
- 2026-12-09 · Decisión del Banco de Canadá (tipo a un día)
- 2026-12-09 · Brasil: decisión del Copom sobre la Selic
