# W06 · Voces y predicciones (18-dic-2026)

Rutina desatendida (Opus, en serie). Sin recomendaciones. [P] primaria leída · [D] declaración localizada · [S] prensa · [C] dicho por el canal · [E]/[ESPECULACIÓN].

## 1. Predicciones con plazo vencido o en ≤ 14 días
| # | Qué | Resultado | Con qué |
|---|---|---|---|
| 78 | El BoJ sube en diciembre | **Acertó la subida** [P]: tipo a un día ~1,5 % por 7-2 (Asada y Sato, en contra), en vigor el 21-dic. El «carry trade inverso violento» no se ha visto: Nikkei ~+1,2 % y yen casi quieto [S] | [BoJ, 18-dic](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k261218a.pdf) |
| 92 | Liquidez + BoJ fuerzan a deshacer posiciones | Sigue abierta: la subida ocurrió [P], sin desbandada el día 18 [S]; se cierra el 31-dic | ídem + investingLive |
| 81 | Lending del XRPL activo antes de fin de año | **Casi seguro falla**: LendingProtocol, LendingProtocolV1_1 y SingleAssetVault con `enabled: false` el 18-dic 08:15 UTC [P]; con 2 semanas de mayoría obligatoria ya no llega | xrplcluster.com, método `feature` |
| 95 (nueva) | JPMorgan (3-dic): la cobertura de cortos ayudará a que BTC y oro reboten «en las próximas semanas» | Abierta; por ahora **en contra** en BTC (~51.000 $ el 3-dic → 44.820 $ el 18-dic) [S] | [The Block](https://theblock.co/news/markets/2026-12-03-jpmorgan-bitcoin-short-covering-after-extreme-bearish-positioning-449739) |

Plazo 31-dic sin novedad hoy: #2, #3, #6 (CLARITY), #16 (Qivalis), #17 y #54 (Brent), #26, #29, #30, #39, #41, #61; voces v014 (Swift) y v041 (JPMD en Canton).

## 2. Voces «sin confirmar» revisadas (fuente primaria releída)
| Voz | Antes → ahora | Motivo |
|---|---|---|
| v677 BlackRock «tokens van a subir» (canal) | D → **C**, sigue sin confirmar (en parte) | PDF releído [P]: sin predicción de precio; «adoption does not automatically translate into value»; XRPL ~2 M$ de ingresos, múltiplo N/M. Sí habla de oportunidad a largo plazo |
| v692 «rippled retirado» (X) | sin confirmar → **compatible** | Renombre real, pero desde xrpld 3.2.0 (16-jun) según GitHub y xrpl.org [P]; no es noticia del 15-dic |
| v696 G20 pide al BIS rebajar Basilea (canal) | D → **C**, sigue sin confirmar (en parte) | Doral releído [P]: ni «Basel», ni «BIS», ni «crypto»; solo pide a los organismos de normas «support private sector-led innovation» |
| v697 Basilea aliviará cripto en el 1S-2027 | S → **E** | bis.org/bcbs del 18-dic [P] sin publicación sobre criptoactivos; revisar 31-mar-2027 |
| v699 Mesa 24/7 de la CFTC «mismo camino» que el G20 | S → **C** | Sin resumen oficial tras la mesa del 15-dic (lista de notas de cftc.gov, 18-dic) [P] |
| v678 «70 %» BIS/G20 para sep-2027 | sin cambio | Sin fuente nueva |

## 3. Voces nuevas (fuentes distintas a las habituales)
- **v712** Cuatro disidentes del Banco de Inglaterra (Greene, Lombardelli, Mann, Pill) piden subir ya al 4,25 % [P, minutas del 17-dic]. Voz crítica desde dentro del banco central.
- **v713** JPMorgan (Panigirtzoglou): cortos «extremos» de fondos de tendencia en BTC, ya cerrándose; más negatividad en IBIT que en GLD [S]. Ligada a la predicción #95.
- **v714** StoneX: el susto cuántico es «a fire drill, not a fire» [S]. Escéptico del pánico; intermediario con interés en el volumen.
- **v715** QCP Capital: flujos de los ETF de BTC «fragile», ~778 M$ de salidas en 4 sesiones (16-dic) [S]; LMAX opina lo contrario.

Nota: el titular de investingLive del 18-dic («interés corto récord en ETF de bitcoin, JPMorgan») no coincide con el informe del 3-dic, que habla de cobertura de cortos [VERIFICAR si hay un informe más reciente].

## 4. Vídeos de la semana
Despeja La X 14-dic (BlackRock) y 16-dic (G20 Doral): ninguna predicción nueva con fecha comprobable; lo de Basilea en el 1S-2027 queda como voz [E] (v697).

## Salida
`informes/predicciones.md` (#78, #81, #92 actualizadas; #95 nueva), `explorador/voces.json` (6 revisadas, v712-v715 nuevas; 712 voces), `revisar_explorador.py`: 0 avisos. Lecciones: 1 línea en fuentes-fiables, 2 en patrones-de-bulos.
