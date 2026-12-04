import os, json, sys
t=open('template3.html').read();v=open('view3d.js').read();bb=open('../b3/t3.js').read()

# Coleção (opcional): colecao.js entra DENTRO do IIFE principal, logo antes da inicialização.
# Sem colecao.js o build sai exatamente como antes.
COL_JS='colecao.js'; COL_JSON='../design/colecao.json'; MARK='/* ---------- inicialização'
if os.path.exists(COL_JS):
    cj=open(COL_JS).read()
    data='[]'
    if os.path.exists(COL_JSON):
        data=json.dumps(json.load(open(COL_JSON)),ensure_ascii=False,separators=(',',':'))
        # dentro de <script>: "<" vira \u003c (fecha nada), e U+2028/2029 viram escapes
        data=data.replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    else:
        print('aviso: '+COL_JSON+' não encontrado; coleção vazia',file=sys.stderr)
    cj=cj.replace('/*__COLECAO_JSON__*/[]',data,1)
    if '</script' in cj.lower(): raise SystemExit('colecao.js contém </script')
    i=t.rfind(MARK)
    if i<0:
        print('aviso: marcador de inicialização não achado; coleção não injetada',file=sys.stderr)
    else:
        t=t[:i]+cj+'\n'+t[i:]

t=t.replace("<script>\n(function(){\n'use strict';","<script>"+bb+"</script>\n<script>\n(function(){\n'use strict';\n"+v,1)
t=t.replace('__CREST__',open('escudo.b64').read().strip())
for k,f in [('cond','font_cond.b64'),('bebas','font_bebas.b64'),('anton','font_anton.b64'),('grad','font_grad.b64')]:
    t=t.replace('__F_'+k+'__',open(f).read().strip())
open('index3.html','w').write(t);print('built',len(t))
