/* Gráfico interactivo de la ventana de velas, con herramientas de dibujo. Lo carga explorador/vistas.html (velaLibs) solo al pulsar el botón.
   Lightweight Charts 5.4.0 (Apache 2.0, TradingView) y lightweight-charts-drawing 0.12.2 (MIT, deepentropy): licencias en esta carpeta. */
/* host: hueco del gráfico; T: todas las velas de la serie; desde: primera vela que se enseña; not: noticias por fecha de vela */
function velaDibujo(host,T,desde,serie,sym,J,not,info){
  velaDibujoFin();host.textContent='';if(host.menu){host.menu.remove();host.menu=null}
  const LWC=LightweightCharts,LWD=LightweightChartsDrawing;
  const n2=v=>v.toLocaleString('es-ES',{maximumFractionDigits:v<10?4:2}),
    nv=v=>v>=1e9?n2(Math.round(v/1e7)/100)+' mil M':v>=1e6?n2(Math.round(v/1e4)/100)+' M':v.toLocaleString('es-ES'),
    signo=v=>(v>=0?'+':'')+v.toFixed(2).replace('.',',')+' %',dec=(v,d)=>v.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d}),
    fd=f=>f.slice(8,10)+'-'+f.slice(5,7)+'-'+f.slice(2,4)+(f.length>10?' '+f.slice(11,16):''),
    tiempo=f=>Date.parse(f.length>10?f.replace(' ','T')+':00Z':f+'T00:00:00Z')/1000;
  /* La librería exige fechas únicas y en orden */
  const F=[...new Map(T.map(r=>[r[0],r])).values()].sort((x,y)=>x[0]<y[0]?-1:1);
  const barra=el('div');barra.style.cssText='display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px';
  const marco=el('div');marco.style.cssText='position:relative;height:min(62vh,760px);min-height:360px';
  /* en tablet: las herramientas van en menús dentro de la barra de la ventana y el gráfico llena el resto */
  const alto=+host.dataset.alto||0,fuera=alto?host.herramientas:null;
  if(fuera){marco.style.height=Math.max(300,alto)+'px';marco.style.minHeight='0';host.append(marco)}else host.append(barra,marco);
  const chart=LWC.createChart(marco,{autoSize:true,
    layout:{background:{type:'solid',color:'#0b0b0c'},textColor:'#a0a0a5',attributionLogo:true,panes:{separatorColor:'#3a3a3e'}},
    grid:{vertLines:{color:'#1c1c1f'},horzLines:{color:'#282828'}},
    rightPriceScale:{borderColor:'#3a3a3e'},timeScale:{borderColor:'#3a3a3e',minBarSpacing:.5,secondsVisible:false,timeVisible:serie==='h'},
    crosshair:{mode:LWC.CrosshairMode.Normal},localization:{locale:'es-ES'}});
  const velas=chart.addSeries(LWC.CandlestickSeries,{upColor:'#2fcf85',downColor:'#e0605a',borderVisible:false,wickUpColor:'#2fcf85',wickDownColor:'#e0605a',priceFormat:{type:'custom',formatter:n2,minMove:.0001}});
  velas.setData(F.map(r=>({time:tiempo(r[0]),open:r[1],high:r[2],low:r[3],close:r[4]})));
  const hayVol=F.filter(r=>r[5]>0).length>F.length*.6;
  if(hayVol){
    const vol=chart.addSeries(LWC.HistogramSeries,{priceFormat:{type:'custom',formatter:nv,minMove:1},lastValueVisible:false,priceLineVisible:false},1);
    vol.setData(F.map(r=>({time:tiempo(r[0]),value:r[5],color:r[4]>=r[1]?'rgba(47,207,133,.55)':'rgba(224,96,90,.55)'})));
    chart.panes()[0].setStretchFactor(4);chart.panes()[1].setStretchFactor(1);
  }
  /* Noticias: «not» va por fecha de vela */
  LWC.createSeriesMarkers(velas,F.filter(r=>not[r[0]]).map(r=>{const fuerte=Math.max(...not[r[0]].map(e=>e.x||0))>=2;
    return{time:tiempo(r[0]),position:'belowBar',shape:'circle',color:fuerte?'#ff6b3b':'#f0a53b',size:fuerte?1.4:.8}}));

  LWD.setNumberFormat({formatNumber:dec,formatPercent:(v,d)=>dec(v,d)+' %',formatVolume:v=>nv(Math.round(v))});
  const ETIQUETA={'price-range':l=>(l.change>0?'+':'')+n2(l.change)+' '+J.m+' ('+signo(l.percent)+')','bars-range':l=>l.bars+' velas',
    'time-span':l=>{const h=Math.round(Math.abs(l.seconds)/3600);return h<48?h+' h':Math.round(h/24)+' días'}};
  const dib=new LWD.DrawingManager(chart,velas,{magnet:'weak',dragToPlace:true,touchHitTolerance:22,formatLabel:l=>ETIQUETA[l.id]&&ETIQUETA[l.id](l)});
  const este=velaDib={chart,dib,cerrando:false};
  const HERR={'Mover':null,'Tendencia':'trend-line','Horizontal':'horizontal-line','Fibonacci':'fib-retracement','Rectángulo':'rectangle','Medir':'date-and-price-range'};
  let lista=null;
  const marca=()=>{const t=dib.tool()||'';if(lista)lista.value=t;for(const b of barra.children)if('k' in b.dataset)b.classList.toggle('on',b.dataset.k===t)};
  const boton=(txt,hace)=>{const b=el('button','cad-bt',txt);b.type='button';b.onclick=hace;barra.append(b);return b};
  const estilo='height:32px;font-size:13px;border-radius:8px;padding:0 8px;margin:0;min-height:0;background:#1a1a1c;color:#dedee1;border:1px solid #3a3a3e';
  const borra=()=>[...dib.selection()].forEach(id=>dib.remove(id));
  if(fuera){
    lista=el('select');lista.setAttribute('aria-label','Herramienta de dibujo');lista.style.cssText=estilo;
    const op=(t,v)=>{const o=el('option',null,t);o.value=v;lista.append(o)};
    for(const k in HERR)op(k==='Mover'?'✋ Mover':'✏️ '+k,HERR[k]||'');op('🗑 Borrar el elegido','!uno');op('🗑 Borrar todo','!todo');
    lista.onchange=()=>{const v=lista.value;if(v==='!uno')borra();else if(v==='!todo')dib.clear();else{dib.cancelPending();dib.setTool(v||null)}marca()};
    fuera.append(lista);
  }else{
    for(const k in HERR)boton(k,()=>{dib.cancelPending();dib.setTool(HERR[k]);marca()}).dataset.k=HERR[k]||'';
    boton('Borrar elegido',borra);boton('Borrar todo',()=>dib.clear());
  }
  const clave='orbita-dibujos-'+sym+'-'+serie;
  try{const g=localStorage.getItem(clave);if(g)dib.importJSON(g)}catch(e){console.warn('dibujos no recuperados',e)}
  dib.on('change',()=>{if(!este.cerrando)try{localStorage.setItem(clave,dib.exportJSON())}catch(e){}});dib.on('tool',marca);marca();

  /* Lo automático: perfil de volumen y líneas calculadas sobre las velas que se ven. Sin IA: reglas fijas, escritas en «Cómo se usa». */
  const AUTO={sr:['Soportes y resistencias',true],ten:['Tendencia',true],fib:['Fibonacci',false],caja:['Rectángulo (20 velas)',false],perfil:['Perfil de volumen',true]};
  let on={};try{on=JSON.parse(localStorage.getItem('orbita-auto')||'{}')}catch(e){}
  for(const k in AUTO)if(typeof on[k]!=='boolean')on[k]=AUTO[k][1];
  const fila=el('div');fila.style.cssText=barra.style.cssText;
  const resumen=el('div');resumen.style.cssText='font-size:13px;line-height:1.55;margin-top:8px';
  const ayuda=el('div');ayuda.style.cssText='display:none;font-size:13px;line-height:1.55;margin-bottom:10px;border:1px solid #3a3a3e;border-radius:8px;padding:10px 12px';
  for(const [t,d] of VELA_AYUDA){const q=el('p');q.style.margin='4px 0';const b=el('b');b.textContent=t+': ';q.append(b,d);ayuda.append(q)}
  let menu=null;
  if(fuera){
    menu=el('div');menu.style.cssText='display:none;position:absolute;top:42px;left:6px;width:min(420px,calc(100% - 12px));max-height:calc(100% - 48px);overflow:auto;overscroll-behavior:contain;background:#111113;border:1px solid #3a3a3e;border-radius:10px;padding:10px;z-index:20;box-sizing:border-box';
    fila.style.marginBottom='0';ayuda.style.marginTop='8px';menu.append(fila,ayuda);host.parentNode.append(menu);host.menu=menu;marco.addEventListener('pointerdown',()=>{menu.style.display='none'},true);
    const bm=el('button','cad-bt','📐 Líneas ▾');bm.type='button';bm.style.cssText=estilo;bm.onclick=()=>{menu.style.display=menu.style.display==='none'?'block':'none'};fuera.append(bm);
    host.extra.prepend(resumen);
  }else{host.insertBefore(fila,marco);host.insertBefore(ayuda,marco);host.append(resumen)}
  const titulo=el('span');titulo.textContent='Automático:';titulo.style.cssText='align-self:center;font-size:13px';fila.append(titulo);
  let perfil=null,pidePerfil=null;
  const vistas=()=>{const r=chart.timeScale().getVisibleLogicalRange();if(!r)return null;const a=Math.max(0,Math.ceil(r.from)),b=Math.min(F.length-1,Math.floor(r.to));return b-a>=8?[a,b]:null};
  const capaPerfil={zOrder:()=>'bottom',renderer:()=>({draw:t=>t.useMediaCoordinateSpace(({context:c,mediaSize:m})=>{
    if(!perfil)return;const AX=Math.min(160,m.width*.2),{mn,bw,bins,poc}=perfil;c.save();
    bins.forEach((val,j)=>{if(val<=0)return;const y1=velas.priceToCoordinate(mn+(j+1)*bw),y2=velas.priceToCoordinate(mn+j*bw);if(y1==null||y2==null)return;
      c.fillStyle=j===poc?'rgba(160,160,160,.5)':'rgba(128,128,128,.25)';c.fillRect(m.width-val/bins[poc]*AX,y1,val/bins[poc]*AX,Math.max(1,y2-y1-1))});c.restore()})})};
  velas.attachPrimitive({attached:p=>{pidePerfil=p.requestUpdate},detached:()=>{pidePerfil=null},paneViews:()=>[capaPerfil]});
  let precios=[],series=[];
  const limpia=()=>{precios.forEach(p=>velas.removePriceLine(p));series.forEach(x=>chart.removeSeries(x));precios=[];series=[];perfil=null};
  const nivel=(price,color,title,estilo)=>precios.push(velas.createPriceLine({price,color,title,lineWidth:1,lineStyle:estilo==null?2:estilo,axisLabelVisible:true}));
  const tramo=(i,vi,j,vj,color,ancho,estilo)=>{const x=chart.addSeries(LWC.LineSeries,{color,lineWidth:ancho||1,lineStyle:estilo||0,lastValueVisible:false,priceLineVisible:false,crosshairMarkerVisible:false,autoscaleInfoProvider:()=>null});
    x.setData([{time:tiempo(F[i][0]),value:vi},{time:tiempo(F[j][0]),value:vj}]);series.push(x)};
  function calcula(){
    if(velaDib!==este||este.cerrando)return;limpia();resumen.textContent='';
    const v=vistas(),di=t=>{const q=el('div');q.textContent=t;resumen.append(q)};
    if(!v){di('Muy pocas velas a la vista para calcular líneas: aleja un poco.');pidePerfil&&pidePerfil();return}
    const [a,b]=v,A=velaAnalisis(F,a,b);
    if(on.sr){for(const z of A.zonas)nivel(z.precio,z.soporte?'#2fcf85':'#e0605a',(z.soporte?'Soporte ':'Resistencia ')+z.toques+' toques');
      di(A.zonas.length?'Soportes y resistencias: '+A.zonas.map(z=>(z.soporte?'soporte ':'resistencia ')+n2(z.precio)+' ('+z.toques+' toques)').join(' · '):'Soportes y resistencias: en lo que se ve no hay ningún precio tocado dos veces.')}
    if(on.ten){for(const t of A.tendencias)tramo(t.i,t.vi,b,t.vi+t.pendiente*(b-t.i),t.sube?'#2fcf85':'#e0605a',2);
      di(A.tendencias.length?'Tendencia: '+A.tendencias.map(t=>(t.sube?'alcista (une mínimos que suben), hoy pasa por ':'bajista (une máximos que bajan), hoy pasa por ')+n2(t.vi+t.pendiente*(b-t.i))+', '+t.toques+(t.toques<3?' toques: provisional':' toques')).join(' · '):'Tendencia: no hay una línea limpia en lo que se ve.')}
    if(on.fib&&A.fib){const {i,j,desde,hasta,niveles}=A.fib;for(const [p,precio] of niveles)tramo(i,precio,b,precio,'#c9a227',1,2),precios.push(velas.createPriceLine({price:precio,color:'#c9a227',title:'Fib '+String(p).replace('.',','),lineVisible:false,axisLabelVisible:true}));
      tramo(i,desde,j,hasta,'#7a6a2a',1,1);di('Fibonacci: del '+(hasta>desde?'mínimo ':'máximo ')+n2(desde)+' al '+(hasta>desde?'máximo ':'mínimo ')+n2(hasta)+'; niveles '+niveles.map(([p,x])=>String(p).replace('.',',')+' % = '+n2(x)).join(' · '))}
    if(on.caja&&A.caja){const c=A.caja;tramo(c.i,c.alto,b,c.alto,'#b7b7b7',1,2);tramo(c.i,c.bajo,b,c.bajo,'#b7b7b7',1,2);
      di('Rectángulo: en las últimas '+(b-c.i+1)+' velas a la vista el precio ha ido de '+n2(c.bajo)+' a '+n2(c.alto)+' ('+signo((c.alto/c.bajo-1)*100)+' de ancho).')}
    if(on.perfil&&hayVol){perfil=velaPerfil(F,a,b);if(perfil)di('Perfil de volumen: el precio con más volumen está cerca de '+n2(perfil.mn+(perfil.poc+.5)*perfil.bw)+'.')}
    di('Cálculo automático sobre lo que se ve ('+fd(F[a][0])+' a '+fd(F[b][0])+'). Describe lo que ya pasó; no predice ni recomienda.');
    pidePerfil&&pidePerfil();
  }
  for(const k in AUTO){const bt=el('button','cad-bt',AUTO[k][0]);bt.type='button';bt.classList.toggle('on',on[k]);
    bt.onclick=()=>{on[k]=!on[k];bt.classList.toggle('on',on[k]);try{localStorage.setItem('orbita-auto',JSON.stringify(on))}catch(e){}calcula()};fila.append(bt)}
  const bh=el('button','cad-bt','❓ Cómo se usa');bh.type='button';bh.onclick=()=>{const v=ayuda.style.display==='none';ayuda.style.display=v?'block':'none';bh.classList.toggle('on',v)};fila.append(bh);
  let espera=0;chart.timeScale().subscribeVisibleLogicalRangeChange(()=>{clearTimeout(espera);espera=setTimeout(calcula,250)});

  const tip=el('div');tip.style.cssText='position:absolute;display:none;z-index:5;pointer-events:none;max-width:min(320px,86%);background:#0d1424;color:#dedee1;border:1px solid #494949;border-radius:8px;padding:8px 10px;font-size:12px;line-height:1.45';
  marco.append(tip);
  chart.subscribeCrosshairMove(p=>{
    const i=p.logical==null?-1:Math.round(p.logical);
    if(!p.point||!F[i]||dib.tool()){tip.style.display='none';return}
    const [f,o,h,l,c,v]=F[i],ant=i?F[i-1][4]:o,d=(c/ant-1)*100;
    tip.textContent='';
    const linea=(t,css)=>{const q=el('div');q.textContent=t;if(css)q.style.cssText=css;tip.append(q)};
    linea(fd(f),'font-weight:600');linea('Apertura '+n2(o));linea('Máximo '+n2(h));linea('Mínimo '+n2(l));
    linea('Cierre '+n2(c)+' '+J.m+' ('+signo(d)+')','color:'+(d>=0?'#2fcf85':'#e0605a'));
    if(hayVol)linea('Volumen '+nv(v));
    for(const e of (not[f]||[]).slice(0,2))linea('● '+e.estado+': '+(e.txt.length>100?e.txt.slice(0,97)+'…':e.txt),'margin-top:4px');
    tip.style.display='block';
    let x=p.point.x+16;if(x+tip.offsetWidth>marco.clientWidth)x=p.point.x-16-tip.offsetWidth;
    tip.style.left=Math.max(0,x)+'px';tip.style.top=Math.max(0,Math.min(marco.clientHeight-tip.offsetHeight,p.point.y-tip.offsetHeight/2))+'px';
  });
  const u=F[F.length-1];info.textContent=fd(u[0])+' · cierre '+n2(u[4])+' '+J.m+' · gráfico interactivo';
  const ini=Math.max(0,F.findIndex(r=>r[0]>=T[desde][0]));
  const ajusta=()=>{if(velaDib===este)chart.timeScale().setVisibleLogicalRange({from:ini-.5,to:F.length+.5})};
  ajusta();requestAnimationFrame(()=>requestAnimationFrame(ajusta));
}

/* Reglas fijas. «Giro»: vela cuyo máximo (o mínimo) supera al de las k velas de cada lado. */
function velaAnalisis(F,a,b){
  const n=b-a+1,k=Math.max(2,Math.round(n/40)),altos=[],bajos=[];
  for(let i=a+k;i<=b-k;i++){let al=true,ba=true;for(let j=i-k;j<=i+k;j++){if(j===i)continue;if(F[j][2]>=F[i][2])al=false;if(F[j][3]<=F[i][3])ba=false}if(al)altos.push(i);if(ba)bajos.push(i)}
  /* Margen para decir que dos precios son «el mismo»: la mitad del recorrido típico de una vela */
  const rangos=F.slice(a,b+1).map(r=>r[2]-r[3]).sort((x,y)=>x-y),tol=(rangos[rangos.length>>1]||0)*.5||F[b][4]*.005,ultimo=F[b][4];
  const giros=[...altos.map(i=>F[i][2]),...bajos.map(i=>F[i][3])].sort((x,y)=>x-y),grupos=[];
  for(const p of giros){const g=grupos[grupos.length-1];if(g&&p-g[0]<=tol*1.5)g.push(p);else grupos.push([p])}
  const todas=grupos.filter(g=>g.length>=2).map(g=>{const precio=g.reduce((s,x)=>s+x,0)/g.length;return{precio,toques:g.length,soporte:precio<ultimo}}),
    cerca=(x,y)=>Math.abs(x.precio-ultimo)-Math.abs(y.precio-ultimo),
    zonas=[...todas.filter(z=>z.soporte).sort(cerca).slice(0,2),...todas.filter(z=>!z.soporte).sort(cerca).slice(0,2)];
  /* Tendencia: entre los giros, la recta con más toques (y más reciente) que ningún cierre haya atravesado hasta hoy */
  const recta=(puntos,col,sube)=>{let mejor=null;
    for(let x=0;x<puntos.length;x++)for(let y=x+1;y<puntos.length;y++){const i=puntos[x],j=puntos[y],vi=F[i][col],m=(F[j][col]-vi)/(j-i);
      if(sube?m<=0:m>=0)continue;let rota=false;for(let t=i+1;t<=b;t++){const l=vi+m*(t-i);if(sube?F[t][4]<l-tol*.5:F[t][4]>l+tol*.5){rota=true;break}}
      if(rota)continue;const toques=puntos.filter(t=>t>=i&&Math.abs(F[t][col]-(vi+m*(t-i)))<=tol).length;
      if(!mejor||toques>mejor.toques||toques===mejor.toques&&j>mejor.j)mejor={i,j,vi,pendiente:m,toques,sube}}
    return mejor};
  const tendencias=[recta(bajos,3,true),recta(altos,2,false)].filter(Boolean);
  /* Fibonacci: el mayor máximo y el menor mínimo a la vista; los niveles miden cuánto se devuelve desde el último de los dos */
  let im=a,iM=a;for(let i=a;i<=b;i++){if(F[i][3]<F[im][3])im=i;if(F[i][2]>F[iM][2])iM=i}
  let fib=null;if(im!==iM){const sube=im<iM,i=sube?im:iM,j=sube?iM:im,desde=sube?F[im][3]:F[iM][2],hasta=sube?F[iM][2]:F[im][3];
    fib={i,j,desde,hasta,niveles:[23.6,38.2,50,61.8].map(p=>[p,hasta-(hasta-desde)*p/100])}}
  const ic=Math.max(a,b-19),ult=F.slice(ic,b+1),caja={i:ic,alto:Math.max(...ult.map(r=>r[2])),bajo:Math.min(...ult.map(r=>r[3]))};
  return{zonas,tendencias,fib,caja:ic<b?caja:null};
}
/* Volumen por precio: el de cada vela se reparte a partes iguales entre las franjas que toca (aproximación) */
function velaPerfil(F,a,b){
  const t=F.slice(a,b+1),mn=Math.min(...t.map(r=>r[3])),mx=Math.max(...t.map(r=>r[2])),NB=36,bw=(mx-mn)/NB;if(!(bw>0))return null;
  const bins=new Array(NB).fill(0);
  for(const r of t){const i=Math.max(0,Math.floor((r[3]-mn)/bw)),j=Math.min(NB-1,Math.floor((r[2]-mn)/bw)),k=Math.max(1,j-i+1);for(let x=i;x<=j;x++)bins[x]+=(r[5]||0)/k}
  const m=Math.max(...bins);return m>0?{mn,bw,bins,poc:bins.indexOf(m)}:null;
}
const VELA_AYUDA=[
  ['Vela','cada vela resume un periodo. El cuerpo va de la apertura al cierre (verde si sube, rojo si baja); las mechas llegan al máximo y al mínimo.'],
  ['Mover','arrastra para desplazarte y usa la rueda o dos dedos para acercar. Es el modo para mirar.'],
  ['Tendencia','toca dos puntos. Subiendo, une mínimos cada vez más altos; bajando, máximos cada vez más bajos. Con dos puntos es una idea; hace falta un tercero para tomarla en serio.'],
  ['Horizontal','un toque marca un precio. Si el precio se frenó varias veces ahí: debajo se llama soporte y encima, resistencia. Es una zona, no un número exacto.'],
  ['Fibonacci','arrastra desde el inicio de un movimiento grande hasta su final. Marca cuánto se ha «devuelto» (23,6, 38,2, 50 y 61,8 %). Hay poca base para pensar que esos números sean especiales.'],
  ['Rectángulo','arrastra para encerrar un tramo en el que el precio va y viene entre un techo y un suelo (rango).'],
  ['Medir','arrastra entre dos puntos: dice cuánto cambió el precio, en porcentaje, y en cuánto tiempo.'],
  ['Borrar','toca un dibujo para elegirlo y pulsa «Borrar elegido», o «Borrar todo». Las líneas automáticas se quitan con su botón.'],
  ['Perfil de volumen','barras a la derecha: cuánto se negoció a cada precio. La más larga es el precio con más actividad.'],
  ['Aviso','todo esto ordena lo que ya pasó. No sabe lo que viene y no es una señal de compra ni de venta.']];
