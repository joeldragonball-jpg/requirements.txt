# Voces del ecosistema Ripple/XRPL/Stellar/Canton/Hedera, 24-nov a 1-dic-2026

Fecha de la búsqueda: 2026-12-01. Sin recomendaciones. Lectura por WebFetch (resúmenes de un lector pequeño: citas literales y cifras a cotejar en la página oficial antes de subir).

## Qué se miró y qué no había
- ripple.com/insights: lo más reciente es «Ripple Swell 2026: A Banner Year» (16-nov), fuera de ventana. Nada nuevo del 24-nov en adelante.
- stellar.org/blog: solo «Soroban Rust SDK v30» (23-nov), fuera de ventana por un día y sin resumen. Nada de Denelle Dixon ni Protocolo 30 en ventana.
- canton.network/news: lo último es «DTCC Tokenization Service Goes Live» (28-oct). Nada en ventana.
- GitHub rippled releases: última versión 3.4.1 (10-oct). Sin versión nueva en ventana.
- ripple.com/ripple-press: 404. X oficial: no se intentó (no legible por este lector).
- La búsqueda web no devolvió noticias de Ripple/RLUSD/Prime con fecha en la ventana (solo Swell y material de 2025). Cifras de RLUSD contradictorias entre medios: [VERIFICAR], no se usan.

## HECHOS (con fuente leída)
1. XRPL, enmiendas Lending/Vault: según la API de XRPScan, SingleAssetVault llegó a mayoría el 2026-11-25 y LendingProtocol y LendingProtocolV1_1 el 2026-11-27, los tres con 30/35 validadores (85,7 %), sin activar. Las fechas están convertidas desde tiempo Ripple por el lector: [VERIFICAR]. Una enmienda se activa tras mantener >80 % durante dos semanas, así que lo previsible sería ~9-dic (Vault) y ~11-dic (Lending) si el apoyo no baja. Esto actualiza v270 (Despeja La X, 27-nov: Lending «a un voto»).
2. XRPL, fixBatchV1_2 activada el 2026-10-09 (32/32), consistente con la nota de rippled 3.4.1 (emergencia de seguridad). Fuera de ventana, solo contexto.
3. XRPL blog (24-nov): caso Heurist y t54, pagos agénticos (x402) en XRPL. Cifras de la propia página: >15 M de pagos agénticos en un año, media 7 días de 134.618 tx/día, 99,37 % pagan el mínimo de 10 drops, ~0,014 USD por 1.000 llamadas frente a 1,03 en Solana y 1,08 en Base (~75-79 veces). Sesgo: es un caso de éxito publicado por el propio ecosistema (RippleX), comparación de costes elegida por ellos; la página no muestra fecha ni autor visibles. Además: pago en XRP o RLUSD, conversión atómica en una transacción, Credentials desde sept-2025 y Permissioned Domains desde feb-2026; Ripple miembro Premier del x402 (Linux Foundation) desde jul-2026.
4. Hedera (post del 20-nov, actualizado el 30-nov por Jake Hall, DevRel): ocho plantillas en testnet para finanzas tokenizadas (bono ERC-3643 con ISIN, cupones en stablecoin vía Schedule Service HIP-1215, DvP atómico, token regulado, colateral con letra del Tesoro tokenizada, auditoría en HCS). Es material de desarrolladores en testnet, no despliegue en producción. Cita Lloyds y Aberdeen con Archax como uso real (afirmación del blog).

## OPINIONES/ESPECULACIÓN
- Que la activación de Lending y Vault «traiga capital institucional» es [ESPECULACIÓN]; las enmiendas solo habilitan la función.
- La comparación de costes con Solana/Base es un argumento de marketing del ecosistema hasta que lo contraste un tercero.

## Pendiente de vigilar
- ~9-dic y ~11-dic: posible activación de SingleAssetVault y LendingProtocol (+V1_1) si mantienen >80 % dos semanas.
- Que Ripple, SDF, Canton o Hedera publiquen algo del 24-nov a 1-dic que este lector no vio (X no consultado).

```json
[
  {
    "tipo": "dato",
    "quien": "Validadores del XRPL (votos de enmiendas, vía XRPScan)",
    "cuando": "2026-11-27",
    "texto": "LendingProtocol y LendingProtocolV1_1 alcanzaron mayoría el 27-nov con 30/35 validadores (85,7 %), y SingleAssetVault el 25-nov con el mismo apoyo; ninguna está activada todavía.",
    "nivel": "D",
    "capas": ["deuda", "fondos"],
    "redes": ["XRPL"],
    "tokens": ["XRP", "RLUSD"],
    "fuente_n": "XRPScan API de enmiendas (api.xrpscan.com/api/v1/amendments), leída 2026-12-01; fechas convertidas desde tiempo Ripple por el lector",
    "fuente_url": "https://api.xrpscan.com/api/v1/amendments",
    "nota": "Actualiza v270 (Lending «a un voto»). Fechas exactas [VERIFICAR] en livenet.xrpl.org/amendments.",
    "proxima_cita": "2026-12-09: activación prevista de SingleAssetVault; ~2026-12-11 LendingProtocol, si el apoyo se mantiene >80 % dos semanas"
  },
  {
    "tipo": "dato",
    "quien": "RippleX / XRPL blog (caso Heurist y t54; cita de Jasmine Cooper, Head of Product de RippleX)",
    "cuando": "2026-11-24",
    "texto": "Dice que se han liquidado más de 15 millones de pagos agénticos en el XRPL en un año (media de 7 días: 134.618 tx/día) y que cuestan ~0,014 USD por 1.000 llamadas frente a 1,03 USD en Solana y 1,08 USD en Base.",
    "nivel": "P",
    "capas": ["stable", "token"],
    "redes": ["XRPL"],
    "tokens": ["XRP", "RLUSD"],
    "fuente_n": "XRPL blog, «How Heurist and t54 built a machine scale payments rail on XRPL» (24-nov-2026)",
    "fuente_url": "https://xrpl.org/blog/2026/heurist-t54-xrpl-case-study-agentic-payments",
    "nota": "Caso de éxito del propio ecosistema; sin autor/fecha visibles en la página (la fecha 24-nov viene del listado del blog). Comparativa de costes no contrastada por terceros. Página leída por resumen: cotejar cifras.",
    "proxima_cita": ""
  },
  {
    "tipo": "dato",
    "quien": "RippleX / XRPL blog (caso Heurist y t54)",
    "cuando": "2026-11-24",
    "texto": "Afirma que los agentes pueden pagar en XRP o RLUSD y convertir de una a otra en una sola transacción atómica, y que Credentials (desde sept-2025) y Permissioned Domains (desde feb-2026) permiten restringir qué agentes pagan a qué comercios.",
    "nivel": "P",
    "capas": ["stable", "reg"],
    "redes": ["XRPL"],
    "tokens": ["XRP", "RLUSD"],
    "fuente_n": "XRPL blog, caso Heurist y t54 (24-nov-2026)",
    "fuente_url": "https://xrpl.org/blog/2026/heurist-t54-xrpl-case-study-agentic-payments",
    "nota": "Las fechas de activación de Credentials y Permissioned Domains son las que da el blog; coherente con known-amendments (PermissionedDEX activada 2026-02-18).",
    "proxima_cita": ""
  },
  {
    "tipo": "dato",
    "quien": "RippleX / XRPL blog (caso Heurist y t54)",
    "cuando": "2026-11-24",
    "texto": "Dice que el estándar x402 empezó en Coinbase, pasó a la Linux Foundation en abril de 2026 y que Ripple se unió como miembro Premier en julio de 2026.",
    "nivel": "P",
    "capas": ["stable", "token"],
    "redes": ["XRPL"],
    "tokens": ["XRP", "RLUSD"],
    "fuente_n": "XRPL blog, caso Heurist y t54 (24-nov-2026)",
    "fuente_url": "https://xrpl.org/blog/2026/heurist-t54-xrpl-case-study-agentic-payments",
    "nota": "Afirmación de la fuente interesada sobre su propia membresía; [VERIFICAR] en la Linux Foundation/x402.",
    "proxima_cita": ""
  },
  {
    "tipo": "dato",
    "quien": "Jake Hall (DevRel, Hedera)",
    "cuando": "2026-11-30",
    "texto": "Actualizó su guía con tres plantillas más hasta ocho para testnet de Hedera: bono ERC-3643, cupones en stablecoin programados (HIP-1215), DvP atómico, token regulado, colateral con letra del Tesoro tokenizada y auditoría en HCS.",
    "nivel": "P",
    "capas": ["token", "stable", "deuda", "reg"],
    "redes": ["Hedera"],
    "tokens": ["HBAR"],
    "fuente_n": "Hedera blog, «Hedera finance templates for tokenized asset workflows» (publicado 20-nov, actualizado 30-nov-2026)",
    "fuente_url": "https://hedera.com/blog/hedera-finance-templates/",
    "nota": "Material para desarrolladores en testnet, no producción. Cita a Lloyds/Aberdeen vía Archax como uso real (afirmación del blog, [VERIFICAR]).",
    "proxima_cita": ""
  },
  {
    "tipo": "vigilar",
    "quien": "Ripple, SDF (Denelle Dixon), Canton",
    "cuando": "2026-12-01",
    "texto": "En la ventana 24-nov a 1-dic no se encontró en sus webs oficiales (ripple.com/insights, stellar.org/blog, canton.network/news) ninguna declaración o anuncio nuevo sobre tokenización o stablecoins; lo más reciente es Swell (16-nov), Soroban Rust SDK v30 (23-nov) y DTCC en vivo (28-oct).",
    "nivel": "D",
    "capas": ["token", "stable"],
    "redes": ["XRPL", "Stellar", "Canton"],
    "tokens": ["XRP", "XLM", "RLUSD"],
    "fuente_n": "Listados de ripple.com/insights, stellar.org/blog y canton.network/news leídos el 2026-12-01",
    "fuente_url": "https://stellar.org/blog",
    "nota": "Ausencia de evidencia, no evidencia de ausencia: X oficial no consultado y ripple.com/ripple-press dio 404. Revisar de nuevo en la próxima sesión.",
    "proxima_cita": ""
  }
]
```
