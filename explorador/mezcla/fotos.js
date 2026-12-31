/* Cada noticia y cada cita lleva una foto que tiene que ver con lo que cuenta (31-dic).
   Orden: foto elegida a mano; institución concreta; tema; país. Nunca un logo suelto si hay foto. */
const TEMF=JSON.parse(document.getElementById('temas').textContent);
/* [expresión, fotos propias (img/n) o tema (img/t)]. Gana lo que aparece antes en el titular. */
const REGLA=[
 [/reserva federal|\bfed\b|\bfomc\b|powell|warsh/i,['n/fed-1.jpg']],
 [/banco central europeo|\bbce\b|lagarde/i,['n/bce-1.jpg','n/bce-2.jpg']],
 [/banco de jap[oó]n|\bboj\b|ueda/i,['n/boj-1.jpg','n/boj-2.jpg','n/boj-p.jpg']],
 [/banco de inglaterra|\bboe\b(?!.*cargos)/,['n/boe-1.jpg']],
 [/banco de corea/i,['n/bok-1.jpg']],
 [/\bsec\b|regulador (?:de valores|burs[aá]til) de ee/i,['n/sec-1.jpg']],
 [/\bcftc\b/i,['n/cftc-1.jpg','n/cftc-2.jpg']],
 [/tesoro de ee|bono[s]? (?:de|del) (?:ee|tesoro)/i,['n/tesoro-1.jpg']],
 [/buffett|berkshire/i,['n/buffett-1.jpg']],
 [/petrolero|buque|ormuz|barco/i,'petrolero'],[/brent|petr[oó]leo|crudo|opep|refiner|gasóleo|carburante/i,'petroleo'],
 [/gas (?:natural|licuado|ruso)|\bgnl\b/i,'gas'],[/\boro\b/i,'oro'],[/\bcobre\b|litio|arancel.{0,30}metal/i,'cobre'],[/tierras raras|minerales/i,'tierrasraras'],
 [/chips|semiconductor|nvidia|servidores/i,'chips'],[/centros? de datos|inteligencia artificial/i,'datacenter'],
 [/hacke|ciber|robo/i,'ciber'],[/bitcoin|\bxrp\b|\bether|cripto|stablecoin|usdt|tether|coinbase|binance|kraken|\bmica\b|xrpl|ledger/i,'cripto'],
 [/misil|dron|ataca|ataque|bombarde|militar|fuerzas armadas|guardia revolucionaria|proyectil|otan/i,'militar'],
 [/onu\b|consejo de seguridad|negocia|alto el fuego|tregua|canje|diplom|declaraci[oó]n conjunta|cumbre/i,'diplomacia'],
 [/tribunal|juez|imputa|condena|sentencia|confisca/i,'justicia'],
 [/inflaci[oó]n|\bipc\b|precios/i,'inflacion'],[/deuda|bonos?\b|letras/i,'deuda'],[/empleo|paro\b|salario/i,'trabajo'],
 [/coche el[eé]ctrico|industria|f[aá]brica|arancel|exporta/i,'comercio'],
 [/ibex|s&p|bolsa|acciones|etf|opv\b|bullish|equiniti|cierra la compra/i,'bolsa'],[/campa[ñn]a de la renta|hacienda|impuesto/i,'deuda'],[/vivienda|alquiler/i,'vivienda'],[/el[eé]ctric|\bluz\b/i,'electricidad'],
 [/pagos?\b|bancos?\b/i,'banco']];
const PAIS=[[/espa[ñn]a|feij[oó]o|s[aá]nchez/i,'madrid'],[/china|beijing|pek[ií]n/i,'china'],[/jap[oó]n/i,'japon'],[/india/i,'india'],[/ucrania|kiev|zelenski/i,'ucrania'],[/rusia|kremlin|putin/i,'rusia'],[/ir[aá]n/i,'iran'],[/israel|l[ií]bano|beirut/i,'israel'],
 [/brasil/i,'brasil'],[/corea/i,'corea'],[/singapur/i,'singapur'],[/m[eé]xico/i,'mexico'],[/argentina/i,'argentina'],[/reino unido|londres/i,'londres'],[/\bue\b|europe|francia|par[ií]s|alemania|italia/i,'ue'],[/ee\. ?uu|trump|casa blanca|senado/i,'washington']];
const USADAS={},CREDF={};
for(const L of Object.values(TEMF))for(const[f,a]of L)CREDF['t/'+f]=a;
for(const x of FOTOS)CREDF['n/'+x.f]=(x.a||'').replace(/^ · /,'');
const semilla=t=>{let h=0;for(const c of t)h=(h*31+c.charCodeAt(0))>>>0;return h};
function primera(lista,texto){let mejor=null,pos=1e9;for(const[rx,v]of lista){const m=rx.exec(texto);if(m&&m.index<pos){pos=m.index;mejor=v}}return mejor}
/* reparte las fotos del mismo grupo para no repetir */
function reparte(v,clave){const L=Array.isArray(v)?v:(TEMF[v]||[]).map(x=>'t/'+x[0]);if(!L.length)return null;
 const i=semilla(clave)%L.length;let f=L[i];for(let j=0;j<L.length;j++){const c=L[(i+j)%L.length];if((USADAS[c]||0)<(USADAS[f]||0))f=c}USADAS[f]=(USADAS[f]||0)+1;return f}
const PUESTAS=new Map();
function fotoDe(titular,resto=''){if(PUESTAS.has(titular))return PUESTAS.get(titular);
 const t=titular||'',v=primera(REGLA,t)||primera(PAIS,t)||primera(REGLA,resto)||primera(PAIS,resto);
 const f=v?reparte(v,t):null;PUESTAS.set(titular,f);return f}
const conFoto=n=>{if(n.img)return n;const f=fotoDe(n.t,(n.que||'')+' '+(n.tema||''));return f?{...n,img:f,ilus:1,cred:'Foto de archivo, Wikimedia Commons'+(CREDF[f]?': '+CREDF[f]:'')}:n};
