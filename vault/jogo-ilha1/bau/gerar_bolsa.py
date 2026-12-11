import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
rng=np.random.default_rng(5)
S=1024
A=np.zeros((S,S,4),float); A[...,:3]=(40,28,18)
def vnoise(h,w,cell):
    g=rng.random((h//cell+2,w//cell+2))
    return np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize(((w//cell+2)*cell,(h//cell+2)*cell),Image.BICUBIC),float)[:h,:w]/255-0.5
def grid(w,h): return np.meshgrid(np.arange(w)+0.5,np.arange(h)+0.5)
def rbox(X,Y,cx,cy,hw,hh,r):
    qx=np.abs(X-cx)-(hw-r); qy=np.abs(Y-cy)-(hh-r)
    return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
def circ(X,Y,cx,cy,r): return np.hypot(X-cx,Y-cy)-r
def seg(X,Y,a,b,r):
    ax,ay=a; bx,by=b; dx,dy=bx-ax,by-ay
    t=np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy),0,1)
    return np.hypot(X-ax-t*dx,Y-ay-t*dy)-r
LD=np.array([-0.45,-0.65,0.61]); LD/=np.linalg.norm(LD)
def paint(C,d,color,bevel=6,grain=0.0,spec=0.0,cell=4,flat=False,inset=False,alpha=1.0):
    h,w=d.shape
    t=np.clip(-d/max(bevel,0.01),0,1); H=np.sin(t*math.pi/2)*bevel
    if inset: H=-H
    gy,gx=np.gradient(H)
    n=np.dstack([-gx,-gy,np.ones_like(H)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    lam=np.clip(n@LD,0,1)
    shade=1.0 if flat else (0.45+0.9*lam)[...,None]
    col=np.array(color,float)*np.ones((h,w,3))*shade
    if grain: col*=(1+grain*(vnoise(h,w,cell)+0.6*vnoise(h,w,cell*5)+0.4*vnoise(h,w,2)))[...,None]
    if spec: col+=spec*(np.clip(n@LD,0,1)**14)[...,None]*np.array([255,236,180])/2
    a=np.clip(0.5-d,0,1)*alpha
    C[...,:3]=C[...,:3]*(1-a[...,None])+np.clip(col,0,255)*a[...,None]
    C[...,3]=a*255+C[...,3]*(1-a)
BRASS=(176,128,56); LEATHER=(76,47,28); DARK=(34,23,15)
def frame(C,X,Y,w,h,r,fill,border=10,stitch=True,fill_grain=0.28):
    cx,cy,hw,hh=w/2,h/2,w/2-4,h/2-4
    o=rbox(X,Y,cx,cy,hw,hh,r)
    paint(C,o,BRASS,5,0.22,0.8,3)
    inner=rbox(X,Y,cx,cy,hw-border,hh-border,max(r-border,4))
    paint(C,inner-3,(48,30,16),3,0.1)
    paint(C,inner,fill,10,fill_grain,0.05,3,inset=False)
    if stitch:
        s=rbox(X,Y,cx,cy,hw-border-11,hh-border-11,max(r-border-11,4))
        dash=((np.floor((X+Y)/9)%2)==0)
        paint(C,np.where(dash,np.abs(s)-1.4,5),(196,160,104),1.4,0.1)
def region(x,y,w,h,fn):
    C=np.zeros((h,w,4)); C[...,:3]=(60,40,24)
    X,Y=grid(w,h); fn(C,X,Y,w,h); A[y:y+h,x:x+w]=C
def rivet(C,X,Y,x,y,r=7):
    paint(C,circ(X,Y,x+1.5,y+2,r+1),(20,12,6),1,alpha=0.6)
    paint(C,circ(X,Y,x,y,r),(206,160,78),r,0.1,1.0)
# painel
def painel(C,X,Y,w,h):
    frame(C,X,Y,w,h,30,LEATHER,12)
    for cx,cy,sx,sy in ((0,0,1,1),(w,0,-1,1),(0,h,1,-1),(w,h,-1,-1)):
        c=np.minimum(seg(X,Y,(cx+sx*16,cy+sy*16),(cx+sx*58,cy+sy*16),11),seg(X,Y,(cx+sx*16,cy+sy*16),(cx+sx*16,cy+sy*58),11))
        c=np.minimum(c,circ(X,Y,cx+sx*21,cy+sy*21,19))
        paint(C,c,(190,142,66),7,0.2,0.9,3)
        rivet(C,X,Y,cx+sx*21,cy+sy*21,6)
region(0,0,512,384,painel)
# pergaminho
def perg(C,X,Y,w,h):
    wob=vnoise(h,w,14)*5+vnoise(h,w,4)*2
    d=rbox(X,Y,w/2,h/2,w/2-8,h/2-8,10)+wob
    paint(C,d,(214,188,140),9,0.13,0,6)
    edge=np.clip(1+d/46,0,1)
    m=(d<0)
    C[...,:3]*=np.where(m,1-0.34*edge**2,1)[...,None]
    stain=np.clip(vnoise(h,w,52)*1.6,0,1)
    C[...,:3]*=np.where(m,1-0.14*stain,1)[...,None]
region(520,0,320,384,perg)
# placa do titulo
def placa(C,X,Y,w,h):
    frame(C,X,Y,w,h,26,(96,58,32),9)
    rivet(C,X,Y,34,h/2); rivet(C,X,Y,w-34,h/2)
region(0,392,384,96,placa)
# espacos
def slot(sel):
    def f(C,X,Y,w,h):
        if sel: paint(C,rbox(X,Y,80,80,79,79,24),(255,206,110),2,flat=True,alpha=0.55)
        paint(C,rbox(X,Y,80,80,72,72,20),(214,166,80) if sel else (140,102,48),6,0.2,0.9 if sel else 0.5,3)
        paint(C,rbox(X,Y,80,80,62,62,13),(74,50,30) if sel else (50,33,21),16,0.22,0,4,inset=True)
        for x,y in ((16,16),(144,16),(16,144),(144,144)): rivet(C,X,Y,x,y,5)
    return f
region(0,496,160,160,slot(False)); region(168,496,160,160,slot(True))
# fechar
def fechar(C,X,Y,w,h):
    paint(C,circ(X,Y,48,48,44),BRASS,7,0.2,0.9,3); paint(C,circ(X,Y,48,48,33),(112,38,28),10,0.2,0.2)
    paint(C,np.minimum(seg(X,Y,(36,36),(60,60),5),seg(X,Y,(60,36),(36,60),5)),(242,222,180),4)
region(336,496,96,96,fechar)
# medalhao da bolsa
def bolsa(C,X,Y,w,h):
    paint(C,circ(X,Y,96,96,89),BRASS,9,0.2,0.9,3); paint(C,circ(X,Y,96,96,75),(48,31,20),12,0.25,0,4,inset=True)
    paint(C,np.abs(circ(X,Y,96,76,30))-6+np.where(Y>76,40,0),(120,76,40),5,0.2,0.3)
    body=rbox(X,Y,96,111,47,38,17)
    paint(C,body+0,(22,14,8),1,alpha=0.5)
    paint(C,rbox(X,Y,96,109,46,37,17),(150,94,48),12,0.28,0.2,3)
    flap=np.maximum(rbox(X,Y,96,92,49,24,14),-(Y-74))
    paint(C,flap,(172,110,58),8,0.25,0.25,3)
    paint(C,np.maximum(np.abs(flap+6)-1.1,np.where((np.floor(X/7)%2)==0,-1,5)),(232,200,140),1)
    paint(C,rbox(X,Y,96,112,10,16,4),(110,68,34),4,0.2)
    paint(C,np.abs(rbox(X,Y,96,116,10,9,3))-3,(220,176,90),3,0,1.0)
region(440,496,192,192,bolsa)
# chave
def chave(C,X,Y,w,h):
    def shape(dx=0,dy=0):
        x,y=X-dx,Y-dy
        d=np.abs(circ(x,y,58,134,30))-11
        d=np.minimum(d,seg(x,y,(80,112),(150,42),9))
        d=np.minimum(d,np.abs(circ(x,y,86,106,0))-14)
        d=np.minimum(d,seg(x,y,(144,48),(166,70),8)); d=np.minimum(d,seg(x,y,(126,66),(142,82),8))
        return np.minimum(d,circ(x,y,152,40,11))
    paint(C,shape(5,7),(10,6,2),8,flat=True,alpha=0.45)
    paint(C,shape(),(196,150,70),8,0.35,0.9,3)
    rust=np.clip(vnoise(h,w,13)*2.4,0,1)*(shape()<-1)
    C[...,:3]=C[...,:3]*(1-0.55*rust[...,None])+np.array([128,66,30])*0.55*rust[...,None]
region(640,496,192,192,chave)
atlas=Image.fromarray(np.clip(A,0,255).astype(np.uint8),'RGBA'); atlas.save('inv_atlas_v1.png')

# ---- previa em cima de um print do jogo
import glob
bg=Image.open(glob.glob('/tmp/claude-tool-results/2a8c2f37-db2b-50d1-b160-182de535e10b/*1796935732771*.jpg')[0]).convert('RGB')
clean=Image.open(glob.glob('/tmp/claude-tool-results/2a8c2f37-db2b-50d1-b160-182de535e10b/*1796935718263*.jpg')[0]).convert('RGB')
k=2
bg=clean.resize((clean.width*k,clean.height*k),Image.LANCZOS).convert('RGBA')
# tapa o botao e o aviso antigos
for box in ((498,124,810,176),):
    b=tuple(v*k for v in box); h_=b[3]-b[1]
    bg.paste(bg.crop((b[0],b[3]+6,b[2],b[3]+6+h_)),b[:2])
bg=Image.blend(bg,Image.new('RGBA',bg.size,(10,6,3,255)),0.35)
def piece(x,y,w,h): return atlas.crop((x,y,x+w,y+h))
def put(img,x,y,w,h): bg.alpha_composite(img.resize((int(w*k),int(h*k)),Image.LANCZOS),(int(x*k),int(y*k)))
def nine(src,w,h,c,sc):
    W,H=int(w*k),int(h*k); cc=int(c*sc*k); out=Image.new('RGBA',(W,H))
    sw,sh=src.size
    xs=[(0,c,0,cc),(c,sw-c,cc,W-cc),(sw-c,sw,W-cc,W)]; ys=[(0,c,0,cc),(c,sh-c,cc,H-cc),(sh-c,sh,H-cc,H)]
    for a,b,p,q in xs:
        for d,e,r,s in ys: out.paste(src.crop((a,d,b,e)).resize((q-p,s-r),Image.LANCZOS),(p,r))
    return out
def text(x,y,t,sz,fill,anchor='mm',stroke=True):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',int(sz*k))
    ImageDraw.Draw(bg).text((x*k,y*k),t,font=F,fill=fill,anchor=anchor,stroke_width=3 if stroke else 0,stroke_fill=(40,26,18))
CREME=(244,232,208); TINTA=(70,44,24)
PX,PY,PW,PH=394,64,520,340
bg.alpha_composite(nine(piece(0,0,512,384),PW,PH,70,0.62),(PX*k,PY*k))
put(piece(0,392,384,96),PX+PW/2-100,PY-26,200,50); text(PX+PW/2,PY-1,'Bolsa',22,CREME)
put(piece(336,496,96,96),PX+PW-30,PY-16,44,44)
for i in range(6):
    c,r=i%2,i//2; x=PX+34+c*90; y=PY+42+r*90
    put(piece(168 if i==0 else 0,496,160,160),x,y,84,84)
    if i==0: put(piece(640,496,192,192),x+8,y+8,68,68)
put(piece(520,0,320,384),PX+226,PY+36,262,278)
put(piece(640,496,192,192),PX+297,PY+54,120,120)
text(PX+357,PY+190,'Chave antiga',19,TINTA,stroke=False)
ImageDraw.Draw(bg).line([((PX+282)*k,(PY+208)*k),((PX+432)*k,(PY+208)*k)],fill=(120,84,46),width=3)
for i,l in enumerate(['Pesada e enferrujada.','Abre alguma coisa','nesta ilha.']): text(PX+357,PY+232+i*22,l,13,TINTA,stroke=False)
put(piece(440,496,192,192),12,222,70,70); text(47,300,'B',13,CREME)
bg.convert('RGB').resize((1308,466),Image.LANCZOS).save('previa_bolsa_peq.png'); bg.convert('RGB').save('previa_bolsa.png')
