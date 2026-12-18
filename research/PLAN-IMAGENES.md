# Plan de imágenes de la Órbita: qué foto va con qué noticia (18-dic-2026)

Principio: la imagen debe **explicar** la noticia, no decorarla. Un hueco vacío es mejor que una foto que no tiene que ver.
Orden de decisión (la primera regla que encaje gana; está en `explorador/vistas.html`: `bannerEntidad`, `colTipos`, `entidadDe`, `collage`).

| Si la noticia habla de… | Imagen |
|---|---|
| Un banco central + decisión de tipos + cifra | **Collage**: bandera + cifra grande (▲ sube rojo / ▼ baja verde / = mantiene azul) + cara del gobernador (`colTipos`) |
| Un banco central (otro tema) | Collage: bandera + sello/edificio + gobernador (Bancos centrales) |
| Ormuz, UKMTO | Foto de satélite/astronauta del estrecho, petrolero o costa del Golfo (tema `ormuz`, alias `ormuz_sat`, `petrolero`) |
| Petroleros, buques-tanque | Petrolero en el mar (`petrolero`) |
| Petróleo, crudo, Brent | Petrolero, refinería, balancín (`petroleo`) |
| Mercantes, graneleros | Buque de carga (`buque`) |
| Puertos, contenedores | Grúas y terminal (`puerto`) |
| Una persona (Trump, Powell…) en un post | Cara en la **cabecera** de la tarjeta (una sola vez); el banner solo lleva la imagen del tema o, si no hay, el degradado de la plataforma (Truth Social morado, X negro) |
| Una entidad con nombre (SEC, USDC, ONU…) | Logo/sello sobre fondo difuminado |
| Un país | Bandera + foto de su capital/edificio de gobierno |
| Nada concreto | Sin banner |

## Qué falta (por orden)
1. Cifra grande para IPC, PIB, paro y nóminas ya hecha (`colMacro`); bolsas y precios también (`colMercado`).
2. Foto de satélite real de Ormuz si Wikimedia la da (consultas en `construir_fotos_tema.py`, tema `ormuz_sat`).
3. Fotos propias de bolsa, diplomacia, Ucrania e Israel (0–1 hoy).
4. Gráfico mini (vela o línea) en la tarjeta cuando la noticia habla de un precio.
5. Mandatarios pasados (faltan datos de predecesores).

## Mantenimiento
La rutina W26 (3 veces al día) ejecuta `scripts/mantener_imagenes.py`, lee `research/imagenes-huecos.md` y añade consultas o títulos de Wikipedia donde haya huecos.
Cuando una noticia salga con una imagen que no encaja, anota la frase y la regla que debía ganar aquí abajo y se corrige en `TEMAS_RX`/`BANCOS_RX`.
