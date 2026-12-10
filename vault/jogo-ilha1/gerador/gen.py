import math, random
def curve(f, cx=0, cy=0, n=360, scale=1.0, rot=0):
    pts=[]
    for i in range(n):
        t=2*math.pi*i/n
        r=f(t)*scale
        x=cx+r*math.cos(t+rot); y=cy+r*math.sin(t+rot)
        pts.append((x,y))
    return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)+" Z"
def noise(seed, amps):
    rnd=random.Random(seed)
    ph=[rnd.uniform(0,6.28) for _ in amps]
    return lambda t: sum(a*math.sin(k*t+p) for (k,a),p in zip(amps,ph))
# A: baia grande ao sul (ferradura suave)
nA=noise(3,[(2,.05),(3,.06),(5,.04),(8,.02)])
def A(t):
    gap=math.exp(-((math.atan2(math.sin(t-math.pi/2),math.cos(t-math.pi/2)))**2)/0.18)
    return 560*(1+nA(t))*(1-0.62*gap)
# B: alongada com peninsula (elipse + ponta)
nB=noise(7,[(3,.05),(5,.04),(9,.02)])
def B(t):
    base=1/math.sqrt((math.cos(t)/1.0)**2+(math.sin(t)/0.55)**2)
    pen=1+0.45*math.exp(-((math.atan2(math.sin(t-0.5),math.cos(t-0.5)))**2)/0.03)
    return 640*base*(1+nB(t))*pen
def Bislet(t):
    return 70*(1+0.25*math.sin(3*t+1)+0.15*math.sin(5*t))
# C: costa recortada, muitas enseadas
nC=noise(11,[(3,.07),(5,.07),(7,.06),(11,.05),(17,.03),(23,.02)])
def C(t): return 520*(1+nC(t))
# D: feijao em arco com enseada interna
nD=noise(19,[(3,.04),(5,.03),(8,.02)])
def D(t):
    # forma de rim: circulo achatado com dente
    dent=1-0.5*math.exp(-((math.atan2(math.sin(t+0.9),math.cos(t+0.9)))**2)/0.35)
    ell=1/math.sqrt((math.cos(t)/1.0)**2+(math.sin(t)/0.7)**2)
    return 600*ell*(1+nD(t))*dent
out={
 "A":curve(A),
 "B":curve(B,rot=-0.25),
 "Bi":curve(Bislet,cx=420,cy=-330),
 "C":curve(C,n=600),
 "D":curve(D,rot=0.4),
}
for k,v in out.items(): print(k, v)
