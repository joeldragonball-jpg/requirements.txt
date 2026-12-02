# Automatización de workflows (plan A) — 2-dic-2026

## Qué se cambió
- `scripts/guarda_diff.py` (nuevo): compara cada archivo modificado de `explorador/` con `HEAD`. Marca DEGRADADO si el tamaño baja >30 %, desaparecen claves de primer nivel, una lista de primer nivel (o un .jsonl) pierde >20 % de elementos, o retrocede la fecha máxima de `leido`/`actualizado`/`generado`. Excepciones al inicio del script: edgar.json, etf-historial.jsonl, precios_vivos.json, precios_r00.json, frescura.json. Con `--restaurar` hace `git checkout HEAD -- archivo` y sigue (sale 0 con aviso `::warning::`); sin él sale 1.
- `.github/workflows/paneles.yml`: paso «Leer la fiscalidad de EE. UU. (solo lunes)» (`leer_fiscal_eeuu.py`, también en ejecución manual), paso «Guarda de diff» tras los lectores y antes de «Comprobar el archivo»/commit, y `explorador/eeuu-fiscal.json` añadido al `git add`.
- `.github/workflows/lecturas-lentas.yml` (nuevo): GDELT (semanal), BDNS y PLACSP+encargos (mensual), guarda de diff y commit solo de `conflictos-gdelt.json`, `espana-subvenciones.json`, `espana-contratacion.json`. **Cron comentados: solo `workflow_dispatch`** (ver abajo).

## Pruebas
- guarda_diff: pasa limpio sobre el estado actual; con una clave de primer nivel borrada de `bancos-eba.json` devuelve 1 con motivo legible y `--restaurar` lo devuelve a HEAD (comprobado con git status).
- `leer_fiscal_eeuu.py`: OK en 12 s, sin fallos, sin cambios respecto a HEAD (ya estaba al día).
- YAML: `yaml.safe_load` correcto en paneles.yml y lecturas-lentas.yml (con el Python de `.agent-reach-venv`).

## Qué quedó fuera y por qué
- `leer_gdelt.py` (~22 min en local: 28 peticiones con espera de 10 s y reintentos por 429), `leer_bdns.py` (~19 min), `leer_contratacion.py --con-encargos` (>15 min, solo la descarga de ZIP). La coordinación los paró; **no probados**, no se comprobó que no degraden datos. Por eso el workflow no tiene cron. Pasos: lanzarlo a mano una vez (Run workflow, grupo = semanal o mensual), mirar tiempos y el aviso de la guarda, y entonces descomentar los cron.
- Riesgo a vigilar: `leer_contratacion.py` sin `--con-encargos` podría perder el bloque `encargos_medios_propios` (la guarda lo detectaría como clave perdida solo si es de primer nivel).
- No se tocaron `frescura.json`, `indice-investigacion.md`, cerebro/ ni privado/. Sin commit ni push; ningún workflow lanzado.
