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

  function revisar(){
    pendiente=0;
    const zona=document.querySelector('.vista.on');
    if(!zona)return;
    zona.querySelectorAll('details:not([data-mz-abierto])').forEach(d=>{
      const titulo=d.querySelector(':scope>summary')?.textContent.trim()||'';
      d.dataset.mzAbierto='1';
      /* los apéndices muy largos se quedan plegados (30-dic) */
      if(!d.matches('.voz-mas,.msec-nota,#v-paises details.cerrado-por-defecto,#v-cumbres details.mas')&&!soloControles.test(titulo)){
        d.dataset.auto='1';d.open=true;
      }
    });
    const nodos=document.createTreeWalker(zona,NodeFilter.SHOW_TEXT);
    while(nodos.nextNode()){
      const n=nodos.currentNode,e=n.parentElement;
      if(e?.closest(ficha)&&!e.closest('a,script,style,svg')&&/undefined/i.test(n.nodeValue))fuenteSinDato(n);
    }
  }
  const programar=()=>{if(!pendiente)pendiente=requestAnimationFrame(revisar)};
  new MutationObserver(programar).observe(document.body,{childList:true,subtree:true});
  programar();
})();
