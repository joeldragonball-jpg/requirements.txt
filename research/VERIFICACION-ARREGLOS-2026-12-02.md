# Arreglos baratos de verificación de noticias (2-dic-2026)

Origen: `research/AUDITORIA-VERIFICACION-NOTICIAS.md` §3.4. Sin commit, sin API, sin red.

## Cambios
- **Vista PC** (`explorador/vistas.html`, `verifNoticia`/`pNoticias`): cruce con `eventos/verificados.json` por «contiene» (>= 25 caracteres normalizados, sin tildes ni mayúsculas) y fecha del registro a ±3 días de la noticia (si el registro trae fecha). Siempre hay etiqueta: «Verificado: confirmado/matizado/dudoso/desmentido · Verificado por Claude con [con], [verificado]» o «Sin contrastar». Ya no se da por confirmada una fuente primaria sin registro (el tipo de fuente sigue visible aparte). Título: «Antigüedad de la noticia».
- **Móvil** (`docs/movil/index.html`, `etqNoticia`; `scripts/construir_movil.py` añade `f` y `v` a `verificados`): mismo cruce; «Sin contrastar» cuando no hay registro.
- **`scripts/noticias_a_orbita.py`**: una noticia con verificación no se archiva ni por caducidad ni por tope (el tope se supera solo por las verificadas). `CADUCA_DIAS` sin cambios. No se ejecutó en real (solo `--simular`).
- **Nuevo `scripts/noticias_pendientes_verificar.py`** (`-n N`, `--json`): noticias vigentes de la Órbita (`explorador/datos.json`, origen noticia) sin registro, por capa, nota y fecha, con título, fecha, fuente y URL.

## Pruebas
- `construir_movil`, `construir_seguimiento`, `construir_orbita` regenerados; `revisar_explorador.py`: 0 avisos.
- Navegador (docs en :8796): Órbita > Noticias muestra 185 etiquetas (13 «Verificado: …», el resto «Sin contrastar»); móvil muestra «Sin contrastar».
- Pendiente (auditoría): registro por id, rutina W23, aviso en Telegram, móvil con 40-60 noticias.
