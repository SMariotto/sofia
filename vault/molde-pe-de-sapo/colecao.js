/* ---------- coleção: galeria de modelos prontos ----------
   Injetado pelo build.py dentro do IIFE principal, logo antes da inicialização.
   Usa state, normalize, defaultDesign, garment, esc, hexOk, $, clone, curId, newId,
   markDirty, histReset, syncUI, renderAll, flush, armDel e histTimer do editor.
   "Usar este modelo" sempre cria um modelo NOVO (nunca altera nem exclui os existentes). */
(function(){
var COLECAO=/*__COLECAO_JSON__*/[];
if(!Array.isArray(COLECAO)||!COLECAO.length)return;

var TIPOS=[['','Todos'],['casa','Casa'],['fora','Fora'],['terceira','Terceira'],['goleiro','Goleiro'],['especial','Especial'],['treino','Treino'],['retro','Retrô']];
var ORIGENS=[['','Todas'],['inspirado','Inspirado'],['original','Original']];
var REQ_LBL={tonal:'textura tom sobre tom',numeros:'placa e contorno do número',golas:'golas novas',frisos:'frisos de contraste',selo:'selo da barra e frase na nuca',
  faixaPeito:'estilos da faixa do peito',chevron:'V no peito',quartos:'quartos',faixaCentral:'faixa central',fitaManga:'fita da manga',raglan:'manga raglan',
  painelLateral:'painéis laterais',filetes:'filetes das listras',desvanecer:'desenho que desvanece'};
function lblOf(list,k){for(var i=0;i<list.length;i++)if(list[i][0]===k)return list[i][1];return k||'';}

/* suporte a recursos novos: o editor suporta quando defaultDesign() já tem o campo (e o ENUMS aceita o valor) */
function isObj(x){return !!x&&typeof x==='object'&&!Array.isArray(x);}
function enumHas(p,v){try{return typeof ENUMS==='object'&&ENUMS[p]?ENUMS[p].indexOf(v)>=0:false;}catch(e){return false;}}
var DD=null;try{DD=defaultDesign();}catch(e){DD={c:{},back:{},frontNum:{}};}
var CHECK={
  tonal:function(d){return isObj(d.tonal)&&'tonal' in d.c;},
  numeros:function(d){return isObj(d.back)&&'style' in d.back&&isObj(d.back.plate);},
  golas:function(d){return 'collar2' in d.c&&enumHas('collarType','transpassada');},
  frisos:function(d){return isObj(d.trim)&&'trim' in d.c;},
  selo:function(d){return isObj(d.badge)&&isObj(d.neck);},
  faixaPeito:function(d){return 'bandStyle' in d;},
  chevron:function(d){return isObj(d.chev)&&enumHas('pattern','chevron');},
  quartos:function(d){return isObj(d.quartos)&&enumHas('pattern','quartos');},
  faixaCentral:function(d){return isObj(d.central)&&enumHas('pattern','central');},
  fitaManga:function(d){return isObj(d.sleeveTrim);},
  raglan:function(d){return 'sleeveCut' in d;},
  painelLateral:function(d){return isObj(d.sidePanel);},
  filetes:function(d){return isObj(d.pin);},
  desvanecer:function(d){return isObj(d.fade);}
};
var SUP={};
Object.keys(CHECK).forEach(function(k){try{SUP[k]=!!CHECK[k](DD);}catch(e){SUP[k]=false;}});
function missing(m){return (Array.isArray(m.requer)?m.requer:[]).filter(function(r){return !SUP[r];});}

/* estado normalizado e SVGs em cache, por modelo */
var normC={},thumbC={},bigC={};
function normOf(i){if(!normC[i]){try{normC[i]=normalize(clone(COLECAO[i].state||{}));}catch(e){normC[i]=defaultDesign();}}return normC[i];}
/* escudo: o data URI (base64) vira um blob URL único, criado uma vez; o SVG gerado só troca o href */
var crestBlob=null;
function crestUrl(){
  if(crestBlob!==null)return crestBlob;
  crestBlob='';
  try{
    var mm=/^data:([^;,]+);base64,(.+)$/.exec(CREST);
    if(mm&&window.URL&&URL.createObjectURL&&window.Blob){
      var bin=atob(mm[2]),u8=new Uint8Array(bin.length);for(var j=0;j<bin.length;j++)u8[j]=bin.charCodeAt(j);
      crestBlob=URL.createObjectURL(new Blob([u8],{type:mm[1]}));
    }
  }catch(e){crestBlob='';}
  return crestBlob;
}
function lean(svg){
  try{var u=crestUrl();if(u&&typeof CREST==='string'&&CREST.length>64&&svg.indexOf(CREST)>=0)return svg.split(CREST).join(u);}catch(e){}
  return svg;
}
function thumbOf(i){
  if(thumbC[i]==null){try{thumbC[i]=lean('<svg viewBox="0 0 500 560" aria-hidden="true" focusable="false">'+garment(normOf(i),'front','c'+i,{shadow:false,lite:true})+'</svg>');}catch(e){thumbC[i]='';}}
  return thumbC[i];
}
/* prévia do detalhe: com "manter", usa o nome e o número do modelo atual do usuário */
function previewState(i,keep){
  var s=normOf(i);if(!keep||!hasMine())return s;
  var c=clone(s);c.back.name=state.back.name;c.back.num=state.back.num;
  try{return normalize(c);}catch(e){return c;}
}
function bigOf(i,side,keep){
  var s=previewState(i,keep),k=i+side+(s===normOf(i)?'':'|'+s.back.name+'|'+s.back.num);
  if(bigC[k]==null){try{bigC[k]=lean('<svg viewBox="0 0 500 560" role="img" aria-label="'+esc((COLECAO[i].nome||'Modelo')+(side==='front'?', frente':', costas'))+'">'+garment(s,side,'cx'+side[0],{shadow:false})+'</svg>');}catch(e){bigC[k]='';}}
  return bigC[k];
}
/* nome sem repetir: "Nome", "Nome (2)", "Nome (3)"… conforme a lista de modelos */
function uniqueName(base){
  base=String(base||'Modelo').slice(0,40);
  var used={};
  try{Object.keys(designs).forEach(function(id){
    try{if(typeof deleted==='object'&&deleted&&deleted[id])return;}catch(e){}
    var d=designs[id];if(!d)return;
    used[String(d.name||'')]=1;if(d.state&&d.state.name)used[String(d.state.name)]=1;
  });}catch(e){}
  if(!used[base])return base;
  var root0=base.replace(/ \((\d+)\)$/,'');
  for(var n=2;n<1000;n++){var suf=' ('+n+')',cand=root0.slice(0,40-suf.length)+suf;if(!used[cand])return cand;}
  return base;
}
function firstSentence(t){t=String(t||'');var m=t.match(/^.*?[.!?](\s|$)/);var s=(m?m[0]:t).trim();return s.length>130?s.slice(0,127).replace(/\s+\S*$/,'')+'…':s;}

/* ---------- estilos ---------- */
var css=''
+'.colx{position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;padding:24px}'
+'.colx[hidden]{display:none}'
+'.colx-back{position:absolute;inset:0;background:rgba(6,8,7,.72)}'
+'.colx-dlg{position:relative;display:flex;flex-direction:column;width:min(1120px,100%);height:min(880px,100%);background:var(--panel);color:var(--text);border:1px solid var(--line);border-radius:10px;box-shadow:0 24px 60px rgba(0,0,0,.55);overflow:hidden;font-family:var(--body)}'
+'.colx-hd{flex:none;display:flex;align-items:center;gap:12px;padding:12px 16px;border-bottom:1px solid var(--line);background:#0c0d0d}'
+'.colx-hd h2{margin:0;font-family:var(--mono);font-size:12px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--cream)}'
+'.colx-count{font-family:var(--mono);font-size:11px;color:var(--muted);letter-spacing:.04em}'
+'.colx-hd .sp{flex:1}'
+'.colx-x{width:34px;height:34px;border:1px solid var(--line);border-radius:5px;background:var(--panel-2);color:var(--text);cursor:pointer;font-size:20px;line-height:1}'
+'.colx-x:hover,.colx-bk:hover{border-color:#4a5052}'
+'.colx-body{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain}'
+'.colx-filters{position:sticky;top:0;z-index:2;display:flex;flex-direction:column;gap:8px;padding:12px 16px;background:var(--panel);border-bottom:1px solid var(--line)}'
+'.colx-fg{display:flex;flex-wrap:wrap;gap:5px;align-items:center}'
+'.colx-fg .k{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);min-width:52px}'
+'.colx-chip{padding:5px 11px;border:1px solid var(--line);border-radius:999px;background:var(--panel-2);color:var(--text);cursor:pointer;font-size:13px}'
+'.colx-chip:hover{border-color:#4a5052}'
+'.colx-chip[aria-pressed="true"]{background:var(--green);border-color:var(--green-2);color:var(--cream)}'
+'.colx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px;padding:14px 16px 20px}'
+'.colx-card{display:flex;flex-direction:column;gap:6px;width:100%;text-align:left;padding:8px;border:1px solid var(--line);border-radius:8px;background:var(--panel-2);color:var(--text);cursor:pointer}'
+'.colx-card:hover{border-color:var(--gold)}'
+'.colx-card[hidden]{display:none}'
+'.colx-th{position:relative;aspect-ratio:500/560;background:var(--paper,#ece9e4);border-radius:5px;overflow:hidden}'
+'.colx-th svg{display:block;width:100%;height:100%}'
+'.colx-th:empty::after{content:"";position:absolute;inset:18% 22%;border-radius:8px;background:rgba(0,0,0,.06)}'
+'.colx-nm{font-weight:600;font-size:15px;line-height:1.2}'
+'.colx-meta{display:flex;flex-wrap:wrap;gap:4px;align-items:center;font-family:var(--mono);font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}'
+'.colx-tag{padding:1px 6px;border:1px solid var(--line);border-radius:3px}'
+'.colx-tag.o{color:var(--cream);border-color:#3e4a3a}'
+'.colx-tag.ap{color:#1a1500;background:var(--gold);border-color:var(--gold)}'
+'.colx-st{margin:0;font-size:12.5px;color:var(--muted);line-height:1.35;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'
+'.colx-empty{padding:30px 16px;text-align:center;color:var(--muted)}'
+'.colx-det{padding:14px 16px 22px}'
+'.colx-bk{padding:6px 11px;border:1px solid var(--line);border-radius:5px;background:var(--panel-2);color:var(--text);cursor:pointer;font-size:13px}'
+'.colx-dw{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(280px,1fr);gap:18px;margin-top:12px;align-items:start}'
+'.colx-pair{display:grid;grid-template-columns:1fr 1fr;gap:10px}'
+'.colx-pair figure{margin:0;background:var(--paper,#ece9e4);border-radius:8px;padding:8px}'
+'.colx-pair figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.08em;color:#6c6962;margin-bottom:2px}'
+'.colx-pair svg{display:block;width:100%;height:auto}'
+'.colx-info h3{margin:0 0 6px;font-family:var(--jersey,var(--body));font-size:30px;line-height:1.05;letter-spacing:.02em;text-transform:uppercase;color:var(--cream)}'
+'.colx-info h4{margin:16px 0 4px;font-family:var(--mono);font-size:10px;font-weight:500;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}'
+'.colx-info p{margin:0;font-size:14px;line-height:1.5}'
+'.colx-warn{margin-top:12px;padding:8px 10px;border:1px solid #5a4a10;border-radius:6px;background:#221d08;color:var(--cream);font-size:12.5px}'
+'.colx-use{margin-top:18px;padding-top:14px;border-top:1px dashed var(--line);display:flex;flex-direction:column;gap:10px}'
+'.colx-keep{display:flex;align-items:center;gap:8px;cursor:pointer;font-size:13px}'
+'.colx-keep input{accent-color:var(--gold);width:16px;height:16px}'
+'.colx-keep[hidden]{display:none}'
+'.colx-go{padding:10px 14px;border:1px solid var(--green-2);border-radius:6px;background:var(--green);color:var(--cream);font-weight:600;font-size:15px;cursor:pointer}'
+'.colx-go:hover{filter:brightness(1.12)}'
+'.colx-hint{font-size:12px;color:var(--muted)}'
+'.colx-hbtn{white-space:nowrap}'
+'@media (max-width:760px){'
+ '.colx{padding:0;align-items:stretch}'
+ '.colx-dlg{width:100%;height:100%;border-radius:0;border:0}'
+ '.colx-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;padding:10px}'
+ '.colx-filters{padding:10px}'
+ '.colx-fg{gap:6px}'
+ '.colx-fg .k{flex-basis:100%;min-width:0}'
+ '.colx-chip{padding:6px 11px}'
+ '.colx-st{-webkit-line-clamp:2}'
+ '.colx-dw{grid-template-columns:1fr}'
+ '.colx-det{padding:10px}'
+ '.colx-info h3{font-size:26px}'
+'}'
+'@media (prefers-reduced-motion:no-preference){.colx-dlg{animation:colxIn .16s ease-out}@keyframes colxIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}}';
var st=document.createElement('style');st.id='colxStyle';st.textContent=css;document.head.appendChild(st);

/* ---------- DOM ---------- */
var root=document.createElement('div');
root.className='colx';root.id='colx';root.hidden=true;
var chipsT='',chipsO='';
TIPOS.forEach(function(t){chipsT+='<button type="button" class="colx-chip" data-ft="'+t[0]+'" aria-pressed="'+(t[0]==='')+'">'+esc(t[1])+'</button>';});
ORIGENS.forEach(function(t){chipsO+='<button type="button" class="colx-chip" data-fo="'+t[0]+'" aria-pressed="'+(t[0]==='')+'">'+esc(t[1])+'</button>';});
var cards='';
COLECAO.forEach(function(m,i){
  var miss=missing(m);
  cards+='<button type="button" class="colx-card" data-ci="'+i+'" aria-label="'+esc((m.nome||'Modelo')+', '+lblOf(TIPOS,m.tipo)+', '+(m.origem==='inspirado'?'inspirado':'original')+(miss.length?', prévia aproximada':'')+'. Ver detalhes')+'">'
    +'<div class="colx-th" data-th="'+i+'"></div>'
    +'<div class="colx-nm">'+esc(m.nome||'Modelo')+'</div>'
    +'<div class="colx-meta"><span class="colx-tag">'+esc(lblOf(TIPOS,m.tipo))+'</span><span class="colx-tag o">'+(m.origem==='inspirado'?'Inspirado':'Original')+'</span>'
    +(miss.length?'<span class="colx-tag ap" title="O editor ainda não tem: '+esc(miss.map(function(r){return REQ_LBL[r]||r;}).join(', '))+'">prévia aproximada</span>':'')+'</div>'
    +'<p class="colx-st">'+esc(firstSentence(m.historia))+'</p>'
    +'</button>';
});
root.innerHTML='<div class="colx-back" data-close></div>'
 +'<div class="colx-dlg" role="dialog" aria-modal="true" aria-labelledby="colxTitle" tabindex="-1">'
 +'<div class="colx-hd"><h2 id="colxTitle">Coleção</h2><span class="colx-count" id="colxCount" aria-live="polite"></span><span class="sp"></span>'
 +'<button type="button" class="colx-x" data-close aria-label="Fechar coleção" title="Fechar (Esc)">×</button></div>'
 +'<div class="colx-body" id="colxBody">'
 +'<section id="colxList" aria-label="Modelos da coleção">'
 +'<div class="colx-filters"><div class="colx-fg" role="group" aria-label="Filtrar por tipo"><span class="k">Tipo</span>'+chipsT+'</div>'
 +'<div class="colx-fg" role="group" aria-label="Filtrar por origem"><span class="k">Origem</span>'+chipsO+'</div></div>'
 +'<div class="colx-grid" id="colxGrid">'+cards+'</div>'
 +'<p class="colx-empty" id="colxEmpty" hidden>Nenhum modelo com esses filtros.</p>'
 +'</section>'
 +'<section class="colx-det" id="colxDet" hidden aria-labelledby="colxDName"></section>'
 +'</div></div>';
document.body.appendChild(root);

var dlg=root.querySelector('.colx-dlg'),body=$('colxBody'),grid=$('colxGrid'),list=$('colxList'),det=$('colxDet');
var fTipo='',fOrig='',opener=null,curI=-1,io=null,gridScroll=0;

/* miniaturas sob demanda */
function fill(el){var i=Number(el.dataset.th);if(el.firstChild)return;el.innerHTML=thumbOf(i);}
function setupLazy(){
  var ths=grid.querySelectorAll('[data-th]');
  if('IntersectionObserver' in window){
    if(!io){io=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){fill(e.target);io.unobserve(e.target);}});},{root:body,rootMargin:'300px 0px'});}
    for(var i=0;i<ths.length;i++)if(!ths[i].firstChild)io.observe(ths[i]);
  }else{
    var k=0;(function step(){var n=0;while(k<ths.length&&n<4){fill(ths[k++]);n++;}if(k<ths.length)requestAnimationFrame(step);})();
  }
}

function applyFilter(){
  var cs=grid.querySelectorAll('.colx-card'),n=0;
  for(var i=0;i<cs.length;i++){
    var m=COLECAO[Number(cs[i].dataset.ci)],ok=(!fTipo||m.tipo===fTipo)&&(!fOrig||m.origem===fOrig);
    cs[i].hidden=!ok;if(ok)n++;
  }
  $('colxEmpty').hidden=n>0;
  $('colxCount').textContent=(n===COLECAO.length?n+' modelos':n+' de '+COLECAO.length+' modelos');
  var b=root.querySelectorAll('[data-ft]');for(i=0;i<b.length;i++)b[i].setAttribute('aria-pressed',String(b[i].dataset.ft===fTipo));
  b=root.querySelectorAll('[data-fo]');for(i=0;i<b.length;i++)b[i].setAttribute('aria-pressed',String(b[i].dataset.fo===fOrig));
}

function hasMine(){return !!(state&&state.back&&(String(state.back.name||'').trim()||String(state.back.num||'').trim()));}
function showDetail(i){
  var m=COLECAO[i];if(!m)return;
  curI=i;gridScroll=body.scrollTop;
  var miss=missing(m),mine=hasMine();
  var mineTxt=mine?[state.back.name,state.back.num].filter(function(x){return x;}).join(' · '):'';
  det.innerHTML='<button type="button" class="colx-bk" id="colxBack">← Voltar à coleção</button>'
   +'<div class="colx-dw"><div class="colx-pair">'
   +'<figure id="colxFigF"><figcaption>01 · FRENTE</figcaption>'+bigOf(i,'front',mine)+'</figure>'
   +'<figure id="colxFigB"><figcaption>02 · COSTAS</figcaption>'+bigOf(i,'back',mine)+'</figure></div>'
   +'<div class="colx-info"><h3 id="colxDName">'+esc(m.nome||'Modelo')+'</h3>'
   +'<div class="colx-meta"><span class="colx-tag">'+esc(lblOf(TIPOS,m.tipo))+'</span><span class="colx-tag o">'+(m.origem==='inspirado'?'Inspirado':'Original')+'</span>'+(miss.length?'<span class="colx-tag ap">prévia aproximada</span>':'')+'</div>'
   +(miss.length?'<div class="colx-warn">O editor ainda não tem: '+esc(miss.map(function(r){return REQ_LBL[r]||r;}).join(', '))+'. A prévia e a cópia saem simplificadas.</div>':'')
   +'<h4>História</h4><p>'+esc(m.historia||'')+'</p>'
   +(m.inspiracao?'<h4>Inspiração</h4><p>'+esc(m.inspiracao)+'</p>':'')
   +'<div class="colx-use">'
   +'<label class="colx-keep"'+(mine?'':' hidden')+'><input type="checkbox" id="colxKeep"'+(mine?' checked':'')+'> Manter meu nome e número'+(mineTxt?' ('+esc(mineTxt)+')':'')+'</label>'
   +'<button type="button" class="colx-go" id="colxUse">Usar este modelo</button>'
   +'<div class="colx-hint">Cria um modelo novo na sua lista. Os seus modelos não mudam.</div>'
   +'</div></div></div>';
  list.hidden=true;det.hidden=false;body.scrollTop=0;
  $('colxCount').textContent=lblOf(TIPOS,m.tipo)+' · '+(m.origem==='inspirado'?'Inspirado':'Original');
  $('colxBack').focus();
}
function redrawPreview(){
  if(curI<0)return;var k=$('colxKeep'),keep=!!(k&&k.checked);
  [['colxFigF','front'],['colxFigB','back']].forEach(function(p){
    var f=$(p[0]);if(!f)return;var old=f.querySelector('svg');
    var tmp=document.createElement('div');tmp.innerHTML=bigOf(curI,p[1],keep);
    if(old&&tmp.firstChild)f.replaceChild(tmp.firstChild,old);
  });
}
function showList(){
  det.hidden=true;det.innerHTML='';list.hidden=false;applyFilter();body.scrollTop=gridScroll;
  var c=grid.querySelector('[data-ci="'+curI+'"]');curI=-1;
  if(c&&!c.hidden)c.focus();else{var f=root.querySelector('[data-ft][aria-pressed="true"]');if(f)f.focus();}
}

function useModel(i){
  var m=COLECAO[i];if(!m)return;
  var keep=$('colxKeep'),mine=keep&&!keep.closest('[hidden]')&&keep.checked&&hasMine();
  var prevName=state.back.name,prevNum=state.back.num;
  clearTimeout(histTimer);flush();
  var ns=normalize(clone(m.state||{}));
  if(mine){ns.back.name=prevName;ns.back.num=prevNum;ns=normalize(ns);}
  ns.name=uniqueName(ns.name||m.nome||'Modelo');
  curId=newId();state=ns;histReset();
  markDirty();syncUI();renderAll();armDel(false);
  close();
}

var prevOverflow='',inertEls=[];
function open(from){
  if(!root.hidden)return;
  opener=from||document.activeElement;
  root.hidden=false;
  prevOverflow=document.body.style.overflow;document.body.style.overflow='hidden';
  inertEls=[];
  Array.prototype.forEach.call(document.body.children,function(el){
    if(el!==root&&el.tagName!=='SCRIPT'&&el.tagName!=='STYLE'&&!el.inert){el.inert=true;el.setAttribute('aria-hidden','true');inertEls.push(el);}
  });
  if(curI>=0)showList();
  applyFilter();setupLazy();
  var f=root.querySelector('[data-ft][aria-pressed="true"]');(f||dlg).focus();
}
function close(){
  if(root.hidden)return;
  root.hidden=true;det.hidden=true;det.innerHTML='';list.hidden=false;curI=-1;
  document.body.style.overflow=prevOverflow;
  inertEls.forEach(function(el){el.inert=false;el.removeAttribute('aria-hidden');});inertEls=[];
  if(opener&&document.contains(opener)&&opener.focus)opener.focus();
  opener=null;
}

root.addEventListener('click',function(e){
  var t=e.target;
  if(t.closest('[data-close]')){close();return;}
  var b=t.closest('[data-ft]');if(b){fTipo=b.dataset.ft;applyFilter();return;}
  b=t.closest('[data-fo]');if(b){fOrig=b.dataset.fo;applyFilter();return;}
  b=t.closest('[data-ci]');if(b){showDetail(Number(b.dataset.ci));return;}
  if(t.closest('#colxBack')){showList();return;}
  if(t.closest('#colxUse')){useModel(curI);return;}
});
root.addEventListener('change',function(e){if(e.target&&e.target.id==='colxKeep')redrawPreview();});
root.addEventListener('keydown',function(e){
  /* o editor por trás não recebe atalhos (Ctrl+Z etc.) enquanto a coleção está aberta */
  e.stopPropagation();
  /* Esc: no detalhe volta para a grade; na grade fecha */
  if(e.key==='Escape'){e.preventDefault();if(!det.hidden)showList();else close();return;}
  if(e.key!=='Tab')return;
  var fs=Array.prototype.filter.call(dlg.querySelectorAll('button,input,select,textarea,a[href],[tabindex]:not([tabindex="-1"])'),function(x){return !x.disabled&&x.offsetParent!==null;});
  if(!fs.length){e.preventDefault();dlg.focus();return;}
  var a=fs[0],z=fs[fs.length-1],ae=document.activeElement;
  if(e.shiftKey&&(ae===a||ae===dlg||!dlg.contains(ae))){e.preventDefault();z.focus();}
  else if(!e.shiftKey&&(ae===z||!dlg.contains(ae))){e.preventDefault();a.focus();}
});

/* ---------- botões de abrir ---------- */
var sb=document.createElement('button');
sb.type='button';sb.className='btn full';sb.id='btnCol';sb.textContent='Coleção ('+COLECAO.length+' modelos)';sb.title='Abrir a coleção de modelos prontos';
sb.setAttribute('aria-haspopup','dialog');sb.setAttribute('aria-controls','colx');
var dup=$('btnDup'),lst=$('list');
if(dup&&dup.parentNode)dup.parentNode.insertBefore(sb,dup.nextSibling);
else if(lst&&lst.parentNode)lst.parentNode.insertBefore(sb,lst.nextSibling);
sb.addEventListener('click',function(){open(sb);});

var bar=document.querySelector('header.bar');
if(bar){
  var hb=document.createElement('button');
  hb.type='button';hb.className='ibtn colx-hbtn';hb.id='btnColH';hb.textContent='Coleção';
  hb.title='Abrir a coleção de modelos prontos';hb.setAttribute('aria-haspopup','dialog');hb.setAttribute('aria-controls','colx');
  var g=bar.querySelector('.grow');
  if(g)bar.insertBefore(hb,g);else bar.appendChild(hb);
  hb.addEventListener('click',function(){open(hb);});
}
})();
