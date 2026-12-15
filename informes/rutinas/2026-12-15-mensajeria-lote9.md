# Mensajería y liquidación — lote 9 (15-dic-2026)

Alcance pedido: Swift, BCE (T2/T2S/TIPS/Pontes/Appia/euro digital), Fed (FedNow/Fedwire/Reg J), CHIPS, mBridge/Agorá/Nexus/Mandala/Dunbar/Pine, CLS/DTCC/Euroclear/Clearstream, CBDC. Propuestas en `2026-12-15-mensajeria-lote9-propuestas.json` (7 movimientos, 8 próximas). Antes se cotejó `explorador/datos.json`: gran parte ya estaba; solo se proponen hechos nuevos o mejoras de nivel.

## Nuevo o mejorado (fuente primaria leída)
- **LCH, 7-dic [P]**: tres pilotos de colateral/liquidez tokenizados (Euroclear DFMI; Treasuries vía J.P. Morgan; dinero de banco central en Pontes con BNP Paribas vía Banque de France). Es la primera conexión de una CCP con Pontes que consta. Sin importes. Fecha y titular leídos en lseg.com; el detalle por entidad viene de Markets Media [S] (la página de LSEG solo mostró el arranque).
- **Swift ledger [P, propia]**: swift.com/ledger dice ahora «lanzado»/«en vivo» y lista 17 bancos con operaciones vivas iniciales. Antes en datos era [S] (403). Matiz: sigue siendo piloto, sin cadena ni cifras.
- **Fedwire, 27-ago [P]**: versión de nov-2026 aplazada a nov-2027, por coordinación con Swift. No estaba en datos.
- **Reg J / FedNow**: ya estaba la aprobación del 1-dic; se añade la fecha del Federal Register inferida (4-dic) y la vigencia ≈ 3-ene-2027 (cálculo propio, [VERIFICAR]).
- **Nexus, 9-feb [P]**: operador técnico PayNet+NETS con Endava y AWS. Lanzamiento en 2027 solo por prensa [S].
- **BCE, discurso 6-oct [P]**: leído íntegro; confirma Pontes 21-sep, piloto 2S-2027, 2029 condicionado, mid-2028 para Pontes completo. **Corrección**: el resumen automático atribuía «plano de Appia en 2028» al discurso; en el texto leído no aparece. Si datos lo cita, bajarlo a [VERIFICAR].
- **Banco de Inglaterra [P]**: decisión sobre libra digital aún pendiente («en 2026»).

## Sin hito nuevo verificable
- **mBridge**: salida de Arabia Saudí (FT, sep-2026) y >95 % yuan digital ya en datos; no leí fuente primaria nueva. Mandala, Dunbar, Pine: nada localizado en 2026 (buscador no devolvió resultados). [VERIFICAR en bis.org/project].
- **Agorá**: informe BIS 27-may leído (7 jurisdicciones, >40 entidades, firmeza jurídica alcanzable en las 7, pruebas con valor real sin fecha); ya en datos (v15). Sin fecha de fase siguiente.
- **CLS, DTCC, Clearstream**: sin anuncio 2026 localizado; la búsqueda dio solo secundarias (CLS cambia su motor central por tecnología convencional [S, Risk.net no leído]). Libro blanco conjunto DTCC-Clearstream-Euroclear-BCG (feb-2026): URL devolvió 404, no leído.
- **e-CNY, e-rupia, Drex**: solo prensa; e-CNY con interés desde 1-ene-2026 [S, sin texto del PBOC]; e-rupia circulante FY26 771,66 crore (−24 %) [S, Business Standard sobre informe RBI, no leído]; Drex: fase sin blockchain centrada en gravámenes [S]. No se proponen como [P].
- **CHIPS/TCH**: Quant elegido, acceso 1S-2027; ya en datos (v232).
- **T2/T2S/TIPS**: el aviso del BCE movía los lanzamientos al 28-nov; que se completara sigue sin comprobar (ya anotado en datos v481). No encontré fuente nueva.

## Cautelas
Ninguna fuente leída nombra XRP ni XLM. Se leyó por navegador integrado (swift.com, ecb.europa.eu, bankofengland.co.uk, lseg.com, frbservices.org, businesswire.com); los lectores automáticos fallaron en Swift (403) y ECB (solo menús). Entregados 7 movimientos, no 25: el resto estaba ya cubierto o solo en secundarias.
