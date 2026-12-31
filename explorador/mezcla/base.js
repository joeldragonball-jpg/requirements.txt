/* Órbita, estilo Mezcla: datos y ayudas. Todo sale de window.parent.DATOS (los mismos datos que las demás vistas) */
const PD=window.parent.DATOS||{},PN=PD.paneles||{},TX=JSON.parse(document.getElementById('textos').textContent),FOTOS=JSON.parse(document.getElementById('fotos').textContent);
const LEJOS='https://joeldragonball-jpg.github.io/requirements.txt/orbita/';
let IMG='img/';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],may=s=>s?s[0].toUpperCase()+s.slice(1):'';
/* fechas: hoy es el día real en España */
const diaMadrid=new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Madrid',year:'numeric',month:'2-digit',day:'2-digit'});
const HOY=diaMadrid.format(new Date()),AA=+HOY.slice(0,4);
const MES=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'],MESL=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],DIASEM=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
const iso=t=>new Date(t).toISOString().slice(0,10);
const dias=i=>Math.round((Date.parse(i)-Date.parse(HOY))/864e5);
const mas=(f,n)=>iso(Date.parse(f)+n*864e5);
const masMes=(f,n)=>{const[y,m,d]=f.split('-').map(Number),u=new Date(Date.UTC(y,m-1+n+1,0)).getUTCDate();return iso(Date.UTC(y,m-1+n,Math.min(d,u)))};
function fecha(i){
 const f=typeof i==='string'&&i.match(/^\d{4}(?:-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12]\d|3[01]))?)?(?=$|[ T])/);
 if(!f)return 'Sin fecha';
 const [y,m,d]=f[0].split('-').map(Number);
 if(!m)return String(y);
 if(!d)return MES[m-1]+' '+y;
 return d+' '+MES[m-1]+(y!==AA?' '+y:'');
}
function hace(i){if(!i)return'';const n=dias(i);if(n===0)return'hoy';if(n===-1)return'ayer';if(n===1)return'mañana';if(Math.abs(n)>730)return(n<0?'hace ':'en ')+Math.round(Math.abs(n)/365.25)+' años';if(n<0)return n>-61?'hace '+-n+' días':'hace '+Math.round(-n/30.4)+' meses';return n<61?'en '+n+' días':'en '+Math.round(n/30.4)+' meses'}
const diasem=i=>DIASEM[new Date(i+'T12:00:00Z').getUTCDay()];
/* un dato de mercado con más de 5 días se marca */
const vieja=(f,n)=>f&&dias(f)<-(n||5)?`, <span class="vj">dato de ${hace(f)}</span>`:'';
const hora=u=>{if(!u)return'';const t=new Date(String(u).replace(' UTC','Z').replace(' ','T'));return isNaN(t)?'':`${fecha(diaMadrid.format(t))} a las ${t.toLocaleTimeString('es-ES',{hour:'numeric',minute:'2-digit',timeZone:'Europe/Madrid'})}`};
const esc=s=>String(s??'').replace(/(\d) (\$|€|%|M\$|M£|puntos|dic|ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov)/g,'$1\u00a0$2').replace(/EE\. UU/g,'EE.\u00a0UU').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const pct=c=>c==null||isNaN(c)?'—':(c>0?'+':c<0?'−':'')+Math.abs(c).toLocaleString('es-ES',{maximumFractionDigits:1,minimumFractionDigits:1})+'\u00a0%';
const sentido=c=>c==null?'':c>0?'sube':c<0?'baja':'';
const sin=s=>String(s||'').replace(/\s*\[(P|S|D|C|V|R)\]/g,'').replace(/\s+/g,' ').trim();
const lim=s=>{s=sin(s);const i=s.slice(0,420).lastIndexOf('. ');return s.length>420&&i>120?s.slice(0,i+1):s};
const lista=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' y '+a.at(-1);
const LOGO=Object.fromEntries(TX.citas.filter(c=>c.red&&c.icon).map(c=>[c.red,c.icon]));LOGO.Stellar=TX.logos.Stellar;
const B=TX.banderas,PA=TX.paises,LR=TX.logos;
function urlFuente(valor){
 try{
   const url=new URL(valor);
   return ['https:','http:'].includes(url.protocol)&&url.hostname?url:null;
 }catch{return null}
}
function nombreFuente(nombre,url){
 const n=typeof nombre==='string'?nombre.trim():'';
 const soloUrl=urlFuente(n);
 if(n&&!soloUrl&&!/^(undefined|null|—)$/i.test(n))return n;
 return (soloUrl||url)?.hostname.replace(/^www\./,'')||'Fuente sin indicar';
}
const fte=(n,u,f)=>{
 const url=urlFuente(u)||urlFuente(n), nombre=esc(nombreFuente(n,url));
 return (url?`<a href="${esc(url.href)}" target="_blank" rel="noopener noreferrer">${nombre}</a>`:nombre)+(f?', '+esc(f):'');
};
/* series */
const D=k=>((PD.precios_historico||{series:{}}).series[k]||{datos:[]}).datos.filter(q=>q[1]!=null),ult=k=>D(k).at(-1)||[HOY,null];
const IND=s=>((PD.bolsas||{}).indices||[]).find(x=>x.simbolo===s)||{},H=id=>(((PD.historia||{}).series||[]).find(x=>x.id===id)||{puntos:[]}).puntos;
const en=(d,f)=>d.filter(q=>q[0]<=f).at(-1);
const cam=(k,f,v)=>{const d=D(k),b=en(d,f);return b&&d.length?((v??d.at(-1)[1])/b[1]-1)*100:null};
const suma=(s,n)=>s.slice(-n).reduce((a,q)=>a+(q[1]||0),0);
const semanas=(d,desde)=>{const m={};d.forEach(([f,v])=>{if(f<desde||v==null)return;const t=new Date(f+'T00:00Z');t.setUTCDate(t.getUTCDate()-(t.getUTCDay()+6)%7);const k=iso(t);m[k]=(m[k]||0)+v});return Object.entries(m)};
const YH=k=>fte('Yahoo Finance','https://finance.yahoo.com/',k&&D(k).length?'cierres hasta el '+fecha(ult(k)[0]):'');
/* precio en vivo de cripto: el del repo y, si hay red, CoinGecko cada 5 min */
const VIVO={leido:hora((PN.mercado||{}).leido)};((PN.mercado||{}).activos||[]).forEach(a=>VIVO[a.simbolo]={p:a.precio,h:VIVO.leido,fecha:a.fecha,fuente:PN.mercado.fuente});
const fallosVivo=new Set();
const KS={'BTC-USD':'BTC','ETH-USD':'ETH','XRP-USD':'XRP','XLM-USD':'XLM'};
const precio=k=>{const v=VIVO[KS[k]],u=ult(k);return v&&v.p?{p:v.p,h:v.h,vivo:1}:{p:u[1],h:fecha(u[0])}};
function pideVivo(){const q=u=>fetch(u,{cache:'no-cache'}).then(r=>r.ok?r.json():null).catch(()=>null);
 const fuente='https://api.coingecko.com/api/v3/simple/price?ids=ripple,stellar,bitcoin,ethereum&vs_currencies=usd';
 q(fuente).then(j=>{const h=hora(new Date().toISOString());for(const[s,c]of[['XRP','ripple'],['XLM','stellar'],['BTC','bitcoin'],['ETH','ethereum']]){
  if(Number.isFinite(j?.[c]?.usd)){VIVO[s]={p:j[c].usd,h,fuente,directo:true};fallosVivo.delete(s)}
  else fallosVivo.add(s);
 }if(j)VIVO.leido=h;const m=$('#vivo');if(m&&VIVOH[m.dataset.k])m.innerHTML=VIVOH[m.dataset.k]()})}
/* velas: el mismo archivo por símbolo que usa la vista de gráficos */
const VD={};const pideVela=s=>{const f=(((PD.velas||{}).simbolos||{})[s]||{}).f;if(VD[s])return Promise.resolve(VD[s]);if(!f)return Promise.reject();const g=u=>fetch(u,{cache:'no-cache'}).then(r=>{if(!r.ok)throw 0;return r.json()});return g('velas/'+f).catch(()=>g(LEJOS+'velas/'+f)).then(j=>VD[s]=j.d.filter(r=>r[4]).map(r=>r[1]&&r[2]&&r[3]?r:[r[0],r[4],r[4],r[4],r[4],r[5]]))};
/* portada automática: manda lo más reciente. Las noticias explicadas a mano valen el día que se escriben y el siguiente, y entre las del mismo día van delante.
   Para dejar una arriba: "fija":"AAAA-MM-DD" en esa noticia de textos.json (vale hasta ese día incluido). */
const TIPO={oficial:'Documento oficial',prensa:'Prensa',red:'Leído en la propia red',empresa:'Comunicado de la empresa'};
const frases=t=>{const o=[];let i=0;for(const m of t.matchAll(/(?<!\b(?:EE|UU|núm|art|Sr|St|aprox|vs))\. (?=[A-ZÁÉÍÓÚÑ«¿])/g)){o.push(t.slice(i,m.index+1));i=m.index+2}o.push(t.slice(i));return o};
const titulo=t=>{t=t.replace(/\.$/,'').replace(/,? (?:(?:de |d)?el )?(?:lunes|martes|miércoles|jueves|viernes|sábado|domingo) \d{1,2}-[a-z]{3}(?:-\d{4})?(?= |,|$)/,'');if(t.length<=125)return t;const c=t.slice(0,125),i=Math.max(c.lastIndexOf(', '),c.lastIndexOf(': '),c.lastIndexOf('; '));return i>55?c.slice(0,i):c.slice(0,c.lastIndexOf(' '))+'…'};
const TEMAS={riesgos:'Guerras y riesgos',liquidez:'Tipos y dinero',liquidacion:'Cripto y custodia'};
/* un suceso contado varias veces sale una sola */
const sinRepe=L=>{const o=[];for(const n of L){const p=pal(n.t);if(!o.some(x=>dias(x.f)-dias(n.f)<=2&&[...p].filter(w=>x.p.has(w)).length>=2))o.push({...n,p})}return o};
function deHecho(m,i){const[a,b]=sin(m.texto).split(/\s*En claro:\s*/),F=frases(a),t=titulo(F[0]),corta=t.length<F[0].replace(/ (?:lunes|martes|miércoles|jueves|viernes|sábado|domingo) \d{1,2}-[a-z]{3}/,'').length-8,low=(m.texto+' '+m.actor).toLowerCase(),ph=FOTOS.find(x=>low.includes(x.m)),z=[].concat(m.pais_id||[])[0];
 return{id:'mv'+i,f:m.fecha,t,que:(corta?F:F.slice(1)).join(' '),por:b?may(b):'',tema:TEMAS[m.capa]||((PD.capas||[]).find(c=>c.id===m.capa)||{}).nombre||'',fu:sin(String(m.fuente||'').split(';')[0]),u:m.url,tipo:m.nivel==='P'?'oficial':'prensa',nota:m.nota_bot||0,...(ph?{img:'n/'+ph.f,cred:[ph.c,ph.a].filter(Boolean).join(', ').replace(' · ',', ')}:{}),icon:B[{UE:'EA',EU:'EA'}[z]||z]}}
/* la foto se pone al final, sobre la lista ya filtrada y ordenada */
let AUTO;const autoN=()=>AUTO??=sinRepe((PD.movimientos||[]).filter(m=>m.origen==='noticia'&&m.fecha<=HOY&&dias(m.fecha)>=-5&&!/^Google News/.test(m.actor)&&m.texto.length>130).map(deHecho).sort((a,b)=>(b.nota+dias(b.f)*1.5)-(a.nota+dias(a.f)*1.5)));
const fijada=n=>n.fija&&dias(n.fija)>=0?1:0;
let NT;const NOT=()=>NT??=(()=>{const d=TX.diario,edad=dias(d.fecha);if(edad<-1||edad>0)return autoN().map(conFoto);
 return sinRepe([...d.noticias,...autoN()]).sort((a,b)=>fijada(b)-fijada(a)||b.f.localeCompare(a.f))})().map(conFoto);
/* agenda: las citas explicadas a mano, más las del calendario vivo que falten */
const QUITA=TX.quita||[];
const ZONAS=[['Redes cripto',/XRPL|Stellar|Ethereum|Ripple/],['España',/Espa[ñn]a|Modelo 7\d\d|[Cc]ampaña de la renta/],['EE. UU.',/EE\. ?UU|Fed\b|FOMC/],['Europa',/Zona euro|BCE|\bUE\b|Reino Unido|Suiza|Noruega|Suecia|Francia/],['América',/Brasil|México|Canadá|Argentina/],['Asia',/Jap[oó]n|China|Corea|India|Singapur|Australia|Nueva Zelanda|Hong Kong/]];
const BZ=[['CA',/Canadá/],['GB',/Reino Unido|Inglaterra/],['CH',/Suiza/],['NO',/Noruega/],['JP',/Jap[oó]n/],['AU',/Australia/],['KR',/Corea/],['IN',/India/],['SG',/Singapur/],['ZA',/Sudáfrica/],['BR',/Brasil/],['MX',/México/],['FR',/Francia/],['CN',/China/],['ES',/Espa[ñn]a|Modelo 7\d\d|[Cc]ampaña de la renta/],['US',/EE\. ?UU|FOMC/],['EA',/Zona euro|BCE|\bUE\b/]];
const llano=t=>{const m=/(?:de|del) (enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)(?: de \d{4})?/.exec(t),R=[[/^Reunión de la Fed/,'La Reserva Federal decide tipos'],[/^Reunión del BCE/,'El BCE decide tipos'],[/Banco de Inglaterra/,'El Banco de Inglaterra decide tipos'],[/^Reunión del Banco de Japón/,'Japón decide tipos'],[/Banco de Canadá/,'Canadá decide tipos'],[/^Suiza: evaluación/,'Suiza decide tipos'],[/^Australia: reunión/,'Australia decide tipos'],[/^India: reunión/,'India decide tipos'],[/^Brasil: reunión del Copom/,'Brasil decide tipos'],[/^Sudáfrica: anuncio del MPC/,'Sudáfrica decide tipos'],[/^Corea: decisión/,'Corea del Sur decide tipos']].find(r=>r[0].test(t));
 if(R)return R[1];if(/^Empleo EE\. UU/.test(t)&&m)return`Empleo de ${m[1]} en EE. UU.`;if(/^Inflación EE\. UU/.test(t)&&m)return`Inflación de ${m[1]} en EE. UU.`;if(/PIB y gasto en consumo PCE/.test(t)&&m)return`PIB de EE. UU. e inflación de ${m[1]} (PCE)`;if(/IPCA adelantado/.test(t)&&m)return`Inflación de ${m[1]} en la zona euro, primer dato`;if(/^España: IPC adelantado/.test(t)&&m)return`Inflación de ${m[1]} en España, primer dato`;return t};
const pal=t=>new Set(t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').split(/[^a-z0-9]+/).filter(w=>w.length>4&&!/^20\d\d$/.test(w)));
let AGD;const TODO=()=>{if(AGD)return AGD;const EV=((PD.calendario||{}).eventos||[]),us=new Set(),tm=(PD.calendario||{}).temas||{};
 const C=TX.citas.map((c,i)=>{const x={...c,id:'ci'+i};if(c.busca){const e=EV.find(e=>e.titulo.includes(c.busca)&&Math.abs(dias(e.fin)-dias(c.f))<60);if(e){us.add(e);if(!(c.f>=e.ini&&c.f<=e.fin))x.f=e.fin}}return x});
 const L=EV.filter(e=>!us.has(e)&&e.fin>=HOY&&(e.impacto==='alto'||e.impacto==='medio'&&!e.aprox)&&!/subasta/i.test(e.titulo)&&!QUITA.some(q=>e.titulo.includes(q))).map((e,i)=>{const largo=dias(e.fin)-dias(e.ini)>10,t=llano(e.titulo),z=(ZONAS.find(z=>z[1].test(e.titulo))||['Mundo'])[0],b=BZ.find(b=>b[1].test(e.titulo)),dom=/^[\w.-]+\.[a-z]{2,}(\/|$)/.test(e.fuente||'');return{id:'ev'+i,f:largo?e.ini:e.fin,t,corto:may(t.replace(b?/^(España|EE\. UU\.|UE|Zona euro y UE|Zona euro|Japón|China|Brasil|Reino Unido): /:/^$/,'').replace(/ \([^)]*\)/g,'').replace('≈ ','').trim()),zona:z,tema:/decide tipos/.test(t)?'Bancos centrales':/^(Empleo|Inflación|PIB)/.test(t)?'Datos':(tm[e.tema]||{}).nombre||'',alto:e.impacto==='alto',que:sin(e.detalle),fu:e.fuente||'',u:dom?'https://'+e.fuente:'',icon:b&&B[b[0]],duda:e.aprox?'[VERIFICAR] Fecha aproximada.':''}})
  .filter(e=>e.f>=HOY&&!C.some(c=>Math.abs(dias(c.f)-dias(e.f))<=1&&(c.t===e.t||[...pal(c.t+' '+(c.busca||''))].filter(w=>pal(e.t).has(w)).length>=2)));
 return AGD=[...C.filter(c=>c.f>=HOY).map(c=>({...c,alto:1})),...L].map(conFoto).sort((a,b)=>a.f<b.f?-1:a.f>b.f?1:(b.alto||0)-(a.alto||0))};
const HECHAS=()=>TX.citas.filter(c=>c.f<HOY).map((c,i)=>conFoto({...c,id:'hc'+i}));
/* marcas de los gráficos */
const marcas=k=>TX.marcas[k].map((m,i)=>({...m,id:k[0]+i,que:m.q||''}));
const MK=marcas('general'),MKC=marcas('cripto'),MKP=marcas('petroleo'),MKH=marcas('historia').map(m=>{
 const h=!m.u&&((PD.historia||{}).hitos||[]).find(h=>h.fecha===m.f&&urlFuente(h.url));
 return h?{...m,u:h.url,fu:nombreFuente(h.url)}:m;
});
const IPO=((PD.bolsas||{}).ipos||{}).recientes||[],ALT=(PD.bolsas||{}).sp500_altas||[];
const EMP=()=>[...IPO.map(x=>({id:'ip'+x.ticker,f:x.fecha,t:x.empresa,red:'opv',que:`Salió a bolsa${x.tamano_musd?` y captó ${con(x.tamano_musd,'M$',0)}`:''}. Ahora cada acción vale ${con(x.precio,'$',2)}, un ${nf(Math.abs(x.retorno_pct),1)} % ${x.retorno_pct<0?'menos':'más'} que al salir.`,fu:'Renaissance Capital',u:'https://www.renaissancecapital.com/IPO-Center/'})),...ALT.map(x=>({id:'al'+x.ticker,f:x.fecha_alta,t:x.empresa,red:'alta',que:'Entra en el S&P 500. Los fondos que copian el índice tienen que comprar sus acciones.',fu:'Lista del S&P 500 en Wikipedia',u:'https://en.wikipedia.org/wiki/List_of_S%26P_500_companies'}))];
const BUSCA=()=>[...TODO(),...NOT(),...HECHAS(),...MK,...MKC,...MKP,...MKH,...EMP()];
