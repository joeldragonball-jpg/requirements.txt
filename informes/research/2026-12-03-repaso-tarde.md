# Repaso del 3-dic-2026: lo hecho tras la auditoría (para comprobar en la tablet)

Todo subido a `main` y publicado en la Órbita. Validador: 0 avisos. Niveles: [P] fuente oficial leída · [S] secundaria · [RAZONADO] cálculo propio · [VERIFICAR] pendiente.

## 1. Auditoría Opus de la mañana (9a5ce54c)
- Cadenas: URLs y fechas de interconexión y pruebas de bancos; BNP Paribas AM pasa de «producción» a experimento intragrupo (comunicado 20-feb-2026) [P].
- Escenarios sin stablecoin: Agorá, Nexus, mBridge (dato de 2022) y CBDC Tracker del Atlantic Council [P].
- Voces: 9 nuevas y 25 revisadas. Noticias: 4 titulares contrastados (Irán, Irak/OPEP, bono de Islas Marshall, USD1).
- Dónde mirarlo: Cadenas › Interconexión y Escenarios; Voces; Seguimiento › verificaciones.

## 2. Bancos centrales (pestaña Bancos centrales)
| Banco | Qué se comprobó | Nivel |
|---|---|---|
| Fed | Rango 3,75-4,00 %: subida 16-sep (12-0), pausa 28-oct (10-2, Cook y Hammack pedían subir) | P |
| BCE | Hernández de Cos presidente desde 8-feb-2027; Brunnermeier vicepresidente desde 1-jun-2027 (Consejo UE ST 15530/26 y 15529/26) | P |
| BPI | Hernández de Cos director general desde 1-jul-2025 | P |
| SNB | Schlegel hasta 30-jun-2027 (admin.ch) | P |
| MAS | Chia Der Jiun renovado 1-jun-2026 a 31-may-2028; S$NEER sin cambios el 14-oct | P |
| HKMA | Eddie Yue renovado 5 años desde 1-oct-2024 (fin 30-sep-2029 por cálculo) | P / RAZONADO |
| BoE | Breeden 1-nov-2023 a 31-oct-2028 | P |
| Banco de Rusia | Nabiullina desde jun-2013 (fin jun-2027 [VERIFICAR]); reunión 18-dic | P |
| Bundesbank | Nagel 8 años desde ene-2022 | S |
| CBUAE | Balama gobernador desde 5-abr-2021 | P |
| PBoC | LPR 3,00/3,50 % sin cambios en 2026; próxima publicación 21-dic; paridad USD/CNY 6,7052 (3-dic) | P |

## 3. Datos y cumbres cerrados (pestaña Cumbres › próximas)
- India: PIB real +7,9 % en jul-sep (MoSPI, 30-nov) [P].
- China: PMI manufacturero 49,4 % en noviembre (NBS, 30-nov) [P].
- Colombia: la reunión del 30-nov no decidía tipos; 12,25 % y próxima decisión 18-dic [P].
- Eurozona: inflación adelantada de noviembre 3,7 % (4,0 % en octubre), energía 18,1 % (Eurostat, 1-dic) [P].
- OTAN, Exteriores 2-dic: Rusia «amenaza a largo plazo»; ayuda a Ucrania ~67.000 M de 70.000 M; «no consensus» sobre la defensa antimisiles polaca (transcripción de Rutte) [P].
- G20 Miami: Rubio (2-dic) confirma que Rusia está invitada y que Putin no ha confirmado [P].
- Hong Kong: ley que amplía la licencia de la SFC a intermediación, asesoría, gestión y custodia de activos virtuales, presentada en el LegCo el 2-dic [P].
- UE: veto al GNL ruso de largo plazo desde 1-ene-2027 (Observatorio Legislativo) [P].
- FMI-Argentina: Directorio sobre la 3.ª revisión (~900 M$) aún sin decisión publicada [S].

## 4. Swift: cuota de divisas (pestaña Liquidación / Indicadores)
- Global Currency Tracker oct-2026 (datos de sep-2026), PDF oficial leído [P]:
  - Pagos globales: USD 49,63 % · EUR 21,69 % · GBP 6,89 % · JPY 3,40 % · **RMB 3,33 % (5.º)**.
  - Sin pagos dentro de la zona euro: USD 58,83 % · EUR 13,58 % · **RMB 2,43 % (6.º)**.
- Aclaración: Swift publica dos bases; el 2,18 % de junio que venía de prensa era la base sin zona euro [RAZONADO].

## 5. Noticias contrastadas (eventos/verificados.json)
- Paxos: orden antigua de mayo (dudoso). Mesa redonda de la CFTC del 15-dic (matizado). Oro y S&P 500 con tres meses seguidos a la baja (confirmado; el Nasdaq solo dos).
- Candidatos a la CFTC (Anonick y Rowland) aprobados en el comité del Senado el 30-nov; falta el pleno [S: senate.gov y congress.gov dan 403].
- Sin fuente primaria todavía: exportaciones de crudo del Golfo; decreto cripto de España.

## 6. XRPL
- 3-dic: el libro validado 108736959 no tiene ninguna mayoría; LendingProtocol, V1_1 y SingleAssetVault siguen sin activar [P].

## 7. Automatización y rutinas
- OFAC SDN en el workflow diario gratuito (conteos en ofac-sdn.json) y bloque en la Matriz.
- Rutinas: W08 (auditoría mensual, último miércoles), W13 con salud de bots, W14 con lo de impacto alto.
- lecturas-lentas (prueba a mano): GDELT supera su tope de 30 min sin guardar; no conviene activar el cron todavía.
- voces_a_revisar: las fechas «AAAA-MM» vencen el último día del mes.

## 8. Qué comprobar en la tablet (lista corta)
1. Bancos centrales: que las fechas «desde/hasta» se vean en cada dirigente.
2. Cumbres › próximas: los 8 resultados nuevos (India, China, Colombia, eurozona, OTAN, Hong Kong, Argentina, GNL).
3. Indicadores: «Renminbi en pagos Swift» = 3,33 % (nivel P, 2026-09).
4. Línea del tiempo: movimientos nuevos del 30-nov al 3-dic enlazados a este informe.
5. Matriz: bloque OFAC.

## 9. Pendiente
- PDF de Swift de noviembre (datos de octubre): Joel lo deja en Descargas.
- Resultado del 3-dic: comité de inversores de la SEC (citas del 5-dic) y audiencia de Corea (4-dic).
- RBI 4-dic; trílogo del euro digital; UE-Mercosur; FMI-Argentina.
