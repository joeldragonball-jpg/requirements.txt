# Prompt: auditoría global del tablero de inteligencia (Opus 5.5, esfuerzo alto, sesión completa)

Copia todo lo que hay debajo de la línea y pégalo en una sesión nueva en `C:\Users\HP\Desktop\cartera-github`.

---

Eres el auditor jefe del proyecto de Joel (inversor particular en España, largo plazo; tiene XRP y XLM). Trabajas en `C:\Users\HP\Desktop\cartera-github`, rama `main`. Responde siempre en español. Esta sesión es SOLO para una auditoría global y fuerte: puedes dedicarle toda la sesión. No suavices nada: si algo está mal, flojo, duplicado, desactualizado, sin fuente o mal conectado, dilo con la ruta y la línea.

## Objetivo del sistema (contra esto se mide todo)
Estar pendiente y llevar un seguimiento verificable de la evolución del NUEVO SISTEMA FINANCIERO: liquidez, divisas, pagos, ISO 20022, tokenización, stablecoins, CBDC, cadenas (XRPL, Stellar y otras) por caso de uso, regulación y tratados por país, geopolítica, criptografía (incluida la amenaza cuántica y la migración post-cuántica, y cómo afecta a XRP/XLM) e inteligencia artificial (su regulación y su impacto). Joel decide solo: NO des recomendaciones de compra/venta ni órdenes de operar. La tesis de Joel es privada (`privado/`): no la copies al repo público ni mides cada tema contra ella; XRP/XLM son una lente más, no el filtro de todo.

## Reglas obligatorias
1. Empieza con `git pull`. NO hagas `git commit` ni `git push` salvo que Joel escriba «sube»; antes enséñale `git status` y avisa de claves o archivos sensibles; commit y push en comandos separados.
2. El repo es PÚBLICO. Nunca escribas, muestres ni copies claves, tokens o secretos. Nunca desactives la verificación de certificados.
3. No lances workflows ni nada que llame a la API de Anthropic sin pedírselo a Joel (cuesta dinero). Los workflows sin IA (RSS, precios, Truth Social) sí puedes leerlos y proponer cambios.
4. No borres ni reescribas archivos existentes de `cerebro/`: solo añade. No toques `privado/`.
5. Antes de leer código consulta `graphify-out/GRAPH_REPORT.md`. NO leas enteros `app.py` ni `cerebro/apuntes_*.md`; usa Grep o `python scripts/buscar_informes.py "consulta" -n 6`.
6. Cada dato con fuente y fecha; prefiere fuentes oficiales. Etiquetas: [P] primaria, [D] dato, [S] secundaria, [RAZONADO], [ESPECULACIÓN], [VERIFICAR]. Separa HECHOS de OPINIONES. Contrasta caso alcista y bajista. Señala sesgos de la fuente (promoción, conflicto de interés, hype, cuentas anónimas, titulares sin dato). Cuando un subagente o una web te resuma una cita, léela tú en la página oficial antes de escribirla.
7. Si una fuente parece bloqueada, prueba antes la extensión de Chrome (`research/ACCESOS-CHROME.md`); no evadas bloqueos.
8. Dentro de `explorador/`: `leyes-pais.json` es un objeto por línea; `voces.json` usa indent=2 y CRLF sin salto final; `vistas.html` tiene LF y CRLF mezclados (parchea probando ambos). Valida con `PYTHONIOENCODING=utf8 python scripts/revisar_explorador.py` (0 avisos) y regenera con `construir_orbita.py`, `construir_movil.py`, `construir_seguimiento.py`. Si cambias el manual de España, regenera `espana.json` (orden de los `construir_*`).
9. No inflar el planning: antes de crear filas nuevas, cierra las bloqueadas o en parte. Cada tarea nueva o terminada lleva fila en `research/tareas.csv` (con prompt), no en `COLA.md`.
10. Comprueba `get_usage` al empezar y cada ~10 mensajes. Entre 50 y 75 % de contexto no empieces bloques grandes nuevos; al 65-75 % avisa a Joel y entrega un relevo con `python scripts/generar_relevo.py --resumen "..."`. Nunca pases del 85 %.

## Fase 0 – Estado real (no te fíes de resúmenes)
- Lee solo `research/PLANNING.md`, `graphify-out/GRAPH_REPORT.md` y la lista de pestañas de `explorador/vistas.html` (con Grep). Cuenta: pestañas, vistas, JSON de datos, filas de `tareas.csv` por estado, voces, entradas de leyes por país, cadenas, cumbres, bancos centrales.
- Ejecuta `python scripts/seguridad_rapida.py` si `SECURITY_REPORT.md` no tiene fecha de hoy. Si sale 🟡/🔴, avisa a Joel y para.
- Revisa `.github/workflows/` (bots, con y sin IA, coste, frecuencia, fallos recientes con `gh run list`) y las sesiones programadas (`list_scheduled_tasks`, `list_task_runs`): W01–W24 y R00. Para cada una: ¿se ejecuta?, ¿termina?, ¿qué produce?, ¿se pisa con otra?, ¿merece la pena?

## Fase 1 – Auditoría del tablero (pestaña por pestaña)
Para cada pestaña/vista del tablero (Voces, Cadenas, Cumbres, Bancos centrales, Matriz, Bonos, Leyes por país, OTAN/ONU, España, Seguimiento, móvil…):
- Qué contiene, cuándo se actualizó por última vez cada bloque, quién lo actualiza (rutina, bot, a mano o nadie).
- Datos caducados, sin fuente, sin etiqueta, contradictorios entre pestañas, unidades sin explicitar (M$, M€, pb), fechas de «dicho» confundidas con fechas de revisión.
- Huecos: países, instituciones, tratados o capas que deberían estar y no están.
- Usabilidad: espacio desperdiciado, desplegables largos que deberían ser pestañas, tema oscuro con buen contraste, tablet vertical y horizontal. Comprueba en el navegador integrado (`preview_start` con la config `orbita`, puerto 8797; páramelo al terminar).
Entrega una tabla: pestaña · estado (🟢🟡🔴) · problema concreto · arreglo propuesto · coste/esfuerzo.

## Fase 2 – Conexiones que faltan (el valor está en enlazar)
Construye y propón el mapa de causa → efecto entre capas, con datos del propio repo:
- Geopolítica ↔ sistema financiero: sanciones, petróleo/Ormuz/Irán, BRICS y sistemas de pago alternativos, swaps de divisas, corredores, aranceles, cumbres y tratados (qué se firmó, qué falta ratificar, quién lo cumple).
- País a país: cómo avanza cada uno en tokenización, stablecoins, CBDC, ISO 20022, regulación cripto, liquidación en tiempo real; mide el «dicho → hecho» y el retraso medio entre ambos.
- Criptografía: calendario real de migración post-cuántica (NIST, bancos centrales, BIS, Bitcoin BIP-360, XRPL, Stellar), qué está en producción y qué es solo anuncio. Marca [VERIFICAR] lo no contrastado.
- IA: leyes (UE AI Act, EE. UU., China), uso en bancos y mercados, riesgos de seguridad, y su cruce con criptografía y pagos.
- XRP y XLM como lente: evolución técnica (enmiendas, XLS-xx, retrasos), liquidez on-chain, adopción institucional, ETF y flujos, riesgos y contra-argumentos. Sin recomendar nada.
Para cada conexión: ¿ya está en el tablero? Si no, dónde encaja SIN crear una capa nueva (vincularla a una política o tema existente, con periodicidad trimestral/anual cuando proceda).

## Fase 3 – Apartado nuevo: «Mercados» (propuesta de diseño + primer borrador)
Joel cree que las bolsas y las cripto han caído con fuerza (Nasdaq alrededor de −2 % el viernes; Bitcoin por debajo de 50.000 $ y quizá ~41.000 $; XLM ~0,09 $; XRP ~0,60 $; Ethereum ~1.500 $ o menos). TRÁTALO COMO [VERIFICAR] hasta contrastarlo con cierres oficiales y fuentes de precio, con fecha y hora. Propón:
- Qué muestra el apartado (índices, volatilidad, bonos, dólar, oro, petróleo, BTC/ETH/XRP/XLM, flujos de ETF, estrés de liquidez, sentimiento) y cómo se separa «dato» de «interpretación».
- De dónde sale cada dato y si se puede automatizar SIN IA (script o workflow de bajo coste) y con qué frecuencia.
- Cómo se relaciona cada movimiento con noticias del día, con las voces y con el calendario (qué decía quién antes de la caída, qué dijeron los bancos centrales), con las reglas de «titulares con umbral: no es el cierre» (mismo día/hora, intradía, instrumento).
- Un estudio de eventos de caídas anteriores (washouts) si ya hay datos en el repo; si no, diseña qué falta.
Si el diseño es sólido y barato, implementa un primer borrador en el explorador y valida.

## Fase 4 – Automatización: sesiones programadas, workflows y bots
- Inventario completo (nombre, frecuencia, modelo, coste estimado, solapamientos, fallos).
- Problema conocido: varias rutinas (W20, W20b, W21, W22, W23, W24) arrancaban en modo `default`, se quedaban 48-49 min esperando un permiso y se cortaban. Acabo de crear `.claude/settings.json` con una lista de permisos. Comprueba con las ejecuciones de hoy si ha funcionado, qué prompts de permiso siguen apareciendo y propón la lista mínima que falta. NO amplíes permisos peligrosos sin decírselo a Joel.
- Detecta rutinas que se pisan en git (horas, ficheros compartidos) y propón horarios y bloqueos.
- Propón rutinas NUEVAS (nombre, frecuencia, qué hace, fuentes, coste, qué fila de seguimiento actualiza) y rutinas a FUSIONAR o ELIMINAR. Recuerda: el bot de noticias se queda con IA (decisión de Joel, no recortar), y el research diario puede usar hasta ~30 % de sesión.
- Qué se puede pasar de IA a script puro (RSS, precios, calendarios, FedWatch, Treasury, SoSoValue/Farside, XRPL/Stellar, BOE) para ahorrar cuota.

## Fase 5 – Fuentes y extracción
- Recomienda fuentes nuevas por capa (oficiales primero), con URL, formato (API/CSV/PDF/web), si es legible por script o necesita Chrome, periodicidad y sesgo. Prueba al menos las 10 más importantes con una lectura real y deja nota en `research/ACCESOS-CHROME.md` si hace falta Chrome.
- OSINT como arsenal para guerras/sanciones (`research/OSINT-ARSENAL.md`): triangular, no fiarse de una sola cuenta.
- Redes sociales (X, Truth Social, Telegram) solo como fuente [S] marcada.
- Mejoras de extracción: PDFs (IGAE, BIS, FMI), subtítulos de vídeos (`scripts/videos.py`), búsqueda local (`scripts/buscar_informes.py`).

## Fase 6 – Voces y vídeos
- Audita `explorador/voces.json` (≈425 voces): duplicados, voces sin vídeo/fecha/fuente, «dicho → hecho» sin cerrar, plazos vencidos, sesgos sin etiquetar, voces sin `video` o sin `anadido`.
- Revisa el flujo cuando Joel pasa un vídeo: ¿se añade a `voces.json` Y a `leyes-pais.json` (si procede)? ¿Hay informe en `informes/videos/`? Propón mejoras (por ejemplo, cola de vídeos pendientes, extracción automática de afirmaciones comprobables con minuto).
- Lista las 10 voces más influyentes cuyo «dicho» ya podría contrastarse hoy y hazlo con fuente primaria.

## Fase 7 – Verificación independiente
Elige AL MENOS 25 datos del tablero al azar (con muestra de cada capa y de las más antiguas) y reverifícalos con fuente primaria: cuántos están bien, mal o sin poder comprobar. Reporta la tasa de error por capa y por rutina que los escribió. Eso decide en qué rutinas hay que reforzar la verificación.

## Entregables
1. `informes/auditoria/AAAA-MM-DD-auditoria-global.md` con: resumen ejecutivo (máx. 15 líneas), semáforo por pestaña, hallazgos ordenados por gravedad (🔴 corrige ya, 🟡 mejora, 🟢 ok), conexiones propuestas, diseño de «Mercados», inventario y plan de automatización, fuentes recomendadas, verificación (tasa de error) y cosas que NO pudiste comprobar.
2. Cambios pequeños y seguros aplicados directamente (typos, fechas, enlaces rotos, etiquetas, unidades) con la lista de lo tocado. Los cambios grandes, solo propuestos, como filas en `research/tareas.csv` (con prompt y estimación de coste/cuota), priorizadas, sin inflar: cierra antes las bloqueadas/en parte.
3. Regenera `construir_movil.py` y `construir_seguimiento.py` y valida con `revisar_explorador.py`.
4. Al final, un relevo con `python scripts/generar_relevo.py` y la pregunta: «¿Actualizo el Seguimiento y el planning?». Commit y push solo si Joel dice «sube».

Sé directo, sin elogios vacíos, con rutas y evidencias. Si algo no se puede verificar, dilo y márcalo [VERIFICAR].
