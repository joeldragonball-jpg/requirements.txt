# Stellar Protocolo 30 y enmiendas XRPL (lectura 1-dic-2026)

Lecturas hechas el 2026-12-01 entre 11:51 y 11:53 UTC. Sin recomendaciones. Etiquetas: [P] primaria, [D] derivada/secundaria, [S] sin contrastar, [VERIFICAR].

## 1. Stellar Protocolo 30 («Bell»)

HECHOS
- Horizon de mainnet (`https://horizon.stellar.org/`, passphrase «Public Global Stellar Network ; September 2015») devuelve `current_protocol_version: 30`, `core_version: stellar-core 30.0.0`, `horizon_version 30.0.1`. Último ledger leído: 65767967, cerrado 2026-12-01T11:52:24Z (lectura 11:52 UTC). [P]
- El ledger más reciente consultado vía `/ledgers?order=desc&limit=1` indica `protocol_version: 30`, secuencia 65767962, cierre 11:51:59Z (lectura 11:52 UTC). [P]
- Conclusión derivada: la mainnet corre el Protocolo 30, es decir, la votación/activación del 23-nov salió adelante (el ledger usa versión 30). [P, inferencia directa]
- stellar.org/protocol-upgrades (lectura 11:52 UTC) solo lista las fechas programadas: voto testnet 3-nov-2026 17:00 UTC y voto mainnet 23-nov-2026 17:00 UTC, con la nota «Dates are subject to change»; no publica el resultado. [P]

NO OBTENIDO
- No se encontró un comunicado de SDF ni cifras de votos de validadores (porcentaje) de la votación del 23-nov; la búsqueda web solo devolvió noticias previas al voto. Fecha-hora exacta de activación en mainnet: [VERIFICAR] (stellarbeat/dashboard.stellar.org no consultados; el recuento de validadores que votaron no consta).
- Una nota de prensa dice que, si se aprueba, activaría el mismo día 23-nov [D/S]; el ledger concreto de activación no verificado.

## 2. Enmiendas XRPL (SingleAssetVault, LendingProtocol, LendingProtocolV1_1)

Fuente: `https://data.xrpl.org/v1/network/amendments/vote/main` (lectura 2026-12-01 11:52 UTC). La respuesta no trae marca de tiempo propia; los ledgers de voto citados son 108692991 (mayoría) [P].

| Enmienda | Versión rippled | Validadores que votan sí | De ellos en UNL de vl.ripple.com | Umbral | Consenso mostrado | ETA |
|---|---|---|---|---|---|---|
| SingleAssetVault | 3.1.0 | 55 | 30 | 28/35 | 85,71 % (30/35) | 2026-12-09T19:38:52Z |
| LendingProtocol | 3.1.0 | 53 | 30 | 28/35 | 85,71 % | 2026-12-11T14:22:10Z |
| LendingProtocolV1_1 | 3.4.0 | 51 | 30 | 28/35 | 85,71 % | 2026-12-11T14:22:10Z |

- El recuento total de claves que votan (55/53/51) incluye validadores fuera de la UNL (unl=false); el consenso del 85,71 % corresponde a 30 de 35 de la UNL (los 30 en UNL de vl.ripple.com contados por mí). Ninguna de las tres figura retirada ni obsoleta. Las ETA son estimaciones del tablero, [D].
- Matiz: la ETA del 9-dic para SingleAssetVault y del 11-dic para las otras dos es una proyección (la regla XRPL exige mantener ≥80 % durante 2 semanas); depende de que el voto no caiga bajo el umbral. ETA exacta: [VERIFICAR] en cada revisión.

Servidor público (`POST https://s1.ripple.com:51234/`, método `feature`, lectura 2026-12-01T11:52:18Z) [P]:
- 115 enmiendas listadas, 96 con `enabled: true`.
- SingleAssetVault: `enabled: false`, `supported: true`.
- LendingProtocol: `enabled: false`, `supported: true`.
- LendingProtocolV1_1: `enabled: false`, `supported: false` (el servidor s1 no la soporta en su versión de rippled; coherente con la versión 3.4.0 exigida).
- Otras no habilitadas en la lista (sin obsoletas): Batch, PermissionDelegation, Sponsor, MPTokensV2, DynamicMPT, ConfidentialTransfer, XChainBridge, InvariantsV1_1, fixDelegateV1_1, fixBatchInnerSigs, entre otras.

HECHOS vs OPINIÓN: nada de lo anterior es predicción salvo las ETA (proyecciones del tablero) [ESPECULACIÓN en cuanto a fecha final].

```json
[
{"fecha":"2026-12-01T11:52Z","contiene":"Mainnet Stellar en Protocolo 30 (current_protocol_version 30, stellar-core 30.0.0, ledger 65767967)","estado":"confirmado","con":"[P] Horizon mainnet raíz y /ledgers","url":"https://horizon.stellar.org/"},
{"fecha":"2026-12-01T11:52Z","contiene":"stellar.org lista voto mainnet P30 el 23-nov 17:00 UTC, sin publicar resultado","estado":"matizado","con":"[P] stellar.org/protocol-upgrades; resultado en % de validadores no hallado [VERIFICAR]","url":"https://stellar.org/protocol-upgrades"},
{"fecha":"2026-12-01T11:52Z","contiene":"SingleAssetVault: 55 votos (30 en UNL), 85,71 %, umbral 28/35, ETA 2026-12-09T19:38Z, no habilitada","estado":"confirmado","con":"[P] data.xrpl.org y feature en s1.ripple.com; ETA es proyección","url":"https://data.xrpl.org/v1/network/amendments/vote/main"},
{"fecha":"2026-12-01T11:52Z","contiene":"LendingProtocol: 53 votos (30 en UNL), 85,71 %, ETA 2026-12-11T14:22Z, no habilitada","estado":"confirmado","con":"[P] data.xrpl.org y feature en s1.ripple.com; ETA es proyección","url":"https://data.xrpl.org/v1/network/amendments/vote/main"},
{"fecha":"2026-12-01T11:52Z","contiene":"LendingProtocolV1_1 (rippled 3.4.0): 51 votos (30 en UNL), 85,71 %, ETA 2026-12-11T14:22Z; s1.ripple.com la marca supported:false","estado":"matizado","con":"[P] data.xrpl.org y feature; ETA proyección, depende de mantener ≥80 % dos semanas","url":"https://data.xrpl.org/v1/network/amendments/vote/main"},
{"fecha":"2026-12-01T11:52Z","contiene":"96 de 115 enmiendas habilitadas en el servidor público s1.ripple.com","estado":"confirmado","con":"[P] método feature JSON-RPC","url":"https://s1.ripple.com:51234/"}
]
```
