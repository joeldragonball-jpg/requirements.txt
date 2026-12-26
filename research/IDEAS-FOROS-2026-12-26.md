# Ideas y herramientas abiertas para la Órbita (26-dic-2026)

Buscado en la web, Hacker News (su buscador público) y GitHub. Solo lectura: no se ha instalado ni probado ninguna herramienta.

**Cómo leer las tablas**
- **Último cambio:** fecha del último commit de la rama principal, leída en la página pública de cada repositorio el 26-dic-2026.
- **Licencia:** la del archivo `LICENSE` del repositorio. MIT, Apache-2.0, BSD e ISC permiten usar el código citando la licencia. AGPL obliga a publicar tu código con la misma licencia si copias el suyo. PolyForm NC no permite uso comercial.
- **¿Ya está?:** comprobado buscando en el código de este repositorio.

**Sin cubrir**
- **Reddit:** el buscador que uso no tiene acceso a reddit.com y no he buscado otra vía. Aquí no hay opiniones de Reddit.
- **Hacker News:** salió poco que sirviera para los cuatro temas. La mayor parte viene de GitHub y de documentación oficial.
- **Tablet real:** nada de esto está medido en ella.

## 0. Lo medido en la Órbita publicada (antes de traer ideas)

| Qué | Cifra | Cómo se midió |
|---|---|---|
| `docs/orbita/index.html` | 11,2 MB sin comprimir; 2,9 MB por la red (gzip) | tamaño del archivo y cabeceras de GitHub Pages |
| De ellos, datos metidos dentro de la página | 10,1 MB | el bloque `<script type="application/json">` |
| Cuatro partes grandes, candidatas a pedirse aparte (no comprobado qué vistas las usan) | voces 1,2 MB, cumbres 0,8 MB, verificados 0,6 MB, composición 0,5 MB | tamaño de cada clave del JSON |
| Leer esos 10 MB (`JSON.parse`) | 54 ms en el ordenador, con Node 22 | mediana de 7 pasadas. En la tablet será más lento; **sin medir** |
| Caché de GitHub Pages | `max-age=600` (10 minutos) y `ETag` | cabeceras |
| Service worker (`docs/sw.js`) | no guarda nada | leyendo el archivo |

En claro: un *service worker* es un pequeño programa del navegador que puede guardar la web en la tablet para abrirla sin volver a descargarla.

## 1. Gráficos y velas en tablet

| Herramienta o idea | Licencia | Último cambio | ¿Ya está? | ¿Merece la pena? |
|---|---|---|---|---|
| [Lightweight Charts](https://github.com/tradingview/lightweight-charts) | Apache-2.0 | 18-dic-2026 | **Sí**, versión 5.4.0 | Seguir con ella. No cambiar de librería |
| [lightweight-charts-drawing](https://github.com/deepentropy/lightweight-charts-drawing) | MIT | 18-dic-2026 | **Sí**, 0.12.2, con `touchHitTolerance:22` | Seguir |
| [Leyenda fija en vez de cuadro flotante](https://tradingview.github.io/lightweight-charts/tutorials/how_to/legends) (tutorial oficial) | documentación | — | **No**: el cuadro sale junto al punto tocado, centrado a la altura del dedo | **Sí, pequeño.** Con dedo, poner apertura, máximo, mínimo, cierre y volumen en una línea arriba |
| [Modo seguimiento](https://tradingview.github.io/lightweight-charts/docs/api/interfaces/TrackingModeOptions) (pulsación larga para leer velas) y [deslizamiento con inercia](https://tradingview.github.io/lightweight-charts/docs/api/interfaces/KineticScrollOptions) | documentación | — | No se configuran: van por defecto | Probar en la tablet antes de tocar nada |
| [KLineChart](https://github.com/klinecharts/KLineChart) | Apache-2.0 | 16-nov-2026 | No | No: trae indicadores y dibujo, pero sería rehacer lo que funciona |
| [uPlot](https://github.com/leeoniya/uPlot) | MIT | 26-dic-2026 | No (los gráficos pequeños son SVG propios) | Solo si algún gráfico con miles de puntos va lento |
| [Apache ECharts](https://github.com/apache/echarts) | Apache-2.0 | 15-dic-2026 | No | No: pesa mucho para lo que añade |
| [TradeCanvas](https://github.com/HEYBOY789/tradecanvas) | MIT | 4-dic-2026 | No | No: proyecto joven y sus cifras las da el propio autor |

## 2. Cargar antes una web estática grande

| Herramienta o idea | Licencia | Último cambio | ¿Ya está? | ¿Merece la pena? |
|---|---|---|---|---|
| Partir los datos: dejar en la página lo del Resumen y pedir voces, cumbres, verificados y composición al entrar (idea; sin librería) | — | — | A medias: velas, imágenes y librerías de gráficos **ya** se piden aparte | **Sí, es la mayor mejora posible.** Cambio medio: hay que ver qué usa cada vista y que el buscador siga funcionando |
| Guardar la página en la tablet y enseñarla al instante mientras se busca la nueva (*stale-while-revalidate*), a mano o con [Workbox](https://github.com/GoogleChrome/workbox) | MIT | 2-sep-2026 | No. **Ya** existe `version.txt` para avisar de versión nueva | **Sí**, a mano (unas 30 líneas), sin Workbox. Riesgo: enseñar datos viejos; hay que mostrar la hora de la copia |
| [`content-visibility: auto`](https://web.dev/articles/content-visibility): no dibujar lo que está fuera de pantalla | estándar web | — | No | **Probar.** web.dev da un ejemplo 7 veces más rápido al dibujar; aquí no está medido. Ojo con los saltos a una sección y la altura reservada |
| [Coste de JavaScript (V8)](https://v8.dev/blog/cost-of-javascript-2019): datos grandes como JSON y no como objeto de JavaScript | artículo | 2019 | **Sí** | Nada que hacer |
| [Lighthouse](https://github.com/GoogleChrome/lighthouse): medir la carga (viene en Chrome) | Apache-2.0 | 24-dic-2026 | No | **Sí, antes y después** de partir los datos, para no fiarse de impresiones |
| [quicklink](https://github.com/GoogleChromeLabs/quicklink): precargar enlaces | Apache-2.0 | 5-ago-2026 | No | No: la Órbita es una sola página |
| [Pagefind](https://github.com/CloudCannon/pagefind): buscador para webs estáticas | MIT | 26-nov-2026 | Hay buscador propio | No ahora: indexa páginas HTML, y aquí el contenido son datos |
| [sql.js](https://github.com/sql-js/sql.js): base de datos en el navegador | MIT | 19-nov-2026 | No | No: añade peso y complica los bots |
| [sql.js-httpvfs](https://github.com/phiresky/sql.js-httpvfs) | Apache-2.0 | 2-mar-2023 | No | No: parado |

## 3. Verificación de fuentes y noticias

| Herramienta o idea | Licencia | Último cambio | ¿Ya está? | ¿Merece la pena? |
|---|---|---|---|---|
| Copia en Internet Archive de las fuentes | servicio | — | **Sí**: `scripts/salud_fuentes.py --guardar 10` pide hasta 10 por pasada y saca una muestra | **Ampliar**: primero las fuentes primarias de lo nuevo, el mismo día, y enseñar el enlace «copia» junto a la fuente |
| [savepagenow](https://github.com/palewire/savepagenow) | MIT | 25-dic-2026 | No (se llama a la web de Archive directamente) | No hace falta otra dependencia |
| [waybackpy](https://github.com/akamhy/waybackpy) | MIT | 17-nov-2022 | No | No: parado |
| [lychee](https://github.com/lycheeverse/lychee): comprobador de enlaces | MIT / Apache-2.0 | 14-dic-2026 | **Sí**, propio: `comprobar_enlaces.py` | No cambiar |
| [changedetection.io](https://github.com/dgtlmoon/changedetection.io) · [urlwatch](https://github.com/thp/urlwatch) | Apache-2.0 · BSD | 26-dic · 21-dic-2026 | **Sí**, propio: `vigilante_paginas.py` | Solo como idea: de urlwatch, los filtros por trozo de página |
| [Complemento de verificación de AFP](https://github.com/AFP-Medialab/verification-plugin): fotos y vídeos virales | MIT | 16-dic-2026 | No | **Útil a mano** en el PC (extensión). Requiere instalarlo: lo decides tú |
| [c2pa-js](https://github.com/contentauth/c2pa-js): leer la «firma de origen» de una imagen | MIT | 23-dic-2026 | No | No todavía: muy pocas fuentes firman sus imágenes (impresión, sin medir) |
| [auto-archiver](https://github.com/bellingcat/auto-archiver) (Bellingcat) · [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | MIT · MIT | 27-nov · 26-dic-2026 | No | Solo para guardar tweets o vídeos que puedan borrarse; necesitan un equipo encendido |
| [Open Journalism Evidence Kit](https://github.com/Ryzean84/Open-Journalism-Evidence-Kit): anotar origen, fecha de consulta y correcciones | Apache-2.0 | 22-nov-2026 | A medias (fuente y nivel) | **Copiar la idea**, no el código: «leído el» e historial de correcciones en cada dato verificado |

## 4. Tableros de inteligencia

| Herramienta o idea | Licencia | Último cambio | ¿Ya está? | ¿Merece la pena? |
|---|---|---|---|---|
| [World Monitor](https://github.com/koala73/worldmonitor) | AGPL-3.0 | 26-dic-2026 | Mapa, GDELT y Ormuz ya | Mirar como inspiración. No copiar código |
| [Shadowbroker](https://github.com/BigBodyCobain/Shadowbroker) ([en HN](https://news.ycombinator.com/item?id=47300102)) | AGPL-3.0 | 24-dic-2026 | No | Inspiración: capas en un mapa. No copiar código |
| [OSINT de BasilSuhail](https://github.com/BasilSuhail/OSINT): índice de tensión por país, con procedencia | PolyForm NC | 27-ago-2026 | No | **Idea interesante**: enseñar de dónde sale cada componente. No usar su código |
| [Glance](https://github.com/glanceapp/glance): panel de portada | AGPL-3.0 | 23-dic-2026 | — | No |
| [Upptime](https://github.com/upptime/upptime): estado de servicios con GitHub Actions y su historial | MIT | 26-dic-2026 | A medias (sala de control) | **Idea**: historial de qué bot falló y cuándo, visible |
| [Datasette](https://github.com/simonw/datasette) | Apache-2.0 | 22-dic-2026 | No | No: necesita servidor |
| [Observable Framework](https://github.com/observablehq/framework) | ISC | 15-may-2026 | No | No: sería rehacer la web. Su idea de preparar los datos al construir ya la cumple `construir_orbita.py` |
| [githubocto/flat](https://github.com/githubocto/flat): guardar datos en git con cada cambio | MIT | 7-jun-2023 | **Sí** (los bots ya lo hacen) | No |
| [FreshRSS](https://github.com/FreshRSS/FreshRSS) | AGPL-3.0 | 26-dic-2026 | **Sí**, bot RSS propio | No |

Las guías de maquetación de tableros (PatternFly, Cloudscape, Carbon y otras) ya están comparadas en [REPASO-TABLET-2026-12.md](REPASO-TABLET-2026-12.md) y no se repiten aquí.

## Las 5 que haría primero

| Orden | Qué | Por qué primero | Tamaño | Cómo saber que ha funcionado |
|---|---|---|---|---|
| 1 | Partir los datos grandes y pedirlos al entrar en su vista | Voces, cumbres, verificados y composición suman unos 3,1 de los 10,1 MB | Medio | Peso de `index.html` y tiempo hasta el primer dato en la tablet, antes y después |
| 2 | Guardar la web en la tablet y abrirla al instante | Hoy, tras cada cambio de los bots, se baja entera (2,9 MB) | Pequeño-medio | Abrirla sin red y ver la copia con su hora |
| 3 | Lectura de la vela en una línea fija arriba, cuando se usa el dedo | El cuadro actual sale a la altura del dedo | Pequeño | Tocar 10 velas y leer las 10 sin mover la mano |
| 4 | Copia en Internet Archive de las fuentes primarias nuevas y enlace «copia» a la vista | Ya existe la mitad; protege lo verificado si la página cambia | Pequeño | Cada dato nuevo de nivel alto tiene su copia |
| 5 | «Leído el» y correcciones en cada dato verificado | Enseña si un veredicto es reciente y qué cambió | Medio | Ver en una ficha la fecha de lectura y el veredicto anterior |

Antes de la 1: medir con Lighthouse o con las herramientas de Chrome conectadas a la tablet. Si la carga real ya es corta, bajan la 1 y la 2.
