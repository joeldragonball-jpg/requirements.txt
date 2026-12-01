# España: mercado al cierre del 30-nov-2026 (research 2026-12-01)

Solo datos, sin recomendaciones. Consulta hecha el 1-dic-2026. Etiquetas: [P] fuente primaria leída / [D] dos fuentes / [S] una o secundaria / [VERIFICAR].
Contexto: el domingo 29-nov-2026 hubo elecciones generales; la sesión del lunes 30 abrió con subida fuerte y la fue perdiendo (Elfolio, resumen vía búsqueda).

| Dato | Valor | Etiqueta | Fuente (fecha/hora) |
|---|---|---|---|
| Ibex 35, cierre 30-nov | 19.394,10 pts (+0,04 %, +7,50 pts); cierre previo 19.386,6 | [D] | Bolsamania (publicado 30-nov-2026 17:38); coinciden Elfolio, Diario Financiero, El Periódico de Ceuta. Valencia Noticias da 19.384,1 (probable errata) |
| Prima de riesgo ES-DE, 30-nov | 55,41 pb | [S] | Europa Press citada por economiaresponsablefinanzas.com (hora no indicada). No hallada en otra fuente |
| Bono español 10 años, 30-nov | 3,800 % (-4,1 pb vs 3,841 % del viernes) | [S] con discrepancia | Europa Press (vía economiaresponsablefinanzas.com). Investing.com daría 3,779 %. Diferencia 2,1 pb: [VERIFICAR] |
| Bono alemán 10 años, 30-nov | no obtenido | [VERIFICAR] | No aparece en las fuentes leídas |
| Euríbor 12 m, media nov-2026 | 3,314 % provisional (21 sesiones, la más alta desde jul-2024; +0,075 pp sobre oct, 3,239 %) | [S], no oficial | Rankia, actualizado 1-dic-2026. El dato oficial BdE aún no publicado a 1-dic. Idealista mostraba 3,266 % pero con tabla diaria solo hasta el día 12 (parcial, no usar) |
| EUR/USD, 30-nov | 1,0894 (tipo de referencia BCE, publicado ~14:15 CET) | [P] | BCE, euro foreign exchange reference rates |
| EUR/USD, cierre 30-nov | 1,0865 (-0,65 %, mínimo desde abril 2025) | [S] | Europa Press vía economiaresponsablefinanzas.com |

Notas y sesgos
- La diferencia 1,0894 (fijación BCE de mediodía) frente a 1,0865 (cierre) es coherente con una caída intradía; no son datos contradictorios, son instantes distintos.
- Prima y bono vienen de un único agregador que cita agencia; comprobar en Investing/Bloomberg o Tesoro antes de usarlos como [D].
- Euríbor: usar 3,314 % solo como provisional hasta que el BdE publique la media oficial (primeros días hábiles de dic).
- Hechos vs. opiniones: todo lo anterior son cifras; no se incluye interpretación sobre el efecto electoral [ESPECULACIÓN].

```json
[
  {"fecha": "2026-11-30", "contiene": "Ibex 35 cierra en 19.394,10 puntos (+0,04 %) tras las elecciones del 29-nov", "estado": "confirmado", "con": "Bolsamania 17:38; Elfolio; Diario Financiero", "url": "https://www.bolsamania.com/noticias/mercados-ultima-hora/el-ibex-35-cierra-practicamente-plano-004-hasta-1939410-puntos--24325754.html"},
  {"fecha": "2026-11-30", "contiene": "Prima de riesgo España-Alemania 55,41 pb y bono español 10 años 3,80 % (Investing: 3,779 %)", "estado": "matizado", "con": "Europa Press vía economiaresponsablefinanzas.com; discrepancia con Investing.com", "url": "https://www.economiaresponsablefinanzas.com/inversiones/mercados/mercados-hoy-30-noviembre-2026/"},
  {"fecha": "2026-11-30", "contiene": "EUR/USD: referencia BCE 1,0894; cierre de mercado 1,0865, mínimo desde abril 2025", "estado": "matizado", "con": "BCE (referencia) y Europa Press (cierre)", "url": "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html"},
  {"fecha": "2026-12-01", "contiene": "Euríbor 12 m: media provisional de noviembre 3,314 %, la más alta desde julio de 2024; oficial BdE pendiente", "estado": "dudoso", "con": "Rankia (provisional); Idealista parcial 3,266 % no válido", "url": "https://www.rankia.com/blog/mejores-hipotecas/7553417-euribor-hoy-16-noviembre"}
]
```
