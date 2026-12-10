from variantes import *
import copy
v=copy.deepcopy(V[3])
v["title"]="Ilha 1, variante 5"; v["desc"]="Variante 4 com um templo elevado e cachoeira na nascente do rio, no sul."
v["plaque"]="Ilha Primeira, V: Campo, Mata e Templo"
v["lakes"]=[lake(-45,172,58,36,11,10,0.06)]
v["templo"]=[(-45,166,25,16)]
v["rivers"]=[[(-50,141),(-56,118),(-30,52),(0,-10),(50,-60),(95,-105),(104,-150)]]
v["forest"]=[f for f in v["forest"] if f[:2]!=(70,155)]+[(125,152,60,32,10,5,0.9)]
v["swamp"]=[(-125,150,38,22,3)]
v["places"]=[p for p in v["places"] if p[0]!="temple"]+[("light",-340,-18,"",0,0)] if False else v["places"]
v["places"]=v["places"]+[("temple",-45,132,"",0,0)] if False else v["places"]
v["regions"]=v["regions"]+[(-40,208,"Templo da Cachoeira")]
v["legend_extra"]=[("temple","Templo, cachoeira")]
v["foot"]="Igual à variante IV, com a nascente do rio num templo elevado, caindo numa cachoeira dentro de um lago no sul."
V5=v
if __name__=="__main__":
    w,ext=build(v,"mapa-ilha1-v5.svg"); print(w)
