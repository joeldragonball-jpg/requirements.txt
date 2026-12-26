# Repaso de la Órbita en tablet horizontal (26-dic-2026)

Revisadas las 21 vistas a 1280×700 y 1280×800. Las capturas y medidas de este informe son de la versión publicada ese día.

**Estado: los puntos 1 a 4 están aplicados en `explorador/`, sin publicar.** Falta regenerar `docs/orbita/` cuando Joel diga «sube». Los puntos 5 y 6 y los de cada sección siguen como propuesta.

| Medido con dedo simulado | Antes | Ahora |
|---|---|---|
| Empresas, pantallas de alto (1280×800) | 56 | 4 |
| España › Presupuesto, pantallas de alto (1280×700) | 108,8 | 36,4 |
| Tiempo hasta ver la vela pulsada, en local | 4,4 s | 0,1-0,4 s |
| Archivos de velas pedidos en Mercados | 230 o más | unos 60 |
| Ancho para el contenido, de 1280 px | 1114 px | 1266 px |

Cómo ha quedado:

- **Empresas y grupos de valores:** un desplegable con «Anterior» y «Siguiente», y una sola ficha o tabla a la vista. Los ministerios siguen en lista, cerrados, y se abre uno cada vez. Vale también para el PC.
- **Menú:** en tablet empieza siempre cerrado; en el PC se recuerda como se dejó.
- **Glosario:** en la barra de arriba, o en el menú si está abierto. Por debajo de 900 px sigue flotante.

Las rutas `vistas.html` y `mapa.html` son las de `explorador/`. Los números de línea valen para el commit `40c8bc4e`.

## Lo principal

Ninguna vista se sale de ancho como página. Lo que molesta en la tablet viene casi todo de seis causas comunes, así que se arregla una vez y mejora en todas las secciones:

| Orden | Problema | Arreglo | Tamaño del cambio |
|---|---|---|---|
| 1 | Las páginas son larguísimas porque todo sale desplegado: Empresas mide 56 pantallas y España › Presupuesto, 108 | Dejar cerradas las fichas largas con la clase `cerrado-por-defecto`, que ya existe | Pequeño |
| 2 | Al entrar en Mercados se piden al menos 230 archivos de velas (15 MB) y la vela que tocas espera en la cola | Lo arregla el punto 1; además, dar prioridad a la vela pulsada | Pequeño |
| 3 | Los botones del menú lateral miden 26 px de alto y el menú quita 146 px de ancho | Menú cerrado al entrar en tablet y botones de 44 px | Pequeño |
| 4 | El botón flotante «Glosario» tapa cifras y texto en casi todas las vistas | Pasarlo a la barra de arriba | Pequeño |
| 5 | Antes del primer dato se gastan entre 310 y 600 px de los 688 útiles | Una sola barra, tamaño de letra en ajustes e introducción plegada | Medio |
| 6 | Las tablas anchas se cortan sin avisar y el botón «Ver velas» duplica la altura de las filas | Tocar la fila entera, menos columnas y un aviso visible de «hay más a la derecha» | Medio |

## Cómo se ha mirado

- **Órbita publicada** (`docs/orbita/`), servida en local. Coincide con el código actual de `explorador/`.
- **Navegador:** un Chrome aparte con pantalla táctil simulada para recorrerlo todo, porque el navegador integrado no simula el dedo a 1280 px. En el integrado se repitieron Resumen a 1280×800 y la ventana de velas.
- **Capturas:** primera pantalla de las 21 vistas en los dos tamaños, desplazamiento por las vistas largas (hasta 14 pantallas por vista) y unas 70 pestañas interiores. Miradas a su tamaño real de 1280 px. Aquí se guardan 33.
- **Medidas:** tamaño de cada botón, tablas más anchas que su caja, zonas con scroll propio, letra por debajo de 11 px y altura total.
- **Referencia para el dedo:** 44×44 px como objetivo; el mínimo de la norma WCAG 2.2 (nivel AA) es 24×24 px.

**Sin comprobar:** la tablet real de Joel; las pestañas interiores de cada país en Leyes, salvo Hong Kong; y Empresas más allá de la pantalla 14.

## Problemas comunes a todas las vistas

### 1. Todo se abre desplegado

![España, Presupuesto: ministerio desplegado con sus tablas](repaso-tablet-2026-12/24-espana-presupuesto.jpg)

- **Causa:** `vistas.html:6017` abre solo cualquier desplegable que no lleve la clase `mas` o `cerrado-por-defecto`. Se hizo a propósito el 15-nov para no esconder cosas, pero desde entonces las listas han crecido mucho.
- **Efecto a 1280×800, en pantallas de alto:** Empresas 56 · Stablecoins y otros datos 22,5 · Leyes 20,8 · Noticias 17,7 · España 13,9 · Cadenas 13,3 (hasta 24,9 en «Pagos y rendimientos») · Deuda 11 · Cumbres 10 · Voces 9,7 · Mercados 9,3. España › Presupuesto llega a 108,8 y Justicia a 26,1 (medidas a 700).
- **Arreglo:** poner `cerrado-por-defecto` a las 41 fichas de empresa, a los ministerios y a los grupos de «Todos los valores con velas». Mejor aún: un selector arriba y una sola ficha a la vista.

### 2. La vela que tocas espera a otras 230

![Ventana de velas con el texto Cargando y el resto vacío](repaso-tablet-2026-12/11-velas-cargando.jpg)

- **Causa:** consecuencia del punto 1. Al abrirse solos los grupos de valores (`vistas.html:3488-3500`), cada uno pide las velas de todos sus valores.
- **Efecto:** 4,4 segundos hasta ver el gráfico, incluso en local y sin internet de por medio. Mientras, una pantalla vacía con «Cargando…». Una vez cargada, [la ventana de velas aprovecha bien la pantalla](repaso-tablet-2026-12/33-velas-cargada.jpg).
- **Arreglo:** grupos cerrados al entrar y que la vela pulsada pase por delante de las demás. Mientras llega, enseñar nombre y último cierre, que ya están en la página.

### 3. Menú lateral pequeño y siempre abierto

![Menú lateral abierto con botones de 26 px](repaso-tablet-2026-12/01-resumen.jpg)

- **Causa:** `mapa.html:26-33` da a los botones poco relleno. La regla táctil de 40 px (`mapa.html:23`) solo cubre `#pest`, la barra que en este ancho no se ve.
- **Efecto:** subsecciones de 126×26 px, secciones de 33 px, «Cerrar menú» de 25 px, «Oscuro» y «Claro» de 23 px. El último tercio de la columna está vacío, así que sitio hay. Abierto, el contenido se queda en 1114 px de 1280.
- **Arreglo:** cerrado al entrar en tablet. Ya funciona bien así: [todo cabe en una fila arriba](repaso-tablet-2026-12/32-menu-cerrado-glosario.jpg). Y 44 px de alto cuando se abre.

### 4. «Glosario» tapa el contenido

![El botón Glosario encima de la columna 1 año](repaso-tablet-2026-12/12-empresas.jpg)

- **Causa:** `vistas.html:479` lo fija abajo a la derecha con 109×44 px. Solo se reduce a icono por debajo de 700 px (`vistas.html:360`).
- **Efecto:** tapa la columna «1 año» en Empresas, «Bajo su máximo» en Mercados y texto en casi todas. [Si se deja abierto, el panel sigue encima al cambiar de sección](repaso-tablet-2026-12/32-menu-cerrado-glosario.jpg).
- **Arreglo:** llevarlo a la barra de arriba, y cerrar el panel al cambiar de sección.

### 5. Demasiado preámbulo antes del primer dato

![Mercados: barra en dos filas, frase, pestañas y texto antes de la tabla](repaso-tablet-2026-12/09-mercados.jpg)

- **Causa:** se apilan la barra de búsqueda y letra (`vistas.html:599-606`, una o dos filas), la frase de entrada, las pestañas y un párrafo de «cómo leerlo».
- **Efecto, altura a la que empieza el primer dato:** Empresas 605 px · Mercados 507 · Stablecoins y otros datos 498 · España 391 · Calendario 387 · Historia 374 · Deuda 342 · Noticias 314 · Matriz 313. En Cadenas, Calendario, Historia y Método la barra solo sirve para el tamaño de letra.
- **Arreglo:** una sola barra de 52 px; tamaño de letra y modo oscuro dentro de un botón de ajustes; el párrafo, plegado bajo «Cómo se lee».

### 6. Tablas cortadas sin aviso

![Tabla de índices: gráfica cortada y botón Ver velas que agranda la fila](repaso-tablet-2026-12/10-mercados-tabla-indices.jpg)

- **Causa:** la barra de scroll mide 3 px (`vistas.html:8`) y la única pista es un degradado de 36 px (`vistas.html:53`). «Ver velas» es un botón de 40 px dentro de la celda del nombre.
- **Efecto:** en Mercados la columna de «últimos cierres» queda fuera, la fecha se parte en dos líneas y caben unas 7 filas por pantalla. También se cortan las tablas de España (hasta 2135 px en 1072), Países, Stablecoins y otros datos, ETF y Cadenas › Interconexión.
- **Arreglo:** abrir las velas tocando la fila entera, fecha corta («24 dic»), y quitar o agrupar columnas. Donde no quepa, la primera columna fija y un botón «más columnas».

### 7. Otros detalles repetidos

- **Botones distintos en cada sección:** pastillas de 30-35 px, cuadrados de 40 px y pestañas redondas con texto amarillo. Conviene un único componente de 44 px en una fila.
- **El «?» del glosario sale ovalado** (22×40 px): `vistas.html:368` obliga a 40 px de alto y `vistas.html:483` fija 22 de ancho. Hay que excluirlo de la regla y darle 44×44 px de zona táctil.
- **Zonas con scroll dentro de la página:** el panel derecho de Línea de tiempo y Matriz (`vistas.html:88`) y las tablas de Cadenas (535 px visibles de 10 716 en Interconexión).
- **Textos de ratón:** «Pasar el ratón enseña un resumen» y similares en Matriz, Deuda, Stablecoins y otros datos (`vistas.html:1191`, `1484`, `1746`, `2611`). En tablet debe decir «Toca».
- **Texto de pruebas:** el pie enseña «Pantalla: 1114×688 px» en todas las vistas (`vistas.html:1466`).

## Problemas de cada sección

| Sección | Qué pasa | Causa | Arreglo | Captura |
|---|---|---|---|---|
| Resumen | El titular ocupa 10 líneas (unos 400 px) y empuja el resto fuera | La primera noticia va entera en letra de titular | Titular de 2-3 líneas y el resto en cuerpo normal | [ver](repaso-tablet-2026-12/01-resumen.jpg) |
| Resumen | Mitad derecha vacía al bajar; enlace «Todas las noticias» de 21 px | Dos columnas de altura muy distinta; `vistas.html:576` | Repartir los bloques entre las columnas; enlace de 44 px | [ver](repaso-tablet-2026-12/02-resumen-hueco.jpg) |
| Noticias | La cifra de la ilustración se parte en «2,/5/%» y sale cortada | La composición de tres imágenes no cabe en columnas de 350 px | Con menos de 400 px, cifra sola y sin foto | [ver](repaso-tablet-2026-12/04-noticias.jpg) |
| Noticias | Párrafos enteros en negrita: 3 noticias por pantalla | Todo el texto va como título | Primera frase en negrita y el resto plegado | [ver](repaso-tablet-2026-12/04-noticias.jpg) |
| Calendario | Pestañas con el nombre cortado y sitio libre al lado | `vistas.html:1377` corta a 24 letras | Nombres cortos escritos a mano: «Próximas», «Ya pasó», «Oficiales» | [ver](repaso-tablet-2026-12/05-calendario.jpg) |
| Calendario | Tarjetas altas con botones hinchados; al saltar a un mes la barra tapa la primera tarjeta; enlaces «↗» de 16 px | Regla de 40 px sobre botones de 11 px (`vistas.html:368`); falta margen al saltar | Etiquetas que no sean botón, `scroll-margin-top` y enlace con texto | [ver](repaso-tablet-2026-12/06-calendario-mes.jpg) |
| Línea de tiempo | Unos 500 de 688 px son filtros; el eje repite «2026-12» cuatro veces | 13 casillas siempre abiertas; el eje solo escribe el mes | Filtros plegados y eje con día («4 dic», «11 dic») | [ver](repaso-tablet-2026-12/07-tiempo.jpg) |
| Historia | Buscador blanco en pantalla oscura | El campo se crea sin estilo en `vistas.html:3633` | Mismo estilo que el buscador de arriba | [ver](repaso-tablet-2026-12/08-historia.jpg) |
| Empresas | El mapa engaña: Exxon (1,1 %) se ve unas 4 veces más ancha que Apple (8 %) | Los cuadros sobrantes se estiran hasta llenar la fila (`vistas.html:3590-3591`) | Un mapa de áreas de verdad, o barras por peso | [ver](repaso-tablet-2026-12/12-empresas.jpg) |
| Empresas | 15 índices en tres filas de botones | Lista de pastillas | Un desplegable o los 5 más usados y «más» | [ver](repaso-tablet-2026-12/12-empresas.jpg) |
| Deuda | La tabla de colores va bien; los puntos básicos salen por debajo de 11 px | Letra secundaria pequeña | Subir a 12-13 px | [ver](repaso-tablet-2026-12/13-deuda.jpg) |
| Bancos centrales | 20 botones en cuatro filas y una foto de 250 px: ni un dato en la primera pantalla | Lista completa y banda de fotos | Desplegable de banco; en lugar de la foto, tipo, última decisión y próxima reunión | [ver](repaso-tablet-2026-12/14-bancos.jpg) |
| Cadenas | Las 9 pestañas caben en una fila, pero hay 250 px de texto antes | Dos introducciones seguidas | Dejar una y plegarla | [ver](repaso-tablet-2026-12/15-cadenas.jpg) |
| Cadenas › Matriz | Filas de 157 px para una sola letra | La columna «Uso del token» apila seis etiquetas y estira la fila | Resumir esa columna en una línea y el detalle en la ficha | [ver](repaso-tablet-2026-12/16-cadenas-matriz.jpg) |
| Cadenas › Interconexión | 104 enlaces pequeños y muchísimo texto en tres columnas estrechas | Fichas largas abiertas dentro de una caja con scroll | Lista de redes a la izquierda y una ficha a la derecha | [ver](repaso-tablet-2026-12/17-cadenas-interconexion.jpg) |
| Matriz por país | Cabeceras montadas: «Tokenización» pisa a «Custodia» | Columnas fijas de 70 px (`vistas.html:62`) para textos de hasta 89 px | Letra de 12 px y nombres cortos («Token.», «IA»), o quitar el panel derecho hasta que se toque una celda | [ver](repaso-tablet-2026-12/18-matriz.jpg) |
| Stablecoins y otros datos | Índice de 16 enlaces en cuatro filas, con títulos cortados | Se generan con el título completo | Pestañas por tema, una fila | [ver](repaso-tablet-2026-12/19-paneles.jpg) |
| Stablecoins y otros datos | Filas el doble de altas por el botón «Ver velas» | Igual que en Mercados | Tocar la fila | [ver](repaso-tablet-2026-12/20-paneles-tabla.jpg) |
| Leyes y EE. UU. | Tres niveles de pestañas; fuentes por debajo de 11 px | País, bloque y tema a la vez | País en desplegable y una fila de temas | [ver](repaso-tablet-2026-12/21-leyes.jpg) |
| Cumbres | Una cuadrícula de 14 botones llena la primera pantalla | Se listan todas las cumbres | Última y próxima a la vista; el resto en un desplegable | [ver](repaso-tablet-2026-12/22-cumbres.jpg) |
| España | 13 pestañas en tres filas; al deslizar una tabla se mueve también el título | Lista larga; el scroll lateral lo lleva el bloque entero y no la tabla | Agrupar en 5-6 pestañas y dar scroll solo a la tabla | [ver](repaso-tablet-2026-12/23-espana.jpg) |
| Geopolítica | Una dirección web entera cortada dentro de una tarjeta; las pestañas de temas quedan dos pantallas más abajo | Texto sin partir; orden de los bloques | Enlace con nombre y pestañas arriba | [ver](repaso-tablet-2026-12/25-geopolitica.jpg) |
| Países | «Comparar todos los países» abre una página vacía con un desplegable cerrado; sale el botón «AlemaniaFM» | `vistas.html:2943` lo deja cerrado también al entrar por su pestaña; `1377` junta nombre e iniciales | Abrirlo al entrar y tomar solo el nombre | [ver](repaso-tablet-2026-12/26-paises-comparar.jpg) |
| Voces | Unos 590 px de filtros antes de la primera tarjeta; cinco o seis filas de etiquetas en cada una | Todos los filtros a la vista; cada dato es una etiqueta | Buscador y un botón «Filtros»; en la tarjeta, quién, cuándo y estado | [filtros](repaso-tablet-2026-12/27-voces.jpg) · [tarjetas](repaso-tablet-2026-12/28-voces-tarjetas.jpg) |
| Método | Bien | | | [ver](repaso-tablet-2026-12/29-metodo.jpg) |
| Capas · Cripto, oro y ETF | Existen pero no están en el menú; se marca «Hoy» como sección activa | No figuran en la lista del menú | Decidir si se añaden o se retiran | [capas](repaso-tablet-2026-12/30-capas.jpg) · [activos](repaso-tablet-2026-12/31-activos.jpg) |

## Fallos de datos vistos de paso

No son de maquetación y no se han tocado. Los cuatro primeros están comprobados en el código o en los datos.

1. **Velas con ceros.** En 6 archivos de `docs/orbita/velas/` la vela del 24-dic tiene apertura, máximo y mínimo a 0. En Euro Stoxx 50 y STOXX 600 afecta a la vela diaria y [aplasta el gráfico del Resumen](repaso-tablet-2026-12/03-resumen-velas.jpg). En S&P 400, VIX y los bonos de EE. UU. a 5 y 10 años, solo a las semanales y mensuales. `scripts/leer_velas.py:86-91` guarda lo que llega sin descartar ceros.
2. **Cambio de 5 días con la palabra «hoy».** En el mapa de Empresas, si falta el dato de 1 día se usa el de 5 días y se rotula igual (`vistas.html:3591-3592`). Microsoft sale «-7,8 % hoy» y ese es su cambio de 5 días.
3. **Ilustración equivocada.** La noticia del paro de Japón (2,5 %) lleva la foto del gobernador y, en el Resumen, el rótulo «Banco de Japón · tipo oficial». `vistas.html:1626-1631` toma el primer porcentaje de la noticia como tipo de interés si el texto nombra un banco central.
4. **La plata no tiene archivo de velas**, así que no se puede abrir su gráfico.
5. **Dos cifras para el mismo día.** El 24-dic el panel da Brent 88,22 $ por barril y las velas 90,80; gas natural 3,125 y 3,444 $ por MMBtu; cobre 5,513 y 5,455 $ por libra. Puede ser el cambio de vencimiento del futuro, pero **la causa está sin confirmar**. Importa porque el Resumen destaca el gas (-11,80 %) como mayor movimiento; con las velas sería -2,79 %.

## Dos maquetas de Mercados

Son la misma sección con datos reales del repositorio, en una sola pantalla. Las dos pasan estas pruebas a 700 y 800 px de alto: sin scroll de página, sin nada cortado y ningún botón menor de 44×44 px. Son archivos sueltos que se abren con doble clic.

### A · Mesa: [abrir](../maqueta/tablet-a-mesa.html)

![Maqueta A, lista a la izquierda y gráfico a la derecha](../maqueta/tablet-a-mesa-1-700.jpg)

Mantiene el estilo actual. Lista a la izquierda y gráfico siempre a la vista a la derecha; el menú lateral pasa a una barra arriba.

- **A favor:** es lo más cercano a lo que ya hay y se ve la lista y el gráfico a la vez.
- **En contra:** solo se ve un grupo de valores cada vez.
- Más capturas: [A a 800](../maqueta/tablet-a-mesa-1-800.jpg) · [materias primas a 700](../maqueta/tablet-a-mesa-2-700.jpg) · [y a 800](../maqueta/tablet-a-mesa-2-800.jpg)

### B · Pulso: [abrir](../maqueta/tablet-b-pulso.html)

![Maqueta B, los 30 valores con barras](../maqueta/tablet-b-pulso-1-800.jpg)

Cambia el estilo: azul petróleo y los 30 valores juntos, con una barra que muestra cuánto sube o baja cada uno. El gráfico sale desde abajo al tocar.

- **A favor:** se ve todo el mercado de un vistazo, y el par turquesa y coral se distingue mejor con daltonismo que el verde y rojo actual.
- **En contra:** al abrir el gráfico se tapa media lista, y el cambio de estilo obligaría a rehacer más secciones.
- Más capturas: [B a 700](../maqueta/tablet-b-pulso-1-700.jpg) · [gráfico abierto a 700](../maqueta/tablet-b-pulso-2-700.jpg) · [y a 800](../maqueta/tablet-b-pulso-2-800.jpg)

**Recomendación:** A como base para todas las secciones y la rejilla de barras de B como primera pantalla de Mercados.

Los precios de las maquetas salen de los archivos de velas, por eso el Brent difiere del que enseña hoy el panel. Se regeneran con `python maqueta/construir_maquetas_tablet.py`. En las maquetas, el menú, «Buscar» y «Glosario» son solo decorado.

## Guías de maquetación en GitHub

Licencia, último cambio y estrellas leídos en la API de GitHub el 26-dic-2026.

| Repositorio | Licencia | Último cambio | Estrellas | Para qué sirve aquí |
|---|---|---|---|---|
| [patternfly/patternfly-org](https://github.com/patternfly/patternfly-org) | MIT | 17-dic-2026 | 74 | **La más útil.** Guía propia de dashboards: rejilla de tarjetas, tarjeta de tendencia y filtro arriba a la derecha |
| [dashboarddesignpatterns](https://github.com/dashboarddesignpatterns/dashboarddesignpatterns.github.io) | Sin licencia | 5-abr-2024 | 42 | 42 patrones sacados de 144 dashboards. Leer y citar, no copiar |
| [w3c/wcag](https://github.com/w3c/wcag) | Propia del W3C | 22-dic-2026 | 1.550 | Tamaño mínimo de lo que se toca (24×24 px) |
| [cloudscape-design/components](https://github.com/cloudscape-design/components) | Apache-2.0 | 24-dic-2026 | 2.714 | Patrones de panel de servicio y de lista con detalle |
| [carbon-design-system/carbon](https://github.com/carbon-design-system/carbon) | Apache-2.0 | 25-dic-2026 | 9.718 | Tablas densas y gráficos; su web de guías está archivada desde el 30-sep-2026 |
| [tabler/tabler](https://github.com/tabler/tabler) | MIT | 26-dic-2026 | 42.318 | Plantilla de panel en HTML y CSS, sin framework |
| [gridstack/gridstack.js](https://github.com/gridstack/gridstack.js) | MIT | 24-dic-2026 | 9.281 | Solo si algún día se quieren mover las tarjetas con el dedo |
| [primer/css](https://github.com/primer/css) | MIT | 24-dic-2026 | 13.070 | Espaciado y rejilla |
| [alphagov/govuk-design-system](https://github.com/alphagov/govuk-design-system) | MIT | 23-dic-2026 | 703 | Escribir claro y plegar contenido |
| [MMS-21/agent-skills](https://github.com/MMS-21/agent-skills) | MIT | 15-nov-2026 | 0 | Resume los 42 patrones para agentes. Sin revisar ni instalar |

**Descartadas:** `grafana/grafana` (AGPL-3.0: copiar su código obligaría a publicar el nuestro con esa licencia), `tremorlabs/tremor` (sin cambios desde oct-2025) y `primer/design`, `Shopify/polaris-react-archive` y `salesforce-ux/design-system` (archivadas).

No hace falta instalar ninguna: sirven como criterio y la Órbita puede seguir sin dependencias.
