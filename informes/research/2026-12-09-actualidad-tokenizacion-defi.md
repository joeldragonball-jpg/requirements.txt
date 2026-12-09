# Actualidad 9-dic-2026: tokenización institucional y DeFi (Chainlink–Swift, DTCC, Swift, JPMD, Cboe–Ondo, Nasdaq, Compound/Blend)

Solo lectura; sin recomendaciones de compra/venta. Etiquetas: [P] primaria (página de la propia entidad o texto oficial), [S] secundaria (prensa, blogs, agregadores), [VERIFICAR] no contrastado, [ESPECULACIÓN] opinión o pronóstico. Fecha de consulta: 9-dic-2026.

Límites de acceso (no se evadieron): swift.com devolvió 403 en las 3 URL probadas (`/news-events/news/swift-add-blockchain-based-ledger`, `/insights/news/swift-platform-transforms-...`, `/news-events/news/swift-platform-transforms-...`); regtech.com devolvió 403; la nota «DTCC Paving the way» (URL de dic-2025 con 404). Lo de Swift se apoya, por tanto, en el blog de Chainlink (que cita a Swift) y en resúmenes de buscador [S]. Los fetch de páginas los resume un modelo pequeño: las citas literales cortas están sin recotejar con el HTML.

## 1. Chainlink–Swift

HECHOS
- 5-nov-2024: piloto Swift + UBS Asset Management + Chainlink (Proyecto Guardian de MAS) para liquidar suscripciones y reembolsos de fondos tokenizados [S, vía buscador; URL swift.com `.../swift-ubs-asset-management-and-chainlink-successfully-complete-innovative-pilot-bridge-tokenized-assets-existing-payment-systems` no abierta por el 403]. Septiembre 2025: ampliación con UBS Tokenize [S, cryptonews.com].
- 28-sep-2026 (Sibos Miami): Chainlink anuncia que «está habilitando» a instituciones financieras a conectar sus sistemas y la infraestructura de firma de claves al libro mayor de Swift mediante CRE (self-signing: los bancos conservan las claves). Única cita: Sergey Nazarov: «We are thrilled to be supporting the Swift ledger as more banks seek to join it». No nombra bancos ni da plazo. La página no dice «piloto», «en vivo» ni «disponible». [P] https://chain.link/press-releases/chainlink-is-enabling-financial-institutions-to-connect-to-swifts-blockchain-ledger y https://chain.link/blog/sibos-2026-recap (publicado 29-sep, actualizado 1-oct).
- Lado Swift: según resumen de buscador, el comunicado de Swift de Sibos habla de 17 bancos pioneros y no nombra a Chainlink [S; VERIFICAR, swift.com dio 403]. Voz ya existente v014 (CEO de Swift vía el blog de Chainlink).
- Colateral DTCC: la Collateral AppChain «aprovechará» CRE (nota DTCC 12-may-2026) [P] https://www.dtcc.com/news/2026/may/12/dtcc-collaborates-with-chainlink-to-advance-24-7-collateral-management (título confirmado por buscador; contenido no abierto).

¿SE CUMPLIÓ LO ANUNCIADO? El anuncio de Chainlink es de intención sin calendario: no hay nada que comprobar todavía. Lo comprobable es que Swift afirma ledger en uso inicial (ver §2).

CASO ALCISTA: Chainlink aparece en dos infraestructuras sistémicas (Swift y DTCC) sin ser el emisor; el modelo de firma propia encaja con los requisitos de custodia de bancos.
CASO BAJISTA: el único comunicado oficial es de Chainlink; Swift no la menciona (si el resumen es exacto); «enabling» ≠ producción; no hay banco ni volumen citado; no hay evidencia de que sea imprescindible frente a otros orquestadores.
SESGOS: Chainlink Labs es parte interesada (promoción); titular de prensa tipo «coloca a Chainlink en el centro del nuevo orden financiero» (Yahoo Finance) = hype [S].

## 2. DTCC, Swift (libro mayor) y JPMorgan

DTCC
- 11-dic-2025: SEC (staff) emite la no-action letter a DTC: 3 años, activos acotados (Russell 1000, ETF de índices principales, bonos del Tesoro), redes preaprobadas, voluntario [P] https://www.sec.gov/files/tm/no-action/dtc-nal-121125.pdf (existencia y fecha vía buscador; el PDF no se abrió). Bufete Morgan Lewis: carta «estrecha y muy dependiente de los hechos» [S].
- 4-may-2026: grupo de trabajo con más de 50 firmas (hoy >100) [P, página hub]. 15-jul-2026: operaciones de producción con activos tokenizados de DTC en Besu (privada) y Canton (pública); >30 firmas (Alpaca, BlackRock, Citadel Securities, Goldman, J.P. Morgan, Nasdaq, NYSE, Vanguard...); casos: pignoración de colateral, préstamo de valores, DVP de Tesoro/repo, DVP de acciones, DVD, margen de CCP. Citas de La Salla, Steele y Chakar [P] https://www.dtcc.com/press-releases/2026/dtcc-turns-tokenization-into-reality.
- 28-oct-2026: DTC Tokenization Service (DTS) en producción [P, hub: https://www.dtcc.com/products-and-services/digital-assets/tokenization/hub]. Ya en voces v111 y v214.
- 12-nov-2026: DTS se conectará a Solana en el 2S-2027; La Salla: mismas protecciones que los valores tradicionales [P] https://www.dtcc.com/press-releases/2026/dtcc-tokenization-service-to-connect-with-solana. Existe v181. Otras redes: la nota no nombra ninguna más (Stellar 1S-2027 según nota del 27-may, voz v001).
- Collateral AppChain: producción prevista 4T-2026 (voz v003; fuente: nota 12-may, titulares de prensa [S]). El artículo DTCC Connection del 15-may habla de «paso a producción» pero NO fija fecha ni confirma el 4T [P] https://www.dtcc.com/dtcc-connection/articles/2026/may/15/the-dtcc-collateral-appchain-from-experiment-to-production-infrastructure. A 9-dic no he encontrado confirmación de salida a producción: [VERIFICAR]; queda pendiente de que acabe el trimestre (31-dic).
- Cumplimiento: lo anunciado en mayo (ops limitadas en julio, lanzamiento en octubre) se cumplió en fecha. Lo de Stellar/Solana es 2027 (no verificable aún).

Swift libro mayor
- 29-sep-2025 (Sibos Fráncfort): Swift anuncia libro mayor con Consensys, diseñado con >30 (después 40+) instituciones [S, cadena de resúmenes; swift.com 403].
- Jul-2026: «listo para uso inicial», 17 pioneros; Sibos Miami (28-sep a 1-oct-2026): el CEO Javier Pérez-Tasso dice que está en vivo y que al menos 19 bancos lo usarán a final de 2026 con 5 divisas (EUR, GBP, HKD, SGD, USD) [S: FF News, rootdata, phemex; Swift primaria no abierta]. FF News: 13 bancos operando en vivo + 6 comprometidos; la cifra de 17 pioneros y la de 13 no concilian [VERIFICAR].
- El «plazo 31-dic» es el fin de 2026 de la frase «al menos 19 bancos»; Swift no ha publicado una fecha concreta ni mecanismo de recuento (qué es «usar»: ¿una transacción de prueba o flujo recurrente?). Voz ya existente v151 y vigilar v163. Revisión sugerida: primera quincena de enero 2027.
- Sesgo: es cifra de intención de la propia Swift, que compite con las blockchains públicas.

JPMorgan
- 7-ene-2026: Kinexys y Digital Asset anuncian la «intención» de emitir JPMD de forma nativa en Canton, por fases en 2026 [P parcial: https://www.prnewswire.com/news-releases/digital-asset-and-kinexys-by-jp-morgan-announce-intention-to-bring-usd-jpm-coin-jpmd-natively-to-the-canton-network-302654967.html (título vía buscador); The Block lo recoge: https://www.theblock.co/news/business/2026-01-07-jpmorgan-jpm-coin-canton-384575 con cita de Naveen Mallela]. Voz v041.
- JPMD en Ethereum L1: 19-oct-2026 (voz v318, Emma Landriault). Base desde nov-2025.
- ¿Nativo en Canton ya en vivo? No he encontrado ningún comunicado de lanzamiento (búsqueda 9-dic); un agregador (futureoffinance.biz, titular «JPMorgan issues JPMD on Canton Network») sugiere emisión pero no pude abrirlo: [VERIFICAR]. Lo anunciado no está confirmado como cumplido; queda el cierre del año.
- 30-jun-2026: Kinexys dice haber procesado >4 billones $ (voz v043).

CASO ALCISTA (conjunto): DTCC cumplió el calendario, tiene 100+ miembros en el grupo de trabajo y casos de uso con colateral y repo; Swift y JPM ya están en producción parcial; multichain real (Besu, Canton, Solana prevista).
CASO BAJISTA: producción = lista cerrada, voluntaria, 3 años de relevo regulatorio; las redes públicas llegan en 2027; sin cifras de volumen tokenizado de DTS; nada de lo anterior obliga a un token cripto concreto; cuentas de «bancos» e hitos son autodeclaraciones.

## 3. Cboe–Ondo, Nasdaq y acciones tokenizadas

Cboe–Ondo (9-dic-2026, HOY)
- Memorando (MOU) para «evaluar y explorar»: (1) acceso global a ETF y acciones cotizadas en Cboe como instrumentos tokenizados en la plataforma de Ondo para inversores elegibles fuera de EE. UU., con emisores de ETF; (2) estudiar un mercado onshore de acciones tokenizadas «dentro del marco regulatorio actual»; (3) uso de datos e índices de Cboe (licencia aparte); (4) derivados de Cboe para gestión de riesgo. Todo sujeto a acuerdos definitivos, aprobaciones regulatorias y estándares de admisión de Cboe. Citas: Iouri Saroukhanov y Heidi Fischer (Cboe), Matthieu de Vergnes (Ondo). [P] https://www.prnewswire.com/news-releases/cboe-and-ondo-finance-to-explore-expanding-global-access-to-tokenized-securities-302961674.html (el texto exacto es de PR Newswire; no encontré copia en cboe.com).
- Matiz: la nota no usa «no vinculante» ni «vinculante»; varios medios sí dicen «non-binding» [S]. Redacción llena de «explore», «may», «potential». Voz relacionada v495 (Cointelegraph, S).
- Contexto Ondo: 2-jul-2026 tokeniza IVV (BlackRock) y Micron con Oasis Pro TA (agente de transferencias registrado en SEC) manteniendo las acciones subyacentes en custodia convencional [S: https://www.theblock.co/news/markets/2026-07-02-ondo-tokenizes-blackrocks-ivv-etf-and-micron-stock-under-us-custodial-model-407031]. Cifra «>1.000 M$ y >430 acciones/ETF» en Global Markets fuera de EE. UU.: dato de Ondo [S, autodeclarado].
- Caso alcista: bolsa regulada con 9,9 % de la renta variable de EE. UU. y ~50 % de nuevos ETP (cifras de Cboe, [P] autodeclaradas) se interesa. Caso bajista: es un memorando; sin fecha, producto ni aprobación; el tramo «EE. UU.» es solo estudio y depende de la SEC; Ondo y Cboe tienen incentivo de comunicación. [ESPECULACIÓN] cualquier lectura de precio de ONDO.

SEC y Nasdaq
- 18-mar-2026: la SEC aprueba SR-NASDAQ-2025-072 (Release 34-105047) para negociar valores en forma tokenizada en Nasdaq durante el piloto de DTC (misma orden de libro, misma prioridad que el equivalente tradicional; elección por marca de tokenización en la orden; si no se puede tokenizar liquida en forma tradicional). Nasdaq avisará con una Equity Trader Alert ≥30 días naturales antes de empezar. [P] https://www.sec.gov/files/rules/sro/nasdaq/2026/34-105047.pdf (texto leído en local; el PDF decía además que la efectividad depende de que DTC tenga la infraestructura lista).
- ¿Cuándo empieza? No he encontrado ninguna alerta ni fecha de inicio de negociación tokenizada en Nasdaq (búsqueda en nasdaqtrader.com sin resultado; las alertas de 2026 que salen no son de tokenización). Dado que DTS se lanzó el 28-oct, la alerta de 30 días podría existir: [VERIFICAR] en nasdaqtrader.com/TraderNews. Lo anunciado en el expediente («2S-2026») se cumple en la parte de DTC, no demostrado en la de Nasdaq.
- 17-sep-2026: «exención de innovación» de la SEC (5 años) para negociar acciones NMS tokenizadas en AMM permisionados (Tokenized Securities Venues): nivel 1 hasta 75 símbolos y 0,25 % del volumen medio diario previo; nivel 2 hasta 250 y 2,5 %; aviso de 30 días; el emisor puede objetar si el token lo crea un tercero; contratos auditables en cadena pública [P: https://www.sec.gov/newsroom/press-releases/2026-90-sec-issues-innovation-exemption-facilitate-trading-tokenized-nms-stock-request-comment (resultado del buscador, no abierto) y resumen de Skadden https://www.skadden.com/insights/publications/2026/09/sec-innovation-exemption-establishes [S]]. Atkins: es un puente hacia reglas permanentes. Voz v021 ya existe.
- Otros: 24X National Exchange y NYSE Texas han presentado propuestas similares ligadas al piloto de DTC [S, buscador]. Que haya más sedes es señal de competencia, no de volumen.
- Caso alcista: marco completo (NAL + regla de bolsa + exención). Caso bajista: topes de símbolos y volumen muy bajos, acceso permisionado, el emisor puede vetar; sin datos de uso.

## 4. DeFi: Compound y Blend (Stellar)

INCIDENTES (HECHOS)
- 22-feb-2026: explotación del pool de YieldBlox DAO en Blend V2: ~10,2 M$ (XLM y USDC) manipulando un precio de USTRY (activo tokenizado del Tesoro, muy poco líquido) en el DEX de Stellar y el oráculo Reflector (VWAP de 300 s); la comprobación de desviación de Blend comparaba con la ventana anterior. Los validadores Tier-1 rechazaron las transacciones de las direcciones del atacante: ~48 M XLM (~7,3 M$) quedaron congelados. [S; la única fuente primaria es la del propio Blockaid, interesada: https://blockaid.io/blog/73-quarantined-how-blockaid-and-stellar-validators-contained-a-10m-price-manipulation-attack (publicada 20-may-2026)]. Otras fuentes: BlockSec, Halborn, Rekt, Bankless [S, solo en lista de buscador].
- ~22-27-ago-2026: error de intercambio USDC-USDC en el pool Comet AMM BLND-USDC (respalda Blend): ~717.000 $; el backstop de Blend se pausó. [S único: CoinTurk, 28-ago (fecha de página contradictoria), edgeX y DailyCoin; NO hay informe técnico de Script3/Blend encontrado: https://en.coin-turk.com/stellar-defi-tvl-plunges-60yuzde-after-717k-blend-exploit-xlm-holds-0-18/].
- Hacks recientes de dic-2026 (no Compound ni Blend): ApeChain 2-dic (~9,9 M$), Hydration 3-dic (~2,2 M$), POTS Money 29-nov (~5,7 M$) [S: changenow.io/blog/crypto-hacks-december y listado DefiLlama]. Cifras preliminares. Ninguna afecta a Stellar, Blend ni Compound.
- A 9-dic NO encuentro ningún incidente de dic-2026 en Compound ni en Blend [P-negativo parcial: DefiLlama sin marca de hack en esas fechas, pero sin consultar la página /hacks].

DISCREPANCIAS DE TVL (datos de la API pública de DefiLlama, consultada hoy: https://api.llama.fi/protocol/blend, /compound-v3, /v2/historicalChainTvl/Stellar) [S, agregador]
- CoinTurk (28-ago) afirma que el TVL de Blend cayó de >150 M$ a «casi cero» y el de DeFi de Stellar de ~270 M$ (22-ago) a ~98 M$ (27-ago). DefiLlama dice otra cosa: Blend 171,5 M$ (22-ago) → 155,4 M$ (27-ago) → máximo 173,2 M$ (1-oct) → 106,7 M$ (9-dic); Stellar (cadena) 264,9 M$ (22-ago) → 249,0 M$ (27-ago) → 272,8 M$ (1-oct) → 191,5 M$ (9-dic). La caída del ~60 % NO aparece en DefiLlama; la nota de CoinTurk parece errónea o mide otra cosa (p. ej. solo el pool Comet/backstop). [VERIFICAR] qué métrica usó.
- Caída reciente real según DefiLlama: Blend 114,7 M$ (10-nov) → 106,7 M$ (9-dic); Compound V3 1.219 M$ (10-nov) → 953,7 M$ (9-dic), con máximo 2.561 M$ (14-ago-2025); Compound V2 64,9 M$. Hallmark de DefiLlama en Compound V3: «liquidaciones de colateral subieron durante la caída del mercado cripto» (~1-dic). Es TVL en USD: se mueve con el precio de los colaterales, no implica hack ni fuga neta.
- Compound: «TVL 1.200 M$» de TechFlow (pico 12.000 M$ en 2021) coincide aproximadamente con V3 en nov; hoy ~954 M$ V3 + 65 M$ V2. Morpho >10.000 M$ habría superado a Compound (jun-2026, [S] sin abrir). Gobernanza: ago-2026, DAO aprueba 52 M$ y nuevo equipo para giro institucional [S: dealroom.co]; V2 deprecado (dic-2025). Ninguna incidencia de seguridad encontrada.

CASO ALCISTA: Blend recuperó y superó el nivel previo (máx. 173 M$ el 1-oct); los validadores pudieron congelar fondos; el exploit de ago fue pequeño (0,7 M$).
CASO BAJISTA: dos incidentes en 2026 en el mismo ecosistema (un oráculo con activos ilíquidos, ~10 M$) y sin post-mortem público del segundo; el TVL de Blend baja ~38 % desde el máximo; la congelación por validadores es una medida de gobernanza que choca con la idea de «sin permiso» [ESPECULACIÓN sobre cómo lo valora cada usuario].
SESGOS: Blockaid vende seguridad; CoinTurk y similares son agregadores de precio con muchos errores internos (propia página: «3 meses atrás» vs. fecha 28-ago; RWA «>3.000 M$» vs. «4.300 M$»).

## Calendario y vigilancia
- 31-dic-2026: «al menos 19 bancos» en el libro mayor de Swift; fin de 4T para Collateral AppChain (DTCC) y para las fases 2026 de JPMD en Canton.
- 1S-2027: DTC–Stellar (v001); 2S-2027: DTC–Solana (nota 12-nov). Sibos 2027 (Singapur, 20-23-sep-2027).
- Alertas de Nasdaq (nasdaqtrader.com/TraderNews): buscar «tokenized» en dic-2026; 30 días de preaviso.
- SEC: notice-and-comment de la exención de innovación (Atkins pide reglas permanentes en los «próximos meses» [P]).

## Resumen de lo no concluyente
No confirmado: Collateral AppChain en producción; JPMD nativo en Canton; estado real de «19 bancos»; fecha del primer trade tokenizado en Nasdaq; cobertura de Swift sobre Chainlink; qué métrica usó CoinTurk para «Blend a cero». Todo con swift.com bloqueado (403).
