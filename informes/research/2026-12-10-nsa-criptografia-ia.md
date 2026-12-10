# NSA: criptografía e IA, qué vigilar (10-dic-2026)
[P] primaria leída hoy · [S] prensa o resumen de buscador · [VERIFICAR] · [ESPECULACIÓN]. Sin recomendaciones de inversión. Sesgo propio: lo redacta Claude, de Anthropic, que es parte del asunto.
**Corrige el informe del 9-dic (§2):** la urgencia ya no es solo cuántica; desde el 2-dic hay hallazgos hechos con IA sobre criptografía clásica, sin detalle público.

## HECHOS: criptografía
- 2-dic [P]: ONCD, NSA y CISA: la IA de empresas de EE. UU. afecta a parte de la criptografía en uso; «no immediate and widespread threat»; no nombran algoritmos. https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- 2-dic [S]: aviso NSA PP-26-4956 (fechado 1-dic): acelerar ya la migración en sistemas de seguridad nacional; en el inventario marca las curvas distintas de P-384/P-521. Coincide con su lista de siempre: no prueba por sí solo una rotura. nsa.gov y el PDF dan 403. https://pqc-security.org/articles/nsa-december-2026-post-quantum-advisory-elliptic-curves
- 3-dic [P]: NIST mantiene la confianza en sus estándares poscuánticos y anuncia que publicará «pronto» un calendario de retirada más agresivo. https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security
- Oct-2026 [P]: NIST IR 8547 final: ECDSA y EdDSA obsoletos tras 2030 y no permitidos tras 2035 (cierra el [VERIFICAR] del 9-dic). EO 14412 + OMB M-26-15: sistemas federales críticos, claves a 31-dic-2030 y firmas a 31-dic-2031. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- CNSA 2.0 (solo sistemas de seguridad nacional) [S]: compras nuevas conformes desde 1-ene-2027, retirada de lo no compatible a 31-dic-2030, obligatorio a 31-dic-2031. FAQ oficial: 403; versión vigente (2.1 o 2.2) [VERIFICAR]. https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF
- 3-dic [P]: Mozilla entiende que hay un «substantial advance» en criptoanálisis clásico de al menos un sistema de clave pública muy usado; no dice cuál. https://blog.mozilla.org/en/mozilla/post-quantum-transition/

## HECHOS e informaciones: IA y la «pausa»
- 5-dic [P]: Anthropic y OpenAI: modelos no publicados hallaron debilidades matemáticas; no afectan a los estándares poscuánticos; no publicarán métodos. El comunicado NO menciona pausa ni petición de la NSA y defiende que frenar la investigación legítima no frena a adversarios. https://www.anthropic.com/news/joint-statement-cryptography
- 8-dic [P]: la política de uso de Anthropic prohíbe usar Claude para crear métodos nuevos o mejorados de romper criptografía muy usada. https://www.anthropic.com/legal/aup
- Origen [S]: The Information (30-nov, pausa de OpenAI); NYT y FT (≈3-dic, pausa pedida por la NSA). No leídos en origen. 6-dic, Reuters (2 fuentes anónimas): la NSA estudia habilitaciones de seguridad, limitar usuarios comerciales y ver antes los hallazgos; Google parado desde noviembre, Anthropic desde octubre. No sabe si será norma, con qué base ni quién la aplicaría. https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html
- 8-dic [S]: portavoz NSA: «not slowing down advances in technology, contrary to reports». No dice si pidió la pausa. Un agregador atribuye al FT un desmentido de la petición [VERIFICAR]. https://thenextweb.com/news/nsa-ai-labs-foreign-spies-actively-targeting-denies-slowdown
- Estado: pausa **no confirmada oficialmente ni desmentida de forma expresa**; Google sin confirmación. No he encontrado norma, texto en Federal Register ni pronunciamiento del Congreso.
- 7-dic [S]: NYT: el ataque sería contra curva elíptica; sus fuentes discrepan (amenaza práctica sin cuántica vs. solo una variante débil). https://www.theblock.co/news/web3/2026-12-08-anthropic-openai-weakness-elliptic-curve-cryptography-nyt-451185
- AI Security Center: no he encontrado guía suya de oct-dic 2026; la última localizada es sobre Model Context Protocol (20-may) [S]. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4496698/nsa-releases-security-design-considerations-for-ai-driven-automation-leveraging/

## Blockchains
- HECHO: Bitcoin, Ethereum y XRPL usan secp256k1 (XRPL admite también Ed25519); Stellar usa Ed25519. Ningún texto oficial leído nombra secp256k1 ni declara rota ninguna firma. Los plazos de NSA/NIST no obligan a las cadenas.
- Stellar [P, sin fecha visible]: firmantes poscuánticos en cuentas clásicas en T1-2027; preparada en T2-2027 para retirar Ed25519, con decisión comunitaria. https://stellar.org/blog/foundation-news/stellars-quantum-preparedness-update
- Ripple 4-dic [S]: adelanta el objetivo de 2028 a 2027; sin clave poscuántica en mainnet. https://www.theblock.co/news/ecosystems/2026-12-04-ripple-ceo-says-firm-moving-faster-to-make-xrp-quantum-safe-as-crypto-scrambles-to-upgrade-security-450165
- [ESPECULACIÓN]: un ataque general a curvas de 256 bits alcanzaría a secp256k1 y Ed25519 (algún criptógrafo lo deduce de las omisiones de la NSA); sin dato público que lo pruebe. Más expuestas serían las direcciones con clave pública visible.

## OPINIONES, a favor / en contra, sesgos
- Opiniones [S]: C. Soghoian: no se puede monopolizar las matemáticas y la NSA tiene interés en explotar fallos (Reuters/CNBC, 6-dic). V. Buterin: critica decidir en «redes de susurros» (The Block, 6-dic).
- A favor de restringir: tiempo para parchear antes de publicar. En contra: otros países seguirán, los defensores trabajan a ciegas y la base legal es desconocida.
- Para cadenas, a favor: algoritmos estándar y hojas de ruta en marcha. En contra: gobernanza lenta, firmas mucho más grandes, cuentas inactivas.
- Sesgos: NSA protege secretos y espía; los laboratorios exhiben capacidad y piden reglas que les afectan; vendedores de poscuántica ganan con la alarma; medios cripto dependen del mercado; Reuters/NYT usan anónimos.

## Vigilar
Calendario nuevo de NIST · norma, orden o texto del Congreso sobre criptoanálisis con IA · NSA confirmando o negando la pausa · qué algoritmo es (publicación técnica) · propuestas de Bitcoin antes de fin de enero-2027 [S] · enmienda de XRPL y protocolo de Stellar (2027) · FAQ CNSA 2.0 (pendiente de leer en origen).
Accesos fallidos, no evadidos: nsa.gov (403), media.defense.gov (403, FAQ y aviso), thehackernews.com (403).
