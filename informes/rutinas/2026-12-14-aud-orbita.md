# Auditoría de la Órbita publicada (14-dic-2026)

URL: https://joeldragonball-jpg.github.io/requirements.txt/orbita/ · build `e1b43219d8` · probado en 1280×800 y 375×812.
Solo lectura: no se ha tocado ningún archivo del repo salvo este informe.

## Resumen

- **Publicado = repo.** El build coincide con `docs/orbita/index.html` local. Los datos incrustados de voces, cumbres, bancos centrales, geopolítica, en curso, cadenas, leyes, paneles y movimientos son iguales a `explorador/*.json`.
- **Lo de ayer se ve:** voces v648-v655 (8 de 8), 699 de 699 movimientos en Capas (incluidos Zeconomy, HQLAx, EFG, Swift, CCIL y Solana Foundation).
- **16 pestañas, ninguna vacía.** Sin desborde horizontal de página ni textos recortados sin desplazamiento; contraste calculado sin casos por debajo de 3,5:1.
- **4 fallos reales** (A1-A4). El resto son molestias y mejoras.

## Conteos (JSON → pantalla)

| Dato | JSON | Visible |
|---|---|---|
| Voces | 652 | 652 ✅ |
| Movimientos | 699 | 699 ✅ (95+140+44+60+71+80+209) |
| Cumbres | 40 | 40 ✅ |
| Bancos centrales | 20 | 20 + «líneas swap» ✅ |
| Frentes de geopolítica / organismos | 9 / 32 | 9 / 32 ✅ |
| Pistas de cadenas | 51 | 51 ✅ |
| Fichas por activo | 5 | 0 (retiradas a propósito el 8-dic, ver C1) |

## A. Bloqueante (se ve mal o falta contenido)

### A1. «Próximo: [object Object]» en Leyes y EE. UU. › Estado por tema
- `radar.celdas[].proxima` es un objeto `{fecha, que}` y se concatena como texto. Afecta a las fichas de todas las jurisdicciones con próxima fecha (unas 60 celdas).
- Arreglo en `explorador/vistas.html:4904`:
  `r.proxima?'Próximo: '+(typeof r.proxima==='string'?r.proxima:[r.proxima.fecha,r.proxima.que].filter(Boolean).join(' · ')):''`

### A2. Ficha del Banco de Japón: error de JavaScript, no salen sus notas
- `TypeError: b.notas.forEach is not a function`. En `explorador/bancos-centrales.json`, `boj.notas` es un texto; en los demás es una lista. Contiene la nota del 9-dic sobre Ueda.
- Lo más probable es que lo escribiera así la rutina W21.
- Arreglo doble: convertir `boj.notas` en lista en el JSON y blindar `explorador/vistas.html:2356` con `[].concat(b.notas||[])`.

### A3. Bancos centrales: `datos_vivos` y `contraste` no se pintan en ningún sitio
- `datos_vivos` (tipo vigente, LPR, etc., con fecha y fuente) existe en al menos 10 bancos.
- `contraste` (alcista / bajista) existe en `pboc`, `mas` y `cbr`.
- `vistas.html` no menciona ninguno de los dos campos.
- Arreglo en `explorador/vistas.html`, dentro de `pinta()` de `pBancos` (antes de la línea 2356): una tabla «Datos vigentes» (Dato, Valor con su unidad en la celda, Fecha, Nivel, Fuente) y dos cajas «Alcista / Bajista».

### A4. El aviso «Datos que se quedan viejos» nunca lista nada de `frescura.json`
- `frescura.json` dice **15 en rojo y 24 en ámbar** (p. ej. `seguridad-eurostat` 713 días, `bancos-eba` 532).
- La pantalla (Resumen › modo foco) solo muestra «Con aviso: Ormuz: dato del 2026-12-06». Da una falsa sensación de datos al día.
- Causa: `explorador.py:341` no carga `frescura`, así que `D.frescura` no existe (`vistas.html:1765` lo espera).
- Arreglo: añadir `("frescura","frescura")` a esa lista y ejecutar `frescura_explorador.py` antes de `construir_orbita.py`.
- Matiz: varios rojos son anuales o trimestrales; conviene mostrar el campo `periodico` para no alarmar.

## B. Molesto

- **B1. Las 16 pestañas no caben.** A 1280 px, con «Paneles de datos» activa quedan fuera «Resumen», «Capas» y parte de «Fondos». En móvil se ven 4-5. Arreglo: dos filas o nombres cortos en `explorador/mapa.html:8` (`#pest`) y `vistas.html:565` (`TABS`).
- **B2. Índices «Ir a:» en una sola tira** (`vistas.html:357`, `flex-wrap:nowrap`). En Paneles mide 6.296 px para una pantalla de 1.231 (26 bloques); España y Países, parecido. Mejor agrupar en sub-pestañas como en Cadenas.
- **B3. Páginas larguísimas en móvil:** Noticias unos 70.000 px, España 33.000, Matriz y Calendario 17.000, Resumen 16.600. Arreglo: recortar más por defecto en Noticias y sub-pestañas.
- **B4. El botón flotante «📖 Glosario» tapa cifras** (en móvil cae sobre la tarjeta de Cripto). `vistas.html:453`: hacerlo un icono redondo pequeño o dejar margen inferior.
- **B5. Gráficos SVG de Paneles en móvil:** 26 rótulos quedan por debajo de 8,5 px de alto. En 1280, unos 53 textos SVG van entre 9 y 11 px.
- **B6. Privacidad en una web pública:** se lee «XRP (lo que tienes)» (`vistas.html:1064`), el filtro «Cripto (lo que tengo)» y «Tus hipótesis frente a los hechos» (`vistas.html:2297`). Revelan qué tienes y qué opinas. Propuesta: «XRP», «Cripto (seguimiento)», «Hipótesis frente a los hechos». Decisión tuya.
- **B7. «G20 de Miami» sale en «Ya celebradas» el mismo día que empieza** (`vistas.html`, `pCumbres`: `fecha<=hoy`). Usar `<` o un grupo «En curso».

## C. Mejoras (datos que están en el JSON y no se ven)

- **C1. `fichas-activos.json`** (5 fichas): la función `pActivos` (`vistas.html:2658`) sigue ahí pero nadie la llama; se retiró el 8-dic (commit `40cab494`). Borrar el código y la carga, o recuperarlo.
- **C2. `tokenizado.json`:** por red no se ven `hace_30d_musd`, `titulares`, `activos_distribuidos`, `clases_activo` ni `top_gestoras`. Sería útil una columna «hace 30 días (M$)» y el desglose.
- **C3. `voces.json`:** `fecha_hecho` (5 voces) no se referencia; encaja con el «dicho → hecho».
- **C4. `espana-leyes.json`:** `vinculo_tema` (46 leyes) no se usa; serviría para enlazar cada ley con su tema.
- **C5. `paneles.json`:** `periodicidad` y `retraso_meses` no se muestran; explicarían por qué un dato parece viejo.
- **C6. Cambios en `scripts/construir_orbita.py`** para que A1-A2 no vuelvan:
  - En `sincronizar_manuales()` (línea 32), normalizar `notas` de bancos centrales a lista.
  - Tras `html = explorador._html(...)` (línea 73), validar tipos (`notas` es lista; `proxima` es texto u objeto con `fecha` y `que`) y avisar o abortar.
  - Los arreglos de pantalla van en `vistas.html` y `explorador.py`, no en este script.

## Cómo se ha comprobado y límites

- Navegador integrado: recorrido de las 16 pestañas con unos 259 clics en botones y sub-pestañas; consola leída.
- Enlaces: 1.487 URL distintas en 8 JSON, ninguna mal formada. Muestra de 150: 136 correctas, 13 con 403 (bloqueo a robots), 1 sin respuesta, 0 rotas (404/410). El resto no se ha probado.
- La cobertura «dato en JSON → visible» es por muestreo de textos: detecta campos ausentes, no garantiza cada fila. Los campos de A3 y C están comprobados contra el código.
- El contraste es un cálculo aproximado sobre el fondo sólido; no sustituye una revisión visual.
- En el panel del navegador hubo dos peticiones bloqueadas (`ERR_BLOCKED_BY_CLIENT`), probablemente precios en vivo; la cabecera sí mostraba «en vivo».

## Capturas descritas

1. **Móvil, Resumen:** barra de pestañas cortada en «Calend…», buscador, cifras de Cripto en una columna y el botón «Glosario» encima de la tarjeta.
2. **1280×800, Línea de tiempo:** rejilla de 13 capas por meses y panel lateral estrecho; texto muy pequeño.
3. **1280×800, Paneles:** curva de bonos a todo el ancho con unidades (%); índice «Ir a:» cortado a la derecha y primeras pestañas fuera de la vista.

## Arreglos aplicados (14-dic, tras la autorización de Joel; sin commit ni push)

| Fallo | Qué se cambió | Comprobado en el HTML local |
|---|---|---|
| A1 `[object Object]` | `explorador/vistas.html`: `temaFichas` pinta fecha y texto de `proxima` | 0 apariciones; 32 «Próximo: fecha» |
| A2 Banco de Japón | `explorador/bancos-centrales.json`: `boj.notas` pasa a lista (3 notas; era una lista escrita como texto); la vista admite texto o lista | Sin error; se ven las notas |
| A3 `datos_vivos` y `contraste` | `vistas.html` (`pBancos`): tabla «Datos vigentes» con unidad en la celda y cajas alcista/bajista | 11 bancos con datos y 3 con contraste |
| A4 frescura | `explorador.py` carga `frescura.json`; la tabla añade «Antigüedad» y «Periodicidad o nota» | 15 en rojo y 24 en ámbar listados (Resumen › modo foco) |
| B6 textos personales | «XRP», «Hipótesis frente a los hechos», «Cripto (principales)» (`vistas.html`, `scripts/precios_vivos.py`, `explorador/precios_vivos.json`) | 0 apariciones en `docs/orbita/index.html` |

- Regenerado `docs/orbita/index.html` con `python scripts/construir_orbita.py`. No modificó `datos.json`, `voces.json`, `cumbres.json` ni `paneles.json`.
- No hizo falta tocar `scripts/construir_orbita.py`: los fallos estaban en la vista y en la carga de datos.
- Probado en 1280×800 y 375×812: sin desborde de página y sin errores en consola.
- Pendiente hasta subir: los precios en vivo se leen de la rama `datos`, que seguirá diciendo «Cripto (lo que tengo)» hasta que se suba `precios_vivos.py` y corra el bot.
- Si se integran después cambios en voces, movimientos o cumbres, hay que volver a regenerar la Órbita.
- Quedan sin tocar B1-B5, B7 y C1-C6.
- Otras apariciones de texto personal que sí se ven neutralizadas por la vista (sustituye «Joel» al leer) siguen en los JSON del repo público.
