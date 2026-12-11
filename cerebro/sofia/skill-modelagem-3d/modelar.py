import bpy, bmesh, math, sys
from mathutils import Vector
OUT='/mnt/user-data/outputs/modelos/'
K=0.00636  # px do símbolo -> studs

def mat(nome,cor,metal=0.0,rough=0.6,emis=None,forca=0):
    m=bpy.data.materials.new(nome); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    lin=lambda c:tuple((x/255)**2.2 for x in c)+(1,)
    b.inputs['Base Color'].default_value=lin(cor); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    if emis: b.inputs['Emission Color'].default_value=lin(emis); b.inputs['Emission Strength'].default_value=forca
    return m
def obj(nome,bm,m,bevel=0.0,suave=True):
    me=bpy.data.meshes.new(nome); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(nome,me); bpy.context.collection.objects.link(o); me.materials.append(m)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    if bevel:
        md=o.modifiers.new('b','BEVEL'); md.width=bevel; md.segments=2; md.limit_method='ANGLE'; bpy.ops.object.modifier_apply(modifier='b')
    if suave: bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    o.select_set(False); return o
def bez(p0,p1,p2,p3,n=12):
    out=[]
    for i in range(n+1):
        t=i/n; u=1-t
        out.append(tuple(u*u*u*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t*t*t*p3[k] for k in range(len(p0))))
    return out
# plano do símbolo (x,y para baixo) -> mundo: X pra direita, Z pra cima
def W(x,y,esp=0.0): return Vector(((x-262)*K,esp*K,(270-y)*K))

def tubo(nome,pts,raios,m,seg=14,fechado=False,achata=1.0):
    bm=bmesh.new(); aneis=[]; n=len(pts)
    for i,p in enumerate(pts):
        t=(pts[(i+1)%n if fechado else min(i+1,n-1)]-pts[(i-1)%n if fechado else max(i-1,0)]).normalized()
        a=t.cross(Vector((0,1,0))); 
        if a.length<1e-4: a=t.cross(Vector((1,0,0)))
        a.normalize(); b=t.cross(a).normalized(); r=raios[i] if isinstance(raios,list) else raios
        aneis.append([bm.verts.new(p+a*math.cos(k*math.tau/seg)*r+b*math.sin(k*math.tau/seg)*r*achata) for k in range(seg)])
    for i in range(n if fechado else n-1):
        A,B=aneis[i],aneis[(i+1)%n]
        for k in range(seg): bm.faces.new((A[k],A[(k+1)%seg],B[(k+1)%seg],B[k]))
    if not fechado: bm.faces.new(aneis[0]); bm.faces.new(aneis[-1])
    return obj(nome,bm,m)
def torno(nome,perfil,m,seg=28,suave=True):  # perfil: [(raio,z)]
    bm=bmesh.new(); aneis=[[bm.verts.new((r*math.cos(k*math.tau/seg),r*math.sin(k*math.tau/seg),z)) for k in range(seg)] for r,z in perfil]
    for A,B in zip(aneis,aneis[1:]):
        for k in range(seg): bm.faces.new((A[k],A[(k+1)%seg],B[(k+1)%seg],B[k]))
    bm.faces.new(aneis[0]); bm.faces.new(aneis[-1])
    return obj(nome,bm,m,suave=suave)
def chapa(nome,pts,esp,m,bevel=0.0):  # contorno no plano do símbolo, espessura por vértice
    bm=bmesh.new()
    F=[bm.verts.new(W(x,y,-esp(x,y)/2)) for x,y in pts]; T=[bm.verts.new(W(x,y,esp(x,y)/2)) for x,y in pts]
    bm.faces.new(F); bm.faces.new(T[::-1]); n=len(pts)
    for i in range(n): bm.faces.new((F[i],F[(i+1)%n],T[(i+1)%n],T[i]))
    return obj(nome,bm,m,bevel=bevel)

def machado():
    madeira=mat('madeira',(142,88,46),0,0.55); couro=mat('couro',(66,36,22),0,0.7)
    ferro=mat('ferro',(74,80,88),0.85,0.42); aco=mat('aco',(226,232,238),0.55,0.3); latao=mat('latao',(190,145,68),0.9,0.35)
    # cabo curvo com a ponta engrossada
    eixo=bez((263,60),(272,200),(279,330),(256,478),36)
    pts=[W(x,y) for x,y in eixo]; R=[]
    for i in range(len(pts)):
        t=i/36; r=21-4*math.sin(math.pi*min(t/.8,1))+ (9*max(0,(t-.86)/.14)**.7 if t>.86 else 0)
        if t>.97: r*=.8
        R.append(r*K)
    tubo('cabo',pts,R,madeira,16,achata=.72)
    # empunhadura de couro: voltas
    for j in range(8):
        i=26+j
        c=pts[i]; t=(pts[i+1]-pts[i-1]).normalized(); a=t.cross(Vector((0,1,0))).normalized(); b=t.cross(a).normalized(); r=R[i]+1.5*K
        volta=[c+a*math.cos(k*math.tau/20)*r+b*math.sin(k*math.tau/20)*r*.74+t*(k/20-.5)*7*K for k in range(21)]
        tubo('volta%d'%j,volta,4.2*K,couro,8)
    # cabeça (mesmo desenho do símbolo): corpo + fio claro
    dentro=bez((190,171),(160,140),(158,96),(170,56),14)   # divisa entre corpo e fio
    corpo=[(306,66),(306,164)]+bez((306,164),(280,162),(256,161),(232,160),4)[1:]+bez((232,160),(216,161),(203,164),(190,171),6)[1:]+dentro[1:]+bez((170,56),(190,66),(210,69),(232,68),8)[1:]+bez((232,68),(256,67),(280,66),(300,66),3)[1:]
    chapa('cabeca',corpo,lambda x,y:max(14,min(46,14+(x-165)*.36)),ferro,bevel=3.5*K)
    fio=bez((190,171),(166,184),(142,200),(122,226),8)+bez((122,226),(88,160),(92,92),(126,30),22)[1:]+bez((126,30),(138,43),(153,50),(170,56),7)[1:]+dentro[::-1][1:-1]
    chapa('fio',fio,lambda x,y:14 if (x-150)>0 else 2.5,aco,bevel=1.2*K)
    # olho (bloco de trás) e cunha
    chapa('olho',[(306,70),(340,74),(346,84),(346,146),(340,156),(306,160)],lambda x,y:52,ferro,bevel=6*K)
    chapa('cunha',[(250,52),(276,52),(274,70),(252,70)],lambda x,y:18,latao,bevel=3*K)
    for z in (-1,1):
        p=W(286,112,z*25); 
        tubo('rebite%d'%z,[p,p+Vector((0,z*5*K,0))],7*K,latao,12)

def lampiao():
    latao=mat('latao',(188,142,66),0.9,0.34); ferro=mat('ferro',(52,40,30),0.7,0.5)
    vidro=mat('vidro',(255,184,84),0,0.12,emis=(255,150,50),forca=1.2); chama=mat('chama',(255,246,214),0,0.5,emis=(255,226,150),forca=9)
    b=vidro.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value=.42
    z=lambda y:(270-y)*K
    argola=[Vector((46*K*math.cos(k*math.tau/36),0,z(84)+46*K*math.sin(k*math.tau/36))) for k in range(36)]
    tubo('argola',argola,10*K,latao,12,fechado=True)
    torno('pino',[(16*K,z(124)),(12*K,z(132))][::-1],latao,16)
    torno('tampa',[(104*K,z(192)),(106*K,z(188)),(96*K,z(166)),(70*K,z(140)),(40*K,z(128)),(18*K,z(122))],latao)
    torno('aba',[(104*K,z(232)),(122*K,z(228)),(122*K,z(208)),(110*K,z(200)),(100*K,z(192))],latao)
    torno('colar',[(78*K,z(244)),(80*K,z(232))],ferro)
    torno('vidro',[(r*K,z(y)) for r,y in ((62,244),(76,268),(88,300),(90,328),(80,362),(62,392))],vidro)
    torno('chama',[(r*K,z(y)) for r,y in ((6,376),(24,368),(32,348),(27,326),(16,300),(6,276),(1,258))],chama,16)
    for a in range(2):
        ang=a*math.pi
        arco=bez((82,232),(124,290),(124,340),(86,404),18)
        pts=[Vector((r*K*math.cos(ang),r*K*math.sin(ang),z(y))) for r,y in arco]
        tubo('haste%d'%a,pts,8.5*K,ferro,10)
    torno('prato',[(100*K,z(436)),(118*K,z(432)),(120*K,z(408)),(110*K,z(402)),(64*K,z(392))],latao)
    torno('pescoco',[(66*K,z(448)),(66*K,z(436))],ferro)
    torno('pe',[(76*K,z(480)),(82*K,z(476)),(80*K,z(452)),(70*K,z(448))],latao)

def cena(nome,fn):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fn()
    tris=sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons)
    print('TRIS',nome,tris)
    bpy.ops.export_scene.gltf(filepath=OUT+nome+'.glb',export_format='GLB')
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=48; s.cycles.use_denoising=True
    s.render.resolution_x=s.render.resolution_y=640; s.render.film_transparent=True
    s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.055,.05,.07,1); bg.inputs[1].default_value=1.6
    def sol(rx,ry,rz,f,cor):
        l=bpy.data.lights.new('s','SUN'); l.energy=f; l.color=cor; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=(rx,ry,rz)
    sol(math.radians(50),0,math.radians(-35),3.6,(1,.9,.76)); sol(math.radians(65),0,math.radians(130),2.2,(.62,.72,1)); sol(math.radians(20),0,math.radians(60),.9,(1,1,1))
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=3.25; c=bpy.data.objects.new('c',cam); s.collection.objects.link(c); s.camera=c
    for i,az in enumerate((0,38)):
        a=math.radians(az); el=math.radians(8 if i==0 else 18)
        d=Vector((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)))
        c.location=d*8; c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
        s.render.filepath=OUT+'%s_%d.png'%(nome,i); bpy.ops.render.render(write_still=True)
for a in sys.argv[1:]: cena(a,{'machado':machado,'lampiao':lampiao}[a])
