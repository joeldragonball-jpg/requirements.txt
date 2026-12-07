# Cobertura, huecos y repeticiones (2026-12-07)

Generado por `scripts/auditar_cobertura.py` (local, sin IA). Los hallazgos son datos objetivos; interpretarlos es aparte.

## 1. Capas sin movimiento reciente en la Línea de tiempo (lo más viejo primero)

Ojo: solo cuenta la Línea de tiempo; la Matriz de regulación es otro almacén (ver sección 6).

| Capa | Hechos | Último | Días | Niveles |
|---|---|---|---|---|
| Depósitos tokenizados | 7 | 2026-10-19 | 49 | {'S': 2, 'P': 5} |
| Fondos, ETF y tesorerías | 22 | 2026-11-20 | 17 | {'sin nivel': 1, 'S': 5, 'P': 16} |
| Bancos centrales y CBDC | 21 | 2026-11-20 | 17 | {'S': 4, 'P': 17} |
| Liquidación y custodia | 17 | 2026-11-25 | 12 | {'P': 11, 'sin nivel': 3, 'S': 3} |
| Tokenización (RWA) | 35 | 2026-11-29 | 8 | {'P': 26, 'S': 9} |
| Deuda soberana y bonos | 46 | 2026-11-30 | 7 | {'P': 41, 'S': 5} |
| Stablecoins | 43 | 2026-12-01 | 6 | {'P': 33, 'S': 7, 'sin nivel': 3} |
| Matriz de riesgos | 37 | 2026-12-02 | 5 | {'sin nivel': 7, 'P': 27, 'S': 3} |
| Regulación y política monetaria | 95 | 2026-12-03 | 4 | {'P': 76, 'S': 18, 'sin nivel': 1} |
| Redes y activo puente | 41 | 2026-12-03 | 4 | {'sin nivel': 6, 'P': 27, 'S': 8} |
| Política y elecciones | 86 | 2026-12-04 | 3 | {'S': 16, 'P': 69, 'V': 1} |
| Liquidez y tipos oficiales | 70 | 2026-12-04 | 3 | {'P': 54, 'S': 16} |
| Energía y Ormuz | 42 | 2026-12-04 | 3 | {'P': 26, 'S': 15, 'V': 1} |

## 2. Concentración por país en los hechos

Menciones totales: 554. Las 3 primeras: EE. UU. 159 (28 %), España 69 (12 %), Internacional 64 (11 %).

- Países con ficha pero **0 hechos** en la Órbita (3): Venezuela, Cuba, México.
- Países con hechos pero **sin ficha**: Hong Kong, Unión Europea, Luxemburgo, Arabia Saudí, Corea del Sur, Zona euro, Taiwán, Catar, Singapur, Australia, UE, Ucrania, Filipinas, Türkiye, Bélgica, Portugal, Hungría, Suiza, Tailandia, Malasia, Turquía.

## 3. Calidad de los hechos

- Sin nivel de certeza: 21 de 563.
- Sin informe de respaldo: 36 de 563.
- Con fecha futura: 1.

## 4. Posibles repeticiones (mismo actor y fecha, o texto casi igual)

- 2026-10-28 · DTCC: Lanza su servicio de tokenización («Goes Live») en Canton y Besu, con 20 partici ⟷ Arranca el DTCC Tokenization Service (DTC): crea representaciones tokenizadas de
- 2026-10-28 · Reserva Federal (FOMC): Mantiene el rango en 3,75–4,00 % con votación 10–2 (Cook y Hammack querían +25 p ⟷ Mantiene el rango de fondos federales en 3,75-4,00 % por 10 votos a 2; Lisa D. C
- 2026-11-04 · Seguridad Social: Paro registrado de octubre: 2.422.633 personas (+43.128 en el mes; −21.133 en un ⟷ Afiliación media de octubre: 22.624.165 personas (+186.612 en el mes; +784.573 i
- 2026-11-01 · OPEP+: Comunicado de los 7 países de OPEP+: mantienen la producción requerida de septie ⟷ Siete países (Arabia Saudí, Rusia, Irak, Kuwait, Kazajistán, Argelia y Omán) dec
- 2026-10-07 · Banco de la Reserva de la India: El comité de política monetaria sube el repo 25 pb a 5,50 % por unanimidad y pas ⟷ Las declaraciones del Gobernador y de políticas de desarrollo del 7-oct no menci
- 2026-11-12 · DTCC: Anuncia planes para tokenizar en Solana activos elegibles custodiados en DTC; in ⟷ Anuncia que enlazará su servicio de tokenización (DTS, en producción desde el 28
- 2026-11-13 · INE: IPC de octubre de 2026 (definitivo): 4,9 % anual (igual que en septiembre) y +0, ⟷ PIB del 3.er trimestre de 2026 (CNTR): +0,63 % trimestral y +2,66 % anual (corre
- 2026-10-30 · Banco de Japón: Mantiene el tipo en 1,25 % (votación 8-1). Solo el disidente Takata dice que la  ⟷ Además de mantener el tipo, sube la venta de ETF de unos ¥330.000 M a unos ¥860.
- 2026-07-27 · Tribunal de Cuentas (España): Informe 1.685 (CSD, Team España y PRTR, 2021-2024): subvención directa de 12 M€  ⟷ Informe 1.686 (programa 133A, Instituciones Penitenciarias, 2023-2024): 2.185 co ⟷ Informe 1.687 (Consorcio Casa del Mediterráneo, 2024-2025): gasto de 1,5 M€ al a
- 2026-11-19 · Kremlin (Putin, rueda de prensa): Putin dice que en la reunión a tres se habló de reformar el Consejo de Seguridad ⟷ Putin dice que el puente de Crimea sufrió daños serios en la calzada y que el fe
- 2026-11-17 · INE: Compraventas de viviendas en sep-2026: 54.548 (nueva 12.145; segunda mano 42.403 ⟷ Hipotecas sobre viviendas en ago-2026: 33.841 (+2,3 % anual); importe 6.134,9 M€
- 2026-11-24 · Consejo de Ministros (España): Aprueba un RDL que prorroga en 2027 el impuesto sobre el margen de intereses de  ⟷ Aprueba un RDL sobre contratos de crédito al consumo, sobreendeudamiento y fraud ⟷ Aprueba un RDL de transporte público: bonificación de abonos en 2027 y financiac ⟷ Aprueba un RDL de permisos por nacimiento, duelo y cuidados (modifica el Estatut
- 2026-07-08 · OTAN: Declaración de la Cumbre de Ankara: los aliados prometen 70.000 M€ en equipo mil ⟷ Cumbre de Ankara: más de 50.000 M€ en nuevos contratos de compra de defensa y pr
- 2026-12-01 · Eurostat: Inflación adelantada de la eurozona en noviembre: 3,7 % (4,0 % en octubre); ener ⟷ IPCA adelantado de la zona euro en noviembre: 3,7 % anual (octubre 4,0 %). Estim
- 2026-11-30 · CoinDesk: El Senado avanza los candidatos a la CFTC hacia la votación final. ⟷ El sistema de préstamos nativo de XRPL consigue los votos de validadores.

## 5. Tensiones entre hechos del mismo tema (revisar a mano)

- Hechos que hablan de tipos: {'tipos: sube': 10}. Si hay de ambos signos en el mismo mes, comprobar que no se contradicen.

## 6. Sincronía entre almacenes (para corregir, no para interpretar)

- Celdas de la Matriz con fuente [P] de los últimos 75 días **sin ningún hecho de la Línea de tiempo cerca** (±10 d, mismo país): 14.
  - 2026-11-21 · sv · tokenizacion
  - 2026-11-14 · es · stablecoins
  - 2026-11-14 · es · custodia
  - 2026-11-14 · Suiza · tokenizacion
  - 2026-11-13 · Canadá · ley_marco
  - 2026-11-04 · es · fiscal
  - 2026-11-02 · Suiza · fiscal
  - 2026-10-31 · Suiza · cbdc
  - 2026-10-30 · brics · ley_marco
  - 2026-10-28 · es · tokenizacion
  - 2026-10-21 · sv · custodia
  - 2026-10-16 · ar · custodia
  - 2026-10-12 · brics · stablecoins
  - 2026-10-01 · sv · ley_marco
- Celdas de la Matriz **caducadas**: 0.
- Celdas con «próxima fecha» **ya pasada** (falta anotar qué ocurrió): 2.
  - India · cbdc (próxima 2026-12)
  - Suiza · fiscal (próxima 2026-12)
- Tipos oficiales: el panel y la Matriz **no coinciden** en: ninguno.
- Voces con plazo vencido y aún «pendiente»: 0.
- Proyectos de CBDC/blockchain sin dato o sin fuente: Singapur: wCBDC, BLOOM, letras MAS tokenizadas, Hong Kong: Ensemble / EnsembleTX, Brasil: Drex, EAU: Dirham digital, Palau (Ripple, XRPL), Bután, Montenegro, Georgia, Colombia (Ripple), Corea: Hangang (Banco de Corea), fase 2, China: CIPS (pagos transfronterizos en RMB), China: e-CNY, cifras PBoC y mBridge (actualización), Rusia: SPFS y ley de cripto para comercio exterior, EE. UU.: prohibición de CBDC minorista vs. GENIUS, UE: euro digital (trílogo) y Pontes/Appia, Singapur: Ubin+, Guardian y MAS (referencia a la fila existente), DTCC: servicio de tokenización (multi-chain), Agorá: detalle de la prueba con valor real (jul-2026), Ripple: registros de valores y fondos en XRPL (Brasil e Irlanda).
- Elecciones aún «en recuento» tras su fecha: EE. UU. (2026-11-03), Nueva Zelanda (2026-11-07).
