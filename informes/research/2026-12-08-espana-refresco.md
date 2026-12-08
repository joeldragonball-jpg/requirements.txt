# España: refresco del 8-dic-2026

[P] = leído en fuente oficial · [S] = prensa · [VERIFICAR] = sin contrastar. Cifras en M€.

## BOE (espana-leyes.json)
- [P] RDL 37 a 41/2026 convalidados por la Diputación Permanente (Resoluciones de 26-nov, BOE 28-nov; leído el título).
- [P] RDL 42/2026 (jornada, permisos), 43 (impuesto a la banca prorrogado a 2027, autónomos), 44 (crédito al consumo) y 45 (abonos de transporte 2027), BOE 25-nov. Sin convalidación publicada a 8-dic; el plazo vence hacia el 24-dic (cálculo propio).
- [P] Añadidos también RD 1062, 1063 y 1065 (energía), Orden HAC/1310 (modelos informativos) y Circulares CNMV 1 y 2/2026.
- No incluidas las leyes autonómicas publicadas en el periodo.

## Justicia (espana-judicial.json)
- [P] Pujol: sentencia de la Audiencia Nacional; Jordi Pujol Ferrusola 16 años, Josep 2 años, resto de hermanos juzgados absueltos. No consta firmeza.
- [P] Procés: sobreseimiento libre por amnistía para Puigdemont, Comín y Puig.
- [P] Plus Ultra: Zapatero citado como investigado el 26-feb-2027. Aparte, sentencia contencioso-administrativa del Supremo sobre acceso al expediente de la SEPI.
- [P] Kitchen: rechazado un recurso del PSOE; la causa sigue pendiente de sentencia.
- [S] Begoña Gómez: apertura de juicio oral con jurado (sep-2026), no recogida antes; recursos sin comprobar.
- Las fechas de las notas de poderjudicial.es (30-nov, 23-nov, 2-dic) son según prensa [S]: la página no las muestra.
- Solo se miraron los 10 titulares más recientes de cada listado. El resto de casos no se ha releído.

## Contratación (espana-contratacion.json), PLACSP noviembre 2026 [P]
- Licitaciones: 39.374 expedientes; 31.656 adjudicaciones con importe, 18.907,7 M€.
- Menores: 48.239 expedientes; 234,0 M€.
- Mayor adjudicación del fichero: Renfe a Siemens Mobility, 1.218,1 M€ (fecha 27-oct-2026).
- Encargos a medios propios (acumulado del ZIP 2026): 3.356, 5.584,9 M€.
- El resumen de octubre queda en historico_meses. Los avisos de auditoría del 18-nov no se han repetido sobre noviembre [VERIFICAR].
- Cambiada la leyenda de la ventana en scripts/leyendas_contratacion.py (decía octubre).

## Subvenciones (espana-subvenciones.json), BDNS [P]
- Ventana añadida 17-nov a 7-dic: 130.493 concesiones, 2.924,4 M€ (provisional, la publicación va con retraso).
- Mayor concesión: Iberdrola Hidrógeno, 241,9 M€ (IDAE, 25-nov).
- La ventana principal no se ha sustituido.

## Investigaciones (espana-investigaciones.json)
- Sin comunicado oficial nuevo localizado de la Fiscalía Europea sobre Adif [VERIFICAR].
- [S] Tribunal de Cuentas, informe 1.703: unos 3.539 M€ de premios de Loterías no repartidos sin rendición. Guardado en prensa_por_verificar.
- Los 5 casos del archivo no se han releído.

## Pendiente
- scripts/vigilante_boe.py solo recorre disposiciones con epígrafe: no vio los RDL 42-45 ni las Resoluciones de convalidación. Hay que arreglarlo (no estaba en mi alcance).
- No se han ejecutado los construir_* (móvil, seguimiento, Órbita, índice).
- revisar_explorador.py: 0 avisos.
