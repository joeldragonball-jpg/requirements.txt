# Verificación de primarias (9-dic-2026)

Lectura directa con WebFetch salvo donde se indica «búsqueda» (no es lectura directa). Nota: WebFetch resume con un modelo pequeño; las citas son lo que devolvió, no copia literal verificada a ojo.

| # | Afirmación | Veredicto | Evidencia (fecha de la página) |
|---|---|---|---|
| 1 | SEC 2026-126: capital neto y custodia cripto para broker-dealers | CONFIRMADO | Fecha 8-dic-2026. Propone cambios a capital neto y protección de clientes, más regla para cripto no valor. |
| 1b | Cita Atkins «clear path» | MATIZADO | La frase exacta no aparece; sí «a clear pathway for broker-dealers to custody non-security crypto assets». |
| 1c | Plazo de comentarios | CONFIRMADO (sin fecha) | 60 días desde publicación en Federal Register; la página no da fecha de cierre. |
| 2 | OCC NR 2026-92 regla final GENIUS, efectiva 18-ene-2027 | CONFIRMADO | Fecha 21-oct-2026. Efectiva 18-ene-2027 (regla y ley). BSA/AML/OFAC quedan para otra norma. |
| 2b | Cita de Gould | CONFIRMADO | «a clear, practical framework for payment stablecoin innovation». |
| 3 | CFTC 9307-26 ANPRM cripto minorista | CONFIRMADO | Fecha 5-oct-2026 (cita FR 91 FR 64811, archivo de 13-oct). Es ANPRM sobre transacciones minoristas de commodities cripto. |
| 3b | Cierre de comentarios | MATIZADO | «within 60 days» de su publicación en el FR; sin fecha en la página. Si FR = 13-oct, cierre ~12-dic [VERIFICAR en el FR]. |
| 4 | xrpld 3.5.0: fixCleanup3_5_0 | CONFIRMADO | Blog fechado 4-dic-2026 (según el índice del blog; la página en sí no mostró fecha). Amendment que agrupa arreglos (p. ej. claves Ed25519, rutas de Payment). |
| 4b | LendingProtocolV1_2 | NO ENCONTRADO | No aparece en la página. |
| 4c | «retira XChainBridge» | MATIZADO | La página dice que está «marked obsolete» y que 3.5.0 ya no vota por ellas; no «retirada» (retired se usa para fixAMMv1_1). |
| 4d | «arreglos de vault y lending» en fixCleanup3_5_0 | NO CONFIRMADO | La lectura solo mencionó Ed25519 y rutas de Payment; revisar el changelog completo [VERIFICAR]. |
| 5 | Stellar Bell (P30) activo 23-nov | CONFIRMADO | «Last updated: November 23, 2026»; «23 de nov, 1700 UTC, votación de mainnet (completa; Mainnet está en Protocol 30)». |
| 5b | CAP-84/87/88 | CONFIRMADO | CAP-84 direcciones de contrato muxed; CAP-87 verificación ML-DSA (FIPS 204) en Soroban; CAP-88 tiempos de cierre en milisegundos. |
| 6 | NIST IR 8547 final | MATIZADO | csrc: «October 2026»; historial final 27-oct-2026 (borrador 12-nov-2024). nist.gov noticia 27-oct-2026 (act. 2-nov). La página csrc NO trae los años 2030/2035; la noticia atribuye 2035 al NSM-10 y 2030/2031 a la EO 14412. Que NIST «deprecia tras 2030 y prohíbe tras 2035» vino solo de búsqueda (no lectura directa); no verificado en el PDF [VERIFICAR]. |
| 7 | Comunicado primario 1-dic retirada de apoyo Lending/Vault | MATIZADO | Primarias encontradas solo por búsqueda (no lectura directa): posts en X de XRPLOperations (id 2127809412936925343) y RippleXDev (id 2127810303014662162). Dicen que la verificación formal halló problemas, nada activado, sin fondos en riesgo, Vault retirado para volver a votar junto al Lending actualizado, informe detallado después. Ningún post en xrpl.org/blog ni ripple.com/insights hallado (el índice del blog no lista nada del 1-dic). X no se abrió directamente. |
| 8 | EO Casa Blanca cripto avanzada | CONFIRMADO | Fecha 22-jun-2026; orden ejecutiva 14412. Sec. 4(b)(ii): PQC en establecimiento de claves antes del 31-dic-2030; Sec. 4(b)(iii): firmas digitales antes del 31-dic-2031; Sec. 6(c): contratistas 31-dic-2030. |

Otros: nist.gov noticia leída directo; csrc IR 8547 final leído directo; la página de la OMB M-26-15 se cita en el resumen de NIST (no abierta). Un intento de cryptoslate dio 403 (no evadido).

## Correcciones sugeridas en voces
- Voz de SEC 2026-126 (texto «una vía clara» y recorte del 20 %/2 %): la cita real es «a clear pathway for broker-dealers to custody non-security crypto assets»; traducir como «vía clara» es aceptable, pero no marcar «clear path» literal. Los recortes 20 %/2 % no se comprobaron en la página leída [VERIFICAR].
- v513 (xrpld 3.5.0): quitar «registra LendingProtocolV1_2» (no aparece); cambiar «retira XChainBridge» por «marca como obsoletas las enmiendas de XChainBridge; los servidores 3.5.0 ya no votan por ellas»; revisar «fixCleanup3_5_0 con arreglos de vault y lending» (solo se vio Ed25519 y rutas de Payment) [VERIFICAR]; fecha del blog 4-dic-2026.
- v514 (Stellar): correcto; CAP-88 es «tiempos de cierre en milisegundos» (la voz dice «cierre de libro», impreciso: es cierre de ledger).
- v511 (EO 14412): añadir fecha 22-jun-2026 y plazos 31-dic-2030 (claves) / 31-dic-2031 (firmas).
- Voces de NIST IR 8547: fecha 27-oct-2026; no atribuir a NIST los años 2030/2035 sin leer el PDF.
- Voces de CFTC 9307-26: fecha 5-oct-2026; cierre «≈12-dic» solo como [VERIFICAR].
- Voces de OCC: ok; BSA/AML/OFAC excluidos de la regla.
- Retirada Lending/Vault del 1-dic: citar como fuente XRPL Ops/RippleX en X (leído en búsqueda), no xrpl.org.
