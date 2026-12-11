import sys, math
sys.argv=sys.argv[:1]
import bpy, modelar as m, cv2, numpy as np
from mathutils import Vector
def torce(nome,pts,fechado,mt,r=0.026,passo=0.17,seg=5):
    n=len(pts); dist=[0]
    for a,b in zip(pts,pts[1:]): dist.append(dist[-1]+(b-a).length)
    voltas=dist[-1]/passo
    if fechado: voltas=round(voltas)
    for s in range(3):
        out=[]
        for i,p in enumerate(pts):
            t=(pts[(i+1)%n if fechado else min(i+1,n-1)]-pts[(i-1)%n if fechado else max(i-1,0)]).normalized()
            u=t.cross(Vector((0,0,1)))
            if u.length<1e-3: u=t.cross(Vector((1,0,0)))
            u.normalize(); v=t.cross(u).normalized()
            a=dist[i]/dist[-1]*voltas*math.tau+s*math.tau/3
            out.append(p+(u*math.cos(a)+v*math.sin(a))*r)
        m.tubo('%s%d'%(nome,s),out,r,mt[s%2],seg,fechado=fechado)
def volta_ret(mx,my,z,raio=0.12,passo=0.025):  # retângulo arredondado
    pts=[]
    cantos=((mx-raio,my-raio,0),(-mx+raio,my-raio,90),(-mx+raio,-my+raio,180),(mx-raio,-my+raio,270))
    for i,(cx,cy,a0) in enumerate(cantos):
        for k in range(8): a=math.radians(a0+90*k/8); pts.append(Vector((cx+raio*math.cos(a),cy+raio*math.sin(a),z)))
        a=math.radians(a0+90); ini=Vector((cx+raio*math.cos(a),cy+raio*math.sin(a),z))
        nx,ny,b0=cantos[(i+1)%4]; b=math.radians(b0); fim=Vector((nx+raio*math.cos(b),ny+raio*math.sin(b),z))
        q=max(1,int((fim-ini).length/passo))
        for k in range(q): pts.append(ini.lerp(fim,k/q))
    return pts
def corda(mx,my,px,py,ponta,z0):
    mt=(m.mat('fibra',(172,132,82),0,0.9),m.mat('fibra_escura',(130,96,58),0,0.92))
    torce('volta_a',volta_ret(mx,my,z0+0.032),True,mt); torce('volta_b',volta_ret(mx,my,z0-0.032),True,mt)
    def no(z,raio):
        for j,(dz,i) in enumerate(((.03,.02),(-.03,-.02))):
            pts=[Vector((px+raio*math.cos(a),py+raio*math.sin(a),z+dz+i*math.sin(a))) for a in [k*math.tau/24 for k in range(24)]]
            m.tubo('no%d_%.2f'%(j,z),pts,0.03,mt[0],7,fechado=True)
    no(z0,0.06)
    torce('ponta',[Vector((px,py,z0-ponta*i/24)) for i in range(25)],False,mt)
    no(z0-ponta,0.055)
    olho=[Vector((px+0.08*math.sin(a),py,z0-ponta-0.1+0.08*math.cos(a))) for a in [k*math.tau/28 for k in range(28)]]
    m.tubo('olhal',olho,0.026,mt[0],7,fechado=True)
O='/mnt/user-data/outputs/modelos/'
m.OUT=O
m.cena('corda_mao',lambda:corda(0.54,0.54,0,-0.58,0.28,0.2))
m.cena('corda_cintura',lambda:corda(1.05,0.6,-0.9,-0.64,0.22,0.15))
W_,H=1400,700; bg=np.zeros((H,W_,3),np.uint8); bg[:]=(24,28,36)
for i,n in enumerate(('corda_mao_1','corda_cintura_1')):
    im=cv2.imread(O+n+'.png',cv2.IMREAD_UNCHANGED); im=cv2.resize(im,(660,660),interpolation=cv2.INTER_AREA)
    a=im[:,:,3:4].astype(np.uint16); x=30+i*680
    r=bg[0:660,x:x+660].astype(np.uint16); bg[0:660,x:x+660]=((im[:,:,:3].astype(np.uint16)*a+r*(255-a))//255).astype(np.uint8)
for t,x in (('na mao',300),('na cintura',960)): cv2.putText(bg,t,(x,672),cv2.FONT_HERSHEY_DUPLEX,.9,(190,200,214),1,cv2.LINE_AA)
cv2.imwrite(O+'previa_cordas.png',bg)
