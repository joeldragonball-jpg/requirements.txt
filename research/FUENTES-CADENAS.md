# Fuentes propias para vigilar XRPL, Stellar y Solana (comprobadas el 10-dic-2026)
200 = respondió hoy a una petición sin clave (no garantiza que el contenido sea completo). D = diaria, S = semanal, M = mensual.

## Protocolo y red
| Fuente | URL | Qué aporta | Cómo leerla | Cada |
|---|---|---|---|---|
| xrpld releases | https://github.com/XRPLF/rippled/releases.atom | Versiones y enmiendas nuevas | Atom | D |
| XRPL enmiendas (nodo) | https://s1.ripple.com:51234 (`feature`), https://xrplcluster.com | Activadas y cuenta atrás de mayoría | JSON-RPC POST | D |
| XRPSCAN enmiendas (tercero) | https://api.xrpscan.com/api/v1/amendments | Recuento de votos | JSON | D |
| Estándares XLS | https://github.com/XRPLF/XRPL-Standards/commits/master.atom | Propuestas XLS | Atom | S |
| Blog y enmiendas xrpl.org | https://xrpl.org/blog · https://xrpl.org/resources/known-amendments | Avisos y estado | HTML (el RSS da 404) | S |
| Ripple (parte interesada) | https://ripple.com/press-releases/ | Acuerdos de pagos | HTML | S |
| stellar-core y CAP/SEP | https://github.com/stellar/stellar-core/releases.atom · https://github.com/stellar/stellar-protocol/commits/master.atom | Versiones y propuestas | Atom | S |
| Blog Stellar | https://stellar.org/blog/rss.xml · https://stellar.org/press | Anuncios SDF | RSS / HTML | S |
| Estado Stellar | https://status.stellar.org/history.atom | Votaciones de protocolo e incidencias | Atom | S |
| Horizon | https://horizon.stellar.org/ (`ledgers`, `assets`, `fee_stats`, `order_book`, `trades`) | Datos en cadena, comisiones, emisores | JSON | D |
| Agave y Firedancer | https://github.com/anza-xyz/agave/releases.atom · https://github.com/firedancer-io/firedancer/releases.atom | Clientes de Solana | Atom | S |
| SIMD | https://github.com/solana-foundation/solana-improvement-documents/commits/main.atom | Cambios de protocolo | Atom | S |
| Blog Anza | https://www.anza.xyz/blog | Activaciones en red principal | HTML | S |
| Estado y RPC Solana | https://status.solana.com/history.atom · https://api.mainnet-beta.solana.com | Incidencias y datos en cadena | Atom / JSON-RPC (el historial Atom parece antiguo [VERIFICAR]) | S |

## Datos de uso e interoperabilidad (terceros, sin auditoría)
| Fuente | URL | Qué aporta | Cómo leerla | Cada |
|---|---|---|---|---|
| DefiLlama DEX | https://api.llama.fi/overview/dexs/{XRPL,Stellar,Solana} | Volumen DEX 24 h, 7 d, 30 d | JSON | S |
| DefiLlama stablecoins y hacks | https://stablecoins.llama.fi/stablecoinchains · https://api.llama.fi/hacks | Saldos e incidentes | JSON | S |
| RWA.xyz | https://app.rwa.xyz/networks | Activos tokenizados por red | HTML pesado; distinguir distribuido y representado | S |
| Wormholescan | https://api.wormholescan.io/api/v1/scorecards | Mensajes y volumen entre cadenas | JSON | M |
| Axelarscan | https://api.axelarscan.io/gmp/GMPStats | Mensajes entre cadenas | JSON | M |
| Directorio CCIP | https://docs.chain.link/ccip/directory/mainnet | Redes y tokens conectados | HTML | M |
| Circle CCTP | https://developers.circle.com/cctp/concepts/supported-chains-and-domains | Dónde viaja USDC por quema/emisión | HTML | M |

## Reguladores, bancos centrales e infraestructura
| Fuente | URL | Qué aporta | Cómo leerla | Cada |
|---|---|---|---|---|
| SEC | https://www.sec.gov/news/pressreleases.rss | Normas y avisos | RSS | D |
| Federal Register | https://www.federalregister.gov/api/v1/documents.json | Normas (GENIUS, stablecoins) | JSON | S |
| Fed y BCE | https://www.federalreserve.gov/feeds/press_all.xml · https://www.ecb.europa.eu/rss/press.html · https://www.ecb.europa.eu/paym/dlt/html/index.en.html | Pagos, Pontes, Appia | RSS / HTML | S |
| ESMA y registro MiCA | https://www.esma.europa.eu/rss.xml · https://registers.esma.europa.eu/solr/esma_registers_upreg/select | Autorizaciones | RSS / JSON | S |
| EBA, BoE, FCA | https://www.eba.europa.eu/news-press/news/rss.xml · https://www.bankofengland.co.uk/rss/news · https://www.fca.org.uk/news/rss.xml | Stablecoins y tokenización | RSS | S |
| BIS y FSB | https://www.bis.org/doclist/all_pressrels.rss · https://www.bis.org/about/bisih/projects.htm · https://www.fsb.org/feed/ | Estándares y proyectos | RSS / HTML | S |
| HKMA y MAS | https://api.hkma.gov.hk/public/press-releases?lang=en · https://www.mas.gov.sg/news | Asia | JSON / HTML | M |
| DTCC | https://www.dtcc.com/news | Tokenización de valores | HTML | S |

## Bloqueadas o no legibles hoy (no se evaden)
- Swift: https://www.swift.com/news-events/news y /rss.xml, 403. Seguir por notas de los bancos participantes, BIS y CPMI.
- CNMV: https://www.cnmv.es/portal/RSS.aspx, 403. Banco de España: 200 pero vacío.
- solana.com (noticias y documentación): 429 (límite). Usar Anza, GitHub, solana-program.com y los feeds de arriba.
- 404: RSS de xrpl.org, `ecb.europa.eu/rss/paym.html`, `bis.org/doclist/cpmi_publs.rss`, `bis.org/cpmi/publications.htm`, xrpl-commons.org/blog.
- GitHub `XRPL-Standards/pulls.atom`: 406. Benzinga (nota de BOXABL): 403.
