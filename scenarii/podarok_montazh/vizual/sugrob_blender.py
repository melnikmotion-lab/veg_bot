import bpy, math, sys, bmesh
from mathutils import Vector
argv=sys.argv[sys.argv.index('--')+1:]; RES=float(argv[0]); SAMP=int(argv[1]); OUT=argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SAMP
try: sc.cycles.use_denoising=False
except: pass
sc.render.resolution_x=int(1080*RES); sc.render.resolution_y=int(1920*RES)
sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=-0.3
def mat(name,col,rough=0.4,trans=0,ior=1.45,sss=0,emit=None,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough
    p.inputs['Transmission Weight'].default_value=trans; p.inputs['IOR'].default_value=ior
    p.inputs['Subsurface Weight'].default_value=sss
    p.inputs['Coat Weight'].default_value=coat
    return m
def srgb(h): 
    c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(((v+0.055)/1.055)**2.4 if v>0.04045 else v/12.92 for v in c)
# циклорама: пол плавно переходит в стену
prof=[]; R=1.0
for i in range(0,40): prof.append((-14+i*0.35,0.0))   # пол y от -14 до ~-0.35
for i in range(0,25):
    a=i/24*math.pi/2; prof.append((0+R*math.sin(a),R-R*math.cos(a)))
for i in range(1,20): prof.append((R,R+i*0.8))
me=bpy.data.meshes.new('cyc'); bm=bmesh.new(); X=[-15,15]
rows=[[bm.verts.new((x,y,z)) for (y,z) in prof] for x in X]
for j in range(len(prof)-1): bm.faces.new((rows[0][j],rows[0][j+1],rows[1][j+1],rows[1][j]))
bm.to_mesh(me); ob=bpy.data.objects.new('cyc',me); sc.collection.objects.link(ob)
for f in me.polygons: f.use_smooth=True
hm=bpy.data.materials.new('hold'); hm.use_nodes=True; nt=hm.node_tree; nt.nodes.clear()
ho=nt.nodes.new('ShaderNodeHoldout'); outn=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(ho.outputs[0],outn.inputs[0])
ob.data.materials.append(hm)
sc.render.film_transparent=True
# сугроб спереди
bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-7.6,0.05)); sn=bpy.context.object; sn.scale=(14,3.2,1)
bpy.ops.object.transform_apply(scale=True)
m=sn.modifiers.new('sub','SUBSURF'); m.levels=6; m.render_levels=6; m.subdivision_type='SIMPLE'
tx=bpy.data.textures.new('n','CLOUDS'); tx.noise_scale=1.2
d=sn.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=1.0; d.mid_level=0.0
# горка к краям и спереди: второй дисплейс градиентом
tx2=bpy.data.textures.new('g','BLEND'); tx2.progression='QUADRATIC_SPHERE'
sn.data.materials.append(mat('snow',srgb('FFFFFF'),rough=0.8,sss=0))
bpy.ops.object.shade_smooth()
# стеклянные шары
gl=mat('glass',srgb('FFE6EE'),rough=0.02,trans=1.0,ior=1.33)
for loc,r in []:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=64,ring_count=32); s=bpy.context.object; s.data.materials.append(gl); bpy.ops.object.shade_smooth()
# свет
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*srgb('F7D3DF'),1); w.node_tree.nodes['Background'].inputs[1].default_value=0.3
def area(loc,rot,size,power,col):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=rot; sc.collection.objects.link(o)
area((-1.5,-3.5,6),(math.radians(-10),0,0),4,550,srgb('FFF6EE'))   # тёплый светло-жёлтый сверху слева
area((5,-6,3),(math.radians(70),0,math.radians(40)),5,60,srgb('FFC2D6'))      # розовый справа
sp=bpy.data.lights.new('s','SPOT'); sp.energy=600; sp.spot_size=math.radians(38); sp.spot_blend=0.9; sp.color=srgb('FFF4DA'); sp.shadow_soft_size=0.5
so=bpy.data.objects.new('s',sp); so.location=(0,-5,3); so.rotation_euler=(math.radians(82),0,0); sc.collection.objects.link(so)                          # свет на стену за героями
# камера
cam=bpy.data.cameras.new('c'); cam.lens=40; cam.sensor_fit='VERTICAL'; cam.sensor_height=24*16/9
co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
co.location=(0,-11,3.4); co.rotation_euler=(math.radians(80),0,0)
cam.dof.use_dof=True; cam.dof.focus_distance=11; cam.dof.aperture_fstop=1.6
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
bpy.ops.render.render(write_still=True)
