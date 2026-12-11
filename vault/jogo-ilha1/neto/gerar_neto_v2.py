import numpy as np, math, json, struct
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(11)
def V(*a): return np.array(a,float)
def unit(a): n=np.linalg.norm(a); return a/n if n else a
SKIN=(238,190,152); SHIRT=(92,138,98); VEST=(122,52,36); PANT=(122,88,56); BOOT=(76,48,28); BRASS=(212,166,70)
# ------------- texturas de roupa (por face, 2x) -------------
S=4  # px por 1/64 stud
def base(w,h,col,folds=0.05,weave=0.035):
    W,H=w*S,h*S
    def vn(c):
        g=rng.random((H//c+2,W//c+2))
        return np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize(((W//c+2)*c,(H//c+2)*c),Image.BICUBIC),float)[:H,:W]/255-0.5
    a=np.ones((H,W,3))*col*(1+folds*2*vn(48)+weave*vn(5)+weave*vn(2))[...,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')
def sh(c,k): return tuple(int(min(255,max(0,v*k))) for v in c)
def soft(img,poly,col,alpha,blur):
    o=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(o).polygon([(x*S,y*S) for x,y in poly],fill=col+(alpha,))
    img.alpha_composite(o.filter(ImageFilter.GaussianBlur(blur*S)))
def P(d,pts,**kw): d.polygon([(x*S,y*S) for x,y in pts],**kw)
def L(d,pts,col,w): d.line([(x*S,y*S) for x,y in pts],fill=col,width=int(w*S),joint='curve')
def E_(d,cx,cy,rx,ry,**kw): d.ellipse([(cx-rx)*S,(cy-ry)*S,(cx+rx)*S,(cy+ry)*S],**kw)
def stitch(d,a,b,col,step=4,ln=2.2,w=0.8):
    a=np.array(a,float); b=np.array(b,float); n=max(1,int(np.linalg.norm(b-a)/step))
    for i in range(n):
        p=a+(b-a)*(i/n); q=p+(b-a)*(ln/np.linalg.norm(b-a))
        L(d,[tuple(p),tuple(q)],col,w)
def button(d,x,y,r=3.4):
    E_(d,x+0.8,y+1.1,r,r,fill=(40,22,12,150)); E_(d,x,y,r,r,fill=BRASS+(255,),outline=sh(BRASS,0.55)+(255,),width=S)
    E_(d,x-r*0.3,y-r*0.35,r*0.32,r*0.32,fill=(255,236,170,255))
def belt(img,y):
    w=img.width/S; d=ImageDraw.Draw(img)
    d.rectangle([0,y*S,w*S,(y+13)*S],fill=(64,40,22,255)); L(d,[(0,y),(w,y)],(108,74,42),1.2); L(d,[(0,y+13),(w,y+13)],(34,20,10),1.4)
    stitch(d,(0,y+3),(w,y+3),(150,112,70)); stitch(d,(0,y+10),(w,y+10),(150,112,70))

CREME_=(236,224,196); LENCO=(176,52,40)
def tronco(face):
    w={'F':128,'B':128,'R':64,'L':64}[face]; img=base(w,128,SHIRT,0.07); d=ImageDraw.Draw(img)
    for y in range(14,96,22):   # listras de marujo
        d.rectangle([0,y*S,w*S,(y+9)*S],fill=CREME_); L(d,[(0,y+9),(w,y+9)],sh(CREME_,0.78),1)
    if face=='F':
        P(d,[(44,0),(84,0),(64,20)],fill=SKIN)
        L(d,[(44,0),(64,20),(84,0)],sh(SHIRT,0.7),3)
    # suspensorios
    if face in 'FB':
        for x in (26,92):
            d.rectangle([x*S,0,(x+11)*S,100*S],fill=(104,66,38)); L(d,[(x,0),(x,100)],(66,40,22),1.4); L(d,[(x+11,0),(x+11,100)],(66,40,22),1.4)
            stitch(d,(x+5.5,2),(x+5.5,96),(196,150,100))
            if face=='F': button(d,x+5.5,92,4.2)
    # cintura da bermuda
    d.rectangle([0,98*S,w*S,128*S],fill=PANT); img.paste(base(w,30,PANT,0.09,0.08),(0,98*S)); d=ImageDraw.Draw(img)
    L(d,[(0,99),(w,99)],sh(PANT,0.55),2); stitch(d,(0,104),(w,104),sh(PANT,1.5))
    if face=='F':
        for x in (31.5,97.5): button(d,x,108,3.4)
        L(d,[(64,104),(64,128)],sh(PANT,0.7),1.4)
    return img
def braco(face):
    img=base(64,128,SKIN,0.03,0.015); d=ImageDraw.Draw(img)
    m=base(64,52,SHIRT,0.07); img.paste(m,(0,0)); d=ImageDraw.Draw(img)
    for y in (14,36): d.rectangle([0,y*S,64*S,(y+9)*S],fill=CREME_)
    d.rectangle([0,47*S,64*S,56*S],fill=sh(SHIRT,0.86)); L(d,[(0,56),(64,56)],sh(SHIRT,0.55),1.8)
    soft(img,[(0,56),(64,56),(64,61),(0,61)],(120,70,40),90,1.5); d=ImageDraw.Draw(img)
    if face in 'FLR':
        for x in (18,32,46): L(d,[(x,117),(x,128)],sh(SKIN,0.78),1.3)
    return img
def perna(face,lado):
    img=base(64,128,SKIN,0.03,0.015); d=ImageDraw.Draw(img)
    img.paste(base(64,66,PANT,0.09,0.08),(0,0)); d=ImageDraw.Draw(img)
    d.rectangle([0,58*S,64*S,68*S],fill=sh(PANT,1.18)); L(d,[(0,68),(64,68)],sh(PANT,0.5),2); stitch(d,(0,62),(64,62),sh(PANT,1.6))
    soft(img,[(0,68),(64,68),(64,73),(0,73)],(120,70,40),100,1.5); d=ImageDraw.Draw(img)
    if face=='F' and lado=='D':   # joelho ralado com curativo
        d.rounded_rectangle([20*S,76*S,44*S,85*S],3*S,fill=(226,176,128),outline=(170,122,84),width=S)
        d.rectangle([29*S,77*S,35*S,84*S],fill=(240,205,165))
    if face=='F' and lado=='E':   # remendo
        d.rectangle([16*S,24*S,42*S,48*S],fill=(150,60,46))
        for a,b in (((16,24),(42,24)),((42,24),(42,48)),((42,48),(16,48)),((16,48),(16,24))): stitch(d,a,b,(236,214,170),6,3.4,1.4)
    # meia e bota
    d.rectangle([0,92*S,64*S,104*S],fill=CREME_); L(d,[(0,96),(64,96)],LENCO,2.4)
    img.paste(base(64,26,BOOT,0.12,0.12),(0,102*S)); d=ImageDraw.Draw(img)
    d.rectangle([0,101*S,64*S,107*S],fill=sh(BOOT,1.4))
    if face=='F':
        for y in (110,116): L(d,[(24,y),(40,y+4)],(214,176,124),1.3); L(d,[(40,y),(24,y+4)],(214,176,124),1.3)
    d.rectangle([0,121*S,64*S,128*S],fill=(40,26,16))
    return img
def liso(w,h,col): return base(w,h,col,0.05)
TX={'torso':{'F':tronco('F'),'B':tronco('B'),'R':tronco('R'),'L':tronco('L'),'U':liso(128,64,SHIRT),'D':liso(128,64,PANT)}}
for k,s in (('ra','D'),('la','E')):
    TX[k]={f:braco(f) for f in 'FBRL'}; TX[k]['U']=liso(64,64,SHIRT); TX[k]['D']=liso(64,64,sh(SKIN,0.92))
for k,s in (('rl','D'),('ll','E')):
    TX[k]={f:perna(f,s) for f in 'FBRL'}; TX[k]['U']=liso(64,64,PANT); TX[k]['D']=liso(64,64,(40,26,16))
# modelos de roupa no formato do Roblox (585x559)
def template(kind):
    T=Image.new('RGBA',(585,559),(0,0,0,0))
    def put(img,x,y,w,h): T.alpha_composite(img.resize((w,h),Image.LANCZOS),(x,y))
    t=TX['torso']
    for f,box in (('R',(165,74,64,128)),('F',(231,74,128,128)),('L',(361,74,64,128)),('B',(427,74,128,128)),('U',(231,8,128,64)),('D',(231,204,128,64))): put(t[f],*box)
    R,Lf=(('ra','la') if kind=='shirt' else ('rl','ll'))
    for f,x in (('L',19),('B',85),('R',151),('F',217)): put(TX[R][f],x,355,64,128)
    put(TX[R]['U'],217,289,64,64); put(TX[R]['D'],217,485,64,64)
    for f,x in (('F',308),('L',374),('B',440),('R',506)): put(TX[Lf][f],x,355,64,128)
    put(TX[Lf]['U'],308,289,64,64); put(TX[Lf]['D'],308,485,64,64)
    return T
template('shirt').save('neto_camisa.png'); template('pants').save('neto_calca.png')
# rosto (decal transparente)

def rosto():
    img=Image.new('RGBA',(128*S,128*S),(0,0,0,0)); d=ImageDraw.Draw(img)
    for s in (-1,1):
        cx=64+s*23
        soft(img,[(cx-11,70),(cx+11,70),(cx+8,81),(cx-8,81)],(236,104,92),110,4); d=ImageDraw.Draw(img)
        E_(d,cx,54,9,11.5,fill=(52,32,22)); E_(d,cx+2.8,49.5,3.4,3.8,fill=(255,255,255)); E_(d,cx-2.8,59,1.7,2,fill=(255,255,255,210))
        L(d,[(cx-9,36+s*0),(cx,33),(cx+9,36)],(112,70,42),3)
        for dx,dy in ((-7,69),(-1,72),(5,68),(1,66)): E_(d,cx+dx,dy,1.2,1.2,fill=(178,108,72))
    d.chord([48*S,70*S,80*S,96*S],8,172,fill=(110,44,36),outline=(76,28,22),width=S)
    d.rectangle([55*S,83*S,73*S,88*S],fill=(255,252,244)); d.rectangle([62*S,83*S,66*S,88*S],fill=(110,44,36))  # dente faltando
    return img.resize((256,256),Image.LANCZOS)
FACE=rosto(); FACE.save('neto_rosto.png')
# ------------- geometria com normais lisas -------------
tris=[]   # (grupo, p[3], n[3], c[3] ou None, uv[3], tex)
def addtri(g,p,n,c=None,uv=None,tex=None): tris.append((g,np.array(p),np.array(n),None if c is None else np.array(c,float),None if uv is None else np.array(uv,float),tex))
def grid(g,F,C,nu,nv,flip=False,wrap=False):
    pts=np.array([[F(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)])
    nor=np.zeros_like(pts)
    for i in range(nu+1):
        for j in range(nv+1):
            du=pts[(i+1)%nu if wrap else min(i+1,nu),j]-pts[(i-1)%nu if wrap else max(i-1,0),j]
            dv=pts[i,min(j+1,nv)]-pts[i,max(j-1,0)]
            n=unit(np.cross(du,dv))
            nor[i,j]=-n if flip else n
    col=np.array([[C(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)])
    for i in range(nu):
        for j in range(nv):
            for t in (((i,j),(i+1,j),(i+1,j+1)),((i,j),(i+1,j+1),(i,j+1))):
                p=[pts[a] for a in t]; n=[nor[a] for a in t]; c=[col[a] for a in t]
                gn=np.cross(p[1]-p[0],p[2]-p[0])
                if np.linalg.norm(gn)<1e-9: continue
                if np.dot(gn,sum(n))<0: p=[p[0],p[2],p[1]]; n=[n[0],n[2],n[1]]; c=[c[0],c[2],c[1]]
                n=[x if np.linalg.norm(x)>0.5 else unit(gn) for x in n]
                addtri(g,p,n,c)
def box(g,c,s,faces,tex):
    c=V(*c); hx,hy,hz=V(*s)/2
    quads={'F':((hx,hy,-hz),(-hx,hy,-hz),(-hx,-hy,-hz),(hx,-hy,-hz),(0,0,-1)),
     'B':((-hx,hy,hz),(hx,hy,hz),(hx,-hy,hz),(-hx,-hy,hz),(0,0,1)),
     'R':((hx,hy,hz),(hx,hy,-hz),(hx,-hy,-hz),(hx,-hy,hz),(1,0,0)),
     'L':((-hx,hy,-hz),(-hx,hy,hz),(-hx,-hy,hz),(-hx,-hy,-hz),(-1,0,0)),
     'U':((hx,hy,hz),(-hx,hy,hz),(-hx,hy,-hz),(hx,hy,-hz),(0,1,0)),
     'D':((hx,-hy,-hz),(-hx,-hy,-hz),(-hx,-hy,hz),(hx,-hy,hz),(0,-1,0))}
    for f in faces:
        a,b,cc,d,n=quads[f]; p=[c+V(*x) for x in (a,b,cc,d)]; uv=[(0,0),(1,0),(1,1),(0,1)]
        for t in ((0,2,1),(0,3,2)): addtri(g,[p[i] for i in t],[n]*3,None,[uv[i] for i in t],tex[f])
# corpo R6: pes em y=0; frente = -Z. Esquerda do boneco = +X
box('corpo',(0,3,0),(2,2,1),'FBRLUD',TX['torso'])
box('corpo',(1.5,3,0),(1,2,1),'FBRLUD',TX['ra']); box('corpo',(-1.5,3,0),(1,2,1),'FBRLUD',TX['la'])
box('corpo',(0.5,1,0),(1,2,1),'FBRLUD',TX['rl']); box('corpo',(-0.5,1,0),(1,2,1),'FBRLUD',TX['ll'])
HY=4.6; R=0.625
def perfil(v):  # cabeca padrao do Roblox: cilindro de bordas redondas
    rb=0.24; h=0.62; segs=[(math.pi/2)*rb, 2*(h-rb), (math.pi/2)*rb]; cap=R-rb
    total=cap*2+sum(segs); s=v*total
    if s<cap: return s, -h
    s-=cap
    if s<segs[0]: a=s/rb; return cap+rb*math.sin(a), -h+rb-rb*math.cos(a)
    s-=segs[0]
    if s<segs[1]: return R, -h+rb+s
    s-=segs[1]
    if s<segs[2]: a=s/rb; return cap+rb*math.cos(a), h-rb+rb*math.sin(a)
    s-=segs[2]; return cap-s, h
def skin(u,v): return SKIN
def head(u,v):
    r,y=perfil(v); a=u*math.tau; return V(r*math.cos(a),HY+y,r*math.sin(a))
grid('corpo',head,skin,48,24,False,True)
# rosto projetado na frente da cabeca
for i in range(20):
    def q(a,b):
        ang=-math.pi/2+(a-0.5)*1.9; return V((R+0.004)*math.cos(ang),HY+0.6-1.2*b,(R+0.004)*math.sin(ang))
    for j in range(10):
        uv=[(i/20,j/10),((i+1)/20,j/10),((i+1)/20,(j+1)/10),(i/20,(j+1)/10)]
        uv=[(1-a,b) for a,b in uv]
        p=[q(1-a,b) for a,b in uv]
        n=[unit(V(x[0],0,x[2])) for x in p]
        for t in ((0,1,2),(0,2,3)): addtri('rosto',[p[k] for k in t],[n[k] for k in t],None,[uv[k] for k in t],FACE)
def tubo(g,ctrl,rads,col,n=14,m=26,ridge=0.0,sq=1.0):
    C=[V(*c) for c in ctrl]
    def catmull(t):
        k=len(C)-1; i=min(int(t*k),k-1); f=t*k-i
        p0=C[max(i-1,0)];p1=C[i];p2=C[i+1];p3=C[min(i+2,k)]
        return 0.5*(2*p1+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3)
    def rad(t): return float(np.interp(t,np.linspace(0,1,len(rads)),rads))
    def F(u,v):
        p=catmull(v); d=unit(catmull(min(v+0.01,1))-catmull(max(v-0.01,0))); ref=V(0,0,1) if abs(d[2])<0.9 else V(1,0,0)
        a1=unit(np.cross(d,ref)); a2=np.cross(a1,d); an=u*math.tau
        r=rad(v)*(1+ridge*math.sin(an*7+v*3))
        return p+r*(math.cos(an)*a1+sq*math.sin(an)*a2)
    grid(g,F,col,n,m,False,True)
    for t,o in ((0,-1),(1,1)):
        c=catmull(t); d=unit(catmull(min(t+0.01,1))-catmull(max(t-0.01,0)))*o
        for i in range(n):
            a,b=F(i/n,t),F((i+1)/n,t)
            if np.linalg.norm(np.cross(a-c,b-c))<1e-9: continue
            if np.dot(np.cross(a-c,b-c),d)<0: a,b=b,a
            addtri(g,[c,a,b],[d]*3,[col(0,t)]*3)

def mechas(a,v): return math.sin(a*11+math.sin(v*7+a*3)*1.4)*0.6+math.sin(a*23-v*5)*0.4
def castanho(k): return np.clip(np.array([112,68,36])*k,0,255)
def pano(k): return np.clip(np.array(LENCO)*k,0,255)
# cabelo bagunçado por baixo do lenco
def cab(u,v):
    a=u*math.tau                       # a=0 atras
    frente=(math.cos(a)<0)
    fim = 0.34+0.52*max(0,math.cos(a))**0.5 if not frente else 0.34-0.1*(-math.cos(a))
    y=HY+0.6-(fim+0.09*abs(math.sin(a*9)))*v
    r=R+0.035+0.09*math.sin(min(v*1.1,1)*math.pi)+0.03*mechas(a,v)
    if v==1 and frente: r=R+0.01
    return V(r*math.sin(a),y,r*math.cos(a))
grid('cabelo',cab,lambda u,v: castanho(1.0+0.16*mechas(u*6,v)-0.1*v),72,12,True,True)
# franja
for x0,x1,yy in ((-0.4,-0.52,0.22),(-0.24,-0.36,0.18),(-0.06,0.02,0.2),(0.12,0.26,0.22),(0.3,0.48,0.24)):
    tubo('cabelo',[(x0*0.7,HY+0.6,-0.6),(x0,HY+0.47,-0.69),(x1,HY+yy+0.12,-0.64)],[0.13,0.125,0.012],lambda u,v: castanho(1.06+0.1*math.sin(u*30)),10,10,0.12,0.6)
# chapeu de pirata (tricornio)
PRETO=(46,38,40); OURO=np.array([214,170,66]); OSSO=np.array([238,233,220])
def preto(k): return np.clip(np.array(PRETO)*k,0,255)
def dupla(g,F,C,nu,nv):
    grid(g,F,C,nu,nv,False,True)
    grid(g,lambda u,v: F(u,v)-V(0,0.022,0),lambda u,v: C(u,v)*0.8,nu,nv,True,True)
BASEY=HY+0.43
def copa(u,v):
    a=u*math.tau; r=0.8*math.cos(v*math.pi/2*0.999)**0.5; return V(r*math.sin(a),BASEY+0.6*math.sin(v*math.pi/2),-r*math.cos(a))
dupla('chapeu',copa,lambda u,v: preto(1.0+0.1*math.sin(u*40+v*13)),64,18)
def aba_p(a,v):
    sobe=((1-math.cos(3*a))/2)**1.2                 # 0 nas tres pontas, 1 nos lados virados
    fora=1.34-0.34*sobe
    r=0.78+(fora-0.78)*v
    return V(r*math.sin(a),BASEY+0.03+(0.62*sobe)*v**1.6,-r*math.cos(a))
dupla('chapeu',lambda u,v: aba_p(u*math.tau,v),lambda u,v: preto(1.08-0.15*v),96,10)
def friso(u,v):
    a=u*math.tau; p=aba_p(a,1.0); return p+V(0.03*math.sin(a)*(v-0.5),0.07*(v-0.5),-0.03*math.cos(a)*(v-0.5))*1.0
dupla('chapeu',friso,lambda u,v: OURO*(1.0+0.15*math.sin(u*120)),96,2)
def fita_c(u,v):
    a=u*math.tau; r=0.81-0.012*v; return V(r*math.sin(a),BASEY+0.04+0.12*v,-r*math.cos(a))
grid('chapeu',fita_c,lambda u,v: np.array([160,44,36]),64,3,False,True)
grid('chapeu',fita_c,lambda u,v: np.array([160,44,36]),64,3,True,True)
# caveira na frente da copa
def bola(g,c,rx,ry,rz,col):
    c=V(*c)
    def F(u,v):
        a=u*math.tau; b=(v-0.5)*math.pi; return c+V(rx*math.cos(b)*math.sin(a),ry*math.sin(b),-rz*math.cos(b)*math.cos(a))
    grid(g,F,lambda u,v: col,18,12,False,True); grid(g,F,lambda u,v: col,18,12,True,True)
CY=BASEY+0.3
for s_ in (-1,1):
    tubo('chapeu',[(-0.22*s_,CY-0.14,-0.77),(0,CY-0.05,-0.8),(0.22*s_,CY+0.06,-0.75)],[0.034,0.028,0.034],lambda u,v: OSSO,8,8)
bola('chapeu',(0,CY+0.02,-0.8),0.12,0.11,0.07,OSSO)
bola('chapeu',(0,CY-0.08,-0.8),0.07,0.06,0.055,OSSO)
for s_ in (-1,1): bola('chapeu',(0.048*s_,CY+0.01,-0.868),0.03,0.034,0.016,np.array([30,24,26]))
# tapa-olho no olho esquerdo dele (-x)
OY=HY+0.095; OA=-0.34
def na_cabeca(a,y,folga): r=R+folga; return V(r*math.sin(a),y,-r*math.cos(a))
def tapa(u,v):
    t=u*math.tau; k=v
    return na_cabeca(OA+0.27*k*math.cos(t),OY+0.15*k*math.sin(t),0.028-0.004*k*k)
grid('tapaolho',tapa,lambda u,v: np.array([24,20,22])*(1.9 if v>0.86 else 1.0),32,5,False,True)
grid('tapaolho',tapa,lambda u,v: np.array([24,20,22])*(1.9 if v>0.86 else 1.0),32,5,True,True)
tira=[(OA-0.1,OY+0.1),(-0.85,HY+0.3),(-1.4,HY+0.45),(-2.2,HY+0.5)]
tubo('tapaolho',[tuple(na_cabeca(a,y,0.02)) for a,y in tira],[0.022]*4,lambda u,v: np.array([30,24,26]),8,20)
tira=[(OA+0.1,OY+0.1),(0.15,HY+0.32),(0.7,HY+0.47),(1.4,HY+0.52)]
tubo('tapaolho',[tuple(na_cabeca(a,y,0.02)) for a,y in tira],[0.022]*4,lambda u,v: np.array([30,24,26]),8,20)
# espada de madeira na mao direita (+x)
def mad(k): return np.clip(np.array([172,122,70])*k,0,255)
tubo('espada',[(1.5,2.04,-0.38),(1.5,2.05,-0.72)],[0.085,0.085],lambda u,v: np.array([92,56,32])*(1.25 if int(v*9)%2 else 1.0),10,18)
tubo('espada',[(1.5,2.05,-0.32),(1.5,2.04,-0.4)],[0.12,0.11],lambda u,v: mad(0.8),12,3)
tubo('espada',[(1.28,2.05,-0.76),(1.5,2.05,-0.76),(1.72,2.05,-0.76)],[0.05,0.07,0.05],lambda u,v: mad(0.72),10,8)
tubo('espada',[(1.5,2.05,-0.8),(1.5,2.07,-1.35),(1.5,2.09,-1.9),(1.5,2.1,-2.2)],[0.095,0.1,0.09,0.008],lambda u,v: mad(1.0+0.12*math.sin(v*40+u*9)),12,26,0.02,0.32)
# ------------- render -------------
TA={}
def arr(t):
    if id(t) not in TA: TA[id(t)]=np.asarray(t.convert('RGBA'),float)
    return TA[id(t)]
def render(eye,tgt,w,h,zoom,ss=2):
    W,H=w*ss,h*ss
    gy=np.linspace(0,1,H)[:,None,None]
    img=np.zeros((H,W,3))+(np.array([168,190,204])*(1-gy)+np.array([112,112,86])*gy)
    z=np.full((H,W),1e9)
    f=unit(tgt-eye); r=unit(np.cross(f,V(0,1,0))); u=np.cross(r,f); foc=H*zoom
    key=unit(V(-0.55,0.65,-0.55)); fill=unit(V(0.8,0.15,-0.4))
    # sombra no chao
    X,Y=np.meshgrid(np.arange(W),np.arange(H))
    d=unit(f)*foc+(X-W/2)[...,None]*r+(H/2-Y)[...,None]*u
    tg=np.where(d[...,1]<-1e-6,-eye[1]/d[...,1],0)
    px=eye[0]+tg*d[...,0]; pz=eye[2]+tg*d[...,2]
    sombra=np.where(tg>0,np.exp(-((px/1.7)**2+(pz/1.1)**2)**1.6),0)
    img*=1-0.45*sombra[...,None]
    for g,p,n,c,uv,tex in sorted(tris,key=lambda t: t[0]=='rosto'):
        if np.dot(np.cross(p[1]-p[0],p[2]-p[0]),eye-p[0])<=0 and g!='rosto': continue
        if g=='rosto' and np.dot(n.mean(0),eye-p.mean(0))<=0: continue
        cam=(p-eye)@np.array([r,u,f]).T
        sx=W/2+foc*cam[:,0]/cam[:,2]; sy=H/2-foc*cam[:,1]/cam[:,2]
        x0,x1=max(int(sx.min()),0),min(int(sx.max())+2,W); y0,y1=max(int(sy.min()),0),min(int(sy.max())+2,H)
        if x0>=x1 or y0>=y1: continue
        XX,YY=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
        den=(sy[1]-sy[2])*(sx[0]-sx[2])+(sx[2]-sx[1])*(sy[0]-sy[2])
        if abs(den)<1e-9: continue
        w0=((sy[1]-sy[2])*(XX-sx[2])+(sx[2]-sx[1])*(YY-sy[2]))/den
        w1=((sy[2]-sy[0])*(XX-sx[2])+(sx[0]-sx[2])*(YY-sy[2]))/den
        w2=1-w0-w1; m=(w0>=-2e-4)&(w1>=-2e-4)&(w2>=-2e-4)
        iz=w0/cam[0,2]+w1/cam[1,2]+w2/cam[2,2]
        dep=1/np.where(m,iz,1)
        if g=='rosto': dep=dep-0.02
        m&=dep<z[y0:y1,x0:x1]
        if not m.any(): continue
        b=np.stack([w0/cam[0,2],w1/cam[1,2],w2/cam[2,2]],-1)[m]*dep[m][:,None]
        b/=b.sum(1,keepdims=True)
        nn=b@n; nn/=np.linalg.norm(nn,axis=1,keepdims=True)
        light=0.58+0.5*np.clip(nn@key,0,1)+0.16*np.clip(nn@fill,0,1)+0.08*np.clip(nn[:,1],0,1)
        if tex is None:
            col=b@c; a=1
        else:
            T=arr(tex); t=b@uv
            tx=np.clip((t[:,0]*(T.shape[1]-1)).astype(int),0,T.shape[1]-1); ty=np.clip((t[:,1]*(T.shape[0]-1)).astype(int),0,T.shape[0]-1)
            s=T[ty,tx]; col=s[:,:3]; a=s[:,3:]/255
        col=col*light[:,None]
        ys,xs=np.nonzero(m); ys+=y0; xs+=x0
        img[ys,xs]=img[ys,xs]*(1-a)+col*a
        if g!='rosto': z[ys,xs]=dep[m]
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS)

C=Image.new('RGB',(2000,800))
C.paste(render(V(0,4.2,-14),V(0,2.75,0),500,800,2.15),(0,0))
C.paste(render(V(10,5,-9),V(0,2.75,-0.5),500,800,2.0),(500,0))
C.paste(render(V(-7,6.5,8),V(0,3.6,0),500,800,2.0),(1000,0))
C.paste(render(V(-2,5.1,-6),V(0,4.2,-0.2),500,800,2.1),(1500,0))
C.save('neto_previa.png')
print(len(tris),'tris')
