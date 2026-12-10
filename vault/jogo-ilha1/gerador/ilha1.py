import copy, json, math
from v5 import V5, lake
import mapa
from mapa import *
W_PER_PX=1/0.33   # studs por px
def to_world(u,v):
    x,y=T(u,v)
    return ((x-450)*W_PER_PX, (y-384)*W_PER_PX)
# (id, nome, u, v, tamanho em studs, glifo, nota)
REG=[
 dict(n=1,nome="Porto da Baía",c=(125,-65),hx=115,ell=(125,-65,72,46),
  est=[("1.1","Cais de madeira com 2 barcos",112,-100,"40 x 10","pier","entra na baía; barcos a remo atracados"),
       ("1.2","Casas do porto (3 modelos)",95,-62,"12 a 20 de lado","house","pequena, com varanda e armazém"),
       ("1.3","Tendas do mercado (3)",122,-44,"8 x 8 cada","tent","bancas de pano; sem vendedor por enquanto"),
       ("1.4","Poste de início e lampiões",152,-40,"3 x 3, altura 10","star","ponto de nascimento do jogador")],
  dum=[("N",70,-18),("D",82,-10),("A",94,-18)],
  nota="Campo de treino ao lado do início: 1 espantalho de cada tipo, para testar sem risco."),
 dict(n=2,nome="Mata Fechada",c=(140,95),hx=150,ell=(140,95,112,80),
  est=[("2.1","Acampamento leste",172,122,"20 x 20","tent","tenda, fogueira, toras de sentar"),
       ("2.2","Cabana abandonada do caçador",118,70,"14 x 12","house","uma sala, porta quebrada, sem teto em parte"),
       ("2.3","Árvore gigante (marco)",150,98,"copa de 60, tronco de 8","bigtree","vista de longe, serve de ponto de orientação"),
       ("2.4","Troncos caídos e pedras com musgo",95,110,"props, 6 a 10 peças","ruin","espalhados, sem colisão pesada")],
  dum=[("A",165,108),("A",182,132),("D",140,86)],
  nota="Floresta densa: é onde a performance aperta, então as árvores vêm em lotes com streaming."),
 dict(n=3,nome="Campos Abertos",c=(-185,-5),hx=195,ell=(-190,0,125,105),
  est=[("3.1","Casa de fazenda, celeiro e cercas",-160,22,"casa 16 x 14, celeiro 22 x 16","house","Campos de Trigo"),
       ("3.2","Plantações de trigo (3 canteiros)",-130,58,"40 x 24 cada","fence","feitas de peças simples, sem upload"),
       ("3.3","Moinho de vento",-215,-22,"base 14, altura 40","mill","marco visível dos campos"),
       ("3.4","Ruínas antigas",-262,-75,"50 x 40","ruin","colunas quebradas, arco, muro baixo"),
       ("3.5","Acampamento do vigia",-95,-105,"20 x 20","tent","tenda e fogueira, perto da serra")],
  dum=[("N",-170,62),("N",-145,76),("N",-120,92),("A",-240,-52),("A",-285,-70),("D",-100,-95)],
  nota="O oeste é aberto: poucos obstáculos, colinas baixas e bastante visibilidade."),
 dict(n=4,nome="Pico do Vigia",c=(10,-125),hx=95,ell=(10,-125,62,34),
  est=[("4.1","Caverna (entrada em rocha)",8,-128,"22 x 14, altura 14","cave","só a entrada por enquanto; interior depois"),
       ("4.2","Torre de vigia de madeira",34,-112,"10 x 10, altura 24","tower","com escada por dentro"),
       ("4.3","Trilha com degraus de pedra",22,-98,"30 de comprimento","fence","sobe do vale até a torre")],
  dum=[("D",-6,-114),("D",18,-116)],
  nota="Montanha pequena perto do porto, boa para ver a baía de cima."),
 dict(n=5,nome="Vale do Rio",c=(-5,15),hx=125,ell=(-8,10,48,92),
  est=[("5.1","Ponte de madeira",-16,22,"28 x 6","bridge","uma única ponte para atravessar o rio"),
       ("5.2","Cais de pesca pequeno",26,-36,"14 x 5","pier","na margem do rio"),
       ("5.3","Pedras de travessia (5)",-28,50,"3 a 5 de largura","ruin","atalho a pé, molha a stamina?")],
  dum=[("N",-8,34)],
  nota="O rio nasce no templo, corta a ilha ao meio e chega à baía do porto."),
 dict(n=6,nome="Templo da Cachoeira",c=(-45,162),hx=78,ell=(-45,168,48,32),
  est=[("6.1","Ilhota elevada (terreno)",-66,170,"50 x 32, 20 de altura","ruin","penhasco em volta, topo plano"),
       ("6.2","Templo (corpo, colunas, telhado)",-45,163,"28 x 20, altura 18","temple","pedra clara, 6 colunas"),
       ("6.3","Acesso ao topo [a decidir]",-24,152,"escada de 20","fence","escada, ponte ou escalada: você ainda não escolheu"),
       ("6.4","Cachoeira (efeito)",-45,181,"borda de 40","reed","água caindo da ilhota, partículas e som")],
  dum=[],
  nota="A nascente do rio. O lago em volta tem fundo para nadar sem risco."),
 dict(n=7,nome="Pântano",c=(-125,150),hx=75,ell=(-125,150,42,24),
  est=[("7.1","Cabana sobre palafitas",-125,148,"16 x 14, 8 de altura","stilt","única construção do pântano"),
       ("7.2","Passarelas de madeira (2)",-110,155,"30 x 3 cada","pier","ligam a cabana à terra firme"),
       ("7.3","Juncos e lama (props)",-140,142,"20 a 30 peças","reed","sem colisão")],
  dum=[("A",-135,158)],
  nota="Região mais escura e úmida; névoa baixa depois."),
 dict(n=8,nome="Costa Oeste e Farol",c=(-322,-8),hx=95,ell=(-322,-8,42,62),
  est=[("8.1","Farol",-336,-18,"base 10, altura 40","light","luz giratória à noite"),
       ("8.2","Casinha do faroleiro",-318,-2,"12 x 10","house","pequena, ao lado do farol"),
       ("8.3","Barco encalhado e cais pequeno",-345,14,"20 x 8","boat","na praia, atrás do farol")],
  dum=[("N",-310,-24)],
  nota="Ponta oeste da ilha, longe do porto: bom para um futuro ponto de viagem."),
]
def screen(x,y,Zk,cx,cy): return (450+Zk*(x-cx), 376+Zk*(y-cy))
DUMCOL={"A":("#b2342a","Atacante"),"D":("#2f5fa8","Defensor"),"N":("#c9b98a","Normal")}
def region_var(r):
    v=copy.deepcopy(V5)
    cx,cy=T(*r["c"]); hx=r["hx"]; k=424/hx; hw=hx; hh=hx*640/848
    v["zoom"]=dict(k=k,cx=cx,cy=cy,hw=hw,hh=hh,gk=1.5/k,spf=0.85/k,pk=1.7)
    v["plaque"]=f'{r["n"]}. {r["nome"]}'
    v["title"]=f'Ilha 1, região {r["n"]}: {r["nome"]}'
    v["desc"]=f'Mapa com zoom da região {r["nome"]} com as estruturas a construir.'
    v["places"]=[(g,u,vv,"",0,0) for (_,_,u,vv,_,g,_) in r["est"]]
    ov=[]
    for (i,nome,u,vv,tam,g,nota) in r["est"]:
        x,y=T(u,vv); sx,sy=screen(x,y,k,cx,cy)
        ov.append(f'<g transform="translate({sx:.0f},{sy-30:.0f})"><circle r="12" fill="#b88a3e" stroke="#2a1a10" stroke-width="2"/><text y="4.5" text-anchor="middle" {FONT} font-size="13" font-weight="700" fill="#2a1a10">{i.split(".")[1]}</text></g>')
        ov.append(f'<path d="M{sx:.0f},{sy-18:.0f} L{sx:.0f},{sy-8:.0f}" stroke="#2a1a10" stroke-width="1.6"/>')
    for (t,u,vv) in r["dum"]:
        x,y=T(u,vv); sx,sy=screen(x,y,k,cx,cy); col,_=DUMCOL[t]
        ov.append(f'<g transform="translate({sx:.0f},{sy:.0f})"><path d="M0,-12 L9,-6 L9,4 L0,12 L-9,4 L-9,-6 Z" fill="{col}" stroke="#2a1a10" stroke-width="1.8"/><text y="4.5" text-anchor="middle" {FONT} font-size="12" font-weight="700" fill="#f4e8d0">{t}</text></g>')
    v["overlay"]="".join(ov)
    # legenda inferior
    L=['<rect x="26" y="708" width="848" height="94" rx="6" fill="#eadcb6" stroke="#2a1a10" stroke-width="2.4"/>']
    for j,(i,nome,u,vv,tam,g,nota) in enumerate(r["est"]):
        y=724+j*14.5
        L.append(f'<circle cx="46" cy="{y-4}" r="7.5" fill="#b88a3e" stroke="#2a1a10" stroke-width="1.2"/><text x="46" y="{y}" text-anchor="middle" {FONT} font-size="10.5" font-weight="700" fill="#2a1a10">{i.split(".")[1]}</text>')
        L.append(f'<text x="60" y="{y}" {FONT} font-size="12.5" font-weight="700" fill="#2a1a10">{nome}</text><text x="330" y="{y}" {FONT} font-size="11.5" fill="#5b4430">{tam}</text>')
    # dummies
    cnt={}
    for t,_,_ in r["dum"]: cnt[t]=cnt.get(t,0)+1
    xx=560
    L.append(f'<text x="{xx}" y="728" {FONT} font-size="12.5" font-weight="700" fill="#2a1a10">Espantalhos nesta região</text>')
    yy=746
    if not cnt: L.append(f'<text x="{xx}" y="{yy}" {FONT} font-size="11.5" fill="#5b4430">nenhum</text>')
    for t,n in cnt.items():
        col,nm=DUMCOL[t]
        L.append(f'<g transform="translate({xx+9},{yy-4})"><path d="M0,-8 L6,-4 L6,3 L0,8 L-6,3 L-6,-4 Z" fill="{col}" stroke="#2a1a10" stroke-width="1.2"/></g><text x="{xx+22}" y="{yy}" {FONT} font-size="12" fill="#2a1a10">{n} {nm.lower()}{"s" if n>1 else ""}</text>')
        yy+=15
    L.append(f'<text x="450" y="798" text-anchor="middle" {FONT} font-size="11" font-style="italic" fill="#5b4430">{r["nota"]}</text>')
    v["legend_svg"]="".join(L)
    return v
def master_var():
    v=copy.deepcopy(V5)
    v["plaque"]="Ilha Primeira: regiões"
    v["regions"]=[]
    v["places"]=[p for p in v["places"] if p[0] in ("port","star")]
    ov=[]
    for r in REG:
        u,vv,rx,ry=r["ell"]
        pts=[T(u+rx*math.cos(a), vv+ry*math.sin(a)) for a in [i*2*math.pi/36 for i in range(36)]]
        ov.append(f'<path d="{pathpts(pts)}" fill="#b88a3e" fill-opacity="0.16" stroke="#7a4f1e" stroke-width="2" stroke-dasharray="6 4"/>')
        x,y=T(u,vv)
        ov.append(f'<g transform="translate({x:.0f},{y:.0f})"><circle r="13" fill="#b88a3e" stroke="#2a1a10" stroke-width="2"/><text y="5" text-anchor="middle" {FONT} font-size="15" font-weight="700" fill="#2a1a10">{r["n"]}</text></g>')
    v["overlay_master"]="".join(ov)
    L=['<rect x="26" y="708" width="848" height="94" rx="6" fill="#eadcb6" stroke="#2a1a10" stroke-width="2.4"/>']
    for j,r in enumerate(REG):
        col=j//4; row=j%4
        x=50+col*280; y=732+row*18
        L.append(f'<circle cx="{x}" cy="{y-4}" r="8" fill="#b88a3e" stroke="#2a1a10" stroke-width="1.2"/><text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="11" font-weight="700" fill="#2a1a10">{r["n"]}</text><text x="{x+16}" y="{y}" {FONT} font-size="13" font-weight="700" fill="#2a1a10">{r["nome"]}</text>')
    L.append(f'<text x="640" y="732" {FONT} font-size="12.5" font-weight="700" fill="#2a1a10">Espantalhos</text>')
    for j,(t,(col,nm)) in enumerate(DUMCOL.items()):
        L.append(f'<g transform="translate({649},{748+j*16})"><path d="M0,-8 L6,-4 L6,3 L0,8 L-6,3 L-6,-4 Z" fill="{col}" stroke="#2a1a10" stroke-width="1.2"/></g><text x="662" y="{752+j*16}" {FONT} font-size="12" fill="#2a1a10">{nm}</text>')
    v["legend_svg"]="".join(L)
    return v
if __name__=="__main__":
    out=[]
    w,e=build(master_var(),"mapa-ilha1-regioes.svg"); print("mestre",w)
    data=[]
    for r in REG:
        v=region_var(r)
        # checagem de pontos dentro da ilha
        bad=[]
        for (i,nome,u,vv,tam,g,nota) in r["est"]:
            x,y=T(u,vv)
            if not (inside(PX,x,y) and dist_edge(PX,x,y)>10): bad.append((i,nome,round(dist_edge(PX,x,y))))
        for (t,u,vv) in r["dum"]:
            x,y=T(u,vv)
            if not (inside(PX,x,y) and dist_edge(PX,x,y)>10): bad.append((t,u,vv))
        w,e=build(v,f"mapa-ilha1-regiao{r['n']}.svg"); print(r["n"],r["nome"],"fora/borda:",bad)
        data.append(dict(n=r["n"],nome=r["nome"],centro_mundo=[round(c) for c in to_world(*r["c"])],
          estruturas=[dict(id=i,nome=nome,mundo=[round(c) for c in to_world(u,vv)],tamanho=tam,nota=nota) for (i,nome,u,vv,tam,g,nota) in r["est"]],
          espantalhos=[dict(tipo=DUMCOL[t][1],mundo=[round(c) for c in to_world(u,vv)]) for (t,u,vv) in r["dum"]]))
    json.dump(data,open("ilha1-regioes.json","w"),ensure_ascii=False,indent=1)
