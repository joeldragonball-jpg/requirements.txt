"""Une el estilo Mezcla (Hoy y Mercados) a la carcasa de la Órbita. Lo llama explorador._html solo con ORBITA_MEZCLA=1."""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
lee = lambda n: (AQUI / n).read_text(encoding="utf-8")


def _script(texto):
    return texto.replace("</", "<\\/").replace("<!--", "<\\!--")


def _cambia(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise RuntimeError(f"Mezcla: no encuentro el punto de unión {viejo!r}")
    return texto.replace(viejo, nuevo)


def pagina():
    fotos = AQUI.parents[1] / "docs" / "orbita" / "img" / "n" / "indice.json"
    fotos = fotos.read_text(encoding="utf-8") if fotos.exists() else "[]"
    temas = AQUI.parents[1] / "docs" / "orbita" / "img" / "tema.json"
    temas = json.loads(temas.read_text(encoding="utf-8")) if temas.exists() else {}
    temas = json.dumps({k: [[x["f"], ", ".join(y for y in (x.get("a"), x.get("l")) if y)] for x in v.get("fotos", [])] for k, v in temas.items()})
    vistas = (AQUI.parent / "vistas.html").read_text(encoding="utf-8")
    meta = vistas.split('<script id="metadatos-orbita">', 1)[1].split("</script>", 1)[0]
    js = "\n".join([meta, *(lee(n) for n in ("base.js", "fotos.js", "graficos.js", "pantallas.js"))])
    return ('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>'
            + lee("estilo.css") + '</style></head><body class="m"><div id="app"></div><script id="textos" type="application/json">'
            + _script(json.dumps(json.loads(lee("textos.json")), ensure_ascii=False)) + '</script><script id="fotos" type="application/json">'
            + _script(json.dumps(json.loads(fotos), ensure_ascii=False)) + '</script><script id="temas" type="application/json">' + temas + "</script><script>" + js + "</script></body></html>")


def montar(plantilla, vistas):
    """plantilla: mapa.html; vistas: texto de vistas.html. Devuelve las dos con el estilo nuevo."""
    plantilla = _cambia(plantilla, "</style></head>", lee("carcasa.css") + "</style></head>")
    plantilla = _cambia(plantilla, "let v0 = 'resumen';", lee("carcasa.js") + "\nlet v0 = 'resumen';")
    html = _script(json.dumps(pagina(), ensure_ascii=False))
    plantilla = _cambia(plantilla, '<script id="vistasHtml"', '<script id="mezclaHtml" type="application/json">' + html + '</script>\n<script id="vistasHtml"')
    vistas = adaptar(vistas)
    vistas = vistas.replace("</head>", "<style>" + lee("vistas.css") + "</style></head>", 1)
    vistas = _cambia(vistas, "</body>", "<script>" + lee("legibilidad.js") + "</script></body>")
    return plantilla, vistas

def adaptar(v):
    def cambia(a,b):
        nonlocal v
        v=_cambia(v,a,b)
    cambia("  act(CAD_SUB.some(x=>x[0]===cadSub)?cadSub:'res')}", """  Object.values(sub).forEach(panel=>{
    [...panel.children].forEach((bloque,i)=>{
      const titulo=bloque.querySelector('h2,h3')?.textContent.trim()||bloque.getAttribute('aria-label')||'Resumen de la sección';
      const detalle=el('details','mzCadBloque'),cabecera=el('summary',null,titulo);
      detalle.open=true;bloque.before(detalle);detalle.append(cabecera,bloque)
    })
  });
  act(CAD_SUB.some(x=>x[0]===cadSub)?cadSub:'res')}""")
    cambia("n.append(cab,vb,pie);","""n.append(tn);const cu=n.querySelector(':scope>.mzCuerpo');if(cu)n.append(cu);n.append(cab,pie);
      if(bn){bn.classList.add('mzFoto');n.append(bn)}
      const fuente=typeof m.fuente==='string'&&m.fuente.trim();
      if(fuente){
        if(fuente!==m.actor)pie.prepend(document.createTextNode('Fuente '+fuente+' · '));
        else pie.prepend(document.createTextNode('Fuente '));
      }else{
        let origen='Fuente sin indicar';
        try{const u=new URL(m.url);if(/^https?:$/.test(u.protocol))origen='Fuente '+u.hostname.replace(/^www[.]/,'')}catch{}
        pie.prepend(document.createTextNode(origen+' · '));
      }
      if(/^https?:[/][/]/i.test(vf.tit||'')){const a=el('a',null,'Documento de comprobación');a.href=vf.tit;a.target='_blank';a.rel='noopener noreferrer';vb.append(a)}
      n.append(vb);""")
    cambia("s.append(c,ar);","""const tabs=el('div','mzTabs'),paneles=[...cols.children,ar],nombres=['Hoy y ayer','2 a 7 días','8 a 30 días','Archivo completo'];
    const planes=c.querySelector(':scope > details');if(planes){paneles.push(planes);nombres.push('Próximas')}
    const mostrar=j=>{paneles.forEach((p,i)=>{p.hidden=i!==j;tabs.children[i].setAttribute('aria-pressed',String(i===j))});cols.hidden=j>=3};
    paneles.forEach((p,i)=>{let b=el('button',null,nombres[i]+(i<3?' · '+g[['n24','n7','n30'][i]].length:''));b.onclick=()=>mostrar(i);tabs.append(b)});
    c.querySelector('h2').textContent='Noticias y hechos';
    cols.style.gridTemplateColumns='1fr';for(const col of cols.children)col.querySelector('h3').hidden=true;
    c.insertBefore(tabs,cols);s.append(c,ar);mostrar(Math.max(0,[g.n24,g.n7,g.n30,[1]].findIndex(x=>x.length)));""")
    cambia("hechos y noticias en las últimas 24 horas y ","hechos y noticias entre hoy y ayer y ")
    cambia("en la última semana. Lo que más se repite: ","desde hace siete días. Lo que más se repite: ")
    cambia("Los datos fechados con su fuente van en columnas por antigüedad; lo anterior a 30 días pasa al archivo.","El archivo reúne todos los hechos pasados.")
    cambia("ctl.append(dcp);","ctl.insertBefore(q,sr);ctl.append(dcp);q.setAttribute('aria-label','Buscar en los hechos');")
    cambia("n.onclick=()=>{selMov=mv;pTiempo()};eje.append(n)", """n.onclick=()=>{selMov=mv;pTiempo()};n.setAttribute('role','button');n.tabIndex=0;n.setAttribute('aria-label',n.title);n.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();n.click()}};eje.append(n)""")
    cambia("g.append(izq,lado);c.append(g);s.append(c);","""if(selMov){const volver=el('button',null,'Volver a los hechos');volver.onclick=()=>{selMov=null;pTiempo()};lado.prepend(volver)}
    izq.prepend(el('h2',null,tot+' movimientos en '+(D.capas.length-capasOff.size)+' capas'));
    g.append(izq,lado);c.append(g);s.append(c);""")
    # Si el titular empieza por un país ("China vota..."), manda la foto del país y no la del tema genérico.
    cambia("if(soloEnt)return best;","if(soloEnt)return best;if(!best||/^tema:/.test(best)||bi>3)for(const [rx,sl] of TEMAS_RX){const m=PAISES_T.has(sl)&&(!Object.keys(LOCT).length||((LOCT[sl]||{}).fotos||[]).length)&&rx.exec(t);if(m&&m.index<=3)return'tema:'+sl}")
    # Mantener toda la informaci?n accesible con p?ginas m?s cortas.
    cambia("const VPG=innerWidth<=820?10:40", "const VPG=10")
    cambia("const tanda=innerWidth<700?8:20,ocultas=", "const tanda=8,ocultas=")
    cambia("let pag=24,cur=[]", "let pag=8,cur=[]")
    cambia("pag=24;pintaA()", "pag=8;pintaA()")
    cambia("pag+=24", "pag+=8")
    cambia("Ver 24 m\u00e1s (quedan ", "Ver 8 m\u00e1s (quedan ")
    cambia("function pDeuda(){", """function mzIndice(s){
      const ix=el('div','mzIndice'),sel=el('select');sel.setAttribute('aria-label','Índice de secciones');
      sel.append(new Option('Ir a un apartado…',''));
      const nodos=[...s.querySelectorAll('h2,h3,summary')].filter(n=>n.textContent.trim().length>12&&!/cómo se lee|ver completo/i.test(n.textContent));
      nodos.forEach((n,i)=>sel.append(new Option(n.textContent.trim().slice(0,100),i)));
      sel.onchange=()=>{if(sel.value==='')return;const n=nodos[+sel.value];for(let p=n;p&&p!==s;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;n.scrollIntoView({block:'center'});sel.value=''};
      ix.append(el('b',null,'Índice · '+nodos.length),sel);s.prepend(ix)
    }
    function pDeuda(){""")
    cambia("try{pPaneles('v-deuda')}","try{pPaneles('v-deuda');mzIndice($('v-deuda'))}")
    cambia("s.append(sub,c,r);ve(0)","""const maxi=el('button',null,'Ampliar rutas');
    maxi.onclick=()=>{ve(1);const full=!window.mzMax;window.mzMax=full;s.classList.toggle('mzFull',full);const box=window.frameElement?.parentElement;if(box)box.classList.toggle('mzBox',full);maxi.textContent=full?'Salir de pantalla completa':'Ampliar rutas';if(full)s.scrollTop=0};
    sub.append(maxi);s.append(sub,c,r);ve(window.mzMax?1:0);if(window.mzMax){s.classList.add('mzFull');maxi.textContent='Salir de pantalla completa'}""")
    cambia("const tarj=filas.map(f=>{", """const mapa=el('div','mzRuta');
    mapa.append(el('b',null,x.nombre),el('span',null,'→'),el('strong',null,filas.length+' vías analizadas'),el('span',null,'→'),el('b',null,y.nombre));out.append(mapa);
    const tarj=filas.map(f=>{""")
    cambia("const tarjeta=r=>{const n=dias(r.hito),nc=dias(r.comprobado);","""const linea=el('div','mzHitos'),destinos=new Map();
    for(const r of g1){const bot=el('button');bot.append(el('strong',null,FM(r.hito)),el('span',null,r.red),el('small',null,r.titulo));bot.onclick=()=>{const f=destinos.get(r);if(f){f.scrollIntoView({block:'center'});f.focus({preventScroll:true})}};linea.append(bot)}
    if(g1.length)c.append(linea);
    const tarjeta=r=>{const n=dias(r.hito),nc=dias(r.comprobado);""")
    cambia("if(r.ambito)iz.append(el('small','nota-v',r.ambito));k.append(iz);","if(r.ambito)iz.append(el('small','nota-v',r.ambito));k.append(iz);k.tabIndex=-1;k.classList.add('mzHito');destinos.set(r,k);")
    cambia("if(!s.children.length)s.append(el('p','nota-v','vacío: sin leyes cargadas para este filtro.'))","""if(!s.children.length)s.append(el('p','nota-v','Sin leyes cargadas para este filtro.'));
    const grupos=[...s.children];if(grupos.length>1){
      const barra=el('div','mzTabs');
      const ver=i=>grupos.forEach((g,j)=>{g.hidden=i!==j;barra.children[j].setAttribute('aria-pressed',String(i===j))});
      grupos.forEach((g,i)=>{const t=g.querySelector('h2')?.textContent||'Apartado '+(i+1),b=el('button',null,t.split(/[:(]/)[0].trim());b.title=t;b.onclick=()=>ver(i);barra.append(b)});
      s.prepend(barra);ver(0)
    }""")
    cambia("const orgs=G.organismos||[];","""const orgs=G.organismos||[],vT=el('div','mzTratados');
    const candidatos=[...(G.proximas||[]),...((CUM&&CUM.proximas)||[])].filter(x=>x.fecha&&/tratado|acuerdo|tregua|convenio|pacto/i.test((x.titulo||x.que||'')+' '+(x.detalle||x.estado||''))&&/venc|expir|caduc|prórroga|prorrog|fin de|revisi/i.test(JSON.stringify(x))).sort((a,b)=>a.fecha.localeCompare(b.fecha));
    vT.append(el('h3',null,'Tratados y acuerdos · plazos por contrastar'),el('p','nota-v','La fecha puede corresponder a una revisión, una reunión o un vencimiento. Confirmar en el texto vigente.'));
    if(!candidatos.length)vT.append(el('p',null,'Sin plazos identificados en las dos agendas.'));
    for(const x of candidatos){const art=el('article','item');art.append(el('b',null,x.fecha+' · '+(x.titulo||x.que||'')),el('p',null,x.detalle||x.estado||''));const u=x.url||x.fuente;if(typeof u==='string'&&/^https?:[/][/]/.test(u))art.append(lk('Fuente del registro',u));else art.append(el('small',null,'Sin enlace directo · [VERIFICAR]'));vT.append(art)}""")
    cambia("vO.style.display=m==='o'?'':'none';","vO.style.display=m==='o'?'':'none';vT.style.display=m==='t'?'':'none';")
    cambia("['o','Organismos ('+orgs.length+')']","['o','Organismos ('+orgs.length+')'],['t','Tratados y plazos']")
    cambia("c.append(modo,vF,vO)","c.append(modo,vF,vO,vT)")
    cambia("const bf=bannerEntidad(f.nombre+' '+(f.estado||''),120);if(bf)host.append(bf);","""const rostros=el('div','mzCaras');host.append(rostros);
    LOCP.then(()=>{const texto=[f.estado,...(f.hechos||[]).map(h=>h.texto)].join(' '),vistos=new Set();
    for(const [alias,n] of [['Zelenski','Volodímir Zelenski'],['Putin','Vladimir Putin'],['Donald Trump','Donald Trump'],['Guterres','António Guterres']]){
      if(!texto.includes(alias)||!locImg(n))continue;vistos.add(n);const t=el('span');t.append(cara(n,48),document.createTextNode(n));rostros.append(t)}
    for(const p of (D.paises_fichas?.paises||[]))for(const cargo of [p.jefe_estado,p.jefe_gobierno]){
      if(typeof cargo!=='string')continue;const n=cargo.split(' (')[0].trim();
      if(n.length<6||!texto.includes(n)||vistos.has(n)||!locImg(n))continue;
      vistos.add(n);const t=el('span');t.append(cara(n,48),document.createTextNode(n));rostros.append(t)
    }});""")
    cambia("S0.appendChild(sel);","sel.className='mzGrupos';S0.appendChild(sel);")
    cambia("hh.append(cara(o.nombre.replace(", """const logo=({'OTAN':'NATO','FMI':'Fondo Monetario Internacional','BIS':'Banco de Pagos Internacionales'})[o.nombre.split(' ')[0]];hh.append(cara(logo||o.nombre.replace(""")
    cambia("s.append(c);pinta()}\n/* 24-nov · Cumbres","s.prepend(c);pinta()}\n/* 24-nov · Cumbres")
    cambia("""if(origen.url){const a=el('a',null,'abrir');a.href=origen.url;a.target='_blank';a.rel='noopener noreferrer';pie.append(' · ',a)}""","""{const directo=u=>{try{const x=new URL(u);return ['http:','https:'].includes(x.protocol)&&x.pathname!=='/'&&!/(^|[.])google[.][a-z]+$/.test(x.hostname)&&!x.pathname.startsWith('/search')&&!x.pathname.startsWith('/@')}catch{return false}};
    const u=v.fuente?.url,vid=v.video?.url;
    const aviso=el('span','mzFalta','Falta comprobar el enlace directo');
    if(directo(u)||directo(vid)){const a=el('a','mzOrigen',directo(u)?(v.fuente.n||'Fuente citada'):'Vídeo citado');a.href=directo(u)?u:vid;a.target='_blank';a.rel='noopener noreferrer';pie.append(' · ',a);if(!directo(u))pie.append(' · ',aviso)}
    else pie.append(' · ',aviso)}""")
    cambia("Lo que hace distinta esta página de un agregador de titulares.","Comprueba quién lo dijo, en qué fecha y qué documento lo respalda.")
    cambia("s.append(c)}\n/* ---------- Portada «Hoy»","""const tabs=el('div','mzTabs'),partes=[...c.querySelectorAll(':scope>div')];
    const mostrar=i=>{partes.forEach((p,j)=>p.hidden=(i===0?j===4:j!==4));[...tabs.children].forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)))};
    ['Guía de lectura','Correcciones'].forEach((t,i)=>{const b=el('button',null,t);b.onclick=()=>mostrar(i);tabs.append(b)});
    if(partes.length>=5){partes[4].append(el('p','nota-v','La fecha de revisión está en cada ficha. Consulta la comprobación asociada en Noticias o en Voces.' ));for(const id of ['noticias','voces']){const b=el('button',null,id==='noticias'?'Ver noticias':'Ver voces');b.onclick=()=>saltar(id);partes[4].append(b)}c.insertBefore(tabs,partes[0]);mostrar(0)}
    s.append(c)}\n/* ---------- Portada «Hoy»""")
    cambia("function verVelas(sym){", """window.abrirGrafico=sym=>{
      const s=velaSim(sym)||((D.velas?.simbolos||{})[sym]?sym:null);
      if(!s)return false;velaDibuja=true;verVelas(s);return true
    };
    function verVelas(sym){""")
    cambia("velaDibujo(host,T,desde,serie,sym,J,not,info);","""velaDibujo(host,T,desde,serie,sym,J,not,info);
      if(herr&&velaDib){
        const scale=velaDib.chart.timeScale();
        const ajusta=f=>{const r=scale.getVisibleLogicalRange();if(!r)return;
          const n=Math.max(5,Math.min(T.length+1,(r.to-r.from)*f)),end=Math.min(T.length+.5,Math.max(n-.5,(r.to+r.from+n)/2));
          scale.setVisibleLogicalRange({from:end-n,to:end})};
        const zoom=el('div','mzZoom');
        for(const [txt,aria,fn] of [['−','Alejar',()=>ajusta(1.45)],['+','Acercar',()=>ajusta(.7)],['1:1','Restablecer periodo',()=>scale.setVisibleLogicalRange({from:desde-.5,to:T.length+.5})]]){
          const b=el('button',null,txt);b.title=aria;b.setAttribute('aria-label',aria);b.onclick=fn;zoom.append(b)
        }
        host.querySelectorAll('.mzZoom').forEach(b=>b.remove());host.append(zoom)
      }""")
    cambia("let ak=ORD[0];const bar=", "let ak=ORD.includes(window.indiceInicial)?window.indiceInicial:ORD[0];const bar=")
    cambia("tb.append(el('p','nota-v','Mapa del índice:", """const ctrl=el('div','mzControles');
      const expand=el('button',null,'Ampliar mapa'),menos=el('button',null,'−'),mas=el('button',null,'+'),reset=el('button',null,'Ajustar');
      let z=1;const escala=f=>{z=Math.min(3,Math.max(.7,f));mp.style.zoom=z};
      menos.onclick=()=>escala(z/1.2);mas.onclick=()=>escala(z*1.2);reset.onclick=()=>escala(1);
      const full=()=>{const activo=top.classList.toggle('mzMapaGrande');expand.textContent=activo?'Reducir mapa':'Ampliar mapa'};
      expand.onclick=full;expand.textContent=top.classList.contains('mzMapaGrande')?'Reducir mapa':'Ampliar mapa';
      ctrl.append(expand,menos,mas,reset);tb.append(ctrl);
      tb.append(el('p','nota-v','Mapa del índice:""")
    cambia("k.onclick=()=>{abre(r.t)};mp.append(k);","k.tabIndex=0;k.setAttribute('role','button');k.onclick=()=>{velaDibuja=true;abre(r.t)};k.onkeydown=e=>{if(e.key==='Enter')k.click()};mp.append(k);")
    cambia("function pEmpresas(){","""window.abrirEmpresas=async fondo=>{window.indiceInicial=fondo;await pedir(['composicion']);ir('empresas');const top=document.querySelector('#v-empresas .mapa-i')?.closest('.caja');if(top){top.classList.add('mzMapaGrande');top.querySelector('.mzControles button').textContent='Reducir mapa'}};
    function pEmpresas(){""")
    cambia("const scrollX=n=>{const d=el('div');", """const scrollX=n=>{const d=el('div','mzTabla');""")
    cambia("const izq=el('div');izq.style.overflow='auto';", """const izq=el('div','mzTabla');izq.style.overflow='auto';""")
    for titulo, claro in (
        ("Protocolos RWA en DeFi", "Activos del mundo real en finanzas descentralizadas"),
        ("Cartera de seguimiento (ETF y valores)", "Cartera de seguimiento (fondos cotizados y valores)"),
        ("CBDC dentro de blockchains: qué existe y quién puede pagar o recibir",
         "Monedas digitales de bancos centrales en redes: quién puede pagar o recibir"),
        ("Deuda pública sobre el PIB (FMI)", "Deuda pública sobre el producto interior bruto (Fondo Monetario Internacional)"),
        ("Economía de España: IPC, PIB, paro, vivienda y costes laborales",
         "Economía de España: precios al consumo, producto interior bruto, paro, vivienda y costes laborales"),
        ("Radar UE · registro provisional MiCA (ESMA): quién está autorizado",
         "Registro provisional de criptoactivos en la Unión Europea: quién está autorizado"),
    ):
        v = v.replace(titulo, claro)
    cambia("let velaRango='Ayer y hoy';","let velaRango='3M';")
    cambia("else{serie='d';F=(J.d||[]).slice(-66);aviso=", "else{serie='d';if(selR)selR.value='3M';F=(J.d||[]).slice(-66);aviso=")
    cambia("if(!F.length){info.textContent='Sin velas para este periodo.';return}", "if(!F.length){info.style.display='';info.textContent='Sin velas para este periodo.';return}")
    cambia("const ctrl=el('div','mzControles');", """const pesos=L.map(r=>Math.max(0,Number(r.pes)||0)),total=pesos.reduce((a,b)=>a+b,0);
      if(total>0&&pesos.every(n=>n>0)){
        mp.classList.add('mzMosaico');
        const divide=(items,x,y,w,h)=>{
          if(items.length===1){const cell=mp.children[items[0]];Object.assign(cell.style,{position:'absolute',left:x+'%',top:y+'%',width:w+'%',height:h+'%',minWidth:'0',minHeight:'0'});return}
          const sum=items.reduce((a,i)=>a+pesos[i],0);let n=1,prim=pesos[items[0]];
          while(n<items.length-1&&Math.abs(prim+pesos[items[n]]-sum/2)<Math.abs(prim-sum/2)){prim+=pesos[items[n++]]}
          const ratio=prim/sum,a=items.slice(0,n),b=items.slice(n);
          if(w*2>=h){divide(a,x,y,w*ratio,h);divide(b,x+w*ratio,y,w*(1-ratio),h)}
          else{divide(a,x,y,w,h*ratio);divide(b,x,y+h*ratio,w,h*(1-ratio))}
        };divide(L.map((_,i)=>i),0,0,100,100)
      }
      const ctrl=el('div','mzControles');""")
    v=v.replace("x.setDate(x.getDate()-Number(rango));ini=x","x.setDate(x.getDate()-Number(rango));x.setHours(0,0,0,0);ini=x")
    return v
