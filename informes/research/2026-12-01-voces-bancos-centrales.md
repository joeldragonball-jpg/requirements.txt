# Voces de bancos centrales y organismos, 24-nov a 1-dic-2026 (stablecoins, tokenización, euro digital, liquidación)

Fecha de la búsqueda: 2026-12-01. Resultado corto: la ventana tuvo poca actividad nueva sobre el tema. Solo una pieza sustantiva nueva (entrevista de Cipollone). Antes se comprobó explorador/voces.json para no duplicar.

## Ya existía en voces.json (no se repite)
- Waller, Clearing House, 17-nov (v312); Chia Der Jiun (MAS), 19-nov (v313).
- BCE y Riksbank, acuerdo T2, 25-nov; Boletín Económico 7/2026; Revisión de Estabilidad Financiera (18-nov); Lagarde "Acting in time" (20-nov); Cipollone 5-nov y 10-nov.
- BIS republicó el 26-nov los discursos de Waller y Chia (fecha de publicación, no de pronunciación): duplicados.

## Hechos nuevos en la ventana (leídos en la fuente)
1. Cipollone (BCE), entrevista con The Asian Banker, realizada el 20-nov y publicada el 30-nov. HECHOS: dice que las stablecoins no pueden expandir su oferta de forma elástica como el dinero de banco central; que hoy son "la única fuente de liquidez" utilizable on-chain; que si el ahorro minorista pasa de depósitos a stablecoins, los bancos acudirían a financiación mayorista más cara; que el dinero de banco central debe seguir como activo de liquidación junto al dinero bancario comercial; que Pontes permite liquidar activos tokenizados en dinero de banco central y que "estamos pasando de la experimentación a la adopción" (bono del ESM). Sobre pagos: Agorá (BIS) para depósitos bancarios tokenizados, enlaces con UPI (India) previstos para 2027 y posible conexión con Nexus. Meta personal: pago Malasia-Francia en 20 segundos en unos dos años [ESPECULACIÓN/objetivo declarado, no compromiso].
   Sesgo: es el promotor institucional del euro digital y de Pontes; omite costes y plazos de ejecución. Caso alcista: más liquidación en dinero de banco central. Caso bajista: el propio Cipollone admite que las stablecoins son hoy la liquidez on-chain.
2. Bowman (Fed, VC de Supervisión), 25-nov, ASBA-BCBS-FSI en Brasilia (vídeo): solo menciona "activos digitales" y "tecnología de pagos" en términos genéricos. No hay postura nueva sobre stablecoins ni tokenización.
3. Lagarde (BCE), audiencia ECON del Parlamento Europeo, 30-nov: el texto introductorio (11.683 caracteres, en el CSV oficial de discursos del BCE) no contiene ninguna mención a stablecoins, euro digital ni tokenización. Las preguntas y respuestas no se leyeron [VERIFICAR].
4. Vujčić (BCE), 24-nov, conferencia sobre integración económica europea: 0 menciones a stablecoins, euro digital o tokenización en el texto (21.468 caracteres).
5. Trílogo del euro digital: la séptima ronda (noche del 18 al 19-nov) terminó sin acuerdo político; nueva ronda en diciembre sin fecha. Fuente secundaria (Bit2Me, 25-nov, citando Agence Europe): [VERIFICAR] con Consejo/Parlamento. Si hay acuerdo en 2026, el BCE prevé un piloto de 12 meses en 2S-2027 con 36 PSP y posible primera emisión en 2029 (Cipollone, 5-nov, ya en voces).

## Sin hallazgos en la ventana (no confirmado que no exista; los listados de BoE, IMF y BIS no cargan sin JavaScript)
- Banco de Inglaterra (Bailey, Breeden), FMI, FSB, IOSCO, BoJ, PBoC, Banco de España: nada nuevo localizado entre el 24-nov y el 1-dic. Lo más reciente del FSB (comunicado 17-nov, prioridades 2027: revisión de stablecoins y posible "stock take" transfronterizo) está fuera de ventana. IOSCO FR/06/2026 (monitorización de tokenización): 403, no leído.
- Miran, Barr: sin intervenciones sobre el tema en la ventana (Barr 18-nov habló de comunidades; Miran no figura).
- BIS Hyun Song Shin: sin discurso localizado.

## JSON

```json
[
  {
    "tipo": "declaracion",
    "quien": "Piero Cipollone (BCE, Comité Ejecutivo), entrevista con The Asian Banker",
    "cuando": "2026-11-30",
    "texto": "Dijo que las stablecoins no pueden ampliar su oferta de forma elástica como el dinero de banco central y que hoy son la única fuente de liquidez utilizable on-chain; advirtió de que un traslado del ahorro minorista de depósitos a stablecoins encarecería la financiación de los bancos; defendió que el dinero de banco central siga siendo activo de liquidación junto al dinero bancario comercial, y que Pontes permite liquidar activos tokenizados en dinero de banco central ('de la experimentación a la adopción', bono del ESM). Citó el proyecto Agorá del BIS y enlaces de pagos rápidos con UPI (2027). Entrevista hecha el 20-nov, publicada el 30-nov.",
    "nivel": "P",
    "capas": ["cbdc", "stable", "deposit", "puente", "token"],
    "redes": ["Pontes (TARGET)", "Agorá (BIS)", "UPI", "Nexus"],
    "tokens": [],
    "fuente_n": "ecb.europa.eu, 2026-11-30",
    "fuente_url": "https://www.ecb.europa.eu/press/inter/date/2026/html/ecb.in261130~cc79fb101a.en.html",
    "nota": "Opinión de un miembro del Comité Ejecutivo, promotor del euro digital y de Pontes; el objetivo de pago Malasia-Francia en 20 s en unos dos años es [ESPECULACIÓN]. No es decisión del Consejo de Gobierno.",
    "proxima_cita": "2026-12 (nueva ronda del trílogo del euro digital, fecha sin confirmar)"
  },
  {
    "tipo": "dato",
    "quien": "Christine Lagarde (BCE), audiencia ECON del Parlamento Europeo",
    "cuando": "2026-11-30",
    "texto": "El texto introductorio publicado por el BCE no menciona stablecoins, euro digital ni tokenización (0 coincidencias en 11.683 caracteres). Las preguntas y respuestas posteriores no se han leído.",
    "nivel": "D",
    "capas": ["reg"],
    "redes": [],
    "tokens": [],
    "fuente_n": "ecb.europa.eu, CSV oficial de discursos, 2026-11-30",
    "fuente_url": "https://www.ecb.europa.eu/press/key/shared/data/all_ECB_speeches.csv",
    "nota": "Ausencia en el texto preparado, no en el turno de preguntas [VERIFICAR]. Útil para no atribuir a esta audiencia citas sobre stablecoins sin comprobarlas.",
    "proxima_cita": ""
  },
  {
    "tipo": "declaracion",
    "quien": "Michelle Bowman (Fed, vicepresidenta de Supervisión), ASBA-BCBS-FSI en Brasilia",
    "cuando": "2026-11-25",
    "texto": "En un vídeo pregrabado habló de modernizar la supervisión bancaria en las Américas y citó los activos digitales y la tecnología de pagos solo como oportunidades y retos genéricos; no mencionó stablecoins, tokenización ni cripto de forma específica.",
    "nivel": "P",
    "capas": ["reg"],
    "redes": [],
    "tokens": [],
    "fuente_n": "federalreserve.gov, 2026-11-25",
    "fuente_url": "https://www.federalreserve.gov/newsevents/speech/bowman20261125a.htm",
    "nota": "Sin postura nueva. Opinión de una gobernadora, no decisión del FOMC. Solo un resumen del discurso, leído mediante extractor.",
    "proxima_cita": ""
  },
  {
    "tipo": "vigilar",
    "quien": "Trílogo del euro digital (Parlamento Europeo y presidencia irlandesa del Consejo)",
    "cuando": "2026-11-25",
    "texto": "La séptima ronda (noche del 18 al 19-nov) acabó sin acuerdo político por exceso de agenda, sin grandes puntos de bloqueo según una fuente parlamentaria; siguen abiertas comisiones a comercios, aceptación de efectivo, acceso de sancionados y compensación a proveedores de pago. Nueva ronda en diciembre, sin fecha.",
    "nivel": "S",
    "capas": ["cbdc", "reg"],
    "redes": [],
    "tokens": [],
    "fuente_n": "Bit2Me News, 2026-11-25 (cita a Agence Europe)",
    "fuente_url": "https://news.bit2me.com/en/euro-digital-trilogo-sin-acuerdo-diciembre/",
    "nota": "Fuente secundaria de un medio cripto; [VERIFICAR] con Consejo de la UE o Parlamento. Cipollone pidió cerrar el texto antes de fin de año (5 y 10-nov, ya en voces).",
    "proxima_cita": "2026-12 (ronda del trílogo, fecha por confirmar)"
  }
]
```
