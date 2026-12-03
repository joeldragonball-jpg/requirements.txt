# A1 (C327/C322): interconexión y pruebas de bancos, 2026-12-03

## 1. «[VERIFICAR fecha]» (6 celdas)
| Celda | Resultado | Fuente leída hoy |
|---|---|---|
| pruebas-bancos hechos[37] y interconexion enlaces[20] (Citi/Avalanche Guardian) | 2023-11-15, nivel P (parte interesada) | https://www.avalanche.com/about/blog/citi-fx-solution-avalanche (datePublished 2023-11-15; la URL antigua avax.network redirige aquí) |
| pruebas-bancos hechos[26] (DBS notas estructuradas en Ethereum) | 2025-08-21, nivel P | https://www.dbs.com/newsroom/DBS_expands_blockchain_capabilities_by_tokenising_and_distributing_structured_notes («Singapore, 21 Aug 2025 - DBS today announced it will tokenise structured notes... Ethereum»). El estado «producción [VERIFICAR]» se mantiene: el comunicado dice «will tokenise». |
| pruebas-bancos hechos[38] (J.P. Morgan Onyx, Avalanche/Provenance) | 2023-11-15, nivel S | Decrypt (datePublished 2023-11-15). El blog de Avalanche lo fecha 14-nov-2023; Blockworks da 403. Sustituida la URL de Blockworks por la de Decrypt. |
| pruebas-bancos hechos[5] (Palau, «piloto cerrado») | SIGUE [VERIFICAR fecha de cierre] | Informe oficial en palaugov.pw bloqueado por captcha (no evadido). Prensa (S, solo en buscador, no abierta): distribución parada 8-sep-2023 y congelación 15-sep-2023. La fecha de lanzamiento (2023-07) sí queda con URL de Ripple (27-jul-2023, P). |
| interconexion iniciativas[14] (Polkadot) | SIGUE [VERIFICAR fecha] | La documentación no lleva fecha de publicación (wiki.polkadot.network redirige a developers.polkadot.com/wiki). |

## 2. «Fuente sin URL»
- Hallazgo: de los ~106 avisos de estas dos tablas, solo 9 celdas carecían realmente de URL (todas en interconexion.json /hipotesis y enlaces[24]). El resto tiene el campo `url`, pero scripts/revisar_explorador.py (C327) mira `u` o `fuente` y no `url`, así que los marca como «sin URL» aunque la tengan. Para que el recuento baje hay que ajustar el script (fuera de mi alcance).
- URL añadidas (6, reutilizando URL ya presentes en el archivo): hipotesis a_favor[1] y en_contra[5] (DTCC 28-oct-2026, leído, grep «Oct. 28, 2026»), a_favor[3] (Swift Sibos, 403 por curl), a_favor[4] (EUR-Lex; curl devuelve 202 vacío), en_contra[0] (BIS AER 2023, grep «one ledger to rule them all» y «network of networks» OK), en_contra[4] (The Block 2026, 403 por curl).
- Sin URL por ser referencias internas (3): a_favor[0], en_contra[1], en_contra[2], en_contra[3] y enlaces[24] remiten a otras celdas del propio archivo; no tienen fuente externa propia.
- Portadas sustituidas por página concreta (4): hechos[5] Palau -> comunicado de Ripple 27-jul-2023 (P); hechos[11] Tascombank -> comunicado de SDF 14-dic-2021 (P, grep «DECEMBER 14, 2021»); hechos[6] Bután/Montenegro/Georgia/Colombia -> The Crypto Basic 17-jun-2024 (S; los cuatro países aparecen en el texto); hechos[25] BNP Paribas -> comunicado de BNP 20-feb-2026 (P).
- Corrección de contenido (hechos[25] BNP Paribas AM): la fecha era 2026-02-23 y el comunicado oficial es del 2026-02-20; el estado «producción [VERIFICAR]» pasa a «experimento intragrupo único y limitado» (el comunicado lo dice así, con llave privada en poder de BNP). Otras tablas (aporta-redes.json, cadenas.json) podrían repetir «producción» para BNP: revisar.
- Bajadas a S: 0 (no hizo falta; las celdas P con URL 403 por curl se mantienen: Visa se abrió en el navegador, fecha 29-abr-2026 coincide).
- Verificación de las 83 URL de ambos archivos con curl: todas 200 salvo 403 (theblock, businesswire, sgforge, swift, visa investor, crowdfundinsider, cryptobriefing, communityone, streetinsider, thedefiant, stablecon) y EUR-Lex (202 vacío). No se evadió ningún bloqueo.

## 3. Canton: «red» o «cadena»
El propio archivo lo explica: interconexion.json, nodos tipo `canton`, campo `nota_tipo` («Antes figuraba como red institucional (permisionada)...»). Hoy figura como `cadena_publica` con esa nota: docs.canton.network (leída hoy, https://docs.canton.network/overview/understand/what-is-canton) abre con «Canton Network is a public layer 1 blockchain designed for privacy-preserving transactions». El matiz (cada validador guarda solo los datos de sus partes, sincronizadores que ordenan, partes con identidad, no EVM) ya está en la nota y en iniciativas[2].hechos[4].

## Pendientes
- Palau: fecha de cierre oficial (informe Phase 1 en palaugov.pw, captcha).
- Polkadot: sin fecha en la documentación.
- Ajustar el script para leer `url`.
- Comprobar si aporta-redes.json/cadenas.json repiten «producción» de BNP Paribas.
