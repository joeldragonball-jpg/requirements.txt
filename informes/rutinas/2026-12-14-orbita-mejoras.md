# Órbita: mejoras de uso (14-dic-2026)

Parte de las molestias B1-B7 de `2026-12-14-aud-orbita.md`. Archivos tocados: `explorador/mapa.html` (barra de pestañas, que no estaba en el encargo pero es donde vive) y `explorador/vistas.html`; regenerado `docs/orbita/index.html`. Sin commit ni push. No se han editado JSON de datos a mano.

## Cambios

| Molestia | Cambio |
|---|---|
| B1 pestañas que no caben | Desde 700 px se reparten en varias filas (a 1280: 16 de 16 a la vista, 2 filas). En móvil, dos filas con desplazamiento lateral (6 enteras a la vista). |
| B2 índice «Ir a:» cortado | Con más de 8 entradas y 700 px o más: varias filas, sin fijar arriba. En móvil sigue en una tira deslizante. |
| B3 páginas largas en móvil | Noticias: 8 por columna (20 en ancho) y botón «Ver más». España y Paneles (solo móvil): abierto el primer bloque; lo que abras o cierres se recuerda. |
| B3 (de paso) | En España no se respetaba lo que dejabas cerrado (se reabría solo); ahora sí. |
| B4 glosario tapa cifras | En móvil es un icono de 44 px y hay margen al final. Sigue flotando sobre el contenido al desplazarse. |
| B7 cumbre del día como «celebrada» | Nuevo grupo «Hoy (aún sin cerrar)». |

## Medido (Chrome sin ventana sobre el HTML local; no el navegador integrado)

- 1280×800 y 375×812, las 16 pestañas: sin desborde horizontal, sin elementos fuera de la pantalla, sin errores de consola.
- Alto en móvil: Noticias de unos 70.000 px (cifra de la auditoría) a 10.458; España de 33.026 a 3.592; Paneles de 42.605 a 3.827.
- `revisar_explorador.py`: 0 avisos.
- Capturas revisadas: Resumen y Paneles en móvil; Paneles y Cumbres en 1280.

## No comprobado

- No probado en tablet ni móvil reales, ni dentro de la app Streamlit.
- El recordar qué bloque abres en España/Paneles no se ha probado con clics.

## Sin tocar

- Siguen largas en móvil: Capas (28.554 px), Calendario (18.935), Matriz (17.744), Resumen (15.953), Países (15.665), Voces (14.848). Piden sub-pestañas, es un rediseño.
- B5 (rótulos pequeños en gráficos SVG en móvil): requiere rehacer los gráficos.
- B6: ya aplicado en la auditoría.
- C1-C6: datos no mostrados; fuera de este encargo.
- Contraste: la auditoría no halló casos por debajo de 3,5:1; no se cambió.
- Cumbres de varios días (G20 14-15 dic): sin fecha de fin en el JSON, mañana pasará a «Ya celebradas».
- Huecos vacíos: no se hizo una revisión visual pestaña por pestaña.
