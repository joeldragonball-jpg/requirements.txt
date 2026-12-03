# Automatización: dejar listo, sin activar · 3-dic-2026

Bloque D de la sesión del 3-dic. Nada de esto se ha activado: no se ha lanzado ningún workflow, no se ha creado ninguna tarea programada y no se ha tocado ningún `.yml`. Todo lo comprobado aquí se hizo en local con `curl` y Python, con el User-Agent por defecto.

## 1. `lecturas-lentas.yml`: plan de prueba a mano

**Qué es (leído en el archivo):** el workflow lanza `leer_gdelt.py` (semanal), `leer_bdns.py` y `leer_contratacion.py --con-encargos` (mensual). Después pasa `guarda_diff.py --restaurar` y hace commit de 3 archivos. Los cron están comentados, así que solo se lanza a mano (Run workflow). El job tiene un tope de 120 min y cada paso uno de 30, 30 y 40 min.

**Línea base (3-dic, local):**

| Archivo | Tamaño | Fecha interna |
|---|---|---|
| explorador/conflictos-gdelt.json | 17.402 B | leido 2026-11-15 |
| explorador/espana-subvenciones.json | 41.492 B | generado 2026-11-10 |
| explorador/espana-contratacion.json | 91.300 B | generado 2026-11-22 |

**Checklist (lo haces tú en GitHub → Actions → «Lecturas lentas» → Run workflow):**
1. Antes de lanzar: en el PC, `git pull`. Comprueba que esos 3 archivos no tienen cambios sin subir (`git status`), porque el workflow hace `pull --rebase` y chocaría.
2. **Prueba 1: grupo `semanal`** (solo GDELT, unos 22 min en local). Así se mide un lector y no tres a la vez.
3. En el registro del run apunta: duración del paso GDELT, si aparecen 429 y si la guarda sacó algún `::warning::` de «DEGRADADO».
4. Si hubo commit: `git pull` en el PC, `git show --stat HEAD` (solo debe tocar `conflictos-gdelt.json`). Comprueba que `leido` es de hoy y que el tamaño no ha bajado más de un 30 %. Después ejecuta `PYTHONIOENCODING=utf8 python scripts/revisar_explorador.py` (0 avisos).
5. **Prueba 2: grupo `mensual`** (BDNS y PLACSP). PLACSP pasó de 15 min solo descargando en local, así que su tope de 40 min puede quedarse corto. Si el paso acaba en «timeout», no es un fallo de datos: la guarda restaura y no se pierde nada.
6. Criterio para activar los cron. Los dos runs deben cumplir tres cosas: (a) terminan dentro de los topes, (b) la guarda no restaura nada, o restaura con motivo claro, y (c) el diff es razonable. Si se cumple, descomenta las 3 líneas de `schedule` y sube PLACSP a `timeout-minutes: 60` si rozó los 40.
7. Si GDELT da 429 seguido desde Actions, se deja semanal y no se insiste. No se cambia el User-Agent.

## 2. `leer_ofac.py` en `paneles.yml`, con guarda de diff (propuesta)

**Prueba hecha hoy:** `python scripts/leer_ofac.py --seco` tardó unos 6 s. La lista SDN está publicada el 2026-12-01 [P], con 19.630 registros: Irán 4.128, Rusia 6.806 y cripto 91 (XBT 65, ETH 41, XRP 0, USDT 18). Sin cambios frente a la línea base de hoy. Fuente: SDN.CSV de OFAC, leído el 3-dic-2026.

**Riesgo detectado:** el lector escribe el resumen dentro de `explorador/regulacion.json` (clave `ofac_sdn`). Ese archivo ha cambiado 44 veces desde el 1-nov (rutinas W03, W05 y research). Si el bot hace commit en el mismo archivo que una rutina local, el `pull --rebase` del workflow puede chocar y el push falla.

**Opción A (mínima, sin tocar la vista):** añadir este paso a `paneles.yml` antes de «Guarda de diff»:

```yaml
      # Sanciones OFAC (SDN): sin IA ni claves, una descarga de ~6 s; si falla, sale con 1 y no escribe nada.
      - name: Leer OFAC SDN
        continue-on-error: true
        timeout-minutes: 3
        env:
          PYTHONIOENCODING: utf-8
        run: python scripts/leer_ofac.py
```

Además, añadir `explorador/regulacion.json explorador/ofac-estado.json` al `git add` del paso «Guardar si hay cambios». La guarda ya cubre el caso de una lista que se vacía o pierde claves. El propio lector se niega a escribir si hay menos de 10.000 registros, si una categoría sale vacía o si `regulacion.json` no se reserializa idéntico.

**Opción B (recomendada por el riesgo de choque):** cambiar `DESTINO` a un archivo propio, `explorador/ofac-sdn.json`, y que `vistas.html` y `docs/orbita` lean `ofac_sdn` de ahí. Así el bot no toca un archivo que se edita a mano casi a diario. Cuesta un cambio pequeño en el lector y en la vista. Haría falta tu OK.

**Limitaciones (ya en el lector):** solo guarda conteos y huellas de IDs, no la lista. Las bajas y los cambios de programa se ven como delta, sin nombre. «Nuevas» se detectan por ID mayor que el máximo anterior, lo cual es una aproximación.

## 3. FRED: spreads, estrés y M2 parados

**Diagnóstico (leído en `scripts/actualizar_paneles.py`):** los paneles leen `fred.stlouisfed.org/graph/fredgraph.csv` sin clave. Desde los runners de GitHub no responde, así que se activa `FRED_CAIDO` y se conserva el dato anterior (paneles parados desde el 8-nov). Desde el PC hoy responde 200. La API oficial `api.stlouisfed.org/fred/series/observations` exige `api_key`: sin ella devuelve el error 400 «Variable api_key is not set» (probado el 3-dic).

**Qué dice FRED (leído en fred.stlouisfed.org/docs/api/api_key.html, 3-dic):** todas las peticiones requieren una clave de 32 caracteres. Se pide desde la cuenta de fredaccount.stlouisfed.org y conviene una clave distinta por aplicación. Al usarla aceptas sus condiciones de uso (fred.stlouisfed.org/docs/api/terms_of_use.html). Los datos ICE BofA de los spreads tienen licencia propia [VERIFICAR redistribución]: hoy ya se muestran solo el valor y la fecha, con enlace.

**Pasos para ti (la clave no pasa por mí ni por ningún archivo):**
1. Entra en https://fredaccount.stlouisfed.org, crea la cuenta y verifica el correo.
2. Menú «API Keys» → «Request API Key». Describe el uso, por ejemplo «panel personal sin fines comerciales, lectura diaria de series públicas». Copia la clave.
3. En GitHub: tu repo → Settings → Secrets and variables → Actions → New repository secret. Nombre: `FRED_API_KEY`. Valor: la clave. Guardar.
4. En el PC, solo si quieres probar en local, ponla como variable de entorno de tu usuario (Configuración de Windows → Variables de entorno → `FRED_API_KEY`). Nunca en `.env` dentro del repo ni en `privado/`.
5. Dime «clave creada». Entonces preparo el cambio (sin ver la clave). `_fred_csv` y `_fred_serie` usarán `api.stlouisfed.org/fred/series/observations?series_id=…&api_key=${FRED_API_KEY}&file_type=json` si la variable existe y, si no, seguirán con `fredgraph.csv`. En `paneles.yml` bastará con añadir `FRED_API_KEY: ${{ secrets.FRED_API_KEY }}` en el `env` de los pasos «Automatizar datos manuales» y «Descargar los datos». La clave nunca se imprime: los registros de Actions la enmascaran y el código no la escribirá en ningún JSON.

**Seguridad:** el repo es público. GitHub no pasa los secretos a los workflows lanzados desde forks. Revisa que ningún `print` de error incluya la URL completa con la clave; lo dejaré con la URL recortada.

## 4. Rutinas programadas que faltan (propuesta, sin crear)

Se compararon las 21 tareas programadas activas con las filas W01-W23 de `research/tareas.csv`. Ya están programadas R00 (apertura y cierre), W01, W02, W03, W05 (+W04), W06 (+W09), W10 (+W07), W12-W23. **Huecos:**

| # | Propuesta | Por qué | Fila |
|---|---|---|---|
| 1 | **Programar W08 · Auditoría mensual** (último miércoles del mes, 10:00: cron `0 10 * * 3` y el prompt sale sin hacer nada si no es el último miércoles. Ojo: `0 10 24-31 * 3` NO sirve, porque cron une día del mes y día de la semana con «o») | La fila existe y es recurrente, pero no hay tarea programada: la última fue el 25-nov y el planning la da como pendiente | Existente (W08); no crea fila |
| 2 | **W14 ampliada: post-evento de impacto alto** (añadir al domingo los eventos «alto» de la semana sin research; o un pase el lunes 09:50) | El planning muestra «SIN research: decidir (EV)» en las elecciones de España del 29-nov (alto), la OPEP+ del 29-nov y el IPCA del 1-dic. W14 se ejecutó el 29-nov a las 11:05, antes del resultado electoral | Existente (W14); se amplía su prompt |
| 3 | **W13 ampliada: salud de bots** (lunes): `gh run list` de paneles, votos y despertador, más los avisos de la guarda de diff y de las lecturas lentas | El planning lista «Bots con problema: votos de noticias, despertador de la app, paneles de datos» y no hay rutina que lo mire | Existente (W13); se amplía su prompt |

Las tres reutilizan filas existentes; no se añade ninguna al planning. Para activarlas hace falta tu OK. Después: `create_scheduled_task` para W08, y editar el SKILL.md de W13 y W14.
