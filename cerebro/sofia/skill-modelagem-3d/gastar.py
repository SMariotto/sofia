import sys, math, random, bpy, bmesh
from mathutils import Vector, noise
args=sys.argv; sys.argv=[args[0]]
import modelar as m
sys.argv=args
OUT=m.OUT

def junta(objs,nome):
    for o in bpy.data.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=nome; o.data.name=nome; return o
def por_material():
    g={}
    for o in list(bpy.data.objects):
        if o.type=='MESH': g.setdefault(o.data.materials[0].name,[]).append(o)
    for nome,objs in g.items(): junta(objs,nome)
def exporta(nome):
    for o in bpy.data.objects: o.select_set(o.type=='MESH')
    bpy.ops.export_scene.gltf(filepath=OUT+nome+'.glb',export_format='GLB',use_selection=True)
    print('OK',nome,sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons))

def limpos():
    for nome,fn in (('machado_limpo',m.machado),('lampiao_limpo',m.lampiao)):
        bpy.ops.wm.read_factory_settings(use_empty=True); fn(); por_material(); exporta(nome)

lin=lambda c:tuple((x/255)**2.2 for x in c)+(1,)
def pinta(mat,base,manchas,rug,met):
    # manchas: [(cor, escala_xyz, corte, suavidade, rugosidade, metal)]
    nt=mat.node_tree; N=nt.nodes; L=nt.links
    co=N.new('ShaderNodeNewGeometry')
    def val(v):
        n=N.new('ShaderNodeValue'); n.outputs[0].default_value=v; return n.outputs[0]
    def rgb(c):
        n=N.new('ShaderNodeRGB'); n.outputs[0].default_value=lin(c); return n.outputs[0]
    def mix(f,a,b):
        n=N.new('ShaderNodeMix'); n.data_type='RGBA'; L.new(f,n.inputs[0]); L.new(a,n.inputs[6]); L.new(b,n.inputs[7]); return n.outputs[2]
    cor,r,me=rgb(base),val(rug),val(met)
    for c,esc,corte,suave,r2,m2_ in manchas:
        mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=esc; L.new(co.outputs['Position'],mp.inputs['Vector'])
        nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=6; nz.inputs['Roughness'].default_value=.65; L.new(mp.outputs[0],nz.inputs['Vector'])
        mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=corte; mr.inputs[2].default_value=corte+suave; L.new(nz.outputs[0],mr.inputs[0]); f=mr.outputs[0]
        cor=mix(f,cor,rgb(c))
        def mistura(a,b):
            n=N.new('ShaderNodeMix'); L.new(f,n.inputs[0]); L.new(a,n.inputs[2]); L.new(val(b),n.inputs[3]); return n.outputs[0]
        r=mistura(r,r2); me=mistura(me,m2_)
    return cor,r,me

def gasto():
    bpy.ops.wm.read_factory_settings(use_empty=True); m.machado()
    random.seed(4)
    # lascas no fio
    for o in bpy.data.objects:
        if o.name.startswith('fio'):
            bm=bmesh.new(); bm.from_mesh(o.data)
            bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.06],cuts=3,use_grid_fill=False)
            centros=[(m.W(100,70),.045),(m.W(93,132),.07),(m.W(104,176),.035)]
            for v in bm.verts:
                for c,r in centros:
                    d=math.hypot(v.co.x-c.x,v.co.z-c.z)
                    if d<r: v.co.x+=(r-d)*.85
            bm.to_mesh(o.data); bm.free()
    receitas={
     'madeira':((139,90,50),[((86,50,26),(22,22,1.6),.47,.1,.75,0),((176,128,80),(40,40,2.5),.58,.06,.6,0),((52,34,22),(3.5,3.5,3),.55,.18,.85,0)],.62,0),
     'couro':((72,42,26),[((36,22,15),(9,9,9),.46,.14,.85,0),((128,86,54),(16,16,16),.58,.08,.6,0)],.7,0),
     'ferro':((72,74,78),[((40,40,44),(3,3,3),.48,.16,.6,.8),((104,68,46),(4.5,4.5,4.5),.6,.09,.88,.25),((74,48,34),(11,11,11),.63,.06,.92,.2),((150,152,156),(3,30,70),.63,.03,.35,.9)],.5,.85),
     'aco':((188,192,196),[((130,128,124),(4,4,4),.46,.18,.55,.8),((124,78,44),(6,6,6),.62,.06,.85,.2),((236,238,240),(2,40,55),.60,.04,.2,.95)],.34,.9),
     'latao':((168,128,62),[((86,66,36),(9,9,9),.48,.14,.65,.7),((214,180,108),(18,18,18),.6,.08,.3,.95)],.42,.9),
    }
    saidas={}
    for nome,(base,manchas,rug,met) in receitas.items():
        mat=bpy.data.materials[nome]; saidas[nome]=pinta(mat,base,manchas,rug,met)
    objs=[o for o in bpy.data.objects if o.type=='MESH']
    o=junta(objs,'machado_gasto')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.006); bpy.ops.object.mode_set(mode='OBJECT')
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8
    imgs={}
    for idx,canal in enumerate(('cor','rug','met')):
        im=bpy.data.images.new(canal,1024,1024); imgs[canal]=im
        if canal!='cor': im.colorspace_settings.name='Non-Color'
        for mat in o.data.materials:
            N=mat.node_tree.nodes; L=mat.node_tree.links
            out=N['Material Output']; em=N.new('ShaderNodeEmission'); L.new(saidas[mat.name][idx],em.inputs[0]); L.new(em.outputs[0],out.inputs[0])
            t=N.new('ShaderNodeTexImage'); t.image=im; N.active=t
        bpy.ops.object.bake(type='EMIT',margin=6)
        im.filepath_raw=OUT+'machado_gasto_%s.png'%canal; im.file_format='PNG'; im.save()
    # material final com as 3 texturas
    f=bpy.data.materials.new('gasto'); f.use_nodes=True; N=f.node_tree.nodes; L=f.node_tree.links; b=N['Principled BSDF']
    for canal,ent in (('cor','Base Color'),('rug','Roughness'),('met','Metallic')):
        t=N.new('ShaderNodeTexImage'); t.image=imgs[canal]; L.new(t.outputs[0],b.inputs[ent])
    o.data.materials.clear(); o.data.materials.append(f)
    for p in o.data.polygons: p.material_index=0
    # malha sem textura embutida (as imagens sobem separadas)
    o.data.materials.clear(); exporta('machado_gasto'); o.data.materials.append(f)
    render(o,'machado_gasto')

def render(o,nome):
    s=bpy.context.scene; s.cycles.samples=48; s.cycles.use_denoising=True
    s.render.resolution_x=s.render.resolution_y=640; s.render.film_transparent=True; s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.055,.05,.07,1); bg.inputs[1].default_value=1.6
    for rx,rz,f,c in ((50,-35,3.6,(1,.9,.76)),(65,130,2.2,(.62,.72,1)),(20,60,.9,(1,1,1))):
        l=bpy.data.lights.new('s','SUN'); l.energy=f; l.color=c; ob=bpy.data.objects.new('s',l); s.collection.objects.link(ob); ob.rotation_euler=(math.radians(rx),0,math.radians(rz))
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=3.25; c=bpy.data.objects.new('c',cam); s.collection.objects.link(c); s.camera=c
    for i,(az,el) in enumerate(((0,8),(38,18))):
        a,e=math.radians(az),math.radians(el); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
        c.location=d*8; c.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); s.render.filepath=OUT+'%s_%d.png'%(nome,i); bpy.ops.render.render(write_still=True)
gasto()
