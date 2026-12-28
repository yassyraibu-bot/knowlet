"""ステンドグラスの質感を描く。使い方: python glass.py 出力先 サンプル数
ふちの不ぞろいな多角形の石を真上から見た画像。アプリ側で窓の1枚ごとに切り抜いて使う"""
import sys,os,math,random
OUT,SPP=sys.argv[1],int(sys.argv[2]); HERE=os.path.dirname(os.path.abspath(__file__))
sys.argv=['x','/tmp/none','100','8','0.338']
src=open(HERE+'/render.py').read(); exec(src[:src.index("bpy.ops.wm.read_factory")])
os.makedirs(OUT,exist_ok=True); DEN=22
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; world(); r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.resolution_x=r.resolution_y=320
cy=sc.cycles; cy.samples=SPP; cy.use_denoising=True; cy.max_bounces=20; cy.transmission_bounces=20; cy.sample_clamp_indirect=10; sc.view_settings.view_transform='Standard'
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=.37; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); co.location=(0,0,5); sc.camera=co
FO=foil()
def stone(n,seed,m):
    random.seed(seed); H=.05; rr=.31
    o=[(rr*random.uniform(.93,1.07)*math.cos(2*math.pi*(i+random.uniform(-.16,.16))/n+.4),rr*random.uniform(.93,1.07)*math.sin(2*math.pi*(i+random.uniform(-.16,.16))/n+.4)) for i in range(n)]
    ring=lambda s,z,h=0:[(((o[i][0]+o[(i+1)%n][0])/2 if h else o[i][0])*s,((o[i][1]+o[(i+1)%n][1])/2 if h else o[i][1])*s,z) for i in range(n)]
    v=ring(1,0)+ring(.8,H*.6,1)+ring(.6,H)+ring(.66,-H*.75,1)+ring(.33,-H*1.35)+[(0,0,-H*1.8)]; f=[]
    for i in range(n):
        j=(i+1)%n; f+=[(i,j,n+i),(n+i,j,n+j),(n+i,n+j,2*n+j),(2*n+i,n+i,2*n+j),(i,3*n+i,j),(3*n+i,3*n+j,j),(3*n+i,4*n+j,3*n+j),(4*n+i,4*n+j,3*n+i),(4*n+i,4*n+j,5*n)]
    f.append(tuple(range(2*n,3*n))); me=bpy.data.meshes.new('g'); me.from_pydata(v,[],f)
    import bmesh; b=bmesh.new(); b.from_mesh(me); assert all(len(e.link_faces)==2 for e in b.edges); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    me.materials.append(m); me.materials.append(FO)
    for p in me.polygons: p.material_index=1 if p.center.z<-1e-4 else 0
    ob=bpy.data.objects.new('g',me); sc.collection.objects.link(ob); return ob
PICK=[tuple(map(int,x.split(':'))) for x in os.environ.get('PICK','6:31,5:22,5:25').split(',')]
for l in ([int(os.environ['L'])] if 'L' in os.environ else range(1,6)):
    m=mat(l)
    for c,(n,sd) in enumerate(PICK,1):
        ob=stone(n,sd,m); r.filepath=f'{OUT}/{l}_{c}.png'; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(ob)
