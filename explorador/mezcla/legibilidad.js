/* Mejora progresiva de las vistas antiguas, sin alterar sus datos. */
(()=>{
  const soloControles=/^(Cómo se lee|En qué se basa|Créditos de las imágenes|Más filtros|Capas visibles)/i;
  const ficha='.nota-v,.pie,.dato-meta,.vz-pie,.voz-fechas,.ap-pie,td';
  let pendiente=0;

  function fuenteSinDato(n){
    const texto=n.nodeValue;
    if(/^\s*(?:(?:Fuente|Origen)\s*:?\s*)?undefined\s*$/i.test(texto)){
      n.nodeValue=/fuente|origen/i.test(texto)?'Fuente sin indicar':'—';
    }else if(/\b(?:Fuente|Origen)\s*:?\s+undefined\b/i.test(texto)){
      n.nodeValue=texto.replace(/\b(Fuente|Origen)\s*:?\s+undefined\b/gi,'$1 sin indicar');
    }
  }

  const raices=new Set();
  function revisar(){
    pendiente=0;
    const zona=document.querySelector('.vista.on');
    if(!zona){raices.clear();return}
    for(const raiz of raices){
      if(!raiz.isConnected||!(raiz===zona||zona.contains(raiz)))continue;
      const detalles=[];
      if(raiz.nodeType===Node.ELEMENT_NODE){
        if(raiz.matches('details:not([data-mz-abierto])'))detalles.push(raiz);
        detalles.push(...raiz.querySelectorAll('details:not([data-mz-abierto])'));
      }
      detalles.forEach(d=>{
        const titulo=d.querySelector(':scope>summary')?.textContent.trim()||'';
        d.dataset.mzAbierto='1';
        if(!d.matches('.voz-mas,.msec-nota,#v-paises details.cerrado-por-defecto,#v-cumbres details.mas')&&!soloControles.test(titulo)){
          d.dataset.auto='1';d.open=true;
        }
      });
      const tratar=n=>{const e=n.parentElement;if(e?.closest(ficha)&&!e.closest('a,script,style,svg')&&/undefined/i.test(n.nodeValue))fuenteSinDato(n)};
      if(raiz.nodeType===Node.TEXT_NODE)tratar(raiz);
      else{const nodos=document.createTreeWalker(raiz,NodeFilter.SHOW_TEXT);while(nodos.nextNode())tratar(nodos.currentNode)}
    }
    raices.clear();
  }
  const programar=n=>{if(n)raices.add(n);if(!pendiente)pendiente=requestAnimationFrame(revisar)};
  new MutationObserver(cambios=>{for(const c of cambios){if(c.type==='attributes'){if(c.target.matches('.vista.on'))programar(c.target)}else c.addedNodes.forEach(programar)}}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});
  programar(document.querySelector('.vista.on'));
})();
