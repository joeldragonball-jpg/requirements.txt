# C440 · XRPL y créditos (XLS-66 LendingProtocol, XLS-65 SingleAssetVault) · 29-nov-2026

Metodología: 8 lecturas/búsquedas. Etiquetas: [P] primaria leída / [D] dos fuentes / [S] una o secundaria / [RAZONADO] / [ESPECULACIÓN] / [VERIFICAR]. Sin recomendaciones de compra/venta.

## HECHOS (fechados)

1. **Tabla de votación pública en vivo (API Validator History del XRPL, data.xrpl.org), leída hoy 29-nov-2026** [P]. URL: https://data.xrpl.org/v1/network/amendments/vote/main
   - SingleAssetVault (XLS-65): rippled 3.1.0; umbral 28/35; consenso 85,71 % (= 30/35); ETA 2026-12-09T19:38:52Z; retired=false, obsolete=false.
   - LendingProtocol (XLS-66): rippled 3.1.0; umbral 28/35; consenso 85,71 %; ETA 2026-12-11T14:22:10Z.
   - LendingProtocolV1_1: rippled 3.4.0; umbral 28/35; consenso 85,71 %; ETA 2026-12-11T14:22:10Z.
   - La respuesta no trae campo `enabled`: que no estén activas se deduce de que existe ETA (no confirmado literalmente). [VERIFICAR] en xrpl.org/resources/known-amendments cuando se refresque.
   - Nota: el campo "count" (51/49/53) no es el nº de validadores; no usarlo como votos. [VERIFICAR] su significado.
2. **Mayoría alcanzada el 27-nov-2026** [D]: cryptotimes.io (27-nov) https://www.cryptotimes.io/2026/11/27/xrp-ledger-lending-upgrade-moves-closer-to-december-11-launch/ ; coin-turk, kucoin news, livebitcoinnews (todos secundarios, mismo hecho: mayoría >80 % y cuenta atrás de 14 días hacia el 11-dic). Recuentos de medios inconsistentes (29/35, 30/35, 30/34). La tabla primaria (hecho 1) da 30/35 = 85,71 %.
3. **Regla de activación** [P-doc/D]: se activa si >80 % de validadores de confianza (UNL) la apoyan de forma continua 2 semanas. Si el apoyo cae por debajo en el periodo, el reloj se reinicia. Con 28/35 como umbral, el margen es 2 votos (30 vs 28): si 3 validadores retiran, quedan 27/35 = 77,1 % y se reinicia (cálculo [RAZONADO]).
4. **Estado en xrpl.org/resources/known-amendments** [P, instantánea desactualizada]: la lectura devolvió una copia fechada 16-sep-2026: LendingProtocol (3.1.0) 37,14 %, SingleAssetVault (3.1.0) 45,71 %, LendingProtocolV1_1 0 %, todas "Open for Voting". Sirve solo como histórico; no refleja hoy. Las fixCleanup3_1_3, 3_2_0 y 3_3_0 (habilitadas 27-may, 29-jul y 11-sep-2026) incluyen correcciones a Vault y Lending [S, lectura resumida]. URL: https://xrpl.org/resources/known-amendments
5. **Trayectoria de votos (medios)** [S]: 6-oct-2026 cryptoticker: Lending 17, Vault 19, V1_1 14 de 35 (https://cryptoticker.io/en/xrp-price-prediction-lending-amendment-14-votes/); 6-nov: Lending 21/35 (60 %); 12-nov: ~63 %; 26-nov: a un voto del umbral (coinalertnews). Votación abierta desde v3.1.0 (28-ene-2026) [S].
6. **Dependencia**: un medio dice que Lending depende de que Vault active antes (bitcoin.com) [S]; el diseño de XLS-66 se apoya en vaults de XLS-65 [RAZONADO]. Vault ETA 9-dic, Lending 11-dic, coherente.
7. **Ripple/RippleX** [S]: Monica Long (presidenta de Ripple) dijo en XRP Seoul el 3-oct-2026 que hay pilotos de crédito y se aspira a activar crédito (XRP como colateral) en 2027; cryptoticker aclara que es intención, no fecha firme. No se leyó comunicado primario de Ripple. [VERIFICAR] en ripple.com/insights o X de RippleX.
8. No se pudo leer: xrpscan.com/amendments, 403 (anotado, no evadido). GitHub XLS-65/66 y rippled releases: no leídos (límite de lecturas). [VERIFICAR]

## CALENDARIO (para Cadenas y Cumbres)

| Fecha | Paso | Etiqueta |
|---|---|---|
| 28-ene-2026 | Voto abierto tras rippled 3.1.0 | [S] |
| 27-nov-2026 | LendingProtocol supera el 80 % (30/35); empieza reloj de 14 días | [D] |
| ~9-dic-2026 (ETA 19:38 UTC) | SingleAssetVault (XLS-65) activación posible si el apoyo se mantiene | [P] ETA de la API |
| ~11-dic-2026 (ETA 14:22 UTC) | LendingProtocol (XLS-66) y LendingProtocolV1_1 (rippled 3.4.0) activación posible | [P] ETA |
| tras 11-dic | Primeros vaults/préstamos reales: sin fecha ni tasas anunciadas | [VERIFICAR] |
| 2027 | Servicio de crédito de Ripple con XRP como colateral (intención) | [S]/[ESPECULACIÓN] |

Notas: ETA = fecha más temprana, no garantizada. Una caída por debajo de 28 votos reinicia 14 días. Aviso: V1_1 viene en 3.4.0; saber qué proporción de validadores corre ≥3.4.0 es [VERIFICAR].

## RUMOR: subidas de precio desde febrero-marzo

- **No encontré ninguna fuente que lo diga** (2 búsquedas, 29-nov-2026). Ni el artículo de cryptoticker (6-oct) lo menciona. Autor y fecha: [VERIFICAR] (¿X/YouTube?).
- Lo localizable es distinto: titulares ("XRP price prediction", FXEmpire sept: $1,40 abre camino a $2,10; Coingape "XRP explota 20 %") de medios que monetizan tráfico; 247wallst (20-nov) argumenta que Lending difícilmente afecte al precio hasta 2028 salvo que bloquee más que los ~300 M XRP liberados cada mes de escrow [S]. Otro análisis: no hay movimiento atribuible a la votación.
- Interés de quien lo difunda: sesgo de promoción, titulares de clic, cuentas de trading. Una enmienda de protocolo no fija un calendario de precio. [ESPECULACIÓN]
- Contraste: caso alcista (más uso de XRPL, colateral institucional, 2027) frente a bajista (sin tasas ni volumen anunciados, la adopción puede tardar, escrow como oferta, enmiendas ya "descontadas"). Todo [ESPECULACIÓN].

## [VERIFICAR] (pendientes)
1. Estado "Enabled" real en xrpl.org tras 9 y 11-dic.
2. Significado del campo `count` y lista de validadores de la UNL que votan sí (nombres: Ripple, Foundation, exchanges...).
3. Comunicado primario RippleX/Ripple y notas rippled 3.1.0, 3.4.0 (GitHub XRPLF/rippled, XRPLF/XRPL-Standards #XLS-65/66).
4. Origen del rumor feb-mar (autor, fecha, interés).
5. Si Vault activa el 9-dic y si Lending depende formalmente.
6. Recuentos contradictorios de medios (29/35, 30/34, 30/35): usar la API primaria.
7. xrpscan.com devolvió 403: probar con Chrome (ACCESOS-CHROME.md).
