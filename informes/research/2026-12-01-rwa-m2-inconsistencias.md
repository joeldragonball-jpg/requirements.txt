# Inconsistencias del tablero: RWA tokenizados, stablecoins y M2 Japón/China (1-dic-2026)

Nivel: P = dato oficial/primario; D = agregador de datos; S = tercero comercial sin auditoría. Unidades: M$ = millones de dólares; B$ = miles de millones (10^9); billones de yenes/yuanes = 10^12.

## 1. RWA tokenizados: no hay contradicción, hay una cifra que se mueve por un solo activo

### Hechos (leídos hoy)
- **RWA.xyz, app.rwa.xyz/networks, «as of 12/01/2026»** (lectura 1-dic-2026) [S]: distribuido 41,54 B$ (41.543,7 M$; −1,46 % en 30 d); representado 304,97 B$ (304.965,3 M$; −23,03 % en 30 d); stablecoins 271,93 B$ (271.928,1 M$; −5,01 % en 30 d). Coincide con `explorador/tokenizado.json` (`totales_rwaxyz`). URL: https://app.rwa.xyz/networks
- **Definiciones oficiales de RWA.xyz** [S, documentación del propio proveedor]: «representado» = activo tokenizado que no puede moverse a carteras fuera de la plataforma emisora ni transferirse entre carteras (registro en cadena para conciliación); «distribuido» = activo emitido y transferible/interoperable en la cadena. RWA.xyz avisa de que la clasificación puede cambiar y de que un activo representado pasa a distribuido si se vuelve transferible. Fuentes: https://docs.rwa.xyz/frameworks/tokenization-type y https://rwa.xyz/blog/a-new-framework-for-tokenized-assets-distributed-and-represented (leídas vía buscador, snippets; no he leído el texto completo).
- **Causa de la caída del representado**: Canton pasó de 405.038 M$ representados (27-nov, anotado en `cadenas.json` `brecha_rwa`) a 257.957 M$ (1-dic, página de RWA.xyz); diferencia −147.081 M$. El total representado cayó de 451.858,9 M$ (commit f85656d7, 27-nov) a 304.663,1 M$ (commit 73fb29a4, 30-nov), −147.196 M$. Es decir, **toda la caída (−23 %) la explica Canton**; el resto de redes casi no cambia (Provenance 27.460 M$, Avalanche ~11.400 M$). El salto entre el 27 y el 30-nov se debe a Canton (en el repo, Canton tiene 2 activos: probablemente repo/Treasuries de colateral que mueven mucho el saldo) [ESPECULACIÓN sobre la causa concreta; la composición de Canton no la he verificado].
- Por tanto `tokenizado.json` (304.965 M$, −23 %) y `cadenas.json` (430.960 M$ el 19-nov → 451.860 M$ el 27-nov, +22 %) **no se contradicen**: son la misma métrica «representado» en fechas distintas; lo que cambió es Canton. Los +22 % de cadenas.json eran el 27-nov a 30 d; los −23 % de tokenizado.json son el 1-dic a 30 d.

### Qué cifra mostrar (recomendación)
1. **Titular: «distribuido» (≈41.544 M$ el 1-dic, S)**. Es el valor emitido y transferible; es estable (−1,5 % a 30 d) y la métrica que RWA.xyz muestra por defecto. Es la comparable entre redes (XRPL, Stellar, Solana).
2. **«Representado» solo como nota aparte, nunca sumado ni como «tamaño del mercado»**. 305 B$ es casi todo Canton (258 B$) y Provenance (27 B$): registros de colateral/crédito, no activos negociables. Su variación de ±150 B$ en días es del orden de un solo emisor o reclasificación, no flujo de dinero.
3. No mostrar nunca «−23 %» ni «+22 %» del representado sin explicar que es Canton.

### Texto propuesto (copiar y pegar)
- Para `explorador/cadenas.json`, `rwa.totales` (y nota del panel) sustituir la idea de «total»: «RWA.xyz (1-dic-2026) [S]: distribuido 41.544 M$ (−1,5 % en 30 d) = emitido y transferible; representado 304.965 M$ (−23 % en 30 d) = solo registrado en la cadena, no transferible ni liquidado, y concentrado en Canton (257.957 M$) y Provenance (27.460 M$). No sumar ni comparar ambos. El −23 % del representado es sobre todo Canton (de ≈405.000 M$ el 27-nov a ≈258.000 M$ el 1-dic).»
- Añadir en `brecha_rwa` (sin borrar lo anterior, solo una línea nueva con fecha): «1-dic-2026: representado 304.965 M$; la cifra de 451.860 M$ del 27-nov incluía Canton a 405.038 M$. No son datos incompatibles: es la misma métrica en otra fecha.»
- En `tokenizado.json` (lo regenera `scripts/leer_tokenizado.py`; no tocar a mano) basta con añadir a `TRAMPA_RWAXYZ` una frase: «El representado se concentra en Canton y Provenance y puede variar ±150.000 M$ en días; no es un indicador de flujo.»

## 2. Stablecoins: tres cifras, tres definiciones

| Cifra | Valor | Fecha/hora | Qué mide | Nivel |
|---|---|---|---|---|
| `paneles.json` `stablecoins.total` | 282.645 M$ | 1-dic 10:05 UTC | DefiLlama `/stablecoins?includePrices=true`, 463 activos de **todas las divisas** (EUR, JPY, etc. pasadas a dólares con su precio) | D |
| `tokenizado.json` `stablecoins_musd` | 271.928 M$ | 1-dic | RWA.xyz, «Stablecoin Value» (su propia lista y metodología; −5,0 % a 30 d) | S |
| DefiLlama hoy (mi lectura) | 281.022 M$ suma de activos ligados al USD (470 activos; USDT 173.133, USDC 69.216, USDe 4.863 M$); serie histórica `stablecoincharts/all` del 1-dic 00:00 UTC: 279.767 M$ | 1-dic ~12:00 local | Misma API de DefiLlama, otro corte de hora y otro filtro | D |

- La cifra «≈277.100 M$» del encargo **no la he podido reproducir** con `stablecoins.llama.fi` hoy; obtuve 281.022 M$ (activos USD) y 279.767 M$ (punto diario). Probablemente sea otra definición (p. ej. total por cadenas o excluir algunos activos) [VERIFICAR].
- Por qué difieren: (a) **universo**: DefiLlama lista 463-470 activos e incluye fondos tokenizados de letras (BUIDL) y sintéticas (USDe); RWA.xyz tiene su propia lista y excluye lo que cuenta como RWA; (b) **divisas**: 282.645 incluye ≈1.600 M$ de monedas no USD (EUR, JPY, etc.), 281.022 no; (c) **hora de corte**: DefiLlama actualiza varias veces al día; el punto de la serie diaria es 00:00 UTC; (d) los dos son terceros, no la atestación de cada emisor.
- Diferencia total entre RWA.xyz y DefiLlama: ≈9.000–10.700 M$ (3–4 %), de definición, no de flujo.
- Recomendación: **un solo número en cabecera, el de DefiLlama de `paneles.json` (282.645 M$, D)** con la nota «incluye todas las divisas y fondos tokenizados como BUIDL; RWA.xyz da 271.928 M$ con otra lista». Mantener la cifra de RWA.xyz solo en la ficha de RWA/redes, etiquetada [S]. Texto propuesto para `tokenizado.json`/panel: «Stablecoins: 282.645 M$ (DefiLlama, 1-dic-2026, D) frente a 271.928 M$ (RWA.xyz, S): diferencia de lista y de divisas (≈3–4 %), no un error.»

## 3. M2 de Japón y China: el archivo bueno es `liquidez-manual.json`; el de `paneles.json` está viejo

### Hechos oficiales
- **Japón** [P]: Banco de Japón, Money Stock, avance de **octubre de 2026**, publicado el **11-nov-2026**: M2 +**1,7 %** interanual (media de saldos mensuales); nivel 1.291,4 billones de yenes. Septiembre se revisó a **1,9 %** (nivel 1.294,9 billones). El 2,0 % de `paneles.json` era el avance de septiembre (14-oct), ya revisado a la baja. Fuente: https://www.boj.or.jp/en/statistics/money/ms/ms2610.pdf (leído con pdftotext). El siguiente (noviembre) debería salir a principios/mediados de diciembre [VERIFICAR fecha exacta en el calendario del BoJ].
- **China** [P]: PBoC, Financial Statistics Report de octubre de 2026, publicado el **13-nov-2026**: M2 **7,1 %** interanual, 359,06 billones de yuanes; M1 +4,4 % (116,9 billones); M0 +10,7 % (15 billones). URL: https://www.pbc.gov.cn/en/3688247/3688978/3709137/2026111713594664567/index.html (leído hoy). El 7,2 % de `paneles.json` era septiembre, vía prensa [S]. La NBS no publica M2 (lo publica el PBoC). El dato de noviembre llega a mediados de diciembre [VERIFICAR].
- Los dos datos de `liquidez-manual.json` (1,7 % y 7,1 %, octubre) coinciden con las fuentes oficiales: son los últimos disponibles hoy.

### Qué corregir
- **`explorador/paneles.json`, bloque `liquidez.manual` (`leido` 2026-11-04)**: es una copia vieja; no tocar a mano si lo regenera un script. Si lo lee la app, hacer que la app tome `liquidez-manual.json` (claves `jp` y `cn`) y que `construir_*` deje de copiar `liquidez.manual`. Si hay que editar el texto: `jp.fecha` 2026-10, `interanual` 1,7, `fuente` «Banco de Japón, Money Stock, avance de octubre de 2026 (11-nov-2026), https://www.boj.or.jp/en/statistics/money/ms/ms2610.pdf», nivel P; `cn.fecha` 2026-10, `interanual` 7,1, `fuente` «PBoC, Financial Statistics Report (October 2026), 13-nov-2026», nivel P (ya no S).
- En cualquier sitio donde se muestre, indicar la fecha de cada dato: «M2 Japón oct-2026: +1,7 % (BoJ, P); M2 China oct-2026: +7,1 % (PBoC, P); en septiembre: +1,9 % revisado (Japón) y +7,2 % (China)».
- Nota de método: el M2 de Japón es media de saldos del mes; el de China es saldo a fin de mes. No son comparables al decimal.

## Resumen de acciones
1. `cadenas.json`: añadir la nota del 1-dic sobre representado/Canton y mostrar distribuido como titular.
2. `scripts/leer_tokenizado.py` (`TRAMPA_RWAXYZ`): añadir la advertencia de concentración en Canton/Provenance.
3. Stablecoins: titular DefiLlama (282.645 M$ D), RWA.xyz (271.928 M$ S) solo en la ficha RWA, con la nota de definición.
4. M2: la app debe leer `liquidez-manual.json` (oct-2026); `paneles.json` `liquidez.manual` queda obsoleto (sep-2026, China S).
5. Pendiente [VERIFICAR]: composición de Canton (qué activos explican los ≈258.000 M$) y origen de la cifra ≈277.100 M$ de stablecoins.
