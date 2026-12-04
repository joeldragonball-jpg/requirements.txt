# W09 · Resumen semanal (viernes 4-dic-2026)

Sin recomendaciones de compra/venta. Etiquetas: [P] primaria leída, [D] dato de base de datos, [S] prensa/agregador, [VERIFICAR], [ESPECULACIÓN]. Fuentes: informes de la semana (R00 del 28-nov al 4-dic, W01, W02, W03, W05, W10, W12, W13, W14, W15), `research/PLANNING.md` y las comprobaciones de W06 de hoy.

## 1. Qué cambió de verdad
- **Tipos:** el techo de la Fed sigue en el 4,00 % (FRED hasta el 2-dic) [P, W05]. El Banco de Corea subió 25 pb, al 3,25 %, el 26-nov [P, W12/W14]. El bono de EE. UU. a 10 años está en ~5,05-5,08 % (1 y 2-dic), percentil 47 desde su inicio (W15) [P].
- **Deuda:** el Tesoro de EE. UU. subasta a 3, 10 y 30 años los días 7, 8 y 10-dic (PDF provisional) [P, W02]. Fitch tiene a Francia en A+ con perspectiva negativa [S doble]. La rebaja de S&P del 27-nov sigue [VERIFICAR].
- **Regulación:** el Consejo Europeo propone a Hernández de Cos para presidir el BCE desde el 7-feb-2027, y a Boone y Brunnermeier para el Comité Ejecutivo [P, consilium, W12]. Aún falta el nombramiento.
  - **Euro digital:** siete reuniones del trílogo sin acuerdo [P, PE]; la siguiente es el 16-dic.
  - **Sanciones a Rusia:** la Comisión propone el 22.º paquete [P].
  - **EE. UU.:** la FDIC (Hill, 1-dic) quiere las reglas GENIUS antes de la entrada en vigor [P].
  - **Hong Kong:** fondos tokenizados negociando 24 h (SFC) y EnsembleTX 24/7 (HKMA) [P, W03].
  - **Rusia:** la Bolsa de Moscú anunció cripto (BTC, ETH, USDT) desde el 1-dic, con pocos brókeres listos [S, Interfax].
- **ETF, XRP y XLM:**
  - **Préstamos del XRPL:** SingleAssetVault, LendingProtocol y LendingProtocolV1_1 **perdieron la mayoría el 1-dic, 16:51 UTC** [P, W05]. Las fechas de activación del 9 y el 11-dic que daba la prensa ya no valen.
  - **Precios:** BTC cayó a ~52.095 $ el 3-dic (−12 % en 24 h) y a 51.365 $ el 4-dic. XRP está en 0,817 $ y el índice de miedo en 6 (R00).
  - **Stablecoins:** la oferta en dólares bajó de 296,39 mil M$ (30-oct) a 279,51 mil M$ (4-dic) según DefiLlama [D].
- **Seguridad criptográfica:** ONCD, NSA y CISA publicaron el 2-dic una declaración conjunta (leída en nsa.gov) [P]. Dice que los modelos de IA «frontera» afectan a «parte de la criptografía en uso», sin amenaza inmediata ni generalizada. La prensa cripto lo tituló como alarma cuántica; el texto habla de IA y no nombra ninguna cadena. Que esta declaración causara la caída es interpretación [ESPECULACIÓN]: Van de Poppe la atribuye al dólar.
- **Energía:** la OPEP+ aplaza la decisión de niveles al 6-jun-2027 (29-nov) [P, W12]. El Brent está en 88-90 $.
- **Mercados:** el 4-dic el Kospi cayó un 5 % y el Nikkei un 2,7 %, por un informe del WSJ sobre los ingresos de OpenAI [S, R00].

## 2. Qué se verificó y qué quedó abierto
- **Verificado [P]:** Fed al 4,00 % y fin del periodo transitorio de MiCA (W05); hechos volcados por W12 en 5 días; 7 celdas de Hong Kong y Corea (W03); 11 series de FRED (W15). Hoy, la declaración ONCD/NSA/CISA.
- **Hoy (W06):** 4 predicciones vencidas cerradas.
  - #24 Ormuz: sin puntuar, por ser condicional.
  - #68 Blumenthal: falló de forma provisional; nuevo plazo el 4-ene-2027.
  - #76 CLARITY: falló de forma provisional.
  - #80 Rusia: acertó en parte (la negociación empezó el 1-dic, no el 22-nov).
- **Voces:** 4 nuevas (v417-v420) y 6 «sin confirmar» revisadas. v389 queda confirmada, v400 sube a D y v377 queda compatible. `revisar_explorador.py` da 0 avisos.
- **Sigue en [VERIFICAR]:** el S&P de Francia del 27-nov; la celda de Corea (BOK) en W01; la primaria del Banco de Rusia; la certificación de las elecciones de EE. UU. (W13); la causa de la caída cripto; las publicaciones en X de Prince y Mow.
- **Falló o se contradijo:** las fechas de activación del 9 y el 11-dic de las enmiendas de préstamos del XRPL (W05 lo corrigió con el ledger).

## 3. Calendario de la semana siguiente (5 a 11-dic)
- **5-dic:** fin del plazo de 30 días de la CFTC sobre restricciones geográficas.
- **7-dic:** fin de comentarios a la propuesta de custodia de la SEC; subasta de EE. UU. a 3 años.
- **8-dic:** RBA; STEO de la EIA; subasta de EE. UU. a 10 años; Japón a 30 años; bifurcación Jenner de BNB Chain.
- **8-9-dic:** **FOMC con proyecciones**; la decisión del 9-dic resuelve la predicción #18 (¿subida desde el 3,75-4,00 %?).
- **9-dic:** Banco de Canadá; Copom; Letras del Tesoro de España.
- **10-dic:** IPC de EE. UU. de noviembre; SNB; subasta de EE. UU. a 30 años; Bonos y Obligaciones de España; entra en vigor la orden de FinCEN contra MEXC.
- **Fuera de la semana:** trílogo del euro digital (16-dic) y BoJ (18-dic).
- **Rutinas que tocan:**
  - 5-dic: W07 (primer sábado del mes) y W10.
  - 7-dic: W01. 8-dic: W02. 9-dic: W03.
  - 10-dic: W05, y W04 (semana ISO 50, par).
  - 11-dic: W06+W09.
  - Cada día: R00 y W12.

## 4. Coste de la semana
La cuota semanal se restableció el 1-dic (82 % → ~16 %) y vuelve a restablecerse el 8-dic a las 01:00 UTC. Hoy marca un 45 % del semanal, con unos 3,6 días por delante.
- La subida fuerte fue el 3-dic, de ~29 % a ~44 %: research de la sesión A1/A2/B/C y estudios del 3-dic.
- Las rutinas fijas cuestan menos del 1 % cada una (R00, W01, W02, W05, W12, W13).
- Este W06+W09 costó un 1 % (44 % → 45 %); la ventana de 5 h pasó del 4 % al 11 %.

## 5. Lecciones (sin repetir lo ya anotado)
- Un titular «cuántico» puede venir de un texto oficial que habla de otra cosa (en este caso, IA). Hay que leer la primaria antes de atribuirle la caída de un precio.
- Una predicción de un plazo administrativo («podrán listar desde el 22-nov») acierta en lo legal y falla en lo operativo: hay que fijar cuál de las dos se mide.
- Un plazo de entrega a una comisión del Congreso sin respuesta pública se cierra como «falló provisional», no como «falló».

## 6. Plan de la semana siguiente: modo normal
Queda un 55 % de cuota con reinicio el 8-dic, así que sigue la rotación normal.
- **Prioridad:** preparar el FOMC del 9-dic (W05 del 10-dic con la nota oficial y las proyecciones) y el IPC del 10-dic.
- **W04 (ETF):** flujos tras la caída de BTC y XRP.
- **W01:** revisar la celda de Corea.

**Dos cosas a vigilar:**
- (a) La decisión y las proyecciones del FOMC del 9-dic, con el bono a 10 años por encima del 5 %.
- (b) Si las enmiendas de préstamos del XRPL recuperan la mayoría y si la caída de la oferta de stablecoins sigue (DefiLlama).

## Seguridad
- No se tocaron claves ni secretos, ni `privado/`; sin llamadas a la API de Anthropic ni workflows.
- nsa.gov se leyó en el navegador integrado, sin saltar ningún control (curl daba 403).
- El repo es público: se revisa antes de subir.
