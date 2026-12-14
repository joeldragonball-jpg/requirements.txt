# RLUSD (total corregido) y caída del TVL de Blend (14-dic-2026)

## Conclusión
1. **RLUSD:** el total correcto es **2.807 M$ (30-nov)** y **2.730 M$ (1-dic)**, no 4.068 / 3.991. **Confirmado en cadena.**
2. **Blend:** la caída de 107 a 57 M$ es **casi toda un artefacto de medición**. Los fondos pasaron del pool antiguo («Fixed») al pool nuevo («Fixed v2.1») y DefiLlama solo mira la fábrica antigua. **Confirmada** en lo esencial (cadena + documentación de Blend + código de DefiLlama). No es un precio, ni un hackeo de estos días.

## 1. RLUSD

| Fecha (00:00 UTC) | XRPL | Ethereum | Total (incl. Base) |
|---|---|---|---|
| 7-nov | 884,5 | 1.786,7 | **2.687,3** |
| 30-nov | 729,3 | 2.061,6 | **2.807,3** |
| 1-dic | 621,5 | 2.092,2 | **2.730,2** |
| 2-dic | 747,5 | 2.080,4 | **2.844,3** |
| 14-dic | 746,6 | 2.180,6 | **2.945,6** |

Cifras en M$. El 14-dic a media mañana XRPL ya marcaba 780,1 M en el libro mayor.

**Cómo se verificó** (14-dic):
- DefiLlama, `stablecoins.llama.fi/stablecoin/250`.
- XRPL: `gateway_balances` del emisor `rMxCKbEDwqr76QuheSUMdEGf4B9xJ8m5De`. Coincide al decimal en 7-nov, 30-nov, 1-dic y 2-dic.
- Ethereum: contrato `0x8292Bb45bf1Ee4d140127049757C2E0fF06317eD`, oferta reconstruida con mints y burns (Blockscout). Coincide en 7-nov, 30-nov, 1-dic y 2-dic.
- Ripple publica auditorías mensuales de reservas (ripple.com/solutions/stablecoin/transparency). No las usé para estas fechas.
- Base (~16-18 M$) solo se cotejó con DefiLlama.

**Origen del error (según la auditoría del 13-dic, coherente con los datos):** se sumó el punto del 1-dic-**2025** (1.261 M$) al de 2026.

**Matiz sobre la conclusión de v332:** del 7-nov al 1-dic el total casi no cambia (+43 M$; XRPL −263, Ethereum +305), así que en el mes sí parece reparto entre cadenas. Del 30-nov al 1-dic **no**: fue oferta neta que desaparece (−77 M$; XRPL −108, Ethereum +31), y volvió el 2-dic.

**Corregido:**
- `informes/research/2026-12-01-rlusd-xrpl.md`: conclusión, columna «Total» (9 filas, 30-oct a 1-dic), porcentajes de reparto (XRPL 32,9 % → 22,8 %) y el JSON final.
- `informes/rutinas/2026-12-05-W20b.md`: fila v332 y pendiente 3.

**No tocado:**
- `explorador/cadenas-token.json`: **no contiene el error**. La coincidencia era `"fees24_musd": 13.991` en el historial de git. La auditoría se equivocó en ese archivo.
- `explorador/voces.json` (v332 y notas de v333/v334) y `docs/`: fuera de mi encargo. Texto propuesto en el JSON.
- `research/tareas.csv` (línea 614, fila C479) menciona las cifras viejas; no estaba en la lista.

## 2. Blend

### Qué pasó (HECHOS)
- DefiLlama, Blend Pools V2: 107,4 M$ (10-dic) → 87,0 (11) → 56,6 (12-13). Stellar total 191,5 → 141,1 M$: −50,4, prácticamente igual que la caída de Blend (−50,8).
- **No es precio:** XLM a ~0,123 $ antes y después. Bajan las **unidades**: XLM 698 → 383 M, USDC 21,4 → 9,5 M.
- **XLM:** la cuenta `GCTSFIICPYZW2R6HWA25IWDHQYSFBJJUAXVYHGUQ7K64G54ZQ6OOJUF6` retiró 316,1 M XLM del pool «Fixed» (`CAJJZSGM…`) entre el 10-dic 20:21 y el 11-dic 18:12 UTC, y los depositó minutos después en «Fixed v2.1» (`CBAKAZUE…`). Allí pidió prestados ~11,3 M USDC y devolvió 1,57 M USDC en el antiguo.
- **USDC:** el contrato `CBUKYTAU…` (apunta al pool antiguo) retiró 12,7 M USDC en ~27.000 operaciones, casi todo el 11-dic (04-07 UTC). El contrato `CCSPXH3T…` (mismo administrador, apunta al pool nuevo) depositó 13,0 M USDC en v2.1.
- **Pool nuevo:** «Fixed v2.1», mismo código (wasm `a41fc53d…`) que el antiguo, creado por la fábrica `CACUXRNB…` con backstop `CCS4AZ5O…`. Ambas direcciones figuran como «v2.1 Mainnet» en la [documentación de Blend](https://github.com/blend-capital/docs-v2/blob/main/mainnet-deployments.md); la fábrica confirma en cadena que el pool es suyo.
- **DefiLlama:** el [adaptador](https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/blend-pools-v2/index.js) enumera solo la fábrica v2 (`CDSYOAVX…`) y su backstop antiguo; no contiene las direcciones v2.1.
- El pool antiguo está en estado 3 (según el contrato: sin préstamos nuevos [VERIFICAR el significado en la documentación]); el nuevo, en estado 0 (activo).

### Cuadratura (M$; 10-dic = serie DefiLlama, v2.1 = saldos en cadena del 14-dic al precio XLM de DefiLlama)

| | TVL | Prestado | Depositado total |
|---|---|---|---|
| 10-dic, pool antiguo y resto de v2 | 107,4 | 15,3 | **122,7** |
| Hoy, v2 | 56,6 | 13,7 | 70,3 |
| Hoy, Fixed v2.1 | 41,1 | 11,5 | 52,6 |
| Hoy, suma | **97,7** | **25,2** | **122,9** |

El depositado total es el mismo: no ha salido dinero neto de Blend. La TVL «real» baja ~10 M$ porque en v2.1 se ha pedido más prestado (TVL no cuenta lo prestado).

Con v2.1, el TVL de Stellar sería ~182 M$ y no 141 M$ [cálculo propio; puede haber otros contratos que no cuente].

### Por qué existe v2.1 (graduado)
- **Compatible, con fuentes de terceros:** v2.1 es un redespliegue del código v2 tras un exploit del pool Comet (BLND:USDC, el que respalda el backstop) del 25-ago-2026 ([PR de StellarIndex](https://github.com/Stellar-Index/StellarIndex/pull/4488), [PR de stellar/wallet-backend](https://github.com/stellar/wallet-backend/pull/767): backstop nuevo el 30-sep, sin migrar estado). La [interfaz de Blend](https://github.com/blend-capital/blend-ui/pull/238) lo admite desde el 4-oct.
- **[VERIFICAR]:** anuncio oficial de Blend/Script3 (no lo encontré; no miré X ni Discord).

### Lo que no está demostrado
- Quién es el dueño de `GCTSF…` y del administrador de las bóvedas (`GDTCHLM3…`). Ninguno está en el directorio de stellar.expert. No identifico a nadie.
- Por qué se movieron justo el 10-11 dic (incentivos BLND, fin de soporte de v2 u otra cosa) [ESPECULACIÓN].
- Si la nueva posición es más arriesgada: `GCTSF…` queda con XLM de colateral y deuda en USDC.
- No sumé el resto de movimientos pequeños cuenta a cuenta; la cuadratura es agregada.

### Arrastres en el tablero (sin tocar)
- La nota de v528 en `voces.json` («causa sin localizar») ya tiene respuesta.
- El TVL de Blend en `fichas-activos.json`, `rendimientos-defillama.json` y los paneles que usan el slug `blend-pools-v2` está **infravalorado** mientras DefiLlama no añada v2.1.
- La nota de `rendimientos.json` que describe «Fixed v2.1» como mercado muy pequeño (203 mil $) ya no vale.
- Las métricas de Blend/Stellar de DefiLlama posteriores al 11-dic no deben leerse como salida de capital.

## Límites
- El RPC público de Soroban guarda solo 7 días: estos eventos dejarán de poder consultarse así hacia el 17-18 de dic. Los hashes quedan en la cadena (ej.: retirada de 140 M XLM `e48706b17f1113d6aee2f6e5edbd27c8b2f70a08ddc8b80c8dfa07376732086d`).
- stellar.expert responde «402» en sus fichas de contrato; usé RPC y Horizon. No lo eludí.
- Sesgos: los PR citados son de terceros que indexan Blend; la documentación es de la parte interesada.
- Sin API de Anthropic, workflows, claves, commit ni push.
