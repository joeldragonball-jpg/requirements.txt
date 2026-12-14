# Barrido regulatorio nov-dic 2026 e hitos hasta mar-2027 (14-dic-2026)

Propuestas sin aplicar en `2026-12-14-regulacion-propuestas.json`: 10 movimientos, 2 voces, 11 próximas. Informativo; no es recomendación.

## Leído en la fuente oficial (Chrome)
- Federal Register (API y textos): FDIC 2026-25361, Fed 2026-24595, CFTC 2026-24896, FinCEN 2026-24633.
- CFTC 9331-26; listados de prensa de SEC, CFTC y OCC; govinfo H.R. 11244; anuncio del Comité de Reglas del 14-dic.
- EUR-Lex 2024/886 (plazos de pagos inmediatos); ESMA (opinión 8-oct); Parlamento Europeo ECON (MISP).
- FCA (ventana de solicitudes); HKMA (nota 11-dic); RBI (Q-SAFE); API del Banco Central de Brasil (Res. 574 y 584); X de Kallas.

## Sin novedad localizada (ausencia en búsqueda, no prueba)
- **Japón:** nada nuevo de la FSA sobre cripto en nov-dic; la reforma FIEA sigue pendiente de entrada en vigor.
- **Corea:** nada en dic (la propuesta del 24-nov ya está en datos).
- **Singapur:** la ley de stablecoins sigue en consulta (cerró el 16-oct) [S]; sin proyecto en el Parlamento.
- **Suiza:** no hallé el mensaje (Botschaft) de la enmienda FINIG; consulta cerrada el 6-feb.
- **EAU:** sin nota oficial de dic; no abrí CBUAE, VARA ni FSRA.
- **Argentina:** sin cambio para bancos y cripto según prensa [S]; no abrí BCRA ni CNV. Resto de Latam (México, Colombia, Chile) no barrido.
- **Reino Unido:** el Código definitivo del Banco de Inglaterra para stablecoins sistémicas sigue sin publicar según búsqueda [S] (previsto antes de fin de año, ya en cumbres).

## No pude leer
- consilium.europa.eu: pide verificación anti-bot; no la salté. El respaldo del paquete 22 queda en [P] «se espera» + [S] «aprobado».
- SFC (la página no dio texto), web de noticias del Banco de Inglaterra (no cargó), EBA (sin lista), PDF de la norma FDIC (solo el resumen).

## Ya estaba en el repo (no lo repito)
GENIUS OCC (vigor 18-ene) y consulta FinCEN CDD; FedNow intermediarios (movimiento del 1-dic: solo añado la fecha 4-ene); SEC 8-dic; euro digital 10-dic; hoja de ruta FCA/BoE; ley cripto de Hong Kong; Corea 24-nov; MEXC (9-ene).

## Cosas que conviene corregir en el repo (no las he tocado)
1. **Brasil, `regulacion.json`:** el hito del 2-feb dice que el art. 82-A de la Res. 521 rige desde el 4-may-2026. La Res. BCB 574 (18-jun) fija el reporte para operaciones desde el **3-nov-2026** [P]. Conviene matizarlo.
2. **Brasil:** la retención de 24 h (Res. 584, 1-ene-2027) está en `regulacion.json` pero no en `cumbres.json > proximas`.
3. **CBDC / NDAA (`datos.json`):** la frase «solo prensa [S]» sobre alargar el veto a 2031 se puede precisar: el texto de H.R. 11244 en govinfo (versión presentada) no contiene «digital currency» ni «central bank digital» [P, comprobado hoy; coincide con la auditoría del 13-dic]. No descarta una enmienda ni el texto del Senado. El veto vigente llega al 31-dic-2030.
4. **CFTC 9331-26:** ya está en voces y regulación; en `datos.json` solo figura como titular de Google News del 9-dic. El movimiento propuesto puede sustituirlo.

## Matices y dudas
- El 8-ene-2027 de ESMA es un cálculo (8-oct + 3 meses). La opinión es orientación a supervisores.
- El tope de 300.000 M€ del piloto DLT y lo demás del MISP son posición de la comisión ECON, no ley.
- «FPS x UnionPay» y el paquete 22 son pagos y sanciones, no adopción de ninguna blockchain.
- FDIC: la norma final está publicada; faltan las de la Fed, FinCEN/OFAC y NCUA (no comprobé OIRA hoy).
- PSR/PSD3: hora y voto tomados de W22; la página del orden del día no me devolvió el texto.
- Sesgos: HKMA promociona su centro; los medios cripto dan versiones opuestas sobre el NDAA.

## Duplicado con otra propuesta de hoy
- «FPS x UnionPay QR» figura también en `2026-12-14-actualidad-2-propuestas.json`: volcar solo uno.
