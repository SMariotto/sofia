import numpy as np, math, json, struct
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(11)
def V(*a): return np.array(a,float)
def unit(a): n=np.linalg.norm(a); return a/n if n else a
SKIN=(231,180,142); SHIRT=(229,216,186); VEST=(122,52,36); PANT=(92,80,66); BOOT=(76,48,28); BRASS=(212,166,70)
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
def tronco(face):
    w={'F':128,'B':128,'R':64,'L':64}[face]; img=base(w,128,SHIRT)
    d=ImageDraw.Draw(img)
    if face=='F':
        # pescoco e gola
        P(d,[(46,0),(82,0),(64,24)],fill=sh(SKIN,0.9))
        for s in (-1,1):
            gx=lambda x: 64+s*x
            P(d,[(gx(19),0),(gx(30),4),(gx(14),25),(gx(2),22)],fill=sh(SHIRT,1.07),outline=sh(SHIRT,0.66),width=S)
        L(d,[(64,26),(64,112)],sh(SHIRT,0.78),1.2); L(d,[(70,26),(70,112)],sh(SHIRT,0.86),0.8)
        for y in (38,58,78,98): button(d,67,y,3.2)
        for s in (-1,1):
            f=lambda p: [(64+s*x,y) for x,y in p]
            vest=f([(64,0),(30,0),(24,18),(18,52),(12,88),(14,114),(30,104),(64,112)])
            soft(img,f([(30,0),(20,20),(8,96),(9,115),(20,108),(18,60),(34,6)]),(50,20,8),120,2)
            m=Image.new('L',img.size,0); ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in vest],fill=255)
            img.paste(base(128,128,VEST,0.09,0.09),(0,0),m); d=ImageDraw.Draw(img)
            L(d,f([(30,0),(24,18),(18,52),(12,88),(14,114),(30,104),(64,112)]),sh(VEST,0.55),2.2)
            L(d,f([(34,1),(28,19),(22,52),(16,87),(18,108)]),sh(VEST,1.45),1.0)
            for a,b in zip(f([(37,2),(31,20),(25,53),(20,86),(21,104)]),f([(31,20),(25,53),(20,86),(21,104),(30,99)])): stitch(d,a,b,(214,160,112))
            soft(img,f([(58,20),(44,40),(54,70),(62,40)]),(60,24,10),70,4); d=ImageDraw.Draw(img)
        # bolsos e corrente de relogio
        for x0 in (9,91):
            d.rounded_rectangle([x0*S,76*S,(x0+28)*S,96*S],3*S,fill=sh(VEST,0.86),outline=sh(VEST,0.5),width=S)
            d.rectangle([x0*S,76*S,(x0+28)*S,82*S],fill=sh(VEST,1.1),outline=sh(VEST,0.5),width=S); button(d,x0+14,79,2.4)
        pts=[(88,72),(84,82),(78,85),(72,78),(68,60)]
        for a,b in zip(pts,pts[1:]):
            for i in range(4):
                p=np.array(a)+(np.array(b)-a)*i/4; E_(d,p[0],p[1],1.5,1.5,outline=BRASS,width=S)
    elif face=='B':
        P(d,[(0,0),(128,0),(116,60),(118,112),(10,112),(12,60)],fill=sh(VEST,0.92))
        m=Image.new('L',img.size,0); ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in [(2,0),(126,0),(114,60),(117,112),(11,112),(14,60)]],fill=255)
        img.paste(base(128,128,sh(VEST,0.92),0.09,0.09),(0,0),m); d=ImageDraw.Draw(img)
        L(d,[(64,0),(64,112)],sh(VEST,0.6),1.4); stitch(d,(60,2),(60,108),(200,148,104))
        d.rounded_rectangle([46*S,74*S,82*S,84*S],3*S,fill=sh(VEST,0.7)); button(d,56,79,2.6); button(d,72,79,2.6)
    else:
        P(d,[(14,0),(50,0),(62,112),(2,112)],fill=sh(VEST,0.85)); L(d,[(14,0),(2,112)],sh(VEST,0.55),1.6); L(d,[(50,0),(62,112)],sh(VEST,0.55),1.6)
    soft(img,[(0,96),(w,96),(w,112),(0,112)],(40,20,10),60,4)
    belt(img,112); d=ImageDraw.Draw(img)
    if face=='F':
        d.rounded_rectangle([52*S,110*S,76*S,127*S],3*S,fill=BRASS,outline=sh(BRASS,0.5),width=S)
        d.rounded_rectangle([57*S,114*S,71*S,123*S],2*S,fill=(64,40,22)); L(d,[(57,118.5),(70,118.5)],sh(BRASS,1.25),1.6)
    return img
def braco(face):
    img=base(64,128,SHIRT,0.08); d=ImageDraw.Draw(img)
    for y,k in ((52,0.84),(60,1.07),(66,0.86)): soft(img,[(0,y),(30,y+6),(64,y-2),(64,y+3),(30,y+11),(0,y+5)],sh(SHIRT,k),110,2.2)
    soft(img,[(0,0),(64,0),(64,14),(0,14)],(90,70,40),60,4); d=ImageDraw.Draw(img)
    d.rectangle([0,84*S,64*S,98*S],fill=sh(SHIRT,0.93)); L(d,[(0,84),(64,84)],sh(SHIRT,0.66),1.6); L(d,[(0,98),(64,98)],sh(SHIRT,0.62),2)
    stitch(d,(0,88),(64,88),sh(SHIRT,0.6)); button(d,32,91,2.4)
    d.rectangle([0,99*S,64*S,128*S],fill=SKIN); soft(img,[(0,99),(64,99),(64,104),(0,104)],(120,70,40),110,1.5); d=ImageDraw.Draw(img)
    if face in ('F','L','R'):
        for x in (18,32,46): L(d,[(x,117),(x,128)],sh(SKIN,0.76),1.3)
        L(d,[(6,113),(58,113)],sh(SKIN,0.9),1)
    return img
def perna(face,lado):
    img=base(64,128,PANT,0.09,0.08); d=ImageDraw.Draw(img)
    L(d,[(32,0),(32,86)],sh(PANT,1.18),1.2); L(d,[(35,0),(35,86)],sh(PANT,0.82),1)
    for y in (46,54): soft(img,[(4,y),(32,y+5),(60,y),(60,y+3),(32,y+9),(4,y+3)],sh(PANT,0.78),110,2)
    d=ImageDraw.Draw(img)
    if face=='F' and lado=='E':
        d.rectangle([14*S,38*S,44*S,66*S],fill=(150,116,76)); 
        for a,b in (((14,38),(44,38)),((44,38),(44,66)),((44,66),(14,66)),((14,66),(14,38))): stitch(d,a,b,(70,46,26),6,3.4,1.4)
    # bota
    d.rectangle([0,88*S,64*S,128*S],fill=BOOT)
    img2=base(64,40,BOOT,0.12,0.12); img.paste(img2,(0,88*S)); d=ImageDraw.Draw(img)
    d.rectangle([0,86*S,64*S,95*S],fill=sh(BOOT,1.35)); L(d,[(0,95),(64,95)],sh(BOOT,0.5),1.8); stitch(d,(0,90.5),(64,90.5),(214,170,120))
    if face=='F':
        for y in (100,107,114):
            L(d,[(24,y),(40,y+5)],(214,176,124),1.3); L(d,[(40,y),(24,y+5)],(214,176,124),1.3)
            for x in (23,41): E_(d,x,y,1.8,1.8,fill=BRASS)
    d.rectangle([0,120*S,64*S,128*S],fill=(40,26,16)); L(d,[(0,120),(64,120)],(160,118,76),1.2)
    soft(img,[(0,0),(64,0),(64,8),(0,8)],(20,12,6),90,2)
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
template('shirt').save('velho_camisa.png'); template('pants').save('velho_calca.png')
# rosto (decal transparente)
def rosto():
    img=Image.new('RGBA',(128*S,128*S),(0,0,0,0)); d=ImageDraw.Draw(img)
    for s in (-1,1):
        cx=64+s*23
        soft(img,[(cx-10,70),(cx+10,70),(cx+8,80),(cx-8,80)],(226,110,90),90,4); d=ImageDraw.Draw(img)
        E_(d,cx,55,7.2,9.2,fill=(48,30,22)); E_(d,cx+2.2,51.5,2.4,2.8,fill=(255,255,255)); E_(d,cx-2.2,58.5,1.2,1.4,fill=(255,255,255,200))
        L(d,[(cx-10,48),(cx-3,43.5),(cx+7,46)],(130,86,66),1.6)
        for dy,ln in ((-3,6),(3,5)): L(d,[(cx+s*11,57+dy),(cx+s*(11+ln),57+dy*2.2)],(168,112,84),1.1)
        L(d,[(cx-7,68),(cx,70.5),(cx+7,68)],(190,132,102),1)
    for y,w in ((20,26),(27,18)): L(d,[(64-w,y+2),(64,y),(64+w,y+2)],(186,128,98),1.1)
    L(d,[(61,58),(59,70),(62,74),(68,73)],(172,112,84),1.8)
    return img.resize((256,256),Image.LANCZOS)
FACE=rosto(); FACE.save('velho_rosto.png')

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
# ------------- barba, bigode, sobrancelhas, cabelo -------------
def white(k): return np.clip(np.array([236,233,226])*k,0,255)
def mechas(a,v): return math.sin(a*17+math.sin(v*7+a*3)*1.4)*0.6+math.sin(a*31-v*5)*0.4
A=1.75
def barba(u,v):
    a=(u*2-1)*A; s=abs(a)/A
    top=HY-0.30+0.34*s**2.2                      # linha da boca ate a costeleta
    bot=HY-1.27+0.92*s**1.35 - 0.05*abs(math.sin(a*6))*(1-s*0.7)
    y=top+(bot-top)*v
    bulge=math.sin(min(v*1.25,1)*math.pi)**0.7
    r=R+0.015+(0.27*(1-s**2)+0.04)*bulge+0.028*mechas(a,v)*(0.3+bulge)
    if v==0 or u in (0,1): r=R-0.09
    z=-r*math.cos(a); x=r*math.sin(a)
    z-=0.12*max(0,v-0.55)*(1-s)
    return V(x,y,z)
grid('barba',barba,lambda u,v: white(1.0+0.07*mechas((u*2-1)*A,v)-0.14*v*v),84,26,False)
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
for s in (-1,1):
    tubo('barba',[(-s*0.05,HY-0.25,-0.75),(s*0.2,HY-0.22,-0.82),(s*0.4,HY-0.34,-0.72),(s*0.55,HY-0.5,-0.58),(s*0.66,HY-0.46,-0.5)],[0.1,0.13,0.095,0.045,0.006],lambda u,v: white(1.05+0.05*math.sin(u*44)),18,28,0.09,0.75)
    tubo('barba',[(s*0.07,HY+0.2,-0.65),(s*0.22,HY+0.27,-0.66),(s*0.37,HY+0.24,-0.58),(s*0.48,HY+0.15,-0.47)],[0.025,0.075,0.055,0.006],lambda u,v: white(1.03+0.06*math.sin(u*38)),14,16,0.12,0.7)
def cabelo(u,v):
    a=math.pi+(u*2-1)*1.72
    y=HY+0.5-(0.78+0.05*math.sin(a*13))*v
    r=R+0.03+0.075*math.sin(min(v*1.1,1)*math.pi)+0.022*mechas(a,v)
    if v==0 or u in (0,1): r=R-0.09
    return V(r*math.sin(a),y,-r*math.cos(a))
grid('barba',cabelo,lambda u,v: white(0.93+0.08*mechas(u*5,v)),60,12,False)
# ------------- chapeu de palha -------------
def palha(u,v,esc=1.0):
    a=u*math.tau
    k=1.0+0.09*math.sin(v*120)+0.07*math.sin(a*70+v*30)*math.sin(v*61)+rng.uniform(-0.035,0.035)
    return np.clip(np.array([219,181,100])*k*esc,0,255)
TY=HY+0.45
def inclina(p):
    t=-0.09; y,z=p[1]-TY,p[2]; return V(p[0],TY+y*math.cos(t)-z*math.sin(t),y*math.sin(t)+z*math.cos(t))
PROF=[(0.0,0.74),(0.28,0.725),(0.5,0.66),(0.63,0.5),(0.665,0.25),(0.68,0.04),(0.74,0.0),(0.95,-0.015),(1.14,-0.03),(1.28,0.015),(1.34,0.06)]
def prof(v,dy=0):
    r,y=zip(*PROF); t=np.linspace(0,1,len(PROF)); return float(np.interp(v,t,r)),float(np.interp(v,t,y))+dy
def chapeu(dy,sg):
    def F(u,v):
        a=u*math.tau; r,y=prof(v,dy)
        w=max(0,v-0.65)*(0.17*math.sin(a*2+0.6)+0.04*math.sin(a*5))
        return inclina(V(r*math.cos(a),TY+y+w,r*math.sin(a)))
    return F
grid('chapeu',chapeu(0,1),palha,64,40,True,True)
grid('chapeu',chapeu(-0.045,-1),lambda u,v: palha(u,v,0.78),64,40,False,True)
def anel(u,v):
    a=u*math.tau; rv,y=PROF[-1][0],PROF[-1][1]
    w=0.35*(0.17*math.sin(a*2+0.6)+0.04*math.sin(a*5))
    return inclina(V(rv*math.cos(a),TY+y+w-0.045*v,rv*math.sin(a)))
grid('chapeu',anel,lambda u,v: (176,138,70),64,2,False,True)
def fita(u,v):
    a=u*math.tau; r=0.69-0.02*v; return inclina(V(r*math.cos(a),TY+0.05+0.19*v,r*math.sin(a)))
grid('chapeu',fita,lambda u,v: np.array([128,50,36])*(1.25 if 0.42<v<0.58 else 1.0),64,8,False,True)
# ------------- bengala (na mao direita do boneco, x=-1.5) -------------
def madeira(u,v): return np.clip(np.array([118,76,42])*(1+0.18*math.sin(u*19+math.sin(v*23)*2)+0.08*math.sin(v*90+u*6)),0,255)
tubo('bengala',[(1.62,0.12,-0.86),(1.62,0.9,-0.84),(1.6,1.7,-0.8),(1.58,2.35,-0.7),(1.56,2.62,-0.6),(1.55,2.66,-0.42),(1.55,2.5,-0.32)],[0.065,0.08,0.092,0.105,0.115,0.108,0.09],madeira,14,40,0.03)
tubo('bengala',[(1.62,0.0,-0.86),(1.62,0.2,-0.857)],[0.095,0.088],lambda u,v: np.array([196,154,66]),14,3)
tubo('bengala',[(1.57,2.27,-0.72),(1.57,2.37,-0.69)],[0.125,0.127],lambda u,v: np.array([196,154,66]),14,3)

tris[:]=[(g,p+(np.array([0,0,0.05]) if g=='bengala' else 0),n,c,uv,t) for g,p,n,c,uv,t in tris]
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
C=Image.new('RGB',(1500,800))
C.paste(render(V(0,4.2,-14),V(0,2.75,0),500,800,2.15),(0,0))
C.paste(render(V(-8,5,-11),V(0,2.75,0),500,800,2.15),(500,0))
C.paste(render(V(-2,5.1,-6),V(0,4.2,-0.2),500,800,2.1),(1000,0))
C.save('previa.png')
print(len(tris),'tris')
