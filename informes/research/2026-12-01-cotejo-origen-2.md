# Cotejo en origen (2) - voces v021, v056, v067, v086, v241, v242, v244 (1-dic-2026)

Método: lectura de la URL citada con WebFetch y, donde faltaba el texto, búsqueda web. Ninguna fuente bloqueó (sin 403/CAPTCHA). No se ha podido abrir ninguna fuente primaria (sec.gov, transcripción de CBS, Xinhua, Kremlin, RTL, X de Teng): todas las comprobaciones son de prensa. Sin recomendaciones de compra/venta.

## v021 - SEC (Atkins), exención de innovación de 5 años
- Coincide: sí. Crypto Briefing (18-sep-2026): exención anunciada el 17-sep-2026, programa de cinco años; Axios y The Block (17-sep-2026) y Stocktwits lo confirman (orden de 5 años, entra en vigor de inmediato, comentarios públicos y rulemaking posterior).
- Matiz: la fuente citada no recoge cita directa de Atkins, solo paráfrasis. Es una exención temporal en entorno "permisionado" (sedes de valores tokenizados), no vía libre general; el emisor puede oponerse; excluye sintéticos.
- Fecha: 2026-09-17. Nivel real: D (Crypto Briefing + Axios/The Block; texto de la orden en sec.gov no leído).
- Cumplimiento a 1-dic: cumplido (orden emitida y vigente). Pendiente: rulemaking permanente (no localizado en noviembre).

## v056 - Richard Teng (Binance)
- Coincide en lo esencial. La URL citada (CNBC, 29-30-oct) NO contiene palabras de Teng: da impacto ~6.300 M$, ~3.000 M$ congelados (parte de Binance) y que Binance cubrirá todas las pérdidas (TRM: ~6.360 M$, 10 cadenas). La declaración de Teng de que el ataque fue "más complejo" que los permisos de un ingeniero aparece en prensa secundaria (agregadores, BeInCrypto y Mitrade, ~4-nov-2026), no en CNBC.
- Fecha: la cifra/promesa es del 29-30-oct; la frase sobre "más complejo" parece posterior (~3-4-nov). Corregir "cuando" o separar.
- Nivel real: S (CNBC para cifras; la cita de Teng solo secundaria).
- Cumplimiento: en_plazo. Reportes (Decrypt, CryptoBriefing, ~1 semana después) dicen que Binance repuso el 95% (otro, 98%) con SAFU y fondos propios, reserva de 6.340 M$; autodeclarado, sin auditoría independiente. Post-mortem técnico prometido: pendiente [VERIFICAR].

## v067 - Jonathan Levin (Chainalysis)
- Coincide: sí. Cointelegraph (30-oct-2026): "Binance hack for $6.4B was likely done by DPRK group TraderTraitor due to links to previous hack". Es evaluación ("likely"), no certeza.
- Fecha: 2026-10-30 (no solo "2026-10"). Nivel: S (una fuente de prensa; Chainalysis primaria no leída; interés comercial). Cifra algo distinta de Binance (6.300) y TRM (6.360). Una fuente adicional (Edgex/Diario Bitcoin) menciona que el FBI atribuye a Corea del Norte, no verificado.
- Cumplimiento: sin_plazo.

## v086 - Trump en 60 Minutes (CBS)
- Coincide en parte. The Block (9-nov-2026): Trump dice que no sabe "nada" de WLF, que lo llevan sus hijos, "How do you divest from cash?"; entrevista con Ross Douthat emitida el domingo (8-nov). La frase "está lo cripto, y antes estuvo el petróleo" NO aparece en The Block; titular de IBTimes ("Every President Has Had This Problem") apoya "todos los presidentes", no el petróleo. Fecha de grabación 6-nov: no verificada. Transcripción de CBS no localizada.
- Nivel real: D para "no sé nada / sus hijos" (The Block + IBTimes); S para la frase del petróleo (solo vídeo/Despeja La X).
- Cumplimiento: sin_plazo.

## v241 - Xi, apertura en Shenzhen
- Coincide. Euronews (19-nov-2026): Xinhua publicó que las armas nucleares deben "prohibirse por completo y destruirse a fondo" y que una guerra nuclear "no se puede ganar y nunca debe librarse". "Mentalidad de Guerra Fría": Euronews lo atribuye a sus palabras conjuntas previas a la cumbre, sin cita literal.
- Nivel real: S (Euronews citando Xinhua, agencia de parte; Al Jazeera no leída). Fecha 2026-11-19. Sin_plazo.

## v242 - Putin, rueda de prensa
- Coincide con matiz. Euronews: Kiev y Europa aún no están listas para los compromisos; reunión en "atmósfera completamente abierta" y "muy útil", "capítulo importante en la historia de la diplomacia". La palabra "franca" no está literal (es "abierta"). Putin es parte interesada.
- Nivel S (Euronews; Kremlin no leído). Fecha 2026-11-19. Sin_plazo.

## v244 - Jean-Noël Barrot
- Coincide. Euronews: "estos tres líderes discrepan fundamentalmente en todo, así que no pueden acordar nada"; a RTL, las tres mayores potencias son EE. UU., China y la UE. Entrevista original de RTL no abierta.
- Nivel S (Euronews citando RTL). Fecha 2026-11-19. Opinión de ministro, no hecho. Sin_plazo.

## Resumen de cambios sugeridos
v021 de S a D; v067 fecha 2026-10-30; v056 separar fecha de la frase; v086 anotar que la frase del petróleo sigue sin texto escrito; v241/v242/v244 mantener S (el D actual no se sostiene: solo se ha leído Euronews).

```json
[
  {"id":"v021","conf_propuesta":"confirmada","nivel":"D","aplicacion":"cumplido","nota_verificacion":"[origen: parcial 1-dic] Crypto Briefing 18-sep, Axios y The Block 17-sep-2026 confirman exención de 5 años (orden 17-sep, vigente; rulemaking permanente pendiente). Sin cita directa de Atkins; texto de la orden en sec.gov no leído.","fuente_url":"https://cryptobriefing.com/ethereum-rises-sec-tokenized-stocks/"},
  {"id":"v056","conf_propuesta":"compatible","nivel":"S","aplicacion":"en_plazo","nota_verificacion":"[origen: parcial 1-dic] CNBC 29-30-oct da 6.300 M$ y ~3.000 M$ congelados y cobertura de pérdidas, pero no cita a Teng; la frase de 'más complejo que un ingeniero' está en prensa secundaria (~3-4-nov). Reposición del 95-98% autodeclarada; post-mortem pendiente.","fuente_url":"https://www.cnbc.com/2026/10/30/billions-in-crypto-frozen-in-binance-hack-heres-what-happens-next-.html"},
  {"id":"v067","conf_propuesta":"compatible","nivel":"S","aplicacion":"sin_plazo","nota_verificacion":"[origen: parcial 1-dic] Cointelegraph 30-oct-2026: Levin dice 6.4B y 'likely' TraderTraitor (DPRK). Es evaluación probable, no certeza; fuente Chainalysis no leída.","fuente_url":"https://cointelegraph.com/news/north-korea-linked-to-63b-binance-hack-by-crypto-investigators"},
  {"id":"v086","conf_propuesta":"compatible","nivel":"D","aplicacion":"sin_plazo","nota_verificacion":"[origen: parcial 1-dic] The Block 9-nov: Trump dice saber 'nothing' de WLF y que lo llevan sus hijos; emitida 8-nov. IBTimes apoya 'todos los presidentes'. La frase del petróleo y la grabación el 6-nov no verificadas; transcripción de CBS no leída.","fuente_url":"https://theblock.co/news/business/2026-11-09-trump-says-he-knows-nothing-about-uae-linked-investment-in-his-crypto-firm-436079"},
  {"id":"v241","conf_propuesta":"compatible","nivel":"S","aplicacion":"sin_plazo","nota_verificacion":"[origen: parcial 1-dic] Euronews 19-nov-2026 (Xinhua): armas nucleares 'prohibidas y destruidas', guerra nuclear 'no se puede ganar'; 'Guerra Fría' sin cita literal. Fuente de parte; Xinhua y Al Jazeera no leídas.","fuente_url":"https://www.euronews.com/2026/11/19/us-and-china-want-to-help-end-ukraine-war-trump-says-ahead-of-trilateral-with-russia"},
  {"id":"v242","conf_propuesta":"compatible","nivel":"S","aplicacion":"sin_plazo","nota_verificacion":"[origen: parcial 1-dic] Euronews 19-nov-2026: Kiev y Europa no listas para compromisos; reunión 'abierta' y 'muy útil' (no literal 'franca'). Parte interesada; transcripción del Kremlin no leída.","fuente_url":"https://www.euronews.com/2026/11/19/us-and-china-want-to-help-end-ukraine-war-trump-says-ahead-of-trilateral-with-russia"},
  {"id":"v244","conf_propuesta":"compatible","nivel":"S","aplicacion":"sin_plazo","nota_verificacion":"[origen: parcial 1-dic] Euronews 19-nov-2026: Barrot dice que los tres líderes discrepan en todo y que las tres potencias son EE. UU., China y UE (RTL). Opinión de parte; entrevista de RTL no abierta.","fuente_url":"https://www.euronews.com/2026/11/19/us-and-china-want-to-help-end-ukraine-war-trump-says-ahead-of-trilateral-with-russia"}
]
```
