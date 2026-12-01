# Voces Asia y BRICS (20-nov a 1-dic-2026): stablecoins, tokenización, CBDC y pagos transfronterizos

Fecha de la búsqueda: 2026-12-01. Cobertura honesta: pocas entradas nuevas con fuente leída; el resto de la ventana ya estaba en `explorador/voces.json` o no apareció nada fechado en el periodo.

## Ya en voces.json (no duplicado)
- Kamiyama (BoJ), 27-nov: ya está como v314 (leído en The Block). Aquí se añade solo una entrada de evolución con el texto oficial del BoJ, que sí se pudo leer.
- Chia Der Jiun (MAS), Singapore FinTech Festival, 19-nov: ya está (letras MAS tokenizadas de 100 M S$; emitidas el 6-nov, anunciadas el 19-nov, vencen el 4-dic; liquidadas con CBDC mayorista; 5 dealers: DBS, HSBC, OCBC, StanChart, UOB; la red de pruebas pasará a llamarse SG Digital Ledger). Leído en mas.gov.sg y coincide.
- BlackRock HKD Digital Liquidity Fund con HKDAP (24-nov): ya está (v315).
- ASEAN+3 «grupo de trabajo» (v276, vídeo 27-nov): ya está con matiz [S].

## Hechos nuevos (fuente leída)
1. **Corea del Sur, FSC, 24-nov (oficial).** Propuesta legislativa de activos digitales presentada en el Comité de Activos Virtuales. Stablecoins llamadas «tokens de pago digital»: licencia de la FSC, capital mínimo de 5.000 M de wones, reservas de al menos el 100 % del saldo emitido, sin intereses para el titular. En la fase inicial emiten los consorcios con más del 50 % de propiedad bancaria; fintech y tecnológicas pueden participar, incluso como accionistas mayoritarios (la composición exacta la fijará un decreto presidencial). Emisores extranjeros: supervisión de una autoridad extranjera, oficina y fondos en Corea y registro en la FSC. Tokens sistémicos (saldo de 1 billón de wones o más): requisitos más estrictos y examen conjunto posible del Banco de Corea. Exchanges: tope de participación del 20 % (34 % con aprobación). Es un proyecto, no una norma vigente; falta la Asamblea Nacional. Sesgo: documento del regulador que lo promueve; no recoge la postura del Banco de Corea (que defiende emisión liderada por bancos; su valoración no se leyó aquí).
2. **Banco de Japón, 27-nov (oficial, texto leído).** Kamiyama: la liquidación atómica y la operación continua en DLT podrían reducir fricción y tiempos; «technical finality on a DLT platform is not necessarily the same as legal finality»; el BoJ trabaja en un CBDC minorista (piloto con privados) pero no ha decidido emitirlo; participa en Agorá (más de 40 instituciones privadas, coordinadas por el IIF); el Eurosistema lanzó Pontes en septiembre. Sesgo: banco central que defiende el dinero de banco central como ancla.
3. **ASEAN+3, Kioto, 25-26-nov.** Los suplentes mantuvieron el plan de trabajo sobre conectividad de pagos y enfoque regulatorio de stablecoins; el resultado es diálogo, no norma. AMRO publicó el 18-nov una convocatoria para un análisis de brechas de pagos minoristas. Próximo hito: reunión ministerial de Nagoya, mayo de 2027. Fuente leída: solo una nota secundaria (altcoinbuzz); la declaración de los copresidentes (PDF del MOF japonés) estaba cifrada y no se pudo leer. [VERIFICAR] contra el original.
4. **Corea, audiencia pública del 3-dic** sobre la Ley Básica de Activos Digitales: dato de agenda tomado de una nota secundaria (optionbeast, 30-nov), sin confirmación oficial. [VERIFICAR].

## No encontrado en la ventana (sin dato fechado 20-nov a 1-dic)
- HKMA: el listado de comunicados hasta el 1-dic no muestra ninguno de stablecoin/Ensemble/e-HKD (solo bonos, estadísticas). Las novedades de Ensemble (24/7, 2-nov) y el trabajo con Swift (16-nov) son anteriores a la ventana y secundarias.
- PBoC / mBridge: nada fechado en la ventana. Atlantic Council (12-nov) recoge nuevos miembros de mBridge (Macao y Mongolia, junio) y dudas por la decisión de Arabia Saudí; es anterior y secundario.
- India (RBI): sin comunicado de CBDC/stablecoin; el del 20-nov es de reglamento de divisas de exportación e importación (sin relación explícita con pagos en rupias).
- CBUAE, Rusia (rublo digital, A7A5), BRICS Pay/Bridge, BIS (Agorá): nada nuevo fechado en la ventana. Rusia: la ley cripto se aprobó el 21-jul y rige desde el 1-sep (cbr.ru); Agorá: informe de 27-may.
- Acceso: CBUAE 403; página de prensa del BIS 404; no se evadió ninguno.

```json
[
  {
    "tipo": "dato",
    "quien": "FSC de Corea del Sur (Comité de Activos Virtuales)",
    "cuando": "2026-11-24",
    "texto": "Presenta una propuesta de ley de activos digitales: las stablecoins («tokens de pago digital») requieren licencia de la FSC, capital mínimo de 5.000 M de wones, reservas del 100 % como mínimo y no pueden pagar intereses. Al inicio emiten consorcios con más del 50 % de capital bancario (las fintech pueden participar, incluso como mayoritarias); los emisores extranjeros deben registrarse y tener oficina y fondos en Corea. Los tokens con 1 billón de wones o más en circulación serían sistémicos.",
    "nivel": "P",
    "capas": ["reg", "stable", "custodia"],
    "redes": ["Corea del Sur"],
    "tokens": ["KRW"],
    "fuente_n": "FSC (Corea), comunicado del 24-nov-2026",
    "fuente_url": "https://www.fsc.go.kr/eng/pr010101/88214",
    "nota": "Es un proyecto, no norma vigente; falta la Asamblea Nacional. La participación bancaria exacta se fijará por decreto presidencial. No incluye la postura del Banco de Corea (que prefiere emisión liderada por bancos). Detalles técnicos en un PDF adjunto no leído.",
    "proxima_cita": "2026-12-03"
  },
  {
    "tipo": "evolucion",
    "quien": "Kazushige Kamiyama (director ejecutivo del Banco de Japón), seminario FMI MCM-OAP en Tokio",
    "cuando": "2026-11-27",
    "texto": "En el texto oficial dice que la liquidación atómica y la operación continua en plataformas DLT podrían reducir fricción y plazos, pero advierte que la finalidad técnica en DLT no equivale necesariamente a la finalidad legal. El Banco de Japón trabaja en un CBDC minorista con piloto privado, sin decisión de emitirlo, y participa en Agorá con más de 40 instituciones privadas.",
    "nivel": "P",
    "capas": ["stable", "cbdc", "deposit", "puente"],
    "redes": ["Japón"],
    "tokens": ["JPY"],
    "fuente_n": "Banco de Japón, discurso «Digital Money and Payments: Transitioning Toward a New Paradigm», 27-nov-2026",
    "fuente_url": "https://www.boj.or.jp/en/about/press/koen_2026/ko261127a.htm",
    "nota": "Complementa v314 (leído en The Block) con el texto oficial; añade la distinción finalidad técnica/legal y el estado del CBDC minorista. Banco central con sesgo a favor del dinero de banco central.",
    "proxima_cita": ""
  },
  {
    "tipo": "evolucion",
    "quien": "Suplentes de ASEAN+3 (copresidencia Japón-Filipinas), reunión de Kioto",
    "cuando": "2026-11-26",
    "texto": "Mantienen el plan de trabajo sobre conectividad de pagos y enfoque regulatorio de stablecoins pedido por los ministros en mayo; el resultado es diálogo, sin normas vinculantes. AMRO convocó el 18-nov consultores para un análisis de brechas de pagos minoristas.",
    "nivel": "S",
    "capas": ["reg", "puente", "stable"],
    "redes": ["ASEAN+3"],
    "tokens": [],
    "fuente_n": "Altcoinbuzz (nota secundaria) que cita la declaración de copresidentes del MOF de Japón; PDF original cifrado, no leído",
    "fuente_url": "https://www.altcoinbuzz.io/asean-3-gives-deputies-until-end-of-2026-on-stablecoin-rules",
    "nota": "[VERIFICAR] contra el original: https://www.mof.go.jp/english/policy/international_policy/convention/others/CochairsStatement.pdf. Refuerza el matiz de v276: no hay grupo de trabajo creado, solo modalidades por acordar. Fecha de la reunión 25-26-nov; se usa el último día.",
    "proxima_cita": "2027-05-01"
  },
  {
    "tipo": "vigilar",
    "quien": "Corea del Sur: audiencia pública sobre la Ley Básica de Activos Digitales",
    "cuando": "2026-12-03",
    "texto": "Audiencia pública prevista el 3-dic sobre el proyecto de ley; vigilar si cambia el requisito de más del 50 % de capital bancario en los emisores de stablecoin en won y qué dice el Banco de Corea.",
    "nivel": "S",
    "capas": ["reg", "stable"],
    "redes": ["Corea del Sur"],
    "tokens": ["KRW"],
    "fuente_n": "Optionbeast, 30-nov-2026 (secundaria, sin enlace primario)",
    "fuente_url": "https://wp.optionbeast.com/2026/11/30/tether-and-circle-face-a-new-asia-compliance-deadline/",
    "nota": "[VERIFICAR] la fecha en la FSC o la Asamblea Nacional. Es una nota secundaria; el comunicado oficial del 24-nov (FSC) sí se leyó pero no cita esta audiencia en lo extraído.",
    "proxima_cita": "2026-12-03"
  }
]
```
