import math,random,json,struct,sys
import numpy as np
rng=random.Random(7)
def V(*a): return np.array(a,float)
def unit(a): n=np.linalg.norm(a); return a/n if n else a
parts={'corpo':[],'tampa':[]}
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

W,H,D=5.6,2.35,3.4
WOOD=[(128,78,40),(112,66,33),(138,88,48)]
IRON=(66,62,62); GOLD=(214,164,62); DARK=(44,27,18)
# ---- corpo
for i in range(3):
    y=0.22+0.12+i*((H-0.34)/3)+((H-0.34)/3)/2-0.12
    hh=(H-0.34)/3-0.04
    for z in (-D/2+0.16,D/2-0.16): box('corpo',(0,y+0.1,z),(W-0.1,hh,0.3),WOOD[(i+(z>0))%3],0.07,0,0.2)
    for x in (-W/2+0.16,W/2-0.16): box('corpo',(x,y+0.1,0),(0.3,hh,D-0.66),WOOD[(i+1)%3],0.07,2,0.2)
box('corpo',(0,0.34,0),(W-0.4,0.2,D-0.4),DARK,0.04,0,0.15)
# rodapé e borda
for y,col in ((0.2,IRON),(H-0.11,IRON)):
    for z in (-D/2,D/2): box('corpo',(0,y,z),(W+0.08,0.22,0.16),col,0.05,0,0.12,False)
    for x in (-W/2,W/2): box('corpo',(x,y,0),(0.16,0.22,D+0.02),col,0.05,2,0.12,False)
    for x in np.linspace(-W/2+0.35,W/2-0.35,9):
        dome('corpo',(x,y,-D/2-0.08),(0,0,-1),0.065,(120,112,104))
        dome('corpo',(x,y,D/2+0.08),(0,0,1),0.065,(120,112,104))
# cantoneiras e pés
for x in (-W/2,W/2):
    for z in (-D/2,D/2):
        sx,sz=np.sign(x),np.sign(z)
        box('corpo',(x-sx*0.17,H/2,z+sz*0.03),(0.46,H,0.14),IRON,0.05,1,0.12,False)
        box('corpo',(x+sx*0.03,H/2,z-sz*0.17),(0.14,H,0.46),IRON,0.05,1,0.12,False)
        box('corpo',(x-sx*0.12,0.05,z-sz*0.12),(0.62,0.3,0.62),(52,48,48),0.1,0,0.1,False)
        for y in (0.55,1.2,1.85):
            dome('corpo',(x-sx*0.17,y,z+sz*0.1),(0,0,sz),0.075,(130,120,110))
            dome('corpo',(x+sx*0.1,y,z-sz*0.17),(sx,0,0),0.075,(130,120,110))
# cintas
for x in (-1.55,1.55):
    for z,s in ((-D/2-0.03,-1),(D/2+0.03,1)):
        box('corpo',(x,H/2,z),(0.42,H-0.05,0.1),IRON,0.04,1,0.14,False)
        for y in (0.5,1.15,1.8): dome('corpo',(x,y,z+s*0.05),(0,0,s),0.09,(140,128,116))
# fecho
box('corpo',(0,H-0.62,-D/2-0.07),(1.05,1.0,0.14),GOLD,0.09,1,0.1,False)
box('corpo',(0,H-1.17,-D/2-0.07),(0.62,0.22,0.12),GOLD,0.07,0,0.1,False)
box('corpo',(0,H-0.62,-D/2-0.15),(0.7,0.66,0.06),(176,128,44),0.03,1,0.1,False)
dome('corpo',(0,H-0.52,-D/2-0.18),(0,0,-1),0.13,(22,14,10))
box('corpo',(0,H-0.72,-D/2-0.19),(0.09,0.28,0.03),(22,14,10),0.01,1,0,False)
for sx in (-1,1):
    for sy in (-1,1): dome('corpo',(sx*0.4,H-0.62+sy*0.38,-D/2-0.14),(0,0,-1),0.07,(240,196,96))
# alças
for s in (-1,1):
    x=s*(W/2+0.12)
    for z in (-0.55,0.55): box('corpo',(s*(W/2+0.05),1.55,z),(0.18,0.36,0.26),IRON,0.05,1,0.1,False)
    pts=[V(x+s*0.1*math.sin(t*math.pi),1.5-0.5*math.sin(t*math.pi),-0.55+1.1*t) for t in np.linspace(0,1,13)]
    for a,b in zip(pts,pts[1:]):
        d=unit(b-a); u=unit(np.cross(d,V(1,0,0))); v=np.cross(d,u)
        A=[a+0.09*(math.cos(i*math.tau/6)*u+math.sin(i*math.tau/6)*v) for i in range(6)]
        B=[b+0.09*(math.cos(i*math.tau/6)*u+math.sin(i*math.tau/6)*v) for i in range(6)]
        for i in range(6):
            j=(i+1)%6; quad('corpo',A[i],A[j],B[j],B[i],IRON,(a+b)/2,2,0.1)
# moedas
for _ in range(150):
    x=rng.uniform(-W/2+0.6,W/2-0.6); z=rng.uniform(-D/2+0.6,D/2-0.6)
    y=H-0.55-0.5*((x/(W/2))**2+(z/(D/2))**2)+rng.uniform(-0.12,0.08)
    n=unit(V(rng.uniform(-0.5,0.5),1,rng.uniform(-0.5,0.5)))
    dome('corpo',(x,y,z),n,rng.uniform(0.19,0.25),(224,170+rng.randint(-20,25),58))
box('corpo',(0,H-1.15,0),(W-0.62,0.2,D-0.62),(150,108,36),0.05,0,0.2)
# ---- tampa (origem na altura H)
RZ,RY=D/2,1.35
def arc(a,rz,ry,x): return V(x,H+ry*math.cos(a),rz*math.sin(a))
def band(x0,x1,rz,ry,col,a0,a1,seg,amp,thick,axis,nu):
    for i in range(seg):
        p,q=a0+(a1-a0)*i/seg,a0+(a1-a0)*(i+1)/seg
        c=V((x0+x1)/2,H,0)
        quad('tampa',arc(p,rz,ry,x0),arc(p,rz,ry,x1),arc(q,rz,ry,x1),arc(q,rz,ry,x0),col,c,axis,amp,nu,1)
        for x,sg in ((x0,-1),(x1,1)):
            quad('tampa',arc(p,rz,ry,x),arc(q,rz,ry,x),arc(q,rz-thick,ry-thick,x),arc(p,rz-thick,ry-thick,x),col,arc((p+q)/2,rz-thick/2,ry-thick/2,x-sg),axis,amp)
        mid=(p+q)/2
        quad('tampa',arc(p,rz-thick,ry-thick,x0),arc(p,rz-thick,ry-thick,x1),arc(q,rz-thick,ry-thick,x1),arc(q,rz-thick,ry-thick,x0),DARK,arc(mid,rz,ry,(x0+x1)/2),axis,0.1)
NS=7
for k in range(NS):
    a0=-math.pi/2+k*math.pi/NS+0.004; a1=-math.pi/2+(k+1)*math.pi/NS-0.004
    band(-W/2+0.08,W/2-0.08,RZ-0.02,RY,WOOD[k%3],a0,a1,3,0.22,0.18,0,24)
for x0,x1 in ((-W/2-0.04,-W/2+0.3),(-1.76,-1.34),(1.34,1.76),(W/2-0.3,W/2+0.04)):
    band(x0,x1,RZ+0.09,RY+0.1,IRON,-math.pi/2,math.pi/2,20,0.12,0.14,2,2)
    for a in np.linspace(-1.2,1.2,6):
        n=(0,math.cos(a)/(RY),math.sin(a)/(RZ))
        dome('tampa',arc(a,RZ+0.09,RY+0.1,(x0+x1)/2),n,0.085,(140,128,116))
# testeiras
for x,sg in ((-W/2+0.14,-1),(W/2-0.14,1)):
    for k in range(5):
        z0=-RZ+0.1+k*(2*RZ-0.2)/5; z1=z0+(2*RZ-0.2)/5-0.04
        top=lambda z: H+(RY-0.12)*math.sqrt(max(0,1-(z/(RZ-0.05))**2))
        quad('tampa',V(x,H,z0),V(x,H,z1),V(x,top(z1),z1),V(x,top(z0),z0),WOOD[(k+1)%3],V(x-sg,H+0.5,(z0+z1)/2),1,0.22,2,6)
for z in (-D/2,D/2): box('tampa',(0,H+0.07,z),(W+0.08,0.16,0.18),IRON,0.05,0,0.12,False)
for x in (-W/2,W/2): box('tampa',(x,H+0.07,0),(0.18,0.16,D),IRON,0.05,2,0.12,False)
box('tampa',(0,H+0.2,-D/2-0.1),(0.66,0.62,0.12),GOLD,0.07,1,0.1,False)
dome('tampa',(0,H+0.14,-D/2-0.17),(0,0,-1),0.11,(240,196,96))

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
glb('bau_corpo.glb',parts['corpo'],'BauCorpo'); glb('bau_tampa.glb',parts['tampa'],'BauTampa')

# ---- preview
from PIL import Image
def render(openang,eye,tgt,w=900,h=700,ss=2):
    W_,H_=w*ss,h*ss
    img=np.zeros((H_,W_,3),float)
    gy=np.linspace(0,1,H_)[:,None,None]
    img[:]=np.array([58,72,50])*(1-gy)+np.array([28,34,24])*gy
    z=np.full((H_,W_),1e9)
    f=unit(tgt-eye); r=unit(np.cross(f,V(0,1,0))); u=np.cross(r,f); foc=W_*1.25
    L=unit(V(-0.5,0.8,-0.6)); hinge=V(0,H,D/2)
    t=math.radians(openang); R=np.array([[1,0,0],[0,math.cos(t),-math.sin(t)],[0,math.sin(t),math.cos(t)]])
    for g,tris in parts.items():
        for a,b,c,k in tris:
            P=np.array([a,b,c])
            if g=='tampa' and openang: P=(P-hinge)@R.T+hinge
            n=unit(np.cross(P[1]-P[0],P[2]-P[0]))
            if np.dot(n,eye-P[0])<=0: continue
            cam=(P-eye)@np.array([r,u,f]).T
            sx=W_/2+foc*cam[:,0]/cam[:,2]; sy=H_/2-foc*cam[:,1]/cam[:,2]
            x0,x1=max(int(sx.min()),0),min(int(sx.max())+2,W_); y0,y1=max(int(sy.min()),0),min(int(sy.max())+2,H_)
            if x0>=x1 or y0>=y1: continue
            X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
            den=(sy[1]-sy[2])*(sx[0]-sx[2])+(sx[2]-sx[1])*(sy[0]-sy[2])
            if abs(den)<1e-9: continue
            w0=((sy[1]-sy[2])*(X-sx[2])+(sx[2]-sx[1])*(Y-sy[2]))/den
            w1=((sy[2]-sy[0])*(X-sx[2])+(sx[0]-sx[2])*(Y-sy[2]))/den
            w2=1-w0-w1
            m=(w0>=-1e-4)&(w1>=-1e-4)&(w2>=-1e-4)
            dep=w0*cam[0,2]+w1*cam[1,2]+w2*cam[2,2]
            m&=dep<z[y0:y1,x0:x1]
            if not m.any(): continue
            hv=unit(L+unit(eye-P.mean(0)))
            lit=0.42+0.75*max(0,np.dot(n,L))
            col=np.stack([w0*k[0][i]+w1*k[1][i]+w2*k[2][i] for i in range(3)],-1)*lit
            if k[0][0]>200 and k[0][2]<120: col+=90*max(0,np.dot(n,hv))**12
            z[y0:y1,x0:x1][m]=dep[m]; img[y0:y1,x0:x1][m]=col[m]
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((w,h),Image.LANCZOS)
tgt=V(0,1.6,0)
A=render(0,V(-6.5,6,-9.5),tgt); B=render(105,V(-5.5,8.5,-9),V(0,2.1,0.3))
C=Image.new('RGB',(1800,700)); C.paste(A,(0,0)); C.paste(B,(900,0)); C.save('previa_bau.png')
