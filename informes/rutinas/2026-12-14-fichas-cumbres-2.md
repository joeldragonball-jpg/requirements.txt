# Fichas de cumbres nuevas, tanda 2 — 14-dic-2026

No es recomendación. Sin API de Anthropic ni workflows. No se ha editado `explorador/cumbres.json`, no hay commit ni push. Las 5 fichas están en [2026-12-14-fichas-cumbres-2.json](2026-12-14-fichas-cumbres-2.json), listas para añadir a `cumbres`.

Comprobado por script: los ids no existen ya, cada ficha tiene las 20 claves pedidas y los niveles de las declaraciones existen en el fichero.

## Fichas y qué se leyó
| id | Fuente principal | Cuánto se leyó |
|---|---|---|
| `hongkong-fintech-week-2026-11-02` | [Comunicado HKMA](https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-3/) y [palabras de Yue (chino)](https://www.hkma.gov.hk/chi/news-and-media/speeches/2026/11/20261102-1/) | Los dos enteros; citas traducidas por mí |
| `sintra-bce-2026-06-29` | [Programa](https://www.ecb.europa.eu/press/conferences/html/20260629_ecb_forum_on_central_banking.en.html), [discurso de Lagarde](https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp260629~cb5a2e2168.en.html), documentos de Hangang y de Casamatta | Programa y discurso enteros; documentos en parte |
| `g7-finanzas-paris-2026-05-19` | [Comunicado G7](https://www.mof.go.jp/policy/international_policy/convention/g7/g7_20260519_01.pdf) y [con países socios](https://www.mof.go.jp/english/policy/international_policy/convention/g7/g7_20260519_04.pdf), copias de Finanzas de Japón | Apartados de pagos, delito, tecnología y economía global |
| `bis-informe-anual-2026-06` | [Capítulo III](https://www.bis.org/publications/aer-2026/anchoring-trust-money) y [nota del 28-jun](https://www.bis.org/media-releases/20260628-global-economic-pressure-points-call-policy-discipline-bis) | Capítulo en parte (búsqueda de términos en todo); nota entera |
| `apec-finanzas-hongkong-2026-10-21` | [Declaración conjunta](https://www.mof.go.jp/english/policy/international%5Fpolicy/convention/apec/2026_APEC_Finance_Ministers_Joint_Statement.pdf) | Entera |

En ninguna de las fuentes en las que busqué aparecen XRP, XRPL, XLM, Ripple ni Stellar.

## Lo que no pude leer
- **Web del Tesoro francés:** no respondió. No insistí; usé las copias oficiales de Japón.
- **HKMA:** no localicé transcripción en inglés de Yue ni el contenido del panel; la web de discursos de noviembre por carpeta dio 404 y usé el índice general.
- **Sintra:** no leí el panel de política del 1-jul (Lagarde, Warsh, Bailey, Macklem) ni a Cipollone.
- **APEC:** falta la declaración de política sobre infraestructura digital.
- **BIS:** capítulos I y II no leídos.

## Dudas para quien integre
- **BIS** es un informe, no una cumbre. Lo metí porque el encargo lo pedía; si la pestaña debe quedarse en reuniones, se puede pasar a Bancos centrales.
- La **fecha** de BIS es el 28-jun (informe completo); el capítulo de dinero es del 23-jun y el movimiento de precios se mide desde ese.
- La **fecha** de Sintra en `fecha` es el 1-jul (cierre); el `id` usa el 29-jun (inicio).
- **Precios:** cierres de Yahoo en `precios_historico.json` [S]. No prueban que ningún movimiento se deba a la cita.
- El G7 pudo reunirse otra vez en la segunda mitad de 2026; no lo comprobé [VERIFICAR].
- No hice Point Zero Forum ni la Declaración Ministerial del GAFI de abril (candidatas para otra tanda).

## Caso alcista y bajista (conjunto)
- **Alcista (tokenización y pagos):** Hong Kong dice operar depósitos tokenizados 24/7, Corea hizo pruebas reales con público, el BIS respalda tokenizar y el G7 mantiene los pagos transfronterizos en agenda. [ESPECULACIÓN sobre a quién beneficia]
- **Bajista (para activos puente y cadenas públicas):** el dinero de esos casos es bancario o de banco central en registros permisionados; el BIS objeta las cadenas sin permisos; G7 y APEC de Finanzas no hablan de tokenización.
