from mapa import *
def lake(u,v,rx,ry,seed=3,n=9,w=0.12):
    r=random.Random(seed); pts=[]
    for i in range(n):
        t=2*math.pi*i/n; k=1+r.uniform(-w,w)
        pts.append((u+rx*k*math.cos(t), v+ry*k*math.sin(t)))
    return pts
NE=[(88,150,40,"Ilha 2"),(846,118,34,"Ilha 3")]
V=[]
V.append(dict(title="Ilha 1, variante 1", desc="Mapa da primeira ilha com uma serra no centro.", plaque="Ilha Primeira, I: Serra Central", neigh=NE,
 mount=[(-70,-10,120,72,17,1,"peak"),(-195,-65,45,28,17,2,"peak")],
 lakes=[lake(-80,128,52,26)],
 rivers=[[(-30,-30),(10,-45),(55,-62),(95,-88),(112,-135)],[(-80,154),(-72,185),(-60,215),(-52,250)],[(-70,28),(-76,70),(-80,104)]],
 forest=[(-235,45,110,90,13,3,0.88),(140,75,110,70,13,4,0.88),(-100,-140,150,35,13,5,0.88),(20,158,85,35,13,6,0.85)],
 meadows=[(150,-12,56,38,"#b7bb78",9)], clear=[(150,-12,56,38)],
 swamp=[(115,150,42,24,3)],
 places=[("port",105,-72,"Porto da Baía",0,24),("star",142,-50,"Início",0,22),("house",-118,92,"Vila do Lago",0,20),("tent",-245,-50,"Acamp. do lenhador",0,18),("tent",175,105,"Acamp. leste",0,18),("ruin",-295,95,"Ruínas",0,20),("cave",-60,-38,"Caverna do Pico",0,-14),("light",-340,-18,"Farol",0,20)],
 regions=[(-70,-100,"Serra Central"),(-230,125,"Mata Velha"),(60,190,"Bosque do Sul")],
 foot="Uma serra única no meio; a ilha se explora em volta dela, com o lago ao sul e o porto no norte."))
V.append(dict(title="Ilha 1, variante 2", desc="Mapa da primeira ilha com uma cordilheira em arco e um rio grande.", plaque="Ilha Primeira, II: Cordilheira e Rio", neigh=NE,
 mount=[(-285,40,50,72,17,1,"peak"),(-240,-60,56,56,17,2,"peak"),(-170,-115,62,38,17,3,"peak"),(-80,-135,60,26,17,4,"peak")],
 lakes=[lake(-200,-8,30,17,5)],
 rivers=[[(-200,-8),(-160,15),(-100,28),(-40,8),(20,-25),(75,-70),(100,-125),(104,-150)]],
 forest=[(-60,92,150,70,12,5,0.9),(205,60,55,60,13,7,0.75),(-30,-70,60,30,13,8,0.8)],
 meadows=[(130,5,75,52,"#b7bb78",9)], clear=[(130,5,75,52)],
 fields=[(118,-14,32,20),(150,20,30,18),(98,24,28,16)],
 places=[("port",105,-72,"Porto da Baía",0,24),("star",140,-45,"Início",0,22),("house",-48,34,"Vila do Rio",0,20),("ruin",-130,-95,"Forte caído",0,20),("cave",-250,-45,"Mina antiga",0,-14),("tent",-250,115,"Acamp. sul",0,18),("tent",195,115,"Acamp. leste",0,18),("light",0,208,"Farol",0,20)],
 regions=[(-170,-150,"Cordilheira do Arco"),(-60,150,"Vale Verde"),(135,-120,"")],
 foot="O rio nasce no lago alto, corta o vale e chega ao porto; as montanhas fecham o oeste."))
V.append(dict(title="Ilha 1, variante 3", desc="Mapa da primeira ilha com um grande lago central e ilhota.", plaque="Ilha Primeira, III: Lago do Templo", neigh=NE,
 mount=[(-290,10,50,85,17,1,"peak"),(150,125,60,42,17,2,"peak"),(-190,-120,70,30,17,3,"peak")],
 lakes=[lake(-20,10,105,62,7,11,0.07)], islets=[(-20,10,18,12,4)],
 rivers=[[(-250,0),(-200,5),(-135,8)],[(85,0),(120,-30),(125,-70),(110,-130)],[(140,115),(100,75),(55,45)]],
 forest=[(-60,-125,110,28,12,4,0.9),(-90,152,150,38,12,5,0.9),(195,10,45,60,13,6,0.85)],
 meadows=[(-20,10,160,100,"#b7bb78",9)], clear=[(-20,10,120,75)],
 swamp=[(-215,125,52,28,3)],
 places=[("port",105,-72,"Porto da Baía",0,24),("star",145,-48,"Início",0,22),("temple",-20,6,"Templo",0,24),("house",-140,62,"Vila da Margem",0,20),("tent",70,-60,"Acamp. norte",0,-12),("ruin",190,-40,"Mirante",0,20),("cave",-290,10,"Gruta",0,22),("tent",-100,175,"Acamp. sul",0,18),("light",-340,-18,"Farol",0,20)],
 regions=[(-190,-85,"Serra Oeste"),(-60,205,"Mata do Sul")],
 foot="Um lago grande no centro com um templo numa ilhota; o resto gira em torno dele."))
V.append(dict(title="Ilha 1, variante 4", desc="Mapa da primeira ilha dividida por um rio em duas regiões.", plaque="Ilha Primeira, IV: Campo e Mata", neigh=NE,
 mount=[(10,-135,58,30,17,1,"peak")],
 hills=[(-200,-20,120,90,26,2),(-250,105,50,50,26,3)],
 rivers=[[(-75,215),(-62,125),(-30,52),(0,-10),(50,-60),(95,-105),(104,-150)]],
 forest=[(140,75,110,85,10,4,0.95),(70,155,70,35,10,5,0.9),(205,-20,50,60,10,6,0.9),(-215,75,55,40,16,7,0.55)],
 meadows=[(-190,10,150,110,"#b9bd7c",9)], clear=[],
 fields=[(-165,38,34,20),(-128,58,30,18),(-195,62,30,18)],
 swamp=[(-90,160,42,24,3)],
 places=[("port",110,-70,"Porto da Baía",0,24),("star",150,-42,"Início",0,22),("house",-162,18,"Campos de Trigo",0,-14),("bridge",-16,22,"Ponte",0,20),("ruin",-262,-75,"Ruínas antigas",0,20),("tent",-95,-105,"Acamp. do vigia",0,-12),("cave",8,-130,"Caverna do Vigia",30,-20),("tent",170,120,"Acamp. leste",0,18),("light",-340,-18,"Farol",0,20)],
 regions=[(-170,-130,"Campos Abertos"),(140,15,"Mata Fechada")],
 foot="O rio separa o campo aberto do oeste da mata fechada do leste; o porto fica na ponta da mata."))
if __name__=="__main__":
    for i,v in enumerate(V,1):
        w,ext=build(v,f"mapa-ilha1-v{i}.svg")
        print(i,"warn",w,"ext",[round(e) for e in ext])
