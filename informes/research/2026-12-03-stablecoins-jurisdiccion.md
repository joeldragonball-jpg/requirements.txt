# Stablecoins por jurisdicción, moneda y emisor · 3-dic-2026

Volcado en `explorador/regulacion.json` > `stablecoins_jurisdiccion`. Informativo, sin recomendación. Etiquetas: [P] fuente oficial leída, [D] dato de agregador leído, [S] prensa/empresa, [RAZONADO], [VERIFICAR].

## Hechos de base
- Oferta total: 295.119 M$ (1-nov) a 279.765 M$ (1-dic) = −15.354 M$ (−5,2 %) [D, DefiLlama]. Lectura del 3-dic: ≈282.950 M (suma de unidades) [D]; sin rebote.
- Por moneda (campo `circulating` de DefiLlama; unidad de las no USD sin confirmar [VERIFICAR]): USD 281.188 M$ (99,4 %; hace 30 d 294.234); EUR 807 M; RUB 576 M (A7A5); JPY 144 M; BRL 61 M (+69 % en 30 d); CHF 44 M; GBP 27 M; CAD 16 M; SGD 13 M; AUD 11 M; AED 11 M; HKD 9 M (−34 %); CNY 0 activos.
- Concentración: USDT 172.935 M$ + USDC 68.445 M$ = 85,9 % del total en USD [RAZONADO]. Cambio 30 d: USDT −3,1 %, USDC −4,0 %.
- ESMA (EMTWP.csv, ARTZZ, CASPS; leídos 3-dic [P]): 26 entidades emisoras de EMT distintas (51 filas de whitepaper, última actualización 13-nov-2026), 0 emisores de ART, 415 CASP. Por país (entidades): FR 6, NL 4, LU 3, MT 2, LT 2, y 1 en CZ, DE, DK, FI, IS, LV, PL, PT, SI. Tether no figura. El CSV no trae la moneda del token.

## Tabla por jurisdicción
| Jurisdicción | Régimen | Estado a 3-dic-2026 | Cifras (M$) | Fuente |
|---|---|---|---|---|
| EE. UU. | GENIUS Act (18-jul-2025) | Norma final OCC 21-oct, efectiva 18-ene-2027; Tesoro, Fed y FDIC solo propuestas; Federal Register 2-dic sin novedades [P] | Emisores con licencia o sede en EE. UU. (Circle 68.445, Paxos ≈4.922, Ripple 2.851) [D]; Tether (172.935) con sede fuera | occ.gov NR 2026-92; DefiLlama |
| UE | MiCA (EMT/ART) | En vigor; 26 emisores EMT; ESMA pidió a los CASP dejar de servir no conformes (8-oct, tope tres meses) [P] | EUR ≈807 (≈0,3 % del total) [D] | ESMA CSV; DefiLlama |
| Singapur | Payment Services Act, borrador para stablecoins SGD/G10 | Consulta cerrada 16-oct; sin ley; la página de la MAS dio «Maintenance» hoy, no se releyó [P previa] | XSGD ≈13 [D] | MAS |
| Hong Kong | Stablecoins Ordinance (1-ago-2025) | 2 licencias (Anchorpoint, HSBC) del 10-abr-2026; página de régimen de la HKMA revisada 13-jul-2026 [P]; el registro no se reabrió hoy | HKDAP ≈8,7 [D] | hkma.gov.hk |
| Japón | Stablecoins de 4.º tipo | En vigor; JPYC y RLUSD (jun-2026) [P empresa] | JPY ≈144 [D] | JFSA, SBI |
| Rusia | Ley 282-ФЗ; Banco de Rusia solo prevé USDT | Указание 7441-У pendiente de registro; A7A5 sancionado por UE y EE. UU. [P] | A7A5 ≈574 [D] | kremlin.ru |
| China | Notice 42: veta stablecoins en RMB sin aprobación | Sin aprobación ni nota nueva (3-20-nov) [P] | CNY: 0 activos [D] | PBoC |

## Emisores principales
Tether (USD, fuera de MiCA), Circle (USDC/EURC; entidad francesa en la lista EMT), Paxos (entidad finlandesa en la lista EMT; PYUSD 2.293, USDG 2.629), Ripple (RLUSD; reconocido en DIFC/ADGM según la empresa [S]), SG-Forge (EURCV 189), emisores EMT menores (AllUnity, Quantoz, StablR, Monerium, Banking Circle), Anchorpoint/HSBC (HK$), A7A5 (RUB). Asociaciones token-emisor del euro por nombre: [RAZONADO].

## Caso alcista
[RAZONADO] Marcos con licencia en EE. UU., UE, HK y Japón dan base legal a bancos y a emisores regulados; la OCC fija fecha; crecen el real y el euro; el euro-stable regulado por MiCA ya tiene 26 emisores.

## Caso bajista
[RAZONADO] La oferta bajó 5,2 % en noviembre; 99,4 % sigue en dólares y 85,9 % de ello en dos emisores; el euro pesa ≈0,3 %; Tether queda fuera de MiCA y se acerca el plazo de ESMA; Singapur y Corea sin ley; la mayor stablecoin no USD ni EUR (A7A5) está sancionada; la caída del yen y HKD sugiere que las locales no despegan.

## Sesgos y límites
- DefiLlama es agregador sin auditoría [D]; la unidad de las monedas no USD no está documentada [VERIFICAR].
- Circle, Paxos y Ripple son parte interesada en las normas; los datos de HK y Japón de lanzamiento vienen de prensa y empresas [S].
- ESMA no da moneda por token; MAS devolvió página de mantenimiento (no se evadió).
- Sin leer hoy: registro nominal de la HKMA, texto final de la MAS, HKMA/MAS API. Dato de partida de oferta total ya verificado por el encargo (1-nov/1-dic).
