# Órbita · usabilidad móvil, ronda 5 (2026-12-15)

Archivo editado: `explorador/vistas.html` (solo CSS + JS de vistas; no se tocan `explorador/*.json`, `mapa.html` ni `explorador.py`). Reconstruido con `construir_orbita.py`; `revisar_explorador.py` = 0 avisos. Sin commit.

## Qué cambia (móvil ≤820 px y tablet táctil ≤1366 px; en escritorio con ratón no cambia nada, comprobado a 1280×800)
- **Barra fija de secciones** (`movilSecc`) en Resumen, Capas, Calendario, Matriz y Países: chips «Todo / sección 1 / sección 2…», «Ir a…» (sustituye al índice largo de anclas) y botón ⊟ «plegar todo». Solo se ve **una sección a la vez**; «Todo» recupera la página completa.
- **Un solo desplegable abierto** por grupo (acordeón) en esas vistas y en Voces.
- **Calendario**: filtros (tema, capa, país, cartera, .ics) en un desplegable «Filtros del calendario»; cada mes pasa a desplegable «2026-12 · 34 fechas».
- **Matriz**: en ≤560 px deja de ser 26 tarjetas (~11 000 px) y es una tabla de calor con cabecera y columna «País» fijas, desplazable en horizontal (alto máx. 72 vh).
- **Tablas** de las 5 vistas: cabecera fija y alto máx. 68 vh con scroll propio.
- **Voces**: 10 voces por página en móvil (antes 40), notas explicativas en «Cómo leer las voces», «Más filtros» cerrado salvo filtros activos.
- **Barra superior global**: buscador + País/Tema/Certeza en una fila; cambios 30 d, densidad y tamaño de letra en «Más opciones».
- Texto 15 px en estas vistas, mínimo 13 px en `small`; tema oscuro intacto; botones ≥40 px.

## Altura de cada vista a 390×844 (antes → después)
Resumen 14 622 → 2 348 px · Capas 28 411 → 2 514 · Calendario 18 762 → 1 485 · Matriz 17 002 → 2 183 (con la tabla) · Voces 13 797 → 4 183 · Países 14 941 → 749 (sección inicial; el resto, por chips). A 768×1024: 1 079 / 1 827 / 1 286 / 2 649 / 2 261 / 617.

## Capturas verificadas (navegador integrado)
1. Calendario 390: barra con chips + «Ir a…» + ⊟ fija bajo la cabecera; filtros plegados.
2. Matriz 390 (tras scroll): tabla de calor con «País» fijo y cabecera fija, chips pegados arriba.
3. Países 768: chips Todo/Cómo va cada bloque/España/Comparar; sin desborde horizontal.
4. Barra superior 390: buscador y tres selectores en una fila + «Más opciones».
Sin errores de consola; sin desborde horizontal en ninguna de las 6 vistas.

## Límites
- La rama táctil 1280×800 (`hover:none`) usa la misma lógica, pero el emulador no simula `hover:none` en esa anchura: verificada la lógica a 390 y 768, y que 1280 con ratón queda igual. Conviene mirarla en la tablet real.
- Voces conserva su propia subbarra (Voces / Pistas) y no usa chips; el scroll lo reduce la paginación de 10.
- Países: la sección «España» sigue siendo muy larga dentro; se navega con «Ir a…» y el acordeón.
