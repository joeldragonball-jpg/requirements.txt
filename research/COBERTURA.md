# Cobertura, huecos y repeticiones (2026-11-30)

Generado por `scripts/auditar_cobertura.py` (local, sin IA). Los hallazgos son datos objetivos; interpretarlos es aparte.

## 1. Capas sin movimiento reciente en la Línea de tiempo (lo más viejo primero)

Ojo: solo cuenta la Línea de tiempo; la Matriz de regulación es otro almacén (ver sección 6).

| Capa | Hechos | Último | Días | Niveles |
|---|---|---|---|---|
| Depósitos tokenizados | 7 | 2026-10-19 | 42 | {'S': 2, 'P': 5} |
| Bancos centrales y CBDC | 18 | 2026-11-10 | 20 | {'S': 4, 'P': 14} |
| Liquidación y custodia | 16 | 2026-11-11 | 19 | {'P': 10, 'sin nivel': 3, 'S': 3} |
| Stablecoins | 36 | 2026-11-13 | 17 | {'P': 26, 'S': 7, 'sin nivel': 3} |
| Tokenización (RWA) | 32 | 2026-11-20 | 10 | {'P': 23, 'S': 9} |
| Fondos, ETF y tesorerías | 20 | 2026-11-20 | 10 | {'sin nivel': 1, 'S': 5, 'P': 14} |
| Deuda soberana y bonos | 44 | 2026-11-24 | 6 | {'P': 39, 'S': 5} |
| Matriz de riesgos | 32 | 2026-11-25 | 5 | {'sin nivel': 7, 'P': 22, 'S': 3} |
| Regulación y política monetaria | 89 | 2026-11-29 | 1 | {'P': 73, 'S': 15, 'sin nivel': 1} |
| Política y elecciones | 76 | 2026-11-29 | 1 | {'S': 16, 'P': 59, 'V': 1} |
| Liquidez y tipos oficiales | 53 | 2026-11-29 | 1 | {'P': 44, 'S': 9} |
| Energía y Ormuz | 35 | 2026-11-29 | 1 | {'P': 21, 'S': 13, 'V': 1} |
| Redes y activo puente | 30 | 2026-11-30 | 0 | {'sin nivel': 6, 'P': 19, 'S': 5} |

## 2. Concentración por país en los hechos

Menciones totales: 490. Las 3 primeras: EE. UU. 138 (28 %), España 65 (13 %), Internacional 55 (11 %).

- Países con ficha pero **0 hechos** en la Órbita (3): Venezuela, Cuba, México.
- Países con hechos pero **sin ficha**: Hong Kong, Unión Europea, Luxemburgo, Arabia Saudí, Corea del Sur, Zona euro, Taiwán, Catar, Singapur, Australia, UE, Ucrania, Filipinas, Türkiye, Bélgica, Portugal, Hungría, Suiza, Tailandia, Malasia.

## 3. Calidad de los hechos

- Sin nivel de certeza: 21 de 489.
- Sin informe de respaldo: 22 de 489.
- Con fecha futura: 1.

## 4. Posibles repeticiones (mismo actor y fecha, o texto casi igual)

- 2026-10-28 · DTCC: Lanza su servicio de tokenización («Goes Live») en Canton y Besu, con 20 partici ⟷ Arranca el DTCC Tokenization Service (DTC): crea representaciones tokenizadas de
- 2026-10-28 · Reserva Federal (FOMC): Mantiene el rango en 3,75–4,00 % con votación 10–2 (Cook y Hammack querían +25 p ⟷ Mantiene el rango de fondos federales en 3,75-4,00 % por 10 votos a 2; Lisa D. C
- 2026-11-04 · Seguridad Social: Paro registrado de octubre: 2.422.633 personas (+43.128 en el mes; −21.133 en un ⟷ Afiliación media de octubre: 22.624.165 personas (+186.612 en el mes; +784.573 i
- 2026-11-01 · OPEP+: Comunicado de los 7 países de OPEP+: mantienen la producción requerida de septie ⟷ Siete países (Arabia Saudí, Rusia, Irak, Kuwait, Kazajistán, Argelia y Omán) dec
- 2026-10-07 · Banco de la Reserva de la India: El comité de política monetaria sube el repo 25 pb a 5,50 % por unanimidad y pas ⟷ Las declaraciones del Gobernador y de políticas de desarrollo del 7-oct no menci
- 2026-11-13 · INE: IPC de octubre de 2026 (definitivo): 4,9 % anual (igual que en septiembre) y +0, ⟷ PIB del 3.er trimestre de 2026 (CNTR): +0,63 % trimestral y +2,66 % anual (corre
- 2026-10-30 · Banco de Japón: Mantiene el tipo en 1,25 % (votación 8-1). Solo el disidente Takata dice que la  ⟷ Además de mantener el tipo, sube la venta de ETF de unos ¥330.000 M a unos ¥860.
- 2026-07-27 · Tribunal de Cuentas (España): Informe 1.685 (CSD, Team España y PRTR, 2021-2024): subvención directa de 12 M€  ⟷ Informe 1.686 (programa 133A, Instituciones Penitenciarias, 2023-2024): 2.185 co ⟷ Informe 1.687 (Consorcio Casa del Mediterráneo, 2024-2025): gasto de 1,5 M€ al a
- 2026-11-19 · Kremlin (Putin, rueda de prensa): Putin dice que en la reunión a tres se habló de reformar el Consejo de Seguridad ⟷ Putin dice que el puente de Crimea sufrió daños serios en la calzada y que el fe
- 2026-11-17 · INE: Compraventas de viviendas en sep-2026: 54.548 (nueva 12.145; segunda mano 42.403 ⟷ Hipotecas sobre viviendas en ago-2026: 33.841 (+2,3 % anual); importe 6.134,9 M€
- 2026-11-24 · Consejo de Ministros (España): Aprueba un RDL que prorroga en 2027 el impuesto sobre el margen de intereses de  ⟷ Aprueba un RDL sobre contratos de crédito al consumo, sobreendeudamiento y fraud ⟷ Aprueba un RDL de transporte público: bonificación de abonos en 2027 y financiac
- 2026-11-28 · Google News · Ormuz/Irán (EN): El petróleo cae cerca de un 20 % en noviembre pese al riesgo de la guerra con Ir ⟷ El petróleo sube tras el endurecimiento de sanciones de EE. UU. a Irán.
- 2026-11-28 · Google News · Mercados (EN): La Fed entra en su periodo de silencio con la subida de diciembre dada por hecha ⟷ El empleo estable en EE. UU. mantiene a la Fed centrada en la inflación.
- 2026-09-16 · capas distintas: Sube 25 pb los tipos, a 3,75-4,00 %. ⟷ Sube los tipos (ola de subidas de septiembre).
- 2026-09-24 · capas distintas: Propuestas de reglas de la GENIUS Act para comentario (hasta el 30-nov). ⟷ Sube el tipo hasta el 1,25 %.

## 5. Tensiones entre hechos del mismo tema (revisar a mano)

- Hechos que hablan de tipos: {'tipos: sube': 5}. Si hay de ambos signos en el mismo mes, comprobar que no se contradicen.

## 6. Sincronía entre almacenes (para corregir, no para interpretar)

- Celdas de la Matriz con fuente [P] de los últimos 75 días **sin ningún hecho de la Línea de tiempo cerca** (±10 d, mismo país): 13.
  - 2026-11-21 · sv · tokenizacion
  - 2026-11-14 · es · stablecoins
  - 2026-11-14 · es · custodia
  - 2026-11-14 · Suiza · tokenizacion
  - 2026-11-13 · Canadá · ley_marco
  - 2026-11-02 · Suiza · fiscal
  - 2026-10-31 · Suiza · cbdc
  - 2026-10-30 · brics · ley_marco
  - 2026-10-28 · es · tokenizacion
  - 2026-10-21 · sv · custodia
  - 2026-10-16 · ar · custodia
  - 2026-10-12 · brics · stablecoins
  - 2026-10-01 · sv · ley_marco
- Celdas de la Matriz **caducadas**: 0.
- Celdas con «próxima fecha» **ya pasada** (falta anotar qué ocurrió): 0.
- Tipos oficiales: el panel y la Matriz **no coinciden** en: ninguno.
- Voces con plazo vencido y aún «pendiente»: 0.
- Proyectos de CBDC/blockchain sin dato o sin fuente: Pontes (BCE), Project Agorá (BIS + 7 bancos centrales + ~40 bancos), Singapur: wCBDC, BLOOM, letras MAS tokenizadas, Hong Kong: Ensemble / EnsembleTX, Brasil: Drex, EAU: Dirham digital, Palau (Ripple, XRPL), Bután, Montenegro, Georgia, Colombia (Ripple).
- Elecciones aún «en recuento» tras su fecha: EE. UU. (2026-11-03), Nueva Zelanda (2026-11-07).
