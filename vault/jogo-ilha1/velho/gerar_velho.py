import math,random,json,struct,sys
import numpy as np
rng=random.Random(7)
def V(*a): return np.array(a,float)
def unit(a): n=np.linalg.norm(a); return a/n if n else a
parts={k:[] for k in ('cabeca','tronco','braco_e','braco_d','perna_e','perna_d')}
def tri(g,a,b,c,cols,centro):
    n=np.cross(b-a,c-a)
    if np.dot(n,(a+b+c)/3-centro)<0: b,c=c,b; cols=(cols[0],cols[2],cols[1])
    parts[g].append((a,b,c,cols))
def noise(p,col,grain_axis,amp):
    q=[p[0]*5.1,p[1]*5.1,p[2]*5.1]; q[grain_axis]*=0.09
    v=math.sin(q[0]*1.7+q[1]*2.3+q[2]*1.9)*0.5+math.sin(q[0]*4.1-q[1]*3.7+q[2]*3.3)*0.3+rng.uniform(-0.25,0.25)
    return np.clip(np.array(col)*(1+v*amp),0,255)
def quad(g,p0,p1,p2,p3,col,centro,axis=0,amp=0.1,nu=1,nv=1):
    def P(u,v): return (p0*(1-u)+p1*u)*(1-v)+(p3*(1-u)+p2*u)*v
    for i in range(nu):
        for j in range(nv):
            a,b,c,d=P(i/nu,j/nv),P((i+1)/nu,j/nv),P((i+1)/nu,(j+1)/nv),P(i/nu,(j+1)/nv)
            ca,cb,cc,cd=[noise(x,col,axis,amp) for x in (a,b,c,d)]
            tri(g,a,b,c,(ca,cb,cc),centro); tri(g,a,c,d,(ca,cc,cd),centro)
def box(g,c,s,col,ch=0.06,axis=0,amp=0.1,sub=True):
    """caixa chanfrada"""
    c=V(*c); h=V(*s)/2; ch=min(ch,min(h)*0.8)
    def pt(sx,sy,sz,ax):
        p=[sx*(h[0]-(0 if ax==0 else ch)),sy*(h[1]-(0 if ax==1 else ch)),sz*(h[2]-(0 if ax==2 else ch))]
        return c+V(*p)
    n=lambda L: max(1,int(L/0.22)) if sub else 1
    for ax in range(3):
        u,v=[i for i in range(3) if i!=ax]
        for sg in (-1,1):
            q=[]
            for su,sv in ((-1,-1),(1,-1),(1,1),(-1,1)):
                s_=[0,0,0]; s_[ax]=sg; s_[u]=su; s_[v]=sv; q.append(pt(*s_,ax))
            quad(g,*q,col,c,axis,amp,n(2*h[u]),n(2*h[v]))
    # chanfros
    edge=np.clip(np.array(col)*1.18,0,255)
    for a,b in ((0,1),(0,2),(1,2)):
        k=3-a-b
        for sa in (-1,1):
            for sb in (-1,1):
                s0=[0,0,0]; s0[a]=sa; s0[b]=sb
                s0[k]=-1; s1=list(s0); s1[k]=1
                quad(g,pt(*s0,a),pt(*s1,a),pt(*s1,b),pt(*s0,b),edge,c,axis,amp)
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                tri(g,pt(sx,sy,sz,0),pt(sx,sy,sz,1),pt(sx,sy,sz,2),(edge,edge,edge),c)
def dome(g,c,n,r,col):
    c=V(*c); n=unit(V(*n)); ref=V(0,1,0) if abs(n[1])<0.9 else V(1,0,0)
    u=unit(np.cross(ref,n)); v=np.cross(n,u)
    ring=[c+r*(math.cos(i*math.tau/7)*u+math.sin(i*math.tau/7)*v) for i in range(7)]
    mid=[c+r*0.65*(math.cos(i*math.tau/7)*u+math.sin(i*math.tau/7)*v)+n*r*0.5 for i in range(7)]
    top=c+n*r*0.7; col=V(*col); hi=np.clip(col*1.35,0,255)
    for i in range(7):
        j=(i+1)%7
        tri(g,ring[i],ring[j],mid[j],(col,col,col),c-n*r); tri(g,ring[i],mid[j],mid[i],(col,col,col),c-n*r); tri(g,mid[i],mid[j],top,(col,col,hi),c-n*r)

def glb(path,tris,nome):
    pos=[];nor=[];col=[]
    for a,b,c,k in tris:
        n=unit(np.cross(b-a,c-a))
        for p,q in zip((a,b,c),k):
            pos+=list(p); nor+=list(n); col+=[q[0]/255,q[1]/255,q[2]/255,1.0]
    nv=len(pos)//3
    blobs=[struct.pack('<%df'%len(x),*x) for x in (pos,nor,col)]
    views=[];off=0
    for b in blobs:
        views.append({"buffer":0,"byteOffset":off,"byteLength":len(b),"target":34962}); off+=len(b)
    mn=[min(pos[i::3]) for i in range(3)]; mx=[max(pos[i::3]) for i in range(3)]
    j={"asset":{"version":"2.0"},"scene":0,"scenes":[{"nodes":[0]}],"nodes":[{"mesh":0,"name":nome}],
       "meshes":[{"name":nome,"primitives":[{"attributes":{"POSITION":0,"NORMAL":1,"COLOR_0":2}}]}],
       "accessors":[{"bufferView":0,"componentType":5126,"count":nv,"type":"VEC3","min":mn,"max":mx},
                    {"bufferView":1,"componentType":5126,"count":nv,"type":"VEC3"},
                    {"bufferView":2,"componentType":5126,"count":nv,"type":"VEC4"}],
       "bufferViews":views,"buffers":[{"byteLength":off}]}
    js=json.dumps(j).encode(); js+=b' '*((4-len(js)%4)%4); bin_=b''.join(blobs)
    total=12+8+len(js)+8+len(bin_)
    open(path,'wb').write(struct.pack('<III',0x46546C67,2,total)+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(bin_),0x004E4942)+bin_)
    print(nome,len(tris),"tris",total,"bytes","centro",[round((mx[i]+mn[i])/2,3) for i in range(3)],"tam",[round(mx[i]-mn[i],3) for i in range(3)])
def eli(g,c,r,col,nu=16,nv=11,amp=0.04,keep=None,ax=1):
    c=V(*c); r=V(*r)
    P=lambda i,j: c+r*V(math.cos(i*math.tau/nu)*math.sin(j*math.pi/nv),-math.cos(j*math.pi/nv),math.sin(i*math.tau/nu)*math.sin(j*math.pi/nv))
    for i in range(nu):
        for j in range(nv):
            q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]
            if keep and not keep((sum(q)/4-c)/r): continue
            k=[noise(x,col,ax,amp) for x in q]
            if j>0: tri(g,q[0],q[1],q[2],(k[0],k[1],k[2]),c)
            if j<nv-1: tri(g,q[0],q[2],q[3],(k[0],k[2],k[3]),c)
def tubo(g,pts,rads,col,n=10,amp=0.05,tampa=True,sq=1.0):
    pts=[V(*p) for p in pts]; rings=[]
    for i,p in enumerate(pts):
        d=unit(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]); ref=V(0,0,1) if abs(d[2])<0.9 else V(1,0,0)
        u=unit(np.cross(d,ref)); v=np.cross(u,d)
        rings.append([p+rads[i]*(math.cos(k*math.tau/n)*u+sq*math.sin(k*math.tau/n)*v) for k in range(n)])
    for i in range(len(pts)-1):
        mid=(pts[i]+pts[i+1])/2
        for k in range(n):
            l=(k+1)%n; q=[rings[i][k],rings[i][l],rings[i+1][l],rings[i+1][k]]
            c=[noise(x,col,1,amp) for x in q]
            tri(g,q[0],q[1],q[2],(c[0],c[1],c[2]),mid); tri(g,q[0],q[2],q[3],(c[0],c[2],c[3]),mid)
    if tampa:
        for i,o in ((0,1),(-1,-2)):
            for k in range(n):
                c=noise(pts[i],col,1,amp); tri(g,rings[i][k],rings[i][(k+1)%n],pts[i],(c,c,c),pts[o])
SKIN=(214,160,124); BEARD=(232,228,218); SHIRT=(222,208,176); VEST=(122,58,40); PANT=(84,74,62)
BOOT=(66,42,28); STRAW=(212,176,98); BAND=(116,54,38); WOOD=(112,74,42); BRASS=(200,154,62)
# pernas e botas
for g,s in (('perna_e',-1),('perna_d',1)):
    x=s*0.42
    tubo(g,[(x,2.05,0.05),(x,1.3,-0.02),(x,0.55,0.04)],[0.38,0.31,0.27],PANT,12,0.09)
    tubo(g,[(x,0.78,0.04),(x,0.28,0.04)],[0.34,0.33],BOOT,12,0.08)
    eli(g,(x,0.25,-0.14),(0.34,0.26,0.55),BOOT,14,9,0.08)
    box(g,(x,0.07,-0.12),(0.66,0.14,1.02),(40,26,18),0.05,0,0.05,False)
    tubo(g,[(x,0.78,0.04),(x,0.68,0.04)],[0.38,0.38],(92,62,40),12)
box('perna_e',(-0.45,1.25,-0.33),(0.3,0.34,0.06),(140,108,72),0.03,0,0.1,False)
# tronco curvado
tubo('tronco',[(0,1.9,0.06),(0,2.35,0.02),(0,2.9,-0.02),(0,3.4,-0.12),(0,3.7,-0.22)],[0.7,0.72,0.8,0.78,0.4],SHIRT,18,0.05,True,0.72)
# colete aberto na frente
def casca(g,pts,rads,col,sq,abertura):
    n=30; pts=[V(*p) for p in pts]; f=math.pi*1.5
    P=lambda k,j: (lambda a: pts[j]+rads[j]*V(math.cos(a),0,math.sin(a)*sq))(f+abertura[j]+(math.tau-2*abertura[j])*k/n)
    for i in range(len(pts)-1):
        for k in range(n):
            q=[P(k,i),P(k+1,i),P(k+1,i+1),P(k,i+1)]; c=[noise(x,col,1,0.1) for x in q]
            tri(g,q[0],q[1],q[2],(c[0],c[1],c[2]),(pts[i]+pts[i+1])/2); tri(g,q[0],q[2],q[3],(c[0],c[2],c[3]),(pts[i]+pts[i+1])/2)
    for lado in (0,n):
        tubo(g,[tuple(P(lado,j)) for j in range(len(pts))],[0.035]*len(pts),(96,44,30),6)
casca('tronco',[(0,2.15,0.04),(0,2.45,0.02),(0,2.9,-0.02),(0,3.4,-0.12),(0,3.66,-0.2)],[0.77,0.78,0.85,0.83,0.55],VEST,0.74,[0.18,0.22,0.3,0.4,0.66])
tubo('tronco',[(0,2.05,0.05),(0,2.24,0.04)],[0.76,0.77],(70,46,28),18,0.08,True,0.74)
box('tronco',(0,2.14,-0.54),(0.34,0.24,0.08),BRASS,0.03,0,0.05,False)
for y,z in ((2.55,-0.57),(2.95,-0.62),(3.3,-0.69)): eli('tronco',(0,y,z),(0.06,0.06,0.05),BRASS,8,6)
box('tronco',(0.45,2.6,-0.55),(0.32,0.3,0.06),(96,44,30),0.03,0,0.1,False)
tubo('tronco',[(0,3.55,-0.2),(0,3.95,-0.3)],[0.28,0.26],SKIN,12)
# braços (esquerdo solto, direito na bengala)
def mao(g,p):
    eli(g,p,(0.2,0.24,0.2),SKIN,12,9)
    eli(g,(p[0],p[1]-0.02,p[2]-0.17),(0.09,0.15,0.09),SKIN,8,7)
for g,s,pts in (('braco_e',-1,[(-0.68,3.42,-0.1),(-1.04,2.85,0.0),(-1.08,2.15,-0.14)]),
                ('braco_d',1,[(0.68,3.42,-0.1),(1.06,2.85,-0.18),(1.1,2.46,-0.74)])):
    eli(g,pts[0],(0.34,0.32,0.32),SHIRT,14,9)
    tubo(g,pts,[0.3,0.24,0.19],SHIRT,12,0.07)
    a,b=V(*pts[1]),V(*pts[2])
    tubo(g,[tuple(a+(b-a)*0.7),tuple(a+(b-a)*0.95)],[0.25,0.24],(196,180,146),12)
    mao(g,tuple(b+unit(b-a)*0.18))
tubo('braco_d',[(1.12,0.04,-1.0),(1.15,1.2,-0.98),(1.15,2.42,-0.9),(1.15,2.62,-0.86)],[0.075,0.09,0.1,0.1],WOOD,9,0.18)
tubo('braco_d',[(1.15,2.6,-0.86),(1.15,2.76,-0.8),(1.15,2.78,-0.62),(1.15,2.66,-0.52)],[0.11,0.12,0.11,0.1],WOOD,9,0.18)
tubo('braco_d',[(1.12,0.0,-1.0),(1.12,0.16,-1.0)],[0.1,0.1],BRASS,9)
# cabeça
hy,hz=4.38,-0.38
eli('cabeca',(0,hy,hz),(0.6,0.62,0.56),SKIN,22,16,0.03)
for s in (-1,1):
    eli('cabeca',(s*0.6,hy-0.02,hz+0.04),(0.1,0.19,0.13),SKIN,10,8)
    eli('cabeca',(s*0.22,hy+0.1,hz-0.52),(0.085,0.055,0.05),(250,246,236),10,8,0)
    eli('cabeca',(s*0.21,hy+0.095,hz-0.565),(0.045,0.045,0.025),(52,34,24),8,6,0)
    tubo('cabeca',[(s*0.08,hy+0.22,hz-0.56),(s*0.24,hy+0.27,hz-0.57),(s*0.4,hy+0.2,hz-0.49)],[0.05,0.085,0.03],BEARD,8,0.08)
    tubo('cabeca',[(s*0.03,hy-0.2,hz-0.62),(s*0.24,hy-0.24,hz-0.6),(s*0.46,hy-0.38,hz-0.44)],[0.12,0.11,0.025],BEARD,9,0.08)
eli('cabeca',(0,hy-0.07,hz-0.58),(0.13,0.17,0.15),(206,138,108),12,9)
# barba em tufos
eli('cabeca',(0,hy-0.28,hz-0.1),(0.56,0.42,0.5),BEARD,22,14,0.1,lambda d: d[1]<0.35 and d[2]<0.35)
for x,top,comp,r in ((0,-0.34,0.82,0.24),(-0.18,-0.34,0.7,0.2),(0.18,-0.34,0.7,0.2),(-0.34,-0.28,0.5,0.17),(0.34,-0.28,0.5,0.17),(-0.47,-0.2,0.34,0.12),(0.47,-0.2,0.34,0.12)):
    z=hz-0.5+abs(x)*0.45
    tubo('cabeca',[(x*0.9,hy+top,z+0.08),(x,hy+top-comp*0.35,z-0.03),(x*0.92,hy+top-comp*0.72,z),(x*0.8,hy+top-comp,z+0.06)],[r*0.8,r,r*0.62,0.015],BEARD,9,0.13,True,0.8)
eli('cabeca',(0,hy+0.02,hz+0.08),(0.64,0.56,0.58),(214,210,200),22,14,0.1,lambda d: d[2]>0.25 and d[1]<0.6)
# chapéu de palha
def disco(g,y,r0,r1,dy,col,n=30,m=5):
    for i in range(n):
        for j in range(m):
            P=lambda i,j: V((r0+(r1-r0)*j/m)*math.cos(i*math.tau/n), y+dy*(j/m)**2+0.05*math.sin(3*i*math.tau/n)*(j/m), hz+0.06+(r0+(r1-r0)*j/m)*math.sin(i*math.tau/n))
            q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)]; c=[noise(x,col,0 if j%2 else 2,0.16) for x in q]
            for cen,off in ((V(0,y-3,hz),0.0),(V(0,y+3,hz),-0.04)):
                Q=[x+V(0,off,0) for x in q]
                tri(g,Q[0],Q[1],Q[2],(c[0],c[1],c[2]),cen); tri(g,Q[0],Q[2],Q[3],(c[0],c[2],c[3]),cen)
disco('cabeca',hy+0.42,0.55,1.18,-0.1,STRAW)
tubo('cabeca',[(0,hy+0.4,hz+0.06),(0,hy+0.68,hz+0.08),(0,hy+0.86,hz+0.1),(0,hy+0.92,hz+0.1)],[0.6,0.54,0.4,0.16],STRAW,20,0.16)
tubo('cabeca',[(0,hy+0.44,hz+0.06),(0,hy+0.58,hz+0.07)],[0.615,0.585],BAND,20,0.08,False)

from PIL import Image, ImageDraw
def render(eye,tgt,w,h,ss=2,zoom=2.3):
    W_,H_=w*ss,h*ss
    gy=np.linspace(0,1,H_)[:,None,None]
    img=np.zeros((H_,W_,3))+(np.array([150,172,184])*(1-gy)+np.array([96,92,70])*gy)
    z=np.full((H_,W_),1e9)
    f=unit(tgt-eye); r=unit(np.cross(f,V(0,1,0))); u=np.cross(r,f); foc=H_*zoom
    L=unit(V(-0.5,0.7,-0.7))
    for tris in parts.values():
        for a,b,c,k in tris:
            P=np.array([a,b,c]); n=unit(np.cross(b-a,c-a))
            if np.dot(n,eye-a)<=0: continue
            cam=(P-eye)@np.array([r,u,f]).T
            sx=W_/2+foc*cam[:,0]/cam[:,2]; sy=H_/2-foc*cam[:,1]/cam[:,2]
            x0,x1=max(int(sx.min()),0),min(int(sx.max())+2,W_); y0,y1=max(int(sy.min()),0),min(int(sy.max())+2,H_)
            if x0>=x1 or y0>=y1: continue
            X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
            den=(sy[1]-sy[2])*(sx[0]-sx[2])+(sx[2]-sx[1])*(sy[0]-sy[2])
            if abs(den)<1e-9: continue
            w0=((sy[1]-sy[2])*(X-sx[2])+(sx[2]-sx[1])*(Y-sy[2]))/den
            w1=((sy[2]-sy[0])*(X-sx[2])+(sx[0]-sx[2])*(Y-sy[2]))/den
            w2=1-w0-w1; m=(w0>=-1e-4)&(w1>=-1e-4)&(w2>=-1e-4)
            dep=w0*cam[0,2]+w1*cam[1,2]+w2*cam[2,2]
            m&=dep<z[y0:y1,x0:x1]
            if not m.any(): continue
            lit=0.55+0.6*max(0,np.dot(n,L))
            col=np.stack([w0*k[0][i]+w1*k[1][i]+w2*k[2][i] for i in range(3)],-1)*lit
            z[y0:y1,x0:x1][m]=dep[m]; img[y0:y1,x0:x1][m]=col[m]
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS)
C=Image.new('RGB',(1500,800))
C.paste(render(V(0,3.6,-13),V(0,2.7,0),500,800),(0,0))
C.paste(render(V(8,4.5,-10),V(0,2.7,0),500,800),(500,0))
C.paste(render(V(1.6,4.7,-5.2),V(0,4.2,-0.3),500,800,2,2.4),(1000,0))
C.save('previa_velho.png')
print(sum(len(v) for v in parts.values()),'tris')
