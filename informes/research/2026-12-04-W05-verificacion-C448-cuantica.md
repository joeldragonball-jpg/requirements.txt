# W05 (lote W05L) + C448 · 4-dic-2026

## C448: seguridad cuántica por red, cotejo en la fuente oficial
- **Algorand [P]:** cuentas Falcon-1024 nativas en mainnet desde la versión 5.0.0 (blog del 16-ago, actualizado el 6-nov). Son opcionales y cuestan más comisión. Le faltan el VRF y el consenso (resiliencia amplia a finales de 2027). https://algorand.co/blog/algorand-v5.0.0-is-here.-heres-what-it-means-for-you
- **Solana [P]:** la Solana Foundation fija el objetivo del 31-mar-2027 para la seguridad poscuántica de los activos, con claves de recuperación en varios esquemas, y el consenso con hash para finales de 2027 (3-dic). https://solana.com/news/solana-is-going-post-quantum
- **Hedera [P] parcial:** la hoja de ruta oficial (10-abr) confirma el consenso híbrido Ed25519 + FN-DSA y la clave de usuario tras FIPS 206, sin fecha. La HIP-1424 y el año 2027 no aparecen en fuentes oficiales [VERIFICAR]. https://hedera.com/blog/post-quantum-cryptography-and-blockchain/
- **Bitcoin [P]:** BIP-360 (P2MR) sigue en borrador en el repositorio oficial, sin activación. https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki
- **BNB Chain [S]:** informe de investigación (14-may): migrar a ML-DSA-44 cuesta un 40-50 % de capacidad (TPS) en las pruebas. Pasa de D a C.
- **Avalanche y Polygon:** no se ha encontrado un plan oficial (grado D) [VERIFICAR].

## W05L: lote de [VERIFICAR]
Tabla completa en `informes/research/verificaciones-consolidado.md` (W05L-01 a W05L-10): 5 cerrados, 1 parcial y 4 sin cerrar.
- El salto del bono del 1-dic coincide con el JOLTS de octubre (7,7 millones de vacantes; BLS [P]).
- El Brent del 4-dic (89,72 $) es una lectura intradía: queda «matizado».
- Siguen abiertos: la ley federal de IA, la remisión de Huang, la probabilidad de subida de la Fed el 9-dic y si el resultado de Anthropic afecta a Falcon.

Eventos leídos: 2026-12-01 JOLTS (BLS)

## Resumen (5 líneas)
1. Algorand y Solana quedan confirmadas en sus fuentes oficiales; Algorand es la única red grande con cuentas poscuánticas nativas en producción.
2. Ripple (XRPL) y la SDF (Stellar) apuntan a 2027 para las cuentas; Ethereum a 2029; Bitcoin, sin fecha.
3. La subida del bono a 10 años por encima del 5 % tiene un dato detrás: el JOLTS del 1-dic [P].
4. La caída del petróleo de esta semana se debe sobre todo a la producción récord de EE. UU. [S], no a Irán.
5. La prensa da entre el 85 y el 98 % de probabilidad de que la Fed suba los tipos el 9-dic [S, sin leer FedWatch].

## Qué vigilar
- La reunión de la Fed del 8-9 de diciembre (subida de +25 pb descontada según la prensa).
- El anuncio de Ripple «a final de año» y FIPS 206 (Falcon).

## Seguridad (3 líneas)
- Sin claves ni secretos tocados; no se lanzó ningún workflow ni API de pago.
- Yahoo no respondió a curl y no se forzó; banking.senate.gov sigue con 403, no se evadió.
- Los archivos de lecciones de `cerebro/documentos/` no se tocaron (tienen cambios locales que no se suben).
