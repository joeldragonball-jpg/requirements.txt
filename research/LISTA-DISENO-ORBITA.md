# Lista de comprobación de diseño de la Órbita (26-dic-2026)

Para pasar antes de dar una vista por buena. Sale de las reglas ya dichas para este proyecto, de [REPASO-TABLET-2026-12.md](REPASO-TABLET-2026-12.md) y de la [guía de cifras](GUIA-ESTILO-CIFRAS.md). Las marcadas con **(propuesta)** son mías y no están acordadas.

## Dónde se comprueba
- [ ] Tablet **horizontal, 1280×800**. De paso, 1280×700 (con las barras del navegador) y 1024×768.
- [ ] PC. El móvil no se revisa para la Órbita: allí se usa la app de Seguimiento.
- [ ] Con dedo (simulado o real), no solo con ratón.
- [ ] Sobre `docs/orbita/` recién construida, recargando con `?v=N` para no ver la copia vieja.

## Ancho, alto y espacio
- [ ] La página no tiene scroll lateral.
- [ ] Una tabla ancha se desliza ella sola: el título y las pestañas no se mueven.
- [ ] Si hay más columnas a la derecha, se nota (aviso o columna cortada a propósito) y la primera columna queda fija **(propuesta)**.
- [ ] Sin huecos ni columnas vacías; mapas y diagramas a todo el ancho y legibles enteros.
- [ ] El primer dato se ve sin desplazar; antes de él, como mucho 200 px **(propuesta)**.
- [ ] Lo importante va arriba. Contenido largo: pestañas o selector, no una página interminable.
- [ ] Las listas largas entran cerradas.
- [ ] Una vista no pasa de unas 5 pantallas de alto al abrirse **(propuesta)**.
- [ ] Sin cajas con scroll propio dentro de la página, salvo tablas **(propuesta)**.

## Dedo
- [ ] Todo lo que se toca mide **44×44 px** como objetivo. Mínimo absoluto, 24×24 px ([WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)). Android recomienda [48 px](https://web.dev/articles/accessible-tap-targets).
- [ ] Separación de 8 px entre botones vecinos **(propuesta)**.
- [ ] Nada depende de pasar el ratón; los textos dicen «Toca», no «Pasa el ratón».
- [ ] Los cuadros flotantes salen al tocar, no quedan bajo el dedo, se cierran al tocar fuera y no tapan el dato.
- [ ] Ningún botón flotante tapa cifras.
- [ ] La explicación de algo pulsado sale en un panel debajo, sin saltar lejos.

## Pestañas y navegación
- [ ] Pestañas en **una sola fila**, con scroll horizontal si no caben. Nunca en varias filas.
- [ ] Como mucho dos niveles de pestañas **(propuesta)**.
- [ ] Nombres cortos escritos a mano, no cortados por número de letras.
- [ ] Al saltar a una sección, la barra de arriba no tapa el título.
- [ ] En tablet el menú lateral empieza cerrado.
- [ ] Un mismo tipo de botón en todas las secciones **(propuesta)**.

## Cifras
- [ ] **Unidad en cada celda** (`145,3 M$`), no en la cabecera.
- [ ] `M` son millones y `mil M` miles de millones; nunca `B` ni `MM`.
- [ ] Coma para decimales y punto para miles, también con 4 cifras (`9.332`).
- [ ] Espacio antes del `%`.
- [ ] Toda cifra con fecha y fuente.
- [ ] La etiqueta del periodo es la del dato (no poner «hoy» a un cambio de 5 días).
- [ ] La misma cifra no sale distinta en dos pantallas (`python scripts/coherencia.py`).

## Letra, color y gráficos
- [ ] Tema **oscuro** por defecto. El contraste se mejora dentro del oscuro.
- [ ] Nada por debajo de **12 px** en tablet; texto de lectura, 14 px o más **(propuesta)**.
- [ ] El color no es la única señal: acompañar con signo o palabra **(propuesta)**.
- [ ] Gráficos con el ancho real de su caja.
- [ ] El gráfico de velas aprovecha la pantalla; «Datos» sigue siendo un desplegable, no un bloque fijo.
- [ ] Mientras carga se ve algo útil (nombre y último cierre), no una pantalla vacía.

## Texto
- [ ] Se entiende sin saber el tema: qué es cada sigla y de qué ley o informe se habla («En claro:»).
- [ ] Fichas cortas: unas 3 líneas y el resto en «Ver completo».
- [ ] Hecho, opinión y especulación se distinguen; lo no confirmado dice qué se miró y qué falta.
- [ ] Sin textos de prueba en el pie.
- [ ] Nada privado: el repositorio es público.

## Velocidad
- [ ] Se anota el peso de `docs/orbita/index.html` antes y después.
- [ ] Una vista no pide archivos de cosas que no se ven (grupos cerrados no descargan velas).
- [ ] Lo que se toca pasa por delante en la cola de descargas.

## Choque entre dos reglas
«Pestañas o selector, no desplegables apilados» y «una sola ficha con un desplegable» (Empresas) conviven así: **pestañas** si caben en una fila deslizable sin perderse (hasta unas 10); **desplegable con «Anterior» y «Siguiente»** si son muchas (41 empresas). **(propuesta)**
