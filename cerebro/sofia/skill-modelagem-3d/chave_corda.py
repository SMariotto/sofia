import sys, math
sys.argv=sys.argv[:1]
import bpy, modelar as m, cairocffi as cairo, cv2, numpy as np
from mathutils import Vector
K,W=m.K,m.W
# chave antiga: mesmas medidas no símbolo e no modelo (px, y pra baixo)
ARO=(262,128,60,19); LOBOS=((262,50),(184,128),(340,128)); RL=(24,11)
DENTE=[(276,352),(352,352),(352,384),(322,384),(322,402),(358,402),(358,444),(276,444)]
def anel(nome,cx,cy,r,esp,mt):
    pts=[W(cx+r*math.cos(k*math.tau/40),cy+r*math.sin(k*math.tau/40)) for k in range(40)]
    return m.tubo(nome,pts,esp*K,mt,14,fechado=True)
def chave():
    ferro=m.mat('latao_velho',(172,126,58),0.9,0.38); escuro=m.mat('ferro',(72,52,34),0.8,0.5)
    cx,cy,r,e=ARO; anel('aro',cx,cy,r,e,ferro)
    for i,(x,y) in enumerate(LOBOS): anel('lobo%d'%i,x,y,RL[0],RL[1],ferro)
    anel('miolo',cx,cy,21,8,escuro)
    for a in range(4):
        an=a*math.pi/2+math.pi/4
        m.tubo('raio%d'%a,[W(cx+21*math.cos(an),cy+21*math.sin(an)),W(cx+(r-8)*math.cos(an),cy+(r-8)*math.sin(an))],5*K,escuro,8)
    z=lambda y:(270-y)*K
    # haste torneada com colares
    m.torno('haste',[(rr*K,z(y)) for rr,y in ((20,186),(30,196),(30,212),(19,220),(19,232),(27,240),(27,252),(17,262),(17,440),(24,448),(24,462),(12,474),(3,482))][::-1],ferro,24)
    m.chapa('dente',DENTE,lambda x,y:20,ferro,bevel=4*K)
def corda():
    fibra=m.mat('fibra',(168,128,80),0,0.9); fibra2=m.mat('fibra_escura',(132,98,60),0,0.92)
    R=0.034
    for s in range(3):
        pts=[Vector((R*math.cos(t*math.tau*9+s*math.tau/3),R*math.sin(t*math.tau*9+s*math.tau/3),1.1-2.2*t)) for t in [i/140 for i in range(141)]]
        m.tubo('corda%d'%s,pts,0.034,fibra if s else fibra2,6)
    def volta(nome,z,raio,esp,incl):
        pts=[Vector((raio*math.cos(a),raio*math.sin(a),z+incl*math.sin(a))) for a in [k*math.tau/28 for k in range(28)]]
        m.tubo(nome,pts,esp,fibra,8,fechado=True)
    for j,(z,i) in enumerate(((-1.06,.03),(-1.12,-.025),(-1.18,.02))): volta('no%d'%j,z,0.075,0.036,i)
    pts=[Vector((0.16*math.sin(a),0,1.26-0.16*math.cos(a))) for a in [k*math.tau/36 for k in range(36)]]
    m.tubo('laco',pts,0.036,fibra,8,fechado=True)
    for j,z in enumerate((1.08,1.03)): volta('amarra%d'%j,z,0.068,0.026,.012)
m.OUT='/mnt/user-data/outputs/modelos/'
m.cena('chave',chave); m.cena('corda',corda)
# símbolo 2D da chave, no mesmo estilo dos outros
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,512,512); c=cairo.Context(s)
c.translate(256,256); c.rotate(math.radians(38)); c.translate(-262,-266)
c.set_source_rgba(1,1,1,1); c.set_line_cap(cairo.LINE_CAP_ROUND)
def circ(x,y,r,l): c.new_path(); c.arc(x,y,r,0,math.tau); c.set_line_width(l); c.stroke()
cx,cy,r,e=ARO
for x,y in LOBOS: circ(x,y,RL[0],24)
circ(cx,cy,r,36); c.new_path(); c.arc(cx,cy,17,0,math.tau); c.fill()
def barra(x,y,w,h): c.rectangle(x,y,w,h); c.fill()
barra(244,186,36,282); barra(228,196,68,20); barra(232,236,60,18)
c.new_path(); [c.line_to(x,y) for x,y in DENTE]; c.close_path(); c.fill()
c.new_path(); c.arc(262,466,18,0,math.tau); c.fill()
s.write_to_png('/mnt/user-data/outputs/modelos/icone_chave.png')
# folha de prévia
O='/mnt/user-data/outputs/modelos/'
W_,H=1980,700; bg=np.zeros((H,W_,3),np.uint8); bg[:]=(24,28,36)
def poe(f,x,y,t,cor=None):
    im=cv2.imread(f,cv2.IMREAD_UNCHANGED); im=cv2.resize(im,(t,t),interpolation=cv2.INTER_AREA)
    a=im[:,:,3:4].astype(np.uint16); rgb=im[:,:,:3].astype(np.uint16)
    if cor: rgb=np.zeros_like(rgb)+np.array(cor,np.uint16)
    r=bg[y:y+t,x:x+t].astype(np.uint16); bg[y:y+t,x:x+t]=((rgb*a+r*(255-a))//255).astype(np.uint8)
poe(O+'chave_1.png',0,30,640); poe(O+'icone_chave.png',680,150,360,(204,232,242)); poe(O+'corda_0.png',1100,30,640)
poe(O+'corda_1.png',1480,30,500)
for txt,x in (('chave 3D',250),('chave 2D',800),('corda do lampiao',1380)): cv2.putText(bg,txt,(x,672),cv2.FONT_HERSHEY_DUPLEX,.9,(190,200,214),1,cv2.LINE_AA)
cv2.imwrite(O+'previa_chave_corda.png',bg)
