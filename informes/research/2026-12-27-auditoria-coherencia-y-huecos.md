# W08 · Auditoría mensual de coherencia y huecos (27-dic-2026)

Muestreo con scripts, hecho a petición el domingo 27-dic (la rutina programada es el miércoles 30) con Sonnet. No es una revisión línea a línea ni una relectura de informes. `revisar_explorador.py`: 0 avisos (13 capas, 1148 movimientos). `validar_ids.py`: 565 ids, 0 fallos.

## Hallazgos nuevos
| Id | Gravedad | Hallazgo | Estado |
|---|---|---|---|
| D1 | Baja | ES euro digital sin `url`. | Corregido: página del BCE, leída el 26-dic [P]. |
| D2 | Baja | Dos eventos para el mismo informe mensual de la AIE del 11-dic (`ev-2026-12-11-aie-informe-mensual-petroleo` y `ev-2026-12-11-aie-informe-petroleo`). | Abierto: unir en uno. |
| D3 | Baja | Enlace 404 nuevo en la voz v291 (aol.com, Citi y bitcoin). | Abierto: `voces.json` lo edita otra sesión. |
| D4 | Baja | El canal «Despeja La X (David Martínez)» aparece con muchas grafías en `quien`; cualquier recuento por voz sale partido. | Abierto: normalizar. |
| D5 | Media | Tipos de Singapur y BRICS con nivel P y sin `url`. La página de la MAS estaba en mantenimiento; BRICS resume varios bancos. | Abierto. |
| D6 | Media | Plazos de voces que vencen el 31-dic (v014, v041, v286, v287, v290, v291, v447, v456, v761). | Abierto: cerrarlos el 1-ene o el 2-ene. |

## Hallazgos del 25-nov
- **Cerrados:** A2 (HK ETF ya tiene `url`), A5 (94 de 792 voces son de Despeja La X; antes 188 de 244), B1 (el texto de la CNV en argentina.gob.ar responde 200).
- **Abiertos:** A3 (6 celdas con etapa sin `url`: UE ETF, Indonesia stablecoins, marco legal y tokenización, Egipto CBDC, Etiopía custodia), A7 (38 de 263 celdas sin etapa; más en Irán 4, Argentina, El Salvador y México 3), B2, B3, B4.
- **No revisado:** A4.

## Enlaces
`comprobar_enlaces.py`: 980 enlaces, 841 correctos, 121 con 403 (anti-bot, no rotos), 1 404 (D3), 1 410 (cryptonews.net), 4 502 y 6 sin respuesta.

## Coherencia
- Sin ids ni eventos duplicados por id. Las dos subastas del 12-abr-2027 no son duplicado (3 y 10 años).
- Los eventos de las próximas reuniones de la Fed, BoJ, Copom, RBI, BoE y Canadá existen. En reuniones de dos días el calendario usa a veces el primer día y el radar el de la decisión.
- No se han comparado cifras entre informes ni buscado niveles P inflados más allá de la lista de dominios.

## Tareas vigiladas
Sin fuente primaria nueva en C230 (IPVA 2025: lo último hallado es el de 2024), C245, C267 (Plume: solo prensa) y C275: revisión aplazada al 26-ene-2027. C61 y C331 no se han buscado y conservan su fecha.

## Dos cosas a vigilar
1. El cierre de los plazos del 31-dic (D6).
2. Los dos tipos con nivel P sin enlace (D5).
