# Auditoría de la Órbita y la Sala · 30-dic-2026 (noche)

Solo lectura: no se ha cambiado nada del tablero. Tres frentes: datos contra su fuente (30 de muestra), maquetación (Codex gpt-6.1-terra sobre capturas a 1024x768) y Sala de control.

## A. Información (30 datos al azar)
Lectura con la herramienta de páginas, que resume; lo marcado "en el navegador" se cotejó en la página.

Fallos que conviene corregir:
1. OPEP+ 29-nov (geopolitica.json): el texto dice que "avisa de ataques a infraestructuras y rutas marítimas". No aparece: cotejado en el navegador, opec.org/pr-detail/628-29-november-2026.html.
2. Japón 27-oct-2025 (bancos-centrales.json): "Ley de Servicios de Pago; lanzamiento de JPYC" no lo dice la fuente enlazada (The Block, 31-ago-2025, habla de un plan para aprobarlo). Falta fuente correcta.
3. BCE (voces v272): la fuente (27-ene-2026) acepta activos DLT emitidos en un depositario central desde el 30-mar; los solo DLT "se exploran". La frase es más amplia que la fuente.
4. Corea (bancos-centrales.json): la fecha (24-nov) y la palabra "licencia" no coinciden con el enlace (EDAILY, 22-dic).
5. Norma GENIUS/OCC, comentarios SEC (v022), OIRA (ley-eeuu.json: el enlace es un fichero que cambia cada día y ya no muestra esos números): el enlace no permite comprobarlo. Falta un enlace fijo. v022 sin confirmar (solo se leyó la página 1 de 9).
6. Cifras cuyo enlace es una portada y no la página del dato: AEAT impuestos especiales (está en la subpágina 5) y SEPE (está en un Excel). Cifra AEAT correcta; SEPE sin comprobar.
7. Matices: Cuba "migrantes cubanos", no "deportados"; Congreso EE. UU. (kptv) no dice que el Senado "compita por el tiempo"; BoJ no dice "aislado"; UE: la página solo cita el 17, no el "17-18".

Sin poder leer (no es fallo del dato): usnews x2, UNCTAD x2, Federal Register, inclusion.gob.es.
Resultado aproximado: 13 correctos, 9 con matiz o enlace flojo, 2 que su fuente no sostiene (1 y 2), 6 sin poder leer.

## B. Maquetación (Codex; sin probar la interacción)
Largo medido a 1024x768, en pantallas: Cumbres 57, Países 36, Leyes EE. UU. 21, Leyes por país 21, Bonos 17, Cadenas 11. Sin desplazamiento horizontal.
Grave: Noticias, comprobado en la captura: el gráfico pone "XRP baja 0,7 %" y el texto dice XRP -1,7 % (el 0,7 % es de bitcoin); Cumbres y Países demasiado largos; en Bonos la columna de 30 años queda a medias (la tabla se desliza; menor); encabezados de Leyes por país partidos a mitad de palabra; Línea de tiempo con filtros que ocupan media pantalla; textos cortados en Cadenas, España y Stablecoins.
Ideas sin pestañas nuevas: resumen de 3 líneas por vista, botón "volver arriba" e índice, siglas explicadas al pulsar, recordar filtros, "vista resumida".

## C. Sala de control
- Sin rojos, y coincide con las ejecuciones: el único fallo de hoy es un paso del bot de paneles.
- Los 3 "con atención" (leer_pagos_espana.py, datos, comparativa) vienen de la ejecución 52755225670 de las 14:01, anterior al arreglo de subvenciones. Comprobar tras la de las 22:30.
- El paso "datos" falla por fuentes externas: BIS 503 (tipos sin actualizar desde el 23-dic), EIA 403 (energía parada el 15-dic), inflación de Japón vieja (sep). La Órbita debería decir "dato viejo" en esas cifras [VERIFICAR si ya lo dice].
- Límite de la prueba: no se buscaron a fondo cosas rotas que salgan en verde.

## Orden propuesto
1. Corregir los datos 1 a 4.
2. Comprobar el gráfico de la noticia de XRP/bitcoin y las columnas de Bonos.
3. Marca "dato viejo" en BIS, EIA y Japón.
4. Acortar Cumbres y Países (abrir solo lo elegido) y arreglar textos cortados (Codex).
5. Cambiar enlaces de portada por el enlace directo (5 y 6).

## Arreglado el mismo día
Dato 1 (OPEP) y dato 2 (Japón, ahora con The Block 27-oct-2025) corregidos; la cifra del gráfico de la noticia ya sale como Bitcoin (comprobado a 1024x768, con caso añadido en scripts/prueba_datos_orbita.py). El resto del plan sigue pendiente.

## Segunda tanda (30-dic noche)
Cumbres 57->7 pantallas y Países 36->10 (apéndices plegados); encabezados de la matriz sin cortes (ahora la tabla se desliza de lado); marca «dato viejo» en tipos del BIS e inflación de Japón (la de energía EIA no se ve en la vista nueva); matices de Cuba, Japón, Corea, Senado, BCE y carta a la SEC. Pendiente: Leyes por país sigue en 21 pantallas y Bonos en 17; scripts/probar_orbita.py da plazos de carga agotados al azar.
