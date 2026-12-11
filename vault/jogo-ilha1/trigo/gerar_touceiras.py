import math, random, json, struct

def add(a,b): return [a[i]+b[i] for i in range(3)]
def sub(a,b): return [a[i]-b[i] for i in range(3)]
def mul(a,s): return [x*s for x in a]
def cross(a,b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def unit(a):
    n=math.sqrt(sum(x*x for x in a)) or 1.0
    return [x/n for x in a]
def mix(c,d,t): return [c[i]+(d[i]-c[i])*t for i in range(3)]
UP=[0,1,0]

def molde(seed,mult):
    rng=random.Random(seed); tris=[]
    def tri(a,b,c,col): tris.append((a,b,c,col))
    def eixos(d):
        ref=[1,0,0] if abs(d[1])>0.9 else UP
        u=unit(cross(ref,d)); return u,cross(d,u)
    def anel(p,u,v,r):
        return [add(p,mul(add(mul(u,math.cos(i*math.tau/3)),mul(v,math.sin(i*math.tau/3))),r)) for i in range(3)]
    def tubo(p0,p1,r0,r1,col):
        u,v=eixos(unit(sub(p1,p0))); a=anel(p0,u,v,r0); b=anel(p1,u,v,r1)
        for i in range(3):
            j=(i+1)%3; c=mix(col,[0,0,0],i*0.08)
            tri(a[i],a[j],b[j],c); tri(a[i],b[j],b[i],c)
    def grao(c,d,ln,w,col):
        d=unit(d); u,v=eixos(d)
        t=add(c,mul(d,ln/2)); bt=sub(c,mul(d,ln/2)); s=anel(c,u,v,w)
        for i in range(3):
            j=(i+1)%3; k=mix(col,[0,0,0],i*0.07)
            tri(t,s[i],s[j],k); tri(bt,s[j],s[i],k)
    palha,espiga,folha=[186,152,74],[214,170,72],[156,138,66]
    for h in range(1,15):
        ang=rng.uniform(0,math.tau); r=math.sqrt(rng.random())*0.95
        base=[math.cos(ang)*r,0,math.sin(ang)*r]; out=[math.cos(ang),0,math.sin(ang)]
        alt=rng.uniform(2.2,3.5)*mult
        meio=add(add(base,[0,alt*0.55,0]),mul(out,rng.uniform(0.05,0.22)))
        topo=add(add(meio,[0,alt*0.45,0]),mul(out,rng.uniform(0.1,0.5)))
        tubo(base,meio,0.055,0.042,mix(palha,folha,rng.random()))
        tubo(meio,topo,0.042,0.03,palha)
        d=unit(add(unit(sub(topo,meio)),mul(out,0.25))); u,_=eixos(d)
        cor=mix(espiga,[236,200,110],rng.uniform(0,0.45))
        for g in range(4):
            lado=1 if g%2==0 else -1
            grao(add(add(topo,mul(d,g*0.15)),mul(u,lado*0.06)),add(d,mul(u,lado*0.45)),0.32,0.095,cor)
        if h%2==0:
            m=add(base,[0,alt*0.3,0])
            ponta=add(add(m,mul(out,rng.uniform(0.5,0.9))),[0,rng.uniform(0.2,0.8),0])
            lat=mul(unit(cross(out,UP)),0.09)
            tri(add(m,lat),sub(m,lat),ponta,folha)
    return tris

def glb(path,tris,nome):
    pos=[];nor=[];col=[]
    for a,b,c,k in tris:
        n=unit(cross(sub(b,a),sub(c,a)))
        for flip,verts in ((1,(a,b,c)),(-1,(a,c,b))):
            for p in verts:
                pos+=p; nor+=mul(n,flip); col+=[k[0]/255,k[1]/255,k[2]/255,1.0]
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
    print(nome,len(tris),"triangulos",total,"bytes",[round(mx[i]-mn[i],2) for i in range(3)])

for i,(s,m) in enumerate([(11,0.85),(23,1.0),(37,1.12)],1):
    glb("touceira%d.glb"%i,molde(s,m),"TrigoTouceira%d"%i)
