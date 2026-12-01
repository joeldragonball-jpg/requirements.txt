# España: cifras del tablero frente a lo oficial más reciente (1-dic-2026)

Alcance: comprobación de vencimiento en `explorador/espana.json` y `explorador/paneles.json`, y búsqueda del dato oficial más reciente. Niveles: P = primaria oficial leída, D = dato oficial citado por tercero/derivado, S = secundaria (prensa o agregador). No se evadió ningún bloqueo; INE y BdE respondieron, BME no muestra cotizaciones sin JavaScript.

## Resumen: qué está vencido

| Métrica | Tablero | Estado a 1-dic |
|---|---|---|
| IPC noviembre (avance) | 4,1 % (nov-2026) | Al día |
| PIB 3T-2026 | 0,6347 % trim., 2,6632 % anual | Al día |
| Paro EPA 3T | 10,18 % | Al día |
| Paro registrado | 2.422.633 personas (oct-2026) | Vencerá el 2-dic (nov-2026) |
| Afiliación media | 22.624.165 personas (oct-2026) | Vencerá el 2-dic |
| Euríbor 12 m | 3,239 % (oct-2026) | Falta noviembre: media provisional 3,314 % [S]; oficial a primeros de dic |
| Bono 10 años (BdE secundario) | 3,85 % (27-nov-2026) | Falta 30-nov [VERIFICAR] |
| Bono 10 años media mensual BCE | 4,066 % (oct-2026) | Falta noviembre (sale a mediados de dic) |
| Ibex 35 | 19.472,1 puntos, fecha 2026-12-01, +0,4 % | No verificado: el cierre del 30-nov no se pudo leer [VERIFICAR] |
| Deuda PDE AAPP | 1.762.935,8 M€, 2T-2026 | Al día en la fuente: el CSV de BdE sigue en jun-2026; el 3T aún no figura |
| Déficit | no localizado en las claves buscadas | Hay dato nuevo de Hacienda (ver abajo) |

## Datos leídos

1. IPC adelantado de noviembre 2026 (INE, publicado 27-nov-2026): general 4,1 % anual (octubre 4,9 %); subyacente 2,6 %; mensual -0,6 %. IPCA adelantado 4,1 % anual, subyacente 2,7 %. Fuente: https://www.ine.es/dyngs/Prensa/adIPC1126.htm. Nivel P. Nota: el tablero ya coincide (4,1 %). El avance puede revisarse con el dato definitivo (mediados de dic).
2. PIB 3T-2026: el tablero tiene 0,6347 % trimestral y 2,6632 % anual, 448.442 M€ corrientes. Prensa (CaixaBank Research, otros) cita 0,6 % trimestral y 2,7 % anual, coherente con el tablero. No pude abrir la nota del INE (la URL CNTR3T26 dio 404; el INE la publica a finales de dic con la revisión). Nivel S para la confirmación externa; el tablero conserva P por la serie Tempus.
3. Deuda PDE de las AAPP (Banco de España, be1101.csv): último periodo JUN-2026, 1.762.935,788 M€ (1.762.935.788 miles de euros); MAR-2026 1.739.640,9 M€; SEP-2025 1.709.354,2 M€. El 3T-2026 (septiembre) no está aún en el CSV. Fuente: https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be1101.csv. Nivel P. CCAA jun-2026: 355.240,9 M€ (be1309.csv), igual que el tablero.
4. Euríbor 12 meses: octubre 2026 3,239 % (oficial, ya en el tablero). Noviembre 2026: media provisional 3,314 % con las 21 sesiones, 0,075 puntos más que octubre y 1,097 puntos más que nov-2025 (2,217 %). Fuente: Rankia, https://www.rankia.com/blog/mejores-hipotecas/7553417-euribor-hoy-16-noviembre (la propia página aún indica 16-nov). Nivel S. [VERIFICAR] con el BdE o el BCE cuando lo publiquen en los primeros días de diciembre. Nota: la lectura de la página tiene una incoherencia interna (otro resultado daba 3,272 % con 10 de 21 sesiones), así que tomar 3,314 % como provisional.
5. Déficit: Hacienda (30-oct-2026). Estado hasta septiembre: 39.034 M€, 2,19 % del PIB (saldo primario -9.824 M€, 0,55 %). AAPP sin entidades locales hasta agosto: 1,75 % del PIB; Seguridad Social: superávit 10.915 M€ (0,61 % del PIB). Fuentes: https://www.hacienda.gob.es/es-ES/Prensa/Noticias/Paginas/2026/20261030-NP-DEFICIT-SEPTIEMBRE.aspx y https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/hacienda/Paginas/2026/301026-deficit-administraciones-publicas-agosto.aspx. Nivel D (leído solo a través de resultados de búsqueda; no abrí la nota). [VERIFICAR] la comparación interanual: el resumen daba 1,84 % frente a otra cita de 1,91 % del año anterior.

## No obtenido

- Paro registrado y afiliación de noviembre: salen el 2-dic-2026; no existen aún. Quedan los de octubre (2.422.633 y 22.624.165 personas).
- Ibex 35, cierre del 30-nov: BME no sirve cotizaciones sin JavaScript y la búsqueda solo devolvió sesiones de mediados de noviembre (19.373 y 19.946,6 puntos, sin fecha exacta) y un dato de octubre 2025. [VERIFICAR] 19.472,1 puntos del tablero.
- Prima de riesgo y bono a 10 años del 30-nov: sin dato. Último dato firme: BdE secundario 3,85 % el 27-nov-2026 (en el tablero) y, en septiembre de 2026, prima de 47 pb con bund en 3,526 % (Europa Press, S). [VERIFICAR] Calcular la prima con el bund de la misma fecha.

## Bloque para volcar

```json
[
  {"metrica": "IPC general, variación anual (indicador adelantado)", "valor": 4.1, "unidad": "% anual", "fecha_dato": "2026-11 (publicado 2026-11-27)", "fuente": "INE, indicador adelantado del IPC", "url": "https://www.ine.es/dyngs/Prensa/adIPC1126.htm", "nivel": "P", "valor_actual_en_tablero": "4,1 % (nov-2026, avance)"},
  {"metrica": "IPC subyacente, variación anual (adelantado)", "valor": 2.6, "unidad": "% anual", "fecha_dato": "2026-11", "fuente": "INE", "url": "https://www.ine.es/dyngs/Prensa/adIPC1126.htm", "nivel": "P", "valor_actual_en_tablero": "no localizado"},
  {"metrica": "IPCA general (adelantado)", "valor": 4.1, "unidad": "% anual", "fecha_dato": "2026-11", "fuente": "INE", "url": "https://www.ine.es/dyngs/Prensa/adIPC1126.htm", "nivel": "P", "valor_actual_en_tablero": "no localizado"},
  {"metrica": "PIB 3T-2026, variación trimestral", "valor": 0.6, "unidad": "% trimestral", "fecha_dato": "3T-2026", "fuente": "CaixaBank Research / prensa (INE no abierto)", "url": "https://www.larepublica.co/globoeconomia/la-economia-espanola-crece-una-decima-menos-hasta-0-6-tras-frenarse-la-inversion-y-el-consumo-4515042", "nivel": "S", "valor_actual_en_tablero": "0,6347 % (3T-2026, provisional)"},
  {"metrica": "PIB 3T-2026, variación anual", "valor": 2.7, "unidad": "% anual", "fecha_dato": "3T-2026", "fuente": "Prensa (INE no abierto)", "url": "https://fashionunited.es/noticias/empresas/el-pib-crece-un-2-7-por-ciento-en-el-tercer-trimestre/2026103051081", "nivel": "S", "valor_actual_en_tablero": "2,6632 % (3T-2026)"},
  {"metrica": "Deuda PDE de las administraciones públicas", "valor": 1762935.788, "unidad": "M€", "fecha_dato": "2T-2026 (jun-2026); 3T aún no publicado en el CSV", "fuente": "Banco de España, be1101", "url": "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be1101.csv", "nivel": "P", "valor_actual_en_tablero": "1.762.935,788 M€ (2T-2026), 101,4 % del PIB"},
  {"metrica": "Deuda PDE de las comunidades autónomas", "valor": 355240.937, "unidad": "M€", "fecha_dato": "2T-2026", "fuente": "Banco de España, be1309", "url": "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be1309.csv", "nivel": "P", "valor_actual_en_tablero": "355.240,937 M€"},
  {"metrica": "Euríbor 12 meses, media mensual noviembre (provisional)", "valor": 3.314, "unidad": "%", "fecha_dato": "2026-11 (provisional)", "fuente": "Rankia (a la espera del Banco de España)", "url": "https://www.rankia.com/blog/mejores-hipotecas/7553417-euribor-hoy-16-noviembre", "nivel": "S", "valor_actual_en_tablero": "3,239 % (oct-2026)"},
  {"metrica": "Déficit del Estado hasta septiembre", "valor": 39034, "unidad": "M€ (2,19 % del PIB)", "fecha_dato": "2026-09 (publicado 2026-10-30)", "fuente": "Ministerio de Hacienda", "url": "https://www.hacienda.gob.es/es-ES/Prensa/Noticias/Paginas/2026/20261030-NP-DEFICIT-SEPTIEMBRE.aspx", "nivel": "D", "valor_actual_en_tablero": "no localizado en las claves buscadas"},
  {"metrica": "Déficit AAPP sin entidades locales hasta agosto", "valor": 1.75, "unidad": "% del PIB", "fecha_dato": "2026-08", "fuente": "Ministerio de Hacienda", "url": "https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/hacienda/Paginas/2026/301026-deficit-administraciones-publicas-agosto.aspx", "nivel": "D", "valor_actual_en_tablero": "no localizado en las claves buscadas"},
  {"metrica": "Paro registrado", "valor": 2422633, "unidad": "personas", "fecha_dato": "2026-10 (noviembre sale el 2-dic)", "fuente": "SEPE", "url": "https://www.sepe.es/noticia/SEPE/2026/Noviembre/paro-registrado-aumento-43128-personas-octubre-situa-2422633", "nivel": "P", "valor_actual_en_tablero": "2.422.633 personas (oct-2026)"},
  {"metrica": "Afiliados medios a la Seguridad Social", "valor": 22624165, "unidad": "personas", "fecha_dato": "2026-10 (noviembre sale el 2-dic)", "fuente": "Seguridad Social", "url": "https://revista.seg-social.es/-/afiliacion-octubre-2026", "nivel": "S", "valor_actual_en_tablero": "22.624.165 personas (oct-2026)"},
  {"metrica": "Bono español a 10 años (mercado secundario, BdE)", "valor": 3.85, "unidad": "%", "fecha_dato": "2026-11-27 (30-nov sin leer)", "fuente": "Banco de España", "url": "https://www.bde.es", "nivel": "P", "valor_actual_en_tablero": "3,85 % (27-nov-2026)"},
  {"metrica": "Rendimiento medio mensual bono 10 años España (BCE convergencia)", "valor": 4.066, "unidad": "%", "fecha_dato": "2026-10", "fuente": "BCE", "url": "https://data.ecb.europa.eu", "nivel": "P", "valor_actual_en_tablero": "4,066 % (oct-2026)"},
  {"metrica": "Ibex 35, cierre 30-nov", "valor": null, "unidad": "puntos", "fecha_dato": "2026-11-30 no verificado", "fuente": "BME (sin acceso sin JavaScript)", "url": "https://www.bolsasymercados.es/bme-exchange/es/mercados-y-cotizaciones/acciones/ibex-35-es0si0000005.html", "nivel": "S", "valor_actual_en_tablero": "19.472,1 puntos (fecha 2026-12-01, +0,4 %) [VERIFICAR]"}
]
```
