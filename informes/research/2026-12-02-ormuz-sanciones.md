# Ormuz, petróleo, OPEP+, sanciones y negociación Irán–EE. UU. (2-dic-2026)

Método: lector `scripts/leer_portwatch.py` (diff: solo cambia «leido»), FRED por curl, EIA y opec.org con Chrome (sin descargas), WebFetch/WebSearch. Sin evadir bloqueos. Nada es consejo de inversión.

## 1. Ormuz: ¿el 0 de petroleros del 29-nov es real?
- HECHO [P] (IMF PortWatch, leído 2-dic): el último dato sigue siendo 29-nov (3 buques, 0 petroleros); rezago de 3 días. No es un hueco puntual: la serie cae de 57-126 buques/día en feb-2026 (28-feb: 57) a 20 el 1-mar y 0-8 casi todos los días desde el 2-mar; excepciones: 29-abr (39) y 24-jun a 8-jul (rango 10-51).
- HECHO [D] (Lloyd's List Intelligence, brief 19-nov): 550 tránsitos totales en octubre (≈18/día) y 442 de petroleros/gas, frente a 504 y 419 en septiembre. Es unas 6 veces la cifra de PortWatch.
- HECHO [S] (The National, 21-sep, cita Reuters): parte de los buques cruza con el transpondedor apagado.
- RAZONADO: el 0 es un dato AIS real, pero no prueba cierre total; PortWatch infravalora el tráfico efectivo. La diferencia entre fuentes no está conciliada [VERIFICAR] (metodología de Lloyd's vs. AIS de PortWatch).
- Incidentes: UKMTO 7-nov, petrolero alcanzado a 15 mn al norte de Khasab (tripulación a salvo) [S, resumen de buscador]. 29-nov: la IRGC afirma que tres petroleros chocaron con minas (afirmación iraní, sin verificación independiente) [S].
- Caso alcista (para el crudo): minas y ataques, seguros y fletes por encima de un tercio del valor de la mercancía (OPEP+, 29-nov), producción del Golfo bajo cuotas. Caso bajista: tránsitos de Lloyd's en máximo de 3 meses en octubre, el plan iraní de dos días para reabrir, y previsión de la AIE de exceso de oferta en 2027 si el flujo se normaliza [S, investinglive 1-nov].

## 2. Brent y WTI
- HECHO [P] (EIA RBRTED/RWTCD leído con Chrome; FRED DCOILBRENTEU/DCOILWTICO por CSV; coinciden): último dato 24-nov: Brent 91,80 $ (23-nov 91,20; 20-nov 92,76), WTI 82,24 $ (81,42). WTI 23-nov es el mínimo desde antes de octubre en la serie leída. Rezago ≈6 días.
- [S] BigGo (2-dic) citando Stocktwits: 1-dic intradía Brent ≈95,70 (cierre previo 95,44) y WTI 87,29 (83,08). Futuros, no comparables con el spot; sin fuente primaria.

## 3. OPEP+ tras el 29-nov
- HECHO [P] (opec.org, 29-nov, 42.ª reunión ONOMM): reafirma la Declaración de Cooperación y el JMMC (cada dos meses); respalda la evaluación de capacidad máxima sostenible (MSC) como referencia para las bases de 2027, aunque algunos países piden más consultas hasta fines de marzo de 2027; la decisión de niveles se aplaza a la 43.ª reunión del 6-jun-2027 «o antes». No hay subida ni recorte anunciado.
- HECHO [P] (opec.org, 29-nov, siete países): subrayan la seguridad de rutas marítimas, preocupación por ataques a infraestructura y costes de envío/seguro de más de un tercio del valor.
- Contexto [S/D]: el 1-nov los siete mantuvieron los objetivos de diciembre (tercer mes sin cambios); los miembros del Golfo bombean muy por debajo de sus cuotas por la restricción en Ormuz.
- Lectura [RAZONADO]: con producción real por debajo de cuota, las cuotas importan poco a corto plazo.

## 4. Sanciones (OFAC)
- HECHO [P] (ofac.treasury.gov/recent-actions, vista el 2-dic; la más reciente listada es 23-nov): Irán: designaciones el 4, 6, 9 (actualización), 20 y 23-nov; Rusia: licencia general enmendada y FAQ el 19-nov (detalle no leído) [VERIFICAR]. La página no menciona cripto en ninguna acción.
- 23-nov (ficha oficial): 8 personas y 22 entidades en SDN, nota «Operation Economic Outcast» sobre redes de banca en la sombra de Irán; incluye casas de cambio (Mellat Exchange, Mina Fashki and Partners Exchange, Iran Center for Exchange of Currency and Gold), comerciantes en EAU, Hong Kong y Turquía, y dos de petróleo/derivados. Afecta a pagos y cambio de divisas; sin referencia a activos digitales en la ficha.
- Limitación: no he descargado la SDN completa ni su diff diario; falta dato posterior al 23-nov [VERIFICAR].

## 5. Negociación Irán–EE. UU.
- [S] BigGo Editorial (2-dic) atribuye a Trump, en Washington el 1-dic: «We're not looking for an agreement in any way, shape or form» y «We don't think we need an agreement any longer». También que no busca cambio de liderazgo en Teherán. No he encontrado texto primario (Casa Blanca, agencia) tras dos búsquedas: [VERIFICAR] fecha y literalidad.
- HECHO [D] (Al Jazeera, 30-nov): Araghchi dice el 29-nov que no hay novedades y que el plan de dos días para reabrir Ormuz sigue sobre la mesa si EE. UU. cumple las demandas de Irán; mediación de Catar y Pakistán.
- Sesgo: declaraciones de ambas partes son posición negociadora; Trump ya había dicho el 8-oct que un acuerdo «no es algo que quiera hacer» (Tribune, [S]) y aun así hubo contactos: [ESPECULACIÓN] sobre el significado.

## Cambios en archivos
- `explorador/hitos_petroleo.json`: nota ampliada (contraste EIA/FRED, intradía 1-dic, OPEP+).
- `explorador/ormuz-portwatch.json`: «leido» actualizado por el lector y aviso ampliado (Lloyd's, AIS apagado).
