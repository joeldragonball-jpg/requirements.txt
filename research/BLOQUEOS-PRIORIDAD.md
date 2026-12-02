# Fuentes bloqueadas: prioridad y qué podría ayudar (2-dic-2026)

Revisión pedida por Joel el 2-dic-2026. Método: primero el lector normal, después la extensión de Chrome (navegador real, sin saltar controles anti-bot ni captchas, sin descargar nada). Informe completo de la prueba: `informes/research/2026-12-02-bloqueos-chrome.md`. Cómo leer cada una: `research/ACCESOS-CHROME.md`.

Criterio de prioridad: ALTA = cambia una conclusión de Órbita y no hay otra fuente primaria; MEDIA = hay sustituto parcial; BAJA = el dato ya está cubierto o es accesorio.
«VPN» = si probar una VPN podría abrirla. Casi todos los bloqueos son **anti-bot (Cloudflare, verificación de navegador)**, no geográficos: una VPN rara vez los arregla; lo que más ayuda es que **tú abras la página en tu Chrome** y me pases el texto o me des el OK de descarga.

## 1. Siguen bloqueadas (lo que importa)

| Prioridad | Fuente | Qué aporta a Órbita | Estado | ¿VPN? | Qué hacer |
|---|---|---|---|---|---|
| ALTA | congress.gov (H.R. 3633 / CLARITY, votaciones) | Estado real del proyecto CLARITY en el Senado | Cloudflare bloquea también a Chrome | Dudoso (es anti-bot) | Sustituto: senado/prensa [S] ya volcados (aparcada 49-50, 15-sep). Si tú la abres y copias el estado de la acción más reciente, lo vuelco como [P] |
| MEDIA | consilium.europa.eu (Consejo Europeo 17-18 dic, trílogo euro digital) | Conclusiones oficiales y fechas del trílogo | Verificación de navegador «GSC Managed Website» sin resolver | Dudoso | Reintentar el día de la cumbre; antes usar Press Corner de la Comisión |
| MEDIA | CoinShares (flujos semanales por activo) | Flujos XRP/SOL/BTC/ETH | Web abre, pero el último informe de flujos es de 1-jun-2026 | No | Usar Farside/SoSoValue (ya legibles) |
| MEDIA | House Financial Services (contenido de audiencias 1-2 dic) | Qué dijeron Bowman, Gould, Crews, Hill | Solo salen los testigos; declaraciones y vídeo no como texto | No | Prensa [S] ya volcada; buscar transcripciones oficiales (docs.house.gov) |
| MEDIA | BOE: transposición DAC8 y modelos 172/173/175 | Obligaciones fiscales cripto en España | Búsqueda por título: no aparece ley ni orden nueva (solo Orden HFP/887/2023 y Ley 13/2023) | No | Repetir por texto completo cuando se publique; riesgo: título genérico |
| BAJA | congreso.es opendata (votaciones) | Votos nominales | Página carga; los ficheros exigen descarga | No | Pedir tu OK de descarga solo si hace falta |
| BAJA | Blumenthal (senate.gov) | Cartas sobre Binance/Tether | Carga, sin notas de diciembre | No | Nada pendiente |
| BAJA | xrpl.org known-amendments | Estado de enmiendas | Columna de estado vacía | No | Ya cubierto por livenet.xrpl.org y s1.ripple.com |

## 2. Antes bloqueadas y ahora legibles con Chrome

| Fuente | Dato leído | Dónde se usó |
|---|---|---|
| opec.org | 42.ª reunión (29-nov): sin decisión de producción; MSC como base de 2027; próxima 6-jun-2027 [P] | Cumbres: «OPEP+ 29-nov» |
| g20.org | Sherpa IV 10-12 dic; Cumbre de Líderes 14-15 dic, Miami [P] | Cumbres (ya coincidía) |
| aft.gouv.fr | TEC 10 = 3,71 % (portada del 2-dic; el campo de fecha dice 30-nov, fecha ambigua) y BTF emitidos 7.794 M€ el 30-nov [P] | Seguimiento de bonos (no volcado como serie: fecha ambigua) |
| cftc.gov | Mesa redonda de trading 24/7 y tokenización, 15-dic, 13:00-16:00 EST [P] | En curso |
| sec.gov | Comité Asesor de Inversores 3-dic: exención de innovación para tokenizar acciones (tope 0,25 % del volumen medio diario) y recomendación de rescindir la Trade Through Rule [P] | En curso / voces |
| livenet.xrpl.org | Enmiendas aún en votación, umbral 28/34: ConfidentialTransfer 61,76 %; DynamicMPT 52,94 %; Lending, LendingV1_1, Sponsor y SingleAssetVault 38,24 %; XChainBridge 11,76 % [P] | Cadenas (ya coherente con la pérdida de mayoría del 1-dic) |

Nota: el umbral que muestra livenet es 28/34 (antes se usó 28/35); conviene confirmarlo el día de cada lectura.

## 3. Bloqueos de otras sesiones (sin cambios hoy)

| Prioridad | Fuente | Nota |
|---|---|---|
| MEDIA | Banca d'Italia / Borsa Italiana (curva BTP diaria, D01) | Sin probar |
| MEDIA | EBA Pillar 3 Data Hub (exposición soberana, D06) | Sin probar |
| MEDIA | Bundesbank API (curva Bund, D02) | ECONNRESET; probar desde otra red |
| MEDIA | Hacienda (algunas páginas) | ECONNRESET; probar desde otra red |
| BAJA | revista.seg-social.es | 403 al lector; el resumen de buscador basta [S] |
| BAJA | coingecko web | 403; la API funciona |
| BAJA | finma.ch PDF en Chrome | El visor de PDF no se deja leer; HTML o descarga con tu OK |
| BAJA | tse.jus.br, interior.gob.es | Anti-bot; prensa como sustituto |

## 4. Si pruebas una VPN

Probable utilidad: ninguna segura. Para las dos de prioridad ALTA/MEDIA (congress.gov y consilium) el bloqueo parece **comprobación anti-bot del navegador**, no por país. Lo más rentable, por orden: (1) abrir tú la página en tu Chrome y decirme qué ves; (2) probar otra red (móvil) para Bundesbank y Hacienda, que dan «conexión reiniciada»; (3) solo si insistes, una VPN para congress.gov y consilium. No usaré cambios de User-Agent ni otras formas de saltar controles.
