import sys, math
sys.argv=sys.argv[:1]
import bpy, m
exec(open('m4.py').read().split("O='/mnt")[0].replace('sys.argv=sys.argv[:1]',''))
exec("def chave():"+open('m3.py').read().split("def chave():")[1].split("def corda():")[0])
exec(open('m3.py').read().split("K,W=m.K,m.W")[1].split("def anel")[0])
K,W=m.K,m.W
from mathutils import Vector
exec("def anel"+open('m3.py').read().split("def anel")[1].split("def chave")[0])
O='/mnt/user-data/outputs/modelos/'
def junta(nome,objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    objs[0].name=nome; objs[0].data.name=nome
def salva(arq,fn,grupos):
    bpy.ops.wm.read_factory_settings(use_empty=True); fn()
    todos=[o for o in bpy.data.objects if o.type=='MESH']
    for nome,filtro in grupos:
        sel=[o for o in todos if filtro(o)]
        todos=[o for o in todos if o not in sel]
        junta(nome,sel)
    for o in bpy.data.objects:
        if o.type=='MESH': print(arq,o.name,sum(len(p.vertices)-2 for p in o.data.polygons))
    bpy.ops.export_scene.gltf(filepath=O+arq+'.glb',export_format='GLB')
def da_ponta(o,z0): return o.name.startswith(('ponta','olhal')) or (o.name.startswith('no') and not o.name.endswith('%.2f'%z0))
salva('rope_mao',lambda:corda(0.54,0.54,0,-0.55,0.18,0.2),[('ponta',lambda o:da_ponta(o,0.2)),('volta',lambda o:True)])
salva('rope_cintura',lambda:corda(1.03,0.57,-0.95,-0.68,0.12,0.15),[('ponta',lambda o:da_ponta(o,0.15)),('volta',lambda o:True)])
salva('key',chave,[('miolo',lambda o:o.data.materials[0].name=='ferro'),('latao',lambda o:True)])
