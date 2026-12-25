# Gráficos de velas para empezar (26-dic-2026)

Para entender el «Gráfico interactivo» de la Órbita. No es una recomendación de compra ni de venta.

## Antes de dibujar nada

- **Vela:** resume un periodo (una hora, un día, una semana). El cuerpo va de la apertura al cierre: verde si cerró más alto, rojo si más bajo. Las mechas llegan al máximo y al mínimo.
- **Volumen:** cuánto se negoció en ese periodo.
- **Orden recomendado para mirar un gráfico:** 1) pon 1A o 2A y mira la dirección general; 2) marca dónde se frenó el precio varias veces; 3) acércate a 1M o 3M para el detalle.

## Las herramientas, una a una

### Horizontal: soportes y resistencias
- **Qué es:** un precio donde el movimiento se ha frenado antes. Debajo del precio actual se llama soporte (ahí aparecieron compradores) y encima, resistencia (ahí aparecieron vendedores).
- **Cómo:** elige «Horizontal» y toca el precio donde ves dos o más frenazos.
- **Ojo:** es una zona, no un número exacto. Si el precio la cruza con claridad, esa zona ya no vale igual.

### Tendencia
- **Qué es:** una recta que une mínimos cada vez más altos (subida) o máximos cada vez más bajos (bajada).
- **Cómo:** elige «Tendencia», toca el primer punto y después el segundo.
- **Ojo:** según StockCharts hacen falta al menos tres puntos para darla por válida. Con dos, es provisional. En periodos de varios años conviene la escala logarítmica, que este gráfico aún no tiene.

### Fibonacci
- **Qué es:** marcas al 23,6, 38,2, 50 y 61,8 % de un movimiento grande, para ver cuánto se ha «devuelto».
- **Cómo:** elige «Fibonacci» y arrastra desde donde empezó el movimiento hasta donde acabó (de abajo arriba si subió; de arriba abajo si bajó).
- **Ojo:** dos personas eligen puntos distintos y salen niveles distintos. La base para creer que esos porcentajes son especiales es débil (ver «Qué dice la investigación»).

### Rectángulo
- **Qué es:** un tramo en el que el precio va y viene entre un techo y un suelo (un «rango»).
- **Cómo:** elige «Rectángulo» y arrastra de una esquina a la otra.

### Medir
- **Cómo:** elige «Medir» y arrastra entre dos puntos: da el cambio en precio y en porcentaje, y el tiempo.
- **Truco útil:** recuerda que una caída del 50 % necesita una subida del 100 % para recuperarse.

### Perfil de volumen
- Las barras grises de la derecha dicen cuánto se negoció a cada precio en lo que se ve. La más larga es el precio con más actividad.
- Es una aproximación: el volumen de cada vela se reparte por igual entre su máximo y su mínimo.

## Lo automático

Los botones de la fila «Automático» dibujan solos y se recalculan al acercar o arrastrar. No usan IA: son reglas fijas.

| Botón | Regla |
|---|---|
| Soportes y resistencias | Busca los giros (velas más altas o más bajas que sus vecinas), junta los que están casi al mismo precio y enseña los que se repiten: hasta 2 por debajo y 2 por encima |
| Tendencia | Recta entre giros, con más toques, que ningún cierre haya atravesado después (con un margen pequeño) |
| Fibonacci | Entre el mayor máximo y el menor mínimo que se ven |
| Rectángulo | Máximo y mínimo de las últimas 20 velas a la vista |
| Perfil de volumen | Volumen repartido en 36 franjas de precio |

Cambian si cambias el zoom: es normal, porque miran solo lo que tienes delante.

## Errores típicos de quien empieza
- Dibujar tantas líneas que alguna siempre «acierta».
- Recordar las veces que la línea funcionó y olvidar las que no.
- Mirar solo un periodo corto y no la dirección de varios años.
- Tomar una línea como una orden. Describe el pasado.

## Qué dice la investigación
- **Soportes y resistencias:** un estudio de la Reserva Federal de Nueva York (Carol Osler, 2000) probó los niveles que publicaban seis firmas de divisas entre 1996 y 1998: anticiparon parones de la tendencia **dentro del día**, y el efecto duraba al menos cinco días. Leída la primera página (resumen). Es de divisas y de hace 30 años: no demuestra que funcione en cripto ni en plazos largos.
- **Fibonacci:** un estudio de 2022 (Tsinaslanidis, Guijarro y Voukelatos, sobre acciones) se cita como que los rebotes en niveles Fibonacci no son distintos de los de otros niveles. **[VERIFICAR]**: no se pudo abrir el original; la cifra viene de un resumen de terceros.

## Fuentes (consultadas el 26-dic-2026)
- StockCharts ChartSchool, líneas de tendencia: https://chartschool.stockcharts.com/table-of-contents/chart-analysis/trend-lines
- StockCharts ChartSchool, soportes y resistencias: https://chartschool.stockcharts.com/table-of-contents/chart-analysis/support-and-resistance
- StockCharts ChartSchool, Fibonacci: https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/fibonacci-retracements
- Osler, C. (2000), FRBNY Economic Policy Review: https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf
- Registro del estudio de 2022 en la Universitat Politècnica de València: https://riunet.upv.es/handle/10251/195083

StockCharts es una empresa que vende herramientas de análisis técnico: tiene interés en que se usen.
