# A3 (C327 + C333): escenarios-redes.json, 3-dic-2026

## 1. «Fuente sin URL» (C327)
- Hallazgo: de ~72 avisos, solo 3 eran reales (leyes[1] y puente_neutral pasos 6 y 8). Los demás (~68) son falsos positivos del chequeo: las celdas `hecho` usan `{fuente: texto, url, nivel}` y `scripts/revisar_explorador.py` lee `fuente` como si fuera la URL cuando no existe la clave `u`. Todas esas celdas ya llevan `url` http. Arreglo propuesto (fuera de mi alcance): que el chequeo mire también `url`.
- URLs añadidas: `marco/leyes[1]` (GENIUS/CLARITY) y `puente_neutral/pasos[6]`: GovInfo BILLSTATUS H.R. 3633 (https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr3633.xml). Leído hoy con curl: «Cloture on the motion to proceed to the measure not invoked in Senate by Yea-Nay Vote. 49 - 50. Record Vote Number: 234. (CR S4706)», moción de Tillis para reconsiderar, updateDate 2026-09-17. leyes[1] sube de S a P; paso 6 pasa a P solo para ese dato (resto, GENIUS/fin del Congreso/elecciones, sigue [VERIFICAR] en el texto).
- Bajada a S con nota: `puente_neutral/pasos[8]` (síntesis del repo) queda S con « (sin URL localizada 3-dic)»; no hay fuente que lo respalde y enlazar CCTP creaba conflicto de niveles.
- Recuento escenarios-redes en `--pendientes`: ~72 antes, 71 después (solo baja 1 neto porque el contador cuenta celdas; resueltas 2 reales, 1 real queda con nota). Avisos de revisar_explorador: 0.

## 2. C333: lista de huecos (escenarios sin stablecoin)
Ya existe (claves: marco.escenarios_ampliados[0-10]): fiat con corresponsal, depósitos tokenizados (Swift), CBDC (Atlantic Council, BIS), nostro/vostro, corredores Kenia/Somalia, matriz país x dinero, BRICS, remesas por país (Banco Mundial API). Huecos y estado de lectura hoy:

| Hueco | Fuente candidata | Lectura hoy |
|---|---|---|
| Coste de remesas por corredor (Kenia, Somalia) | Banco Mundial Remittance Prices Worldwide | 403 Cloudflare con curl y con el navegador integrado (reto de seguridad); no evadido. Sigue en S/[VERIFICAR] |
| Cuota de divisas en reservas (COFER) | FMI | 429 por curl; sin leer |
| Estado actual de mBridge | bis.org | URLs de proyecto probadas dan 404; solo leído el informe de 2022 |
| Agorá | bis.org | 200, leído |
| Nexus | bis.org | 200, leído |
| CBDC en el mundo | Atlantic Council | 200, leído |
| Informe FSB G20 2025 | fsb.org | 200 (ya citado en el archivo, no releído en detalle) |
| Volumen real de depósitos tokenizados en producción; cifra de capital inmovilizado nostro/vostro; ruta real con XRP/XLM como puente | sin fuente primaria localizada | hueco |

## 3. Hechos añadidos (bloque `huecos_sin_stablecoin_3dic`, celdas {t,f,u,d,n})
1. Agorá (P): estado «Ongoing»; prueba con valor real julio-2026, 28 instituciones, ~800.000 CHF, 17 escenarios (9.000-125.000 CHF), ~80 s de media. Aviso: el encabezado dice «Last updated 27 May 2026» aunque describe la prueba de julio. https://www.bis.org/about/bisih/topics/fmis/agora.htm
2. Nexus (P): «Concluded»; entregado a Nexus Global Payments, constituida en 2025 por India, Indonesia, Malasia, Filipinas, Singapur y Tailandia. https://www.bis.org/about/bisih/topics/fmis/nexus.htm
3. mBridge (P, dato de 2022): piloto de 6 semanas, 20 bancos, >12 M USD emitidos, >160 operaciones, >22 M USD. https://www.bis.org/publ/othp59.htm
4. Atlantic Council CBDC Tracker (mayo 2026): 146 países explorando, 77 avanzada, 41 pilotos, 3 lanzamientos completos (Bahamas, Jamaica, Nigeria). Nivel P como el resto de celdas del archivo con esa URL (es un think tank, no organismo oficial). https://www.atlanticcouncil.org/cbdctracker/

Cotejo: curl -sL (UA por defecto) + extracción de texto/grep sobre el HTML descargado; sin WebFetch.
