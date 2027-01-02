"""街の外を囲む、巨大な水門と壁の遠景（town/gwall.webp と夜の灯り gwallL.webp）。python gwall.py 大きさ 回数 [L]
街の背景（sea_bg.py）の水平線に重ねる透ける絵。横は街の幅（400）ちょうど。形も模様も計算で作る"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_)
Q,N_=sys.argv[1:3]; LT=len(sys.argv)>3; sys.argv=['x','gwall'+('L' if LT else ''),Q,N_]
exec(open(D_+'/hd.py').read().split("STONE=")[0]); exec(open(D_+'/daimon.py').read())
reset(); D=Dai(2.2,light=9 if LT else 1.2,moss=9); R=100; EY=15.5; GA=rd(12.5)
F=lambda a:(Vector((R*sin(a),R*cos(a),0)),Vector((sin(a),cos(a),0)))
g=.094; D.wall(F,rd(-62),GA-g,90,11.5,2.2,.95,7,2); D.wall(F,GA+g,rd(62),72,11.5,2.2,.95,7,2)
p,e=F(GA); u=Vector((e.y,-e.x,0)); M=Matrix.Translation(p)@Matrix(((u.x,e.x,0,0),(u.y,e.y,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Scale(1.72,4); D.gate(M,0)
for a in(-50,-36,-22,-8,33,47): # 小さな見張りの塔
    p,e=F(rd(a)); u=Vector((e.y,-e.x,0)); M=Matrix.Translation(p)@Matrix(((u.x,e.x,0,0),(u.y,e.y,0,0),(0,0,1,0),(0,0,0,1)))@Matrix.Scale(.84,4); D.bx(M,D.dk,(0,0,-2),(5,5,4),(.94,.94)); D.bx(M,D.st,(0,0,2),(4.5,4.5,14.5),(.84,.84)); D.bx(M,D.tp,(0,0,16.5),(4.4,4.4,.7)); D.bx(M,D.br,(0,0,17.2),(3.2,3.2,2),(.25,.25)); D.rg(M,D.go,(0,0,20.2),.9,.16,28); D.bx(M,D.li,(0,-2.15,8),(.55,.1,4)); D.bx(M,D.go,(0,0,13.6),(3.96,3.96,.3))
W,H=1200,600; fx=286/400*36 # 36mm の幅に 400 の街
if LT: world((0,0,0),0)
else: world((.50,.62,.86),.95); sun((.55,.62,-.6),4.6,(1,.92,.78),.04)
import bpy
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); bpy.context.collection.objects.link(co); s=bpy.context.scene; s.camera=co; cd.lens=fx; cd.sensor_width=36; cd.clip_end=1000; co.location=(0,0,EY); co.rotation_euler=(pi/2,0,0)
HZ=300; cd.shift_y=(HZ-H/2)/W # 水平線は上から HZ 画素め
s.render.resolution_x=int(W*float(Q)); s.render.resolution_y=int(H*float(Q)); s.cycles.samples=int(N_); s.cycles.use_denoising=True; s.render.film_transparent=not LT; s.render.image_settings.color_mode='RGBA'; s.render.filepath=O+('gwallLraw.png' if LT else 'gwallraw.png')
bpy.ops.render.render(write_still=True)
