# Barrido de regulación, lote 9 (15-dic-2026): EAU, Latam, Asia, Suiza y Reino Unido

Propuestas sin aplicar en `2026-12-15-regulacion-lote9-propuestas.json`: 12 movimientos y 6 próximas. Informativo; no es recomendación.

## Leído en fuente oficial (navegador integrado; PDF con curl + pdftotext)
- **HKMA:** listado de notas de prensa (15-dic) y nota HKEX-HKMA e-HKD.
- **MAS:** listado de notas, consulta de stablecoins (1-sep), PayNow Gen 2 (18-nov), RMB con China (23-nov).
- **ADGM:** anuncios del 13-nov (CP 8/2026) y del 9-dic (balance 2026).
- **Banco de Inglaterra:** listado de noticias, nota de colateral tokenizado (29-oct), discurso de Bailey (7-dic).
- **SIF (Suiza):** comunicado del 25-nov sobre CARF.
- **BCRA:** texto ordenado de PSP (al 4-dic) e Informe de Estabilidad Financiera de julio.
- **Banxico:** Reporte de Estabilidad Financiera de diciembre 2026 (PDF completo).
- **Banco Central de Chile:** resumen del Informe de Sistemas de Pago 2026. **Con esto se puede pasar de [S] a [P]** la entrada de `regulacion.json` que decía «texto oficial sin poder leerse».
- **VARA:** listado de noticias (último hito: circulares del 6 y 28-oct; la del 28-oct solo la leí por su resumen).
- **FINMA y FSC (Corea):** listados de noticias hasta 15 y 11-dic.

## Sin novedad localizada (ausencia en lo leído, no prueba)
- **FINMA/Suiza:** ningún aviso de stablecoins o cripto en dic; no hallé el mensaje (Botschaft) del Consejo Federal sobre la enmienda FINIG (instituciones de medios de pago): sigue sin fecha confirmada [VERIFICAR].
- **Corea:** nada de activos virtuales en las notas de la FSC hasta el 11-dic; la propuesta del 24-nov ya está en datos.
- **Japón, India:** solo noticias de terceros (la reforma FIEA ya está en `regulacion.json`); el RBI no menciona stablecoins en la política del 4-dic.
- **VARA/CBUAE:** sin nota oficial de dic.
- **México:** ninguna norma nueva; solo el reporte de Banxico.
- **Colombia:** no hay hito nuevo. Una búsqueda devolvió un comunicado de la SFC sobre el piloto de «laArenera» y resultó ser de **enero de 2021**: descartado. La página de superfinanciera.gov.co sin «www» dio error de certificado y no lo salté.
- **FCA:** la web exige verificación anti-bot (Cloudflare); no la salté. Lo del Reino Unido sale del Banco de Inglaterra.
- **Brasil:** el portal de normas del BCB no se pudo consultar desde el navegador; Brasil ya está bien cubierto en el repo (Res. 574, 584, 589).

## Ya estaba en el repo (no lo repito)
Consulta MAS de stablecoins (P015-2026, cierre 16-oct) en `datos.json` y `regulacion.json`; hoja de ruta FCA/BoE del 7-dic; investigación del Comité del Tesoro británico; FPS x UnionPay QR; BUIDL en ADI Chain; staking de ADGM (abril).

## Matices y posibles correcciones (no toqué el repo)
1. **FPS x UnionPay QR:** `datos.json` lo fecha el 14-dic; la lista de notas de la HKMA lo da el **11-dic** («launch»). No abrí esa nota; conviene mirarla antes de corregir.
2. **Banxico:** la fecha exacta del reporte no aparece en el PDF; puse 10-dic por analogía con el de 2025 (10-dic-2025). Es una suposición: [VERIFICAR].
3. **Chile:** fecha de agosto sin día; puse el 1-ago por convención. La propuesta de stablecoins no consta publicada a hoy.
4. **Argentina:** el texto ordenado muestra la prohibición del punto 4.6, pero no cuándo entró; otra búsqueda sugería la Com. «A» 8454 (1-may-2026), sin confirmar en la página. El caso de sanción de la RS-2026-243 que abrí (Se-Socio / Fiduciarios Digitales) trata de intermediación financiera no autorizada, no de cripto: lo descarté.
5. **Banxico y CLARITY:** el reporte dice que la ley CLARITY «no ha avanzado en el pleno del Senado» por ética y recompensas de stablecoins; es lectura de Banxico, no de fuente estadounidense.

## Sesgos de las fuentes
- ADGM, HKMA, MAS y el Banco de Inglaterra se describen a sí mismos: promoción de su centro financiero; sus resúmenes no son norma.
- Los despachos de despachos jurídicos y la prensa cripto que salieron en búsquedas se usaron solo para localizar la fuente oficial, no como dato.
- Ninguna fuente aquí nombra cadenas ni activos concretos (XRP o XLM) salvo la mención genérica a Tether/Circle de Banxico.
