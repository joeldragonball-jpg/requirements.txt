# Órbita: carga partida (27-dic-2026)

Sin publicar: `docs/orbita/` no se ha regenerado. El cambio actúa la próxima vez que corra `scripts/construir_orbita.py` con este código.

## Qué hace
La página publicada deja fuera cinco grupos de datos, que van a `docs/orbita/datos/*.json` y se piden al entrar en su vista. La app de escritorio y las copias de prueba siguen llevando todo dentro.

| Fichero | Sin comprimir | Comprimido | Lo piden |
|---|---|---|---|
| `voces.json` | 1,27 MB | 0,33 MB | Capas, Mercados y ETF, Leyes, Voces, Historia, buscador |
| `cumbres.json` | 0,88 MB | 0,28 MB | Cumbres, Geopolítica, Bancos centrales, Cadenas |
| `composicion.json` | 0,49 MB | 0,07 MB | Empresas, ventana del gráfico |
| `cadenas.json` | 0,64 MB | 0,18 MB | Cadenas |
| `espana.json` | 1,24 MB | 0,26 MB | España |

## Medido
| | Antes | Después |
|---|---|---|
| Página inicial | 10,79 MB (2,85 comprimida) | 6,27 MB (1,73 comprimida) |
| Resumen visible, CPU frenada ×4, sin caché, en local, 4 pasadas | 2,2 · 2,7 · 3,4 · 2,6 s | 2,2 · 2,0 · 2,1 · 2,0 s |

En local casi no cuenta la descarga; en la tablet por wifi la diferencia debería notarse más (sin medir).

## Probado (Chrome sin ventana, 1280×800 táctil)
- 21 vistas, página entera frente a partida: mismo texto. Las diferencias de Leyes y Geopolítica son imágenes que salen al azar (también entre dos cargas de la página entera).
- Las 11 vistas que piden datos, abiertas en frío con `?v=`.
- Ventana del gráfico y buscador (piden su fichero), corte de red en Cumbres (aviso y «Reintentar»).
- `probar_orbita.py`: 21 pestañas, 0 errores, 0 vacías. `prueba_datos_orbita.py`: todo bien.
- No probado en la tablet ni en GitHub Pages.

Capturas: `C:\Users\HP\Desktop\Orbita-capturas\2026-12-27-carga-partida\`.

## Rutinas
`paneles.yml` guarda `docs/orbita/datos` y las rutinas W20–W25 también (ver el final). Una vez en main, el bot regenera y **publica** la partición sin más pasos.

## Otros límites
- Abrir `docs/orbita/index.html` con doble clic (`file://`) no puede pedir los ficheros: esas vistas muestran el aviso. Servida por web funciona.
- Una vista nueva que use alguno de esos datos tiene que apuntarse en `NECESITA` (`explorador/vistas.html`); las claves de cada grupo están en `PARTES` (`explorador.py`).
- Quedan dentro y pesan: `movimientos` (759 KB) y `verificados` (663 KB), que usa el Resumen.

## Botoneras (elegidas por Joel el 27-dic)
- Bancos centrales (20) y Cumbres (52, en grupos «Hoy», «Próximas» y «Ya celebradas»): desplegable.
- Índice «Ir a»: una fila que se desliza, con el borde degradado cuando hay más.
- Probado a 1280×800: cada opción de los dos desplegables se pinta sin errores, sin scroll lateral; capturas en `C:\Users\HP\Desktop\Orbita-capturas\2026-12-27-botoneras\`.

## Aviso sobre `probar_orbita.py`
Espera 0,7 s por pestaña. Con la carga partida, a veces da por «vacías» pestañas que aún están pidiendo sus datos (hasta 5 en una pasada). Con 2,5 s: tres pasadas sin fallos. Conviene que espere a que desaparezca `.cargando`. El script está sin seguimiento en la carpeta principal y no lo he tocado. La primera entrada a una vista tardó en local entre 0,2 s (Empresas) y 2,2 s (Voces).

Las rutinas locales W20–W25 ya suben `docs/orbita/datos` (ajustadas el 27-dic con el OK de Joel).
