# W09 · Resumen semanal (viernes 18-dic-2026, por la mañana)

Sin recomendaciones de compra/venta. Etiquetas: [P] primaria leída, [D] documento de la propia parte, [S] prensa/agregador, [VERIFICAR], [ESPECULACIÓN]. Fuentes: R00 del 12 al 18-dic, W01 (14-dic), W02 (15-dic), W03 (16-dic), EV del 16-dic, W05 (17-dic) y W06 de hoy. Corte: apertura del 18-dic (08:07 Madrid). Rutina desatendida.

## 1. Qué cambió de verdad
- **Tipos (semana de bancos centrales):**
  - **BoJ** sube a ~1,5 % por 7-2 (18-dic, en vigor el 21-dic); disienten Asada y Sato, que querían esperar a ver el efecto de las subidas anteriores [P, [boj.or.jp](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf)].
  - **BCE** sube 25 pb (depósito 2,75 % [cifra S]) por la «perturbación energética que comenzó en marzo» (17-dic) [P].
  - **BoE** mantiene el 4 % por 5-4; cuatro querían 4,25 % y deja abierta una subida en febrero (17-dic) [P, minutas].
  - En claro: los tres grandes fuera de EE. UU. van hacia más tipos por el petróleo caro; ninguno baja.
- **Bonos:** el 10 años de EE. UU. sube de 4,895 % (16-dic) a **4,971 %** (17-dic), a las puertas del 5 % [S, `precios_vivos.py`]. W02 (15-dic): sin cambios de calificación soberana en la semana [P en W02].
- **Bolsa:** martes 15 S&P −1,3 % (mínimo 6.893); miércoles 16 +1,2 % con chips +6,6 %; jueves 17 **+3,2 %** (segundo mejor día del año) y Nasdaq +4,1 % por Nvidia y una frase de Trump sobre chips a China (no es licencia ni norma) [S, AP]. Micron (17-dic, tras el cierre) bate con 63.610 M$ de ingresos y aun así cae en el *after hours* [P en ingresos; S en reacción].
- **Regulación y Congreso de EE. UU.:**
  - H.R. 1520 firmada el 12-dic: el Gobierno federal tiene fondos hasta el 19-mar-2027 [P, W05].
  - NDAA (ley de defensa) tumbada tres veces en la Cámara: regla H.Res. 1699 (212-216, 15-dic) y la ley por vía rápida (205-216, 16-dic) [P/S, W05 y v711]. Arrastra la prórroga del veto al dólar digital de la Fed que, según prensa, iba dentro (v630) [VERIFICAR].
  - FDIC: norma GENIUS aprobada el 10-dic, en vigor el 18-ene-2027 [P, W05].
  - CFTC: mesa sobre derivados 24/7 el 15-dic (v701); sin resumen oficial a 18-dic [P].
  - CLARITY: sin votación; quedan días hábiles hasta el 3-ene-2027.
- **G20 de Doral (15-dic):** la declaración pide a los organismos de normas apoyar la innovación privada; no nombra Basilea, BIS ni cripto [P, releído en W06].
- **Comercio:** UE e India firman su acuerdo de libre comercio (16-dic, Bruselas) [P, EV 16-dic].
- **ETF, XRP y XLM:**
  - **ETF de BTC:** cuatro salidas seguidas hasta el 16-dic (−250,8 M$ el 15 y −281,6 M$ el 16, Farside [P en W05]); ~778 M$ en cuatro sesiones según The Block (v715) [S].
  - **Precios:** BTC 46.806 $ (11-dic) → 43.849 $ (16-dic) → 45.939 $ (17-dic) → 44.820 $ (18-dic, 08:07); XRP 0,7821 → 0,7262 → 0,7819 → 0,7625 $; XLM 0,1237 → 0,1127 → 0,1208 → 0,1174 $. Miedo y codicia entre 5 y 10 toda la semana: miedo extremo [S, `precios_vivos.py`].
  - **XRPL:** préstamos (LendingProtocol, V1_1) y bóvedas (SingleAssetVault) siguen sin activar [P, ledger 18-dic]; fixCleanup3_5_0 con 25 de 35 votos el 16-dic [P, W05]. El software se llama xrpld desde junio (v692).
- **Energía y geopolítica:** ataques a petroleros en el Golfo (UKMTO, 14 y 16-dic) [P, EV]; Brent de 85 $ (16-dic) a 87,5 $ (17-dic) [S]; investingLive habla de ~90 $ y ocho ataques en 24 h [S, VERIFICAR]. España: IPC definitivo de noviembre 4,0 % [P, INE].

## 2. Qué se verificó y qué quedó abierto
- **Predicciones (W06):** #78 (BoJ sube en diciembre) **acertó** [P]; #81 (lending del XRPL antes de fin de año) casi seguro **falla** [P]; #92 sigue abierta sin desbandada; nueva #95 (JPMorgan: rebote de BTC y oro) va en contra por ahora.
- **Voces (W06):** 6 «sin confirmar» revisadas con fuente primaria: v692 pasa a compatible; v677, v696 y v699 bajan a C (atribuciones del canal que no están en el texto oficial); v697 pasa a E. Nuevas v712-v715: disidentes del BoE [P], JPMorgan, StoneX y QCP [S].
- **W05 (17-dic):** 14 afirmaciones: 11 cerradas, 2 parciales, 1 sin fuente (acuerdo EE. UU.–India en el G20).
- **Sigue en [VERIFICAR]:** cierres exactos de Asia del 18-dic (Yahoo y la agencia no cuadran); desfase del Brent (87 $ frente a ~90 $); titular de «cortos récord» en ETF de BTC (investingLive) frente al informe de JPMorgan del 3-dic; qué dijeron Ueda (rueda de prensa del 18-dic) y Lutnick; texto de la NDAA y la prórroga anti-CBDC.
- **Calendario a corregir:** `eventos/calendario.toml` aún da el impuesto cripto de Corea el 1-ene-2027, pero el W03 del 11-dic recogía su aplazamiento a 2029 [S, VERIFICAR antes de cambiarlo].

## 3. Calendario (19-dic a 4-ene)
| Fecha | Qué | Por qué importa |
|---|---|---|
| 21-dic | Entra en vigor la subida del BoJ; LPR de China; USDC como margen en ICE Futures U.S. | Yen, tipos chinos y colateral cripto |
| 23-dic | PCE de noviembre y PIB de EE. UU. (3.ª estimación) [calendario del repo]; constitución de las Cortes en España (10:00) | Inflación que mira la Fed; política española |
| 24-25 dic | Mercados cerrados o a media sesión por Navidad [VERIFICAR horarios] | Poca liquidez: movimientos bruscos con poco volumen |
| 31-dic | Plazos: Swift con 19 bancos (v014), JPMD en Canton (v041), DTCC Collateral AppChain, Qivalis, trílogo del euro digital; predicciones #2, #3, #6, #16, #17, #54, #81, #92, #95 | Muchas promesas de «fin de 2026» se resuelven ese día |
| 1-ene | Escrow mensual de Ripple; DAC8 (primeros modelos 172 y 175 en España); Brasil, retención de 24 h (Res. BCB 584) | Hitos regulatorios y de oferta |
| 3-ene | Fin del 119.º Congreso de EE. UU. | Lo que no se apruebe (CLARITY, NDAA) decae y vuelve a empezar |

**Rutinas que tocan (según el patrón de las semanas anteriores):** lun 21 W01 · mar 22 W02 · mié 23 W03 y W08 · jue 24 W05 (y revisión de vigiladas C340-C342, C68B, C261) y W04 (semana par) · vie 25 W06+W09 (festivo: si no se lanza, pasar al 26-27). Cada día: R00, W12, W20-W23.

## 4. Coste de la semana
- La semana de cuota empezó el 15-dic a la 01:00 UTC y se restablece el **22-dic a la 01:00 UTC**. Medidos: W03 en 20 % al empezar (16-dic); W05 38 % → 39 % (17-dic); esta sesión W06+W09 empezó en **57 %**.
- El salto de 39 % a 57 % entre el 17 y el 18-dic corresponde sobre todo a las sesiones de la Órbita del 17-dic por la tarde-noche (decenas de commits de diseño), no a rutinas [ESPECULACIÓN por los commits; no medido por tarea].
- Columna «Real» de `research/COLA.md`: solo W06/W09 tienen coste anotado esta semana; el resto va en `informes/rutinas/` [VERIFICAR completitud].
- Margen hasta el umbral de esta rutina (75 %): ~18 puntos para 3,5 días.

## 5. Lecciones (sin repetir las anteriores)
- Las agencias de calificación y los bancos de inversión aparecen casi siempre vía prensa [S]; los bancos centrales publican el voto y el razonamiento de cada miembro [P]: para voces «críticas» conviene tirar primero de minutas oficiales.
- Una promesa de «fin de año» en el XRPL se puede descartar antes: si la enmienda no tiene mayoría 14 días antes del plazo, ya no llega.

## 6. Plan de la semana siguiente: modo ahorro moderado
Con 57 % usado y reinicio el 22-dic, y una semana de Navidad con poca actividad oficial:
- **Prioridad:** cerrar el 31-dic con una sola pasada (todas las promesas de «fin de 2026» de la tabla) en vez de varias sueltas; PCE del 23-dic dentro del R00 o W01.
- **Sin temas nuevos** hasta cerrar los [VERIFICAR] de la sección 2 y el error del calendario de Corea.
- Hasta el 22-dic (antes del reinicio): solo R00 y las rutinas diarias ligeras; la Órbita, si hay más trabajo de diseño, mejor tras el reinicio.

**Dos cosas a vigilar:**
- (a) El bono a 10 años de EE. UU. y el 5 %, con tres bancos centrales subiendo y el PCE del 23-dic.
- (b) El 31-dic: cuántas promesas institucionales de «fin de 2026» se cumplen de verdad (Swift, JPMD, DTCC, Qivalis, euro digital).

## Seguridad
- Sin claves ni secretos; `privado/` sin tocar; sin API de Anthropic ni workflows.
- Se descargaron PDF públicos (BoJ, BlackRock) a la carpeta temporal de la sesión y se leyeron con pdftotext; no se ejecutó nada de ellos.
- Consultas de solo lectura al XRPL (xrplcluster.com) y a la API pública de GitHub; ningún formulario ni inicio de sesión.
