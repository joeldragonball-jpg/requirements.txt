# C500 · Fuentes nuevas de voces: canales y pódcast (26-dic-2026)

Sin API de Anthropic. Solo feeds públicos y subtítulos automáticos (no se descargó vídeo ni audio, salvo lo que yt-dlp baja como subtítulo); transcripciones en `privado/videos/`, que no se sube. Informativo: no es recomendación.

## En claro
David Martínez ya estaba cubierto. Faltaban voces que no sean de su entorno: reguladores, gente que discrepa y macro. Se han añadido 8 voces (v783-v790) y 5 canales al aviso automático.

## Fuentes propuestas

«Comprobado» indica qué se miró de verdad. Donde dice «solo actividad», no se ha contrastado ninguna afirmación y no hay historial de aciertos.

| Fuente | Quién y para qué | Conflicto / sesgo | Comprobado |
|---|---|---|---|
| Thinking Crypto (YouTube) | Tony Edward; entrevistas a reguladores y consultores | Afiliado de iTrust Capital; titulares de reclamo | Entrevistas a Peirce y Campbell leídas (v783-v785) |
| Stellar Development Foundation | Equipo de la red | Parte interesada | Plan poscuántico: el vídeo coincide con el blog oficial (v786) |
| Tokenized (YouTube) | Pódcast de tokenización y pagos | Patrocinado por el sector | La carta a WisdomTree coincide con el blog de la gestora (v787); la carta del Senado, con la web del comité (v788) |
| IMF (pódcast en YouTube) | Economistas invitados | Institucional; el invitado defiende su tesis | Cifra de intereses de Cochrane, contra el Tesoro (v789) |
| Patrick Boyle | Profesor de finanzas | Patrocinadores; tono irónico | Exportaciones de China, contra medios que citan la aduana (v790); la aduana no se leyó |
| Better Markets | Organización que pide reglas financieras más duras | Activismo declarado | Solo actividad |
| ChinaTalk | Jordan Schneider; China y tecnología | Mirada de EE. UU. | Solo actividad |
| Peterson Institute | Comercio, sanciones | Libre comercio | Solo actividad |
| CSIS | Geopolítica y seguridad | Centro de estudios con donantes públicos y privados | Un episodio leído: el hackeo a Binance ya constaba (v541); sus cifras no se añadieron |
| Material Matters (SEC) | Presidente y directores de la SEC | Institucional | Solo actividad (feed oficial) |
| Macro Musings | David Beckworth, Mercatus | Libre mercado | Solo actividad |
| Citation Needed | Molly White | Muy crítica con cripto | Solo actividad; su noticia sobre los préstamos a Trump Media no se ha verificado |
| Unchained | Laura Shin | Sector | Solo actividad |
| CIEN por CIEN | Banco de España | Institucional | Solo actividad |
| XRPL Insights | XRPL Commons | Parte interesada | Solo actividad |

**Voces que discrepan:** Better Markets y Citation Needed (críticas), Campbell (duda de que haya ley y de que usar una red suba su token), Cochrane (los bancos centrales no bastan contra la inflación).

**Descartadas o aparcadas:** Forward Guidance (su último vídeo anuncia cambios en el programa y no hay entregas desde noviembre), Crypto Critics' Corner (sin episodios desde febrero), DTCC y Swift en YouTube (piezas comerciales cortas; mejor sus notas de prensa), George Gammon y Eurodollar University (titulares de alarma). Identificadores que llevan a otro canal: @patrickboyle, @PIIE, @bankofengland.

## Lo que no se añadió como voz
- **Swift:** su página dice que el libro mayor se desarrolló con más de 40 entidades y lista 17 bancos piloto ([swift.com](https://www.swift.com/es/ledger), leída el 26-dic). Ya constaba (v014, v151).
- **China, bono a 10 años bajo el 1,5 %** (dicho por Boyle): los medios hablan de un cruce intradía; sin dato oficial [VERIFICAR].
- **BCE, cierre de la sesión sobre Pontes:** sin contenido nuevo.

## Límites
- Las transcripciones son automáticas y pueden confundir nombres.
- No hay historial de aciertos medido para ninguna fuente nueva; el marcador de `Órbita › Voces` lo irá dando.
- Varios vídeos solo tenían subtítulos pidiendo el idioma original (`en-orig`); `scripts/videos.py` no los encuentra (mejora pendiente, fuera de esta tarea).
