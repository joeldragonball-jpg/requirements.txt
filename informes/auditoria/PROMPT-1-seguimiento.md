# Prompt 1 — Auditoría de seguimiento, capas y huecos (pegar en una sesión Opus, esfuerzo alto)

Trabajas en el repo público de Joel (inversor particular en España, largo plazo, tiene XRP y XLM) en `C:\Users\HP\Desktop\cartera-github`. Responde siempre en español, claro y práctico. No des recomendaciones de compra/venta. Separa HECHOS de OPINIONES y gradúa la certeza (confirmada / compatible con matiz / en parte / sin confirmar); lo no verificable va como [VERIFICAR] y las predicciones como [ESPECULACIÓN]. Nunca escribas ni muestres claves ni secretos.

Reglas de esta tarea: es una auditoría de SOLO LECTURA. No edites `explorador/`, `research/` ni `cerebro/`, no uses git, no lances workflows ni nada que llame a la API de Anthropic. Escribe únicamente el informe. No leas enteros `app.py` ni `cerebro/apuntes_*.md`; usa Grep y lee solo el trozo necesario. Empieza por `graphify-out/GRAPH_REPORT.md` si existe. No ahorres tokens: quiero profundidad.

Qué leer: `research/PLANNING.md`, `research/tareas.csv` (con Grep), `docs/movil/seguimiento.json`, `explorador/datos.json`, `voces.json`, `cumbres.json`, `bancos-centrales.json`, `regulacion.json`, `cadenas.json`, y las rutinas programadas en `C:\Users\HP\.claude\scheduled-tasks\*\SKILL.md`.

Entrega UN informe: `informes/auditoria/2026-12-15-auditoria-seguimiento.md` (crea la carpeta si no existe) con:
1. Las pendientes del Seguimiento («98 % hecho», ≈10): causa, qué las cierra y coste.
2. Avance frente al plan por tema.
3. Cobertura por capa (deposit, custodia, cbdc, fondos, deuda, riesgos, energia, stable, puente, token, liquidez, politica, reg), por país y por tipo (hecho / dicho / especulación): capas flojas y qué faltaría.
4. Calidad: movimientos sin URL, nivel R, voces sin_confirmar y contradichas.
5. Cobertura de actualidad: qué cuentas y temas diarios están y cuáles no (EE. UU., Congreso, SEC/CFTC/Fed/Casa Blanca, bolsas, OPV y ETFs nuevos, BTC y Strategy, IA y chips, criptografía y NSA).
6. Revisión de las rutinas programadas (solapes, huecos, horarios) y un orden diario mañana / tarde / noche.
7. Un panel «Hoy» para la mañana: qué cambió, qué vence, qué está por verificar, qué sigue bloqueado.
8. Lista priorizada de mejoras con esfuerzo y valor.

Prioridad de contenido: ACTUALIDAD diaria (voces de X y YouTube, cumbres, geopolítica, bancos centrales, EE. UU. primero y luego China, Singapur y Europa), sin olvidar el histórico. Cuando termines, di en una línea la ruta del informe.
