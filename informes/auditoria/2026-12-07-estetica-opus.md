# Auditoría estética del tablero (explorador/vistas.html) — 7-dic-2026

Solo lectura del código (Grep + trozos). No se ha tocado `vistas.html` ni se ha compilado nada.
Tema oscuro se mantiene. Ya hecho hoy: `equilibrar()` (l. 4686), popover de `details.mas` (`.pop-v`, l. 475 y 4702), `proxTarjetas()` (l. 4718), `.cx-conex`.

## Referencias leídas (todas accesibles, ninguna bloqueó)
- R1 NN/g, divulgación progresiva: https://www.nngroup.com/articles/progressive-disclosure/ — máx. 2 niveles; el disparador debe decir qué hay detrás.
- R2 NN/g, tooltips: https://www.nngroup.com/articles/tooltip-guidelines/ — abrir también con foco de teclado; en táctil, «popup tip» con icono; nada imprescindible solo en el tooltip.
- R3 NN/g, tablas de datos: https://www.nngroup.com/articles/data-tables/ — cabecera fija, cebra suave, resaltar fila al pasar, 1.ª columna legible.
- R4 NN/g, tarjetas: https://www.nngroup.com/articles/cards-component/ — tarjetas para contenido heterogéneo; para elementos parecidos, lista o rejilla (más escaneable); alturas dispares dificultan comparar.
- R5 NN/g, patrón F: https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/ — palabras clave al principio, negrita, agrupar con fondo/borde.
- R6 NN/g, chunking: https://www.nngroup.com/articles/chunking/ — líneas de 50-75 caracteres; fechas en formato convencional.
- R7 Smashing, temas oscuros accesibles: https://www.smashingmagazine.com/2025/04/inclusive-dark-mode-designing-accessible-dark-themes/ — gris oscuro, no negro; ≥4,5:1; colores menos saturados; texto algo más grueso.
- R8 Material (dark theme): https://m2.material.io/design/color/dark-theme.html — la elevación se marca con superficies MÁS claras (solo leí el resumen; cifras exactas [VERIFICAR]).
- R9 FRED: https://fred.stlouisfed.org/series/UNRATE — una línea «dato | unidad | frecuencia» arriba; fuente y notas abajo.
- R10 Our World in Data: https://ourworldindata.org/grapher/gdp-per-capita-worldbank — ficha compacta etiqueta-valor (actualizado, próxima, unidad) y lo largo en plegables.

## Diagnóstico rápido (lo encontrado con Grep)
- Ancho de línea sin límite: `.nota .txt`, `.prox-c`, `.hecho`, `.esc-paso` llenan columnas de hasta 520 px+ o todo el ancho (`.eq-largo`) → líneas de >100 caracteres (R6).
- Elevación invertida: tarjetas (`.nota`, `.hecho`, `.cx-card`, `.ic-col`) usan `background:var(--bg)` (#0e1420) DENTRO de `.caja` `var(--panel)` (#161e2e): la tarjeta queda más oscura que su contenedor (R8 dice lo contrario).
- `.lista`, `.cols2`, `.noticias`, `.ap-cols` con `align-items:start` → alturas desiguales en filas (R4).
- El popover `.pop-v` solo abre con ratón/clic, no con teclado (R2). Usa `white-space:pre-line` (bien).
- `.ev .lin` ya recorta a 2 líneas: buen patrón, generalizable.

## Propuestas priorizadas (máx. 10)

**1. Ancho de lectura de 70 caracteres** · Esfuerzo: muy bajo · R6
Dónde: `.nota .txt`, `.prox-c`, `.hecho`, `.ap-li`, `.pop-v`, `.eq-col`.
```css
.nota .txt,.hecho,.prox-c,.ap-li,.esc-paso p{max-width:72ch}
.eq-col{column-width:34ch;column-gap:28px}   /* bloques largos de equilibrar(): columnas estrechas */
```

**2. Recorte uniforme + «Ver completo» genérico** · Esfuerzo: medio · R1, R2
Dónde: nueva función junto a `proxTarjetas()`; reutiliza `.pop-v` y su lógica `abrir()`.
Idea: todo texto de tarjeta con >280 caracteres se pinta con `.recorte` (3 líneas) y un botón «Ver completo ▸» que abre el mismo popover. Así todas las tarjetas de una fila miden parecido.
```css
.recorte{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.ver-mas{background:none;border:0;color:var(--ac);font:inherit;font-size:var(--fs-xs);cursor:pointer;padding:2px 0}
```
```js
function recortar(nodo,max=280){if(nodo.textContent.length<=max)return nodo;nodo.classList.add('recorte');
 const b=el('button','ver-mas','Ver completo ▸');b.onclick=()=>verPop(b,nodo.textContent);return [nodo,b]}
```
(Que `verPop` comparta código con el popover de `details.mas`; 2 niveles máximo: dentro del popover no más plegables.)

**3. Popover accesible: teclado y táctil** · Esfuerzo: bajo · R2
Dónde: bloque del popover (l. 4702-4716). Añadir `focusin` sobre `details.mas>summary` igual que `mouseover`, y en táctil (`hover:none`) solo clic (ya ocurre). Indicar con «▸ Ver completo (n líneas)» qué hay detrás (R1).
```js
document.addEventListener('focusin',e=>{const s=resumen(e);if(s&&!fija)abrir(s,false)});
```

**4. Elevación correcta en oscuro (tarjeta más clara que el panel)** · Esfuerzo: bajo · R7, R8
Dónde: `:root` (l. 6) y `.nota`, `.hecho`, `.cx-card`, `.ic-col`, `.ap-cols>.cad-usc`.
```css
:root{--card:#1b2538;--card-h:#212d44}
.nota,.hecho,.cx-card,.ic-col,.ic-gl>div,.ap-cols>.cad-usc{background:var(--card)}
.hecho:hover,.nota:hover,.ev:hover{background-color:var(--card-h)}
```
Contraste: `--tx` #e6ebf5 sobre #1b2538 y `--tx2` #9fb0cf siguen por encima de 4,5:1 [VERIFICAR con WebAIM antes de aplicar].

**5. Filas de altura igual en rejillas de elementos comparables** · Esfuerzo: bajo · R4
Dónde: `.prox-g` (l. 477), `.lista` (l. 110), `.esc-cols` (l. 400). Cambiar `align-items:start` → `stretch` SOLO donde las tarjetas son del mismo tipo (no en `.cols2`/`.ap-cols`, que mezclan bloques y ya los trata `equilibrar()`). Combinar con la propuesta 2.
```css
.prox-g,.lista,.esc-cols{align-items:stretch}.prox-c,.hecho{display:flex;flex-direction:column}
.prox-c>a:last-child{margin-top:auto}   /* fuente siempre abajo */
```

**6. «Quién dijo qué», fechas próximas y foco/calendario como lista-tabla, no como tarjetas** · Esfuerzo: medio · R3, R4
Para elementos homogéneos (fecha · quién · qué · fuente) una fila por elemento escanea mejor que tarjetas. Rejilla de 4 columnas, cebra suave, cabecera fija y resaltado al pasar.
Dónde: `focoPanel()` (l. 1710), `pCalendario()` (l. 1813), listas de voces.
```css
.fila-g{display:grid;grid-template-columns:9ch 16ch minmax(0,72ch) auto;gap:4px 14px;align-items:baseline;padding:5px 8px}
.fila-g:nth-child(even){background:rgba(255,255,255,.025)}.fila-g:hover{background:var(--card-h)}
.fila-cab{position:sticky;top:0;background:var(--panel);font-size:var(--fs-xs);color:var(--tx2);z-index:1}
```

**7. Primera frase en negrita (patrón F) y meta en una línea tipo FRED** · Esfuerzo: bajo · R5, R9
Dónde: helper usado en `.prox-c`, `.hecho`, `.ev .lin`, escenarios (`.esc-paso`).
```js
function cabeza(t){const m=String(t).match(/^(.{12,90}?[.:;—])\s/);const f=document.createDocumentFragment();
 if(m){f.append(el('b',null,m[1]+' '),document.createTextNode(t.slice(m[0].length)))}else f.append(t);return f}
```
Meta: «7-dic · Fed · P · fuente ↗» en `--fs-xs`/`--tx2`, siempre en la misma posición (arriba).

**8. Línea del tiempo: separadores por mes y fecha relativa** · Esfuerzo: medio · R6
Dónde: `pTiempo()` (l. 1493) y `.ev .fe`. Insertar un rótulo fijo por mes (`position:sticky`) y bajo la fecha «hace 3 d»/«en 5 d» (misma lógica de `proxTarjetas`). Corta la lista larga en trozos reconocibles.
```css
.tl-mes{position:sticky;top:0;z-index:2;background:var(--panel);font-weight:800;color:var(--ac);padding:4px 0;border-bottom:1px solid var(--lin);grid-column:1/-1}
```

**9. Escenarios: pasos con altura igual y texto recortado** · Esfuerzo: bajo · R1, R4
Dónde: `.esc-pasos`/`.esc-paso` (l. 402-404). Ya usa `align-items:stretch`; falta recortar `.esc-paso .nota-v` a 3 líneas con «Ver completo» (propuesta 2) y quitar `max-width:330px` para que no quede hueco a la derecha en pantallas anchas (usar `flex:1 1 240px`).

**10. Ficha de datos estilo OWID/FRED al inicio de cada panel** · Esfuerzo: medio · R9, R10
Una línea etiqueta-valor: «Último dato · Unidad · Actualizado · Próxima publicación · Fuente». Las explicaciones largas («Cómo se lee», `.cerrado-por-defecto`) se quedan plegadas debajo (ya es así: mantener).

## Pestaña Noticias (le gusta: solo mejoras suaves) — `pNoticias()` l. 1928, CSS l. 93-94
**N1. Lectura más cómoda** · muy bajo · R6/R7: `.nota` tiene `font-size:14.5px` fijo y `line-height:1.45`.
```css
.nota{line-height:1.55;font-size:var(--fs-s)}.nota .txt{max-width:72ch}
```
**N2. Cabecera de cada tramo fija y fecha relativa** · bajo · R3/R6: el `h3` de cada columna (n24/n7/n30) queda pegado arriba al hacer scroll, y junto a `m.fecha` un «hace 2 d» en `--tx2`.
```css
.noticias>div>h3{position:sticky;top:0;z-index:1;background:var(--panel);padding:4px 0;margin:0 0 6px}
```
```js
cab.append(el('span','rel',dias(m.fecha)===0?'hoy':dias(m.fecha)===1?'ayer':'hace '+dias(m.fecha)+' d'));
```
**N3. Recorte de noticias muy largas** · bajo · R1: si `m.texto.length>320`, `.txt` con `.recorte` (4 líneas) + «Ver completo ▸» en el popover. Las cortas no cambian. Opcional: chips `tipo-f`/`ver` con borde fino y color atenuado para que el titular pese más que la meta.

## Orden sugerido
1 → 4 → N1/N2 → 3 → 2+5 (juntas) → 7 → 6 → 8 → 9 → 10 → N3. Las de esfuerzo muy bajo/bajo son solo CSS y no tocan datos.
Antes de aplicar 4 y N1: comprobar contraste en WebAIM y revisar en tablet vertical y horizontal (regla del proyecto).
