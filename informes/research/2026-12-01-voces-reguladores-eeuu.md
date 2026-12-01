# Voces de reguladores y Congreso de EE. UU. sobre cripto (24-nov a 1-dic-2026)

Fecha de la búsqueda: 2026-12-01. Sin recomendaciones. HECHOS separados de opiniones.

## Resumen
- La ventana fue muy tranquila en fuentes primarias. Lo único nuevo y oficial sobre cripto es el aviso de personal de la CFTC (23-nov, un día antes de la ventana) y la convocatoria del Comité Asesor de Inversores de la SEC (25-nov) con un panel de acciones tokenizadas.
- SEC: la página oficial Crypto@SEC no muestra nada posterior al 1-oct-2026. Notas de prensa 24-nov a 1-dic: solo la 2026-118 (25-nov), sobre el comité asesor. No hay declaraciones nuevas de Atkins, Uyeda ni Peirce (Peirce salió el 1-oct según el listado oficial) en la ventana.
- FDIC (24-30 nov): seis notas, ninguna sobre cripto por su título (limitación: solo leí títulos). Casa Blanca (briefings): nada de cripto en la ventana. Tesoro: solo el resumen de la reunión Bessent-Healey (30-nov); sin cripto en el título.
- Cámara (Servicios Financieros): audiencias del 1-dic («Oversight of Prudential Regulators») y 2-dic («The Future of Financial Services»); los títulos no mencionan cripto.
- No pude leer banking.senate.gov (403, no evadido), agriculture.senate.gov (403) ni occ.gov (404). Las cartas de Warren/Van Hollen (24-nov), Bowman (25-nov) y las nominaciones del 12-nov ya están en voces.json y no se repiten. El estado del CLARITY (cierre fallido 49-50 el 15-sep) y la reserva de bitcoin (comité de la Cámara, 28-21 el 16-sep según prensa) no cambian en esta ventana: no encontré acto nuevo.
- Dedupe: el aviso CFTC 9331-26 ya aparece en v271 como afirmación del canal Despeja La X (fuente CFTC leída); aquí se propone la entrada primaria, con matiz de lo que sí dice el texto.

## Lo no contrastado
- [VERIFICAR] Texto completo de la Staff Letter 26-31 (PDF; el lector devolvió binario). Los datos salen de la nota 9331-26.
- [VERIFICAR] Estado de la norma final de FinCEN/OFAC sobre PBSI (propuesta del 8-abr-2026); no encontré versión final.
- [VERIFICAR] Regla final de la OCC (21-oct-2026, vigente 18-ene-2027): solo por prensa (The Block, Decrypt), no leí occ.gov; no entra en el JSON.

## Fuentes leídas
1. CFTC, nota 9331-26 (23-nov-2026): https://www.cftc.gov/PressRoom/PressReleases/9331-26
2. SEC, nota 2026-118 (25-nov-2026): https://www.sec.gov/newsroom/press-releases/2026-118-sec-investor-advisory-committee-host-dec-3-virtual-meeting
3. House Financial Services, calendario de diciembre (aviso del 18-nov): https://financialservices.house.gov/news/documentsingle.aspx?DocumentID=411255
4. SEC Crypto Newsroom (listado): https://www.sec.gov/about/crypto-task-force/crypto-newsroom
5. FDIC, listado de notas: https://www.fdic.gov/news/press-releases
6. FinCEN/OFAC, propuesta GENIUS AML (8-abr-2026): https://www.fincen.gov/news/news-releases/treasury-proposes-rule-implement-genius-acts-requirements-counter-illicit
7. Tesoro, listado de notas: https://home.treasury.gov/news/press-releases

```json
[
  {
    "tipo": "dato",
    "quien": "CFTC (Divisiones de Supervisión de Mercados y de Compensación y Riesgo), aviso de personal 9331-26 / Letter 26-31",
    "cuando": "2026-11-23",
    "texto": "El personal de la CFTC explica que las SEF, DCM y DCO pueden usar ciertos criptoactivos para cubrir el requisito de recursos financieros (12 meses de costes operativos, reglas 37.1301, 38.1101(a) y 39.11(a)(2)), aplicando recortes de valor (haircuts). Cita bitcoin, ether y stablecoins de pago. No cuentan como efectivo ni como valores muy líquidos, así que no sirven para el requisito de liquidez.",
    "nivel": "P",
    "capas": ["regulacion", "mercado"],
    "redes": ["BTC", "ETH"],
    "tokens": ["BTC", "ETH", "stablecoins"],
    "fuente_n": "CFTC, nota 9331-26 (23-nov-2026), leída en cftc.gov",
    "fuente_url": "https://www.cftc.gov/PressRoom/PressReleases/9331-26",
    "nota": "Aviso de personal: no es norma, no es no-action y no refleja necesariamente a la Comisión. Matiz frente a v271 (canal): la nota nombra bitcoin, ether y stablecoins; no consta que diga «incluyendo» ni que otros activos queden abiertos, ni que haya que pedir permiso (no leí la carta completa). Ya relacionado con v271; no duplicar como nueva voz.",
    "proxima_cita": "Sin fecha; revisar el texto de la Letter 26-31"
  },
  {
    "tipo": "vigilar",
    "quien": "SEC, Comité Asesor de Inversores (nota 2026-118)",
    "cuando": "2026-11-25",
    "texto": "El comité se reúne el 3-dic-2026 (9:30 ET, virtual) con un panel titulado «Tokenizing U.S. Public Company Shares: The SEC's Innovation Exemption». También tratará la propuesta de derogar la regla trade-through y un estudio sobre mercados privados.",
    "nivel": "P",
    "capas": ["regulacion", "tokenizacion"],
    "redes": [],
    "tokens": [],
    "fuente_n": "SEC, nota de prensa 2026-118 (25-nov-2026)",
    "fuente_url": "https://www.sec.gov/newsroom/press-releases/2026-118-sec-investor-advisory-committee-host-dec-3-virtual-meeting",
    "nota": "Se refiere a la exención de innovación del 17-sep-2026 (acciones NMS tokenizadas). El comité asesora; no decide. Los paneles no son posición de la Comisión. No leí el orden del día completo.",
    "proxima_cita": "2026-12-03: reunión del comité y posibles recomendaciones"
  },
  {
    "tipo": "vigilar",
    "quien": "Comité de Servicios Financieros de la Cámara (presidente French Hill)",
    "cuando": "2026-11-18",
    "texto": "Calendario de diciembre: audiencia del pleno del comité el 1-dic («Oversight of Prudential Regulators») y el 2-dic («The Future of Financial Services: Opportunities, Challenges, and the Path Forward»), ambas a las 10:00 ET en 2128 Rayburn.",
    "nivel": "P",
    "capas": ["regulacion", "congreso"],
    "redes": [],
    "tokens": [],
    "fuente_n": "House Financial Services, aviso de audiencias de diciembre (18-nov-2026)",
    "fuente_url": "https://financialservices.house.gov/news/documentsingle.aspx?DocumentID=411255",
    "nota": "Los títulos no mencionan cripto; no consta si saldrá GENIUS, CLARITY o tokenización. Tras la audiencia del 1-dic conviene mirar el vídeo o las transcripciones de Hill, Waters y los reguladores prudenciales (Fed, FDIC, OCC).",
    "proxima_cita": "2026-12-01 y 2026-12-02: audiencias"
  },
  {
    "tipo": "dato",
    "quien": "SEC, Crypto Task Force (Crypto Newsroom)",
    "cuando": "2026-12-01",
    "texto": "El listado oficial Crypto@SEC no muestra ninguna declaración nueva después del 1-oct-2026 (propuesta de custodia de criptoactivos, salida de Peirce, declaraciones de Atkins, Uyeda y Peirce). Entre el 24-nov y el 1-dic la única nota de prensa de la SEC es la 2026-118, sobre el comité asesor.",
    "nivel": "P",
    "capas": ["regulacion"],
    "redes": [],
    "tokens": [],
    "fuente_n": "SEC, Crypto Newsroom y listado de notas (consultados el 1-dic-2026)",
    "fuente_url": "https://www.sec.gov/about/crypto-task-force/crypto-newsroom",
    "nota": "Ausencia de novedades según la página en esa fecha; la web puede ir con retraso. Último hito conocido: custodia de criptoactivos propuesta el 1-oct. La nota 2026-115 (19-nov, plataformas falsas de trading cripto, 37 M$) queda fuera de la ventana.",
    "proxima_cita": "Revisar tras la reunión del 3-dic"
  },
  {
    "tipo": "dato",
    "quien": "FDIC, notas de prensa",
    "cuando": "2026-11-30",
    "texto": "Entre el 24-nov y el 30-nov el FDIC publicó seis notas (resultados del 3T, cita con CSBS el 24-nov, aviso sobre exámenes de TI, acciones de ejecución, calendario CRA); por su título, ninguna trata de stablecoins, GENIUS ni depósitos tokenizados.",
    "nivel": "D",
    "capas": ["regulacion", "banca"],
    "redes": [],
    "tokens": ["stablecoins"],
    "fuente_n": "FDIC, listado de notas de prensa (consultado el 1-dic-2026)",
    "fuente_url": "https://www.fdic.gov/news/press-releases",
    "nota": "Limitación: solo leí títulos, no los textos. No hay regla final del FDIC para GENIUS hallada; el plazo de 18-ene-2027 sigue vigente.",
    "proxima_cita": "2027-01-18: plazo legal GENIUS (permitted payment stablecoin issuers)"
  },
  {
    "tipo": "vigilar",
    "quien": "FinCEN y OFAC (Tesoro), propuesta de normas AML y sanciones para emisores de stablecoins (GENIUS)",
    "cuando": "2026-04-08",
    "texto": "Propuesta conjunta para que los emisores permitidos de stablecoins de pago adopten programas AML y de sanciones como entidades financieras. Frases del texto: «fit for purpose, assist law enforcement, and minimize unnecessary burden».",
    "nivel": "P",
    "capas": ["regulacion", "stablecoins"],
    "redes": [],
    "tokens": ["stablecoins"],
    "fuente_n": "FinCEN, nota sobre la propuesta (8-abr-2026)",
    "fuente_url": "https://www.fincen.gov/news/news-releases/treasury-proposes-rule-implement-genius-acts-requirements-counter-illicit",
    "nota": "[VERIFICAR] No encontré versión final ni plazo de comentarios en la nota. En la ventana 24-nov a 1-dic el Tesoro solo publicó el resumen de la reunión Bessent-Healey (30-nov, título sin cripto). Contexto, no novedad.",
    "proxima_cita": "Antes del 2027-01-18: posible norma final"
  }
]
```
