# Corredores de pago y proyectos de bancos centrales: ampliación (7-dic-2026)

Pregunta de Joel: ¿hay que seguir los corredores de pago (Agorá, DTCC, Swift, Singapur, zona euro) para ver qué monedas y redes ganan peso, y qué vínculos hay con XRPL? Búsqueda web del 7-dic-2026 + lectura directa de dtcc.com y bis.org (vía lector, resumen). Marcas: [P] primaria, [S] secundaria, [VERIFICAR].

## Corrección a una afirmación previa
Dije que Agorá no tenía vínculo con XRP porque «no hay evidencia». Era una búsqueda corta. Con más búsqueda: SBI Holdings (socio de Ripple) dice participar en Agorá [S]; el BIS probó datos oficiales en XRPL (doc. de trabajo 2-sep-2026, DevNet) [S]; Ripple entró en un grupo de trabajo del CPMI (22-abr-2026) [S]; Ripple está en BLOOM (Singapur) [S]. Sigue sin haber evidencia de que Agorá, Pontes, Swift o DTCC liquiden en XRPL o con XRP.

## Hechos por proyecto
- **Agorá [P, bis.org leído]:** prueba con valor real jul-2026, 28 entidades (lista 27), 17 escenarios, 30 operaciones, ~CHF 800.000, ~80 s, 6 divisas (CHF, EUR, GBP, JPY, KRW, USD), mensajes ISO 20022, SIX operador, Kaleido tecnología. Bancos centrales en la prueba: Inglaterra, Francia, Japón, Corea, Suiza. Sin red pública nombrada. La página lleva fecha de 27-may pero describe julio [VERIFICAR].
- **Pontes (BCE) [P]:** en vivo 21-sep-2026 con 13 entidades (ABANCA, Cecabank, Santander, BayernLB, DZ Bank, BEI, KfW, SocGen…) + Bundesbank y 4 operadores DLT; Appia: modelo de referencia en 2028. Resumen del lector, no texto literal.
- **DTCC [P]:** servicio en vivo 28-oct-2026 en Canton y Besu; Stellar 1S-2027 (comunicado DTCC-SDF 27-may-2026); frase «integrar múltiples redes L1 y L2» sin lista. Solana 2S-2027 [S]. XRPL: no figura.
- **Swift [S]:** 17 bancos, pruebas reales en sept-2026; no nombra cadena; nota oficial da 403.
- **Singapur [S/P]:** BLOOM suma Malasia y Tailandia (23-oct-2026); Ripple, Visa y Mastercard dentro; sin activo común. Ubin+ y Guardian: MAS liquida letras tokenizadas con wCBDC.
- **Ripple fuera de la banca central [S]:** CSD BR (Brasil), Aviva (fondo tokenizado en XRPL, 29-jul-2026); compras Hidden Road, GTreasury, Rail, Palisade; Garlinghouse frena nuevas compras en 2026.

## Lectura (caso alcista / bajista para XRPL) [ESPECULACIÓN]
- Alcista: hay contactos reales de Ripple con reguladores y bancos centrales (BLOOM, BIS, CPMI) y activos en XRPL (fondos, registros).
- Bajista: los proyectos mayoristas grandes liquidan con reservas y depósitos tokenizados en redes privadas o de consorcio; las redes públicas que DTCC nombra son Stellar y Solana. Estar presente en un foro no es ser el riel.
- Sesgo: casi todo lo de XRPL viene de prensa cripto y de la propia Ripple.

## Pendiente [VERIFICAR]
Swift (nota oficial y cadena), hub de DTCC (lista de redes), Banxico/Fed NY en Agorá, notas de MAS/BNM/BoT, documento BIS-XRPL, fuentes primarias de CSD BR y Aviva, Hong Kong Ensemble.

## Anexo (7-dic-2026): preguntas de Joel sobre estrategia, Solana y el «14 %»
- **XRPL ↔ Solana [S, una oficial]:** Wormhole conecta XRPL con Solana, Ethereum y otras (anuncio de Ripple, jun-2025, ripple.com [P]); Axelar integró Solana el 3-jun-2026 y SOL ya cotiza en el DEX de XRPL (ago-2026) [S]; XRP envuelto en Solana vía Hex Trust (abr-2026, CoinDesk) [S]. Son puentes con tokens envueltos: el XRP nativo sigue en XRPL. Riesgo: emisor falso del SOL envuelto; verificar el emisor «Axelar Bridge». Otras fuentes citan LayerZero para el wXRP de Solana [VERIFICAR].
- **Coste legal de Ripple [S]:** Garlinghouse habla de unos 150 M$ en ~4 años de defensa y de que se planteó disolver la empresa; caso cerrado en ago-2025 con la multa de 125 M$ en pie (prensa cripto sobre un acto de la Univ. de Kansas, jul-2026) [VERIFICAR con fuente primaria].
- **Traslado a Singapur [VERIFICAR]:** no hallé fuente que lo confirme en esta búsqueda; no darlo por hecho.
- **«14 % de Swift» [ESPECULACIÓN con conflicto de interés]:** Garlinghouse, XRP APEX (Singapur), 11-jun-2025: XRP podría llevar ~14 % del volumen de Swift en 5 años, razonando sobre la parte de liquidez, no la de mensajería. Es un objetivo del CEO de la empresa, no una medición; las cifras en dólares varían mucho según el volumen de Swift que se tome (21 billones o 175 billones al año).
- **¿Se «oculta» un token detrás de la empresa o del estándar? [ESPECULACIÓN, no dato]:** los reguladores y las infraestructuras (DTCC, Swift, BIS) tienen incentivos para no nombrar un token (neutralidad, riesgo legal de valores, dependencia de un emisor): DTCC dice «múltiples redes L1 y L2» y solo nombra Stellar y, según prensa, Solana. Eso es compatible con «hay un token no nombrado» y también con «no está»: la ausencia de nombre no prueba ninguna de las dos. Pruebas que sí discriminan: listas oficiales de redes, flujos en cadena (RLUSD, ODL, activos tokenizados en XRPL), documentos regulatorios.
