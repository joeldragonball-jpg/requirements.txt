# Auditoría: por qué se ven pocas verificaciones de noticias (2-dic-2026)

Solo lectura. HECHOS = medidos hoy en el repo; PROPUESTAS = diseño sin implementar. Cifras con `origen/datos` a 2-dic-2026 11:01 UTC.

## 1. Cómo fluye una noticia hoy (HECHOS)

1. **Entrada**: `noticias/noticias.py` (workflow cada hora, cron `23 * * * *`) recoge RSS, hace triaje y manda a Telegram solo las de `nota_minima = 7` (`noticias/config.toml:21`). Embudo típico: ~490 entran, ~95 pasan el triaje, **4-8 enviadas/día**. Guarda en `noticias/noticias.json` de la rama `datos` (417 noticias; campos `titulo`, `fecha`, `tema`, `puntuacion` 7-9, `por_que`; **ningún campo de verificación**).
2. **El bot no verifica**: en `noticias.py` solo hay un aviso de prompt («conviene verificarlo»). No escribe estado de verificación ni la lleva a Telegram (`alertas/` solo trata precios/datos, sin noticias verificadas).
3. **`verificacion/verificar.py` no verifica noticias**: lanzado a mano o 1 vez al mes (`.github/workflows/verificar.yml`), comprueba los `[VERIFICAR]` de los apuntes del cerebro y guarda `cerebro/verificaciones.json`. Es otra cosa.
4. **La verificación de noticias es 100 % manual**: la anota una sesión de Claude (o W05/W22/W20) en `eventos/verificados.json` (605 entradas: 234 confirmado, 200 matizado, 161 dudoso, 10 desmentido; campos `fecha`, `contiene`, `estado`, `con`, `url`, `verificado`). No hay campo de «verificado por», ni de tipo de fuente, ni id de la noticia.
5. **Volcado a la Órbita (PC)**: `scripts/noticias_a_orbita.py` toma noticias con nota ≥ 7 de las últimas **72 h** (`VENTANA_H = 72`), las cuelga como movimientos `origen: noticia` en `explorador/datos.json`, con **tope de 5 por capa** (`MAX_POR_CAPA`) y **caducidad**: tema `24h` → 2 días, `7d` → 14 días, `30d` → 60 días (`CADUCA_DIAS`, líneas ~25-35). Lo vencido pasa a `explorador/noticias-archivo.json` (174: 89 «caducada», 85 «tope»). «Geopolítica y política» no tiene capa y **no entra** en la Órbita (13 noticias en 30 días).
6. **Vista PC** (`explorador/vistas.html`, `pNoticias`, ~l.1883-1915): columnas «Últimas 24 h / 7 días / 30 días» por antigüedad de `m.fecha`; el título de la sección dice «Noticias con caducidad (24 h · 7 días · 30 días)». La etiqueta la calcula `verifNoticia(m)`: busca en `D.verificados` una entrada con **misma fecha exacta** (`v.fecha===m.fecha`) y `contiene` incluido en el texto; si no, `nivel P` = «Confirmado (fuente primaria)»; si no, «Sin contrastar».
7. **Vista móvil**: `scripts/construir_movil.py` (`noticias(n=20)` l.135 y `verificados()` l.154) mete en `docs/movil/data.json` **solo las 20 últimas noticias** y las 605 verificaciones recortadas (`con` a 220 car.). `etqNoticia` (`docs/movil/index.html` l.402) etiqueta por subcadena, sin fecha. Solo muestra etiqueta si hay coincidencia; si no hay, **no muestra nada** (ni «sin contrastar»).
8. **Rutinas** (`~/.claude/scheduled-tasks/`): W05 jueves verifica `[VERIFICAR]` de informes (no noticias del día, tabla en `informes/research/verificaciones-consolidado.md`); W12 vuelca hechos [P] de informes (no toca verificados.json); W22/W20/W21 diarias añaden entradas a verificados.json solo de su tema (producción/voces/cumbres). **Ninguna rutina tiene por tarea «verificar las noticias del bot de hoy»**. R00 no menciona verificación de noticias.

## 2. Causas probables de que se vean pocas (con evidencia)

| # | Causa | Evidencia |
|---|---|---|
| C1 | **Nadie verifica sistemáticamente las noticias del bot**: no hay rutina ni script. Las verificaciones son colaterales de otras tareas | 605 entradas en total; cobertura por títulos del bot: **1 de 18** noticias de los últimos 4 días (29-nov a 2-dic) y 80 de 173 en 30 días (sobre todo de ráfagas de revisión). Actividad irregular: 24 entradas el 27-nov, 0 en 10 días del 30-oct al 11-nov salvo 1-3 sueltas |
| C2 | **Cruce frágil por texto**: `contiene` es un trozo redactado a mano que debe estar dentro del titular traducido | 47 de 605 `contiene` tienen < 25 caracteres (casan por azar o nunca); el bot reescribe y traduce titulares, y la entrada suele describir el hecho de otra fuente |
| C3 | **Fecha exacta en la vista PC**: `v.fecha===m.fecha`, pero `verificados.fecha` es la fecha del *evento* y `m.fecha` la de la noticia; 6 entradas tienen fecha con hora («2026-12-01T11:52Z») que nunca igualan | Medido hoy: de las 13 noticias vigentes en la Órbita, **0 casan con fecha estricta** y 1 con fecha laxa |
| C4 | **Caducidad de 24 h-48 h en la Órbita**: noticias de energía y liquidez caducan a los 2 días; se retiran con su estado | `noticias_a_orbita.py` `CADUCA_DIAS`; 89 archivadas por caducidad. La verificación hecha después de que la noticia se archiva ya no se ve junto a ella |
| C5 | **Tope 5/capa y ventana 72 h**: de 174 noticias nota ≥ 7 en 30 días, solo 13 están vigentes; 85 se archivaron por tope | `noticias-archivo.json`: motivo «tope» 85; vigentes: 29-nov 1, 30-nov 7, 1-dic 5 |
| C6 | **Móvil solo 20 noticias** (`noticias(n=20)`) y sin estado por defecto: lo no verificado no se distingue de lo olvidado | `data.json`: 20 noticias, 1 con etiqueta |
| C7 | **Sin tipo ni autor de la verificación**: la UI muestra `con` (texto libre) pero no «verificado por Claude con fuente X, fecha» y la entrada no enlaza al id de la noticia (`url`/`id`) | Campos de verificados.json: no existe `verificado_por`, `fuente_tipo`, `noticia_id` |
| C8 | **Telegram nunca recibe la verificación**: el aviso sale al instante con nota del bot; si se verifica después no hay mensaje de seguimiento | `alertas/` y `noticias.py` sin lectura de verificados.json |

No he encontrado expiración a 24 h en prompts de verificación ni en `verificar.py`; la «caducidad» de 24 h es solo la columna temporal de la vista y los 2 días de `CADUCA_DIAS` (C4). La antigüedad máxima que muestra la Órbita para una noticia es 30 días en pantalla (14/60 días de vigencia por tema); en el móvil, las 20 últimas (~4 días de bot).

Verificaciones por día (campo `verificado`, últimos 30 días): 11-nov 4, 12-nov 7, 13-nov 3, 14-nov 41, 16-nov 4, 17-nov 1, 19-nov 14, 21-nov 29, 24-nov 14, 25-nov 94, 26-nov 91, 27-nov 121, 28-nov 29, 29-nov 60, 1-dic 41; **0 el 30-nov y los días no listados**. Es decir, rachas grandes y días vacíos; la sensación de «menos» coincide con que ninguna rutina lo cubre a diario.

## 3. Propuesta (PROPUESTAS, nada implementado)

### 3.1 Datos
- **Un registro por noticia**, no por texto: nuevo `eventos/verificacion_noticias.json` (o ampliar verificados.json) con clave estable `id` = `id` del bot (12 hex en noticias.json) o hash de la `url`. Campos: `id`, `titulo` (recorte), `fecha_noticia`, `estado` (`confirmado|matizado|dudoso|desmentido|sin_contrastar`), `verificado_por` (`claude|bot|manual`), `fuente_verif` (nombre de la fuente primaria), `url_verif`, `tipo_fuente` (`P|D|S`), `verificado` (fecha ISO), `nota` (1 línea).
- Estado por defecto **`sin_contrastar`** para cada noticia nota ≥ 7 (lo genera un script sin IA). Persiste: no caduca al archivarse; `noticias-archivo.json` conserva el `id` y el registro sigue enlazado.
- Mantener verificados.json tal cual para eventos de calendario (no mezclar) y que el script de cruce acepte ambos (por `id` primero, por `contiene` + ventana ±3 días como respaldo).

### 3.2 Vistas
- PC (`vistas.html` `verifNoticia`) y móvil (`etqNoticia`): cruce **por id**; si no hay registro, mostrar siempre «◐ Sin contrastar (hace N d)» (hoy el móvil no muestra nada). Quitar `v.fecha===m.fecha`; usar ventana de fechas.
- Etiqueta de texto fija: «Verificado por Claude con [fuente], [fecha]» / «Matizado…» / «Dudoso: sin fuente primaria al [fecha]» / «Desmentido por [fuente]».
- Columna nueva o filtro «Verificadas / pendientes» y una pestaña de histórico **sin caducidad** de verificaciones (ordenadas por `verificado`), para que una noticia archivada siga con su estado.
- Móvil: subir `noticias(n=20)` a las últimas 7 días con nota ≥ 7 (~40-60 filas, <60 KB) y recortar `verificados` a lo necesario.
- Separar visualmente «Antigüedad de la noticia» de «Frescura de la verificación» (para que 24 h no se lea como «verificación caducada»).

### 3.3 Rutina diaria (sin API de Anthropic)
- **Paso A, sin IA (script, Python)**: `scripts/pendientes_verificacion.py` lista las noticias nota ≥ 7 de las últimas 48-72 h sin registro, ordenadas por nota; lo ejecuta la rutina y también `construir_movil.py` para pintar «sin contrastar».
- **Paso B, rutina de la app (no API)**: nueva tarea programada **W23 «Verificación diaria de noticias»** (p. ej. 21:30 Madrid, tras el último envío del bot y tras W22). Para cada pendiente (máx. 8-10): buscar la fuente primaria (comunicado oficial, SEC/EDGAR, Fed/BCE/BOE, emisor, XRPL/Stellar), leer el dato, anotar estado + `fuente_verif` + fecha; si no hay primaria, `dudoso` con motivo. Reglas: [P] solo si se leyó la página; no usar opiniones; sin recomendaciones. Después `construir_movil.py`/`construir_orbita.py`, informe `informes/rutinas/AAAA-MM-DD-W23.md`, subida con las reglas ya autorizadas para rutinas (solo `eventos/`, `explorador/`, `docs/`, `informes/`).
- Coste: ~1-2 % de la cuota semanal por ejecución (estimación, [ESPECULACIÓN]; mismo orden que W22/W20).
- Opcional C8: el bot (sin IA) envía a Telegram un mensaje breve «Actualización: [titular] → confirmado/desmentido por [fuente]» al leer el registro; Python normal, 0 coste de API.

### 3.4 Arreglos baratos previos (valen aunque no se haga lo grande)
1. Quitar la igualdad de fecha en `verifNoticia` y normalizar fechas con hora (C3): minutos de trabajo.
2. Mostrar «sin contrastar» por defecto en el móvil (C6, C7).
3. No archivar noticias que tengan un registro en verificados.json (o conservar enlace) (C4).
4. Cambiar el título «Noticias con caducidad (24 h…)» por «Antigüedad de la noticia» para no sugerir que la verificación caduca.

## 4. Esfuerzo y riesgos

| Pieza | Esfuerzo | Riesgo |
|---|---|---|
| Arreglos baratos 3.4 | 1 sesión corta | Bajo: solo vistas y un filtro |
| Registro por `id` + script de pendientes + construcción | 1-2 sesiones | Medio: ids de noticias distintos entre rama `datos` y Órbita; migrar las 605 entradas por coincidencia de texto sin perder estados (mantener el viejo como respaldo) |
| Rutina W23 | 1 sesión de diseño + prueba en seco | Medio: coste de cuota si hay muchas noticias; riesgo de **falsa confirmación** (mitigar: exigir URL de fuente primaria leída y cotejar citas de subagentes, regla ya en memoria) y de que el lector resuma mal; conflictos de merge con otras rutinas que escriben en `eventos/` |
| Móvil con 40-60 noticias | 0,5 sesión | Bajo: peso de `data.json` (ya 994 KB) |
| Aviso en Telegram | 1 sesión | Bajo-medio: ruido en el móvil, tope diario existente (`max_urgentes_dia`) |

Riesgos generales: repo público (no volcar nada de `privado/` ni de la tesis en las notas de verificación); no etiquetar «confirmado» con fuente de prensa; la verificación de ayer puede quedar obsoleta (guardar `verificado` y mostrar su antigüedad); si una noticia se desmiente, retirarla de columnas «hoy» y marcarla visiblemente. Decidir primero si cada noticia debe entrar siempre en el registro aunque no tenga capa (caso «Geopolítica y política»: hoy no llega a la Órbita).
