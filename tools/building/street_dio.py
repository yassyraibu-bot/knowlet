"""街を近くで歩くとき（v164 から）の、はじまりの泉（f_spring）とギルドの石段（f_mgd、f_mgdL）。形は diorama/springlot.py と gdstair.py をそのまま使い、正面の低い所（28度）から見る。
PYTHONPATH=guild python street_dio.py 出力先 [回数]"""
import sys,os,math; _O=sys.argv[1]; _N=int(sys.argv[2]) if len(sys.argv)>2 else 32; _h=os.path.join(os.path.dirname(os.path.abspath(__file__)),'diorama')
from PIL import Image as _I
def _shot(src,out,yaw,light):
    s0=open(os.path.join(_h,src),encoding='utf8').read(); s0=s0[:s0.index('# 街の建物と同じ角度')]; g={'__file__':os.path.join(_h,src),'__name__':'x'}; sys.argv=[src,'-','-',str(_N)]; exec(compile(s0,src,'exec'),g)
    import bpy; from mathutils import Vector,Matrix
    el=math.radians(28); d=Matrix.Rotation(yaw,4,'Z')@Vector((0,-math.cos(el),math.sin(el))); s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=10; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=d*40; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); s.camera=o
    g['sun']((-.2,.75,-1),3.4,(1,.94,.82),.05); s.world=s.world or bpy.data.worlds.new('w'); s.world.use_nodes=True; b=s.world.node_tree.nodes.get('Background'); b.inputs[0].default_value=(.72,.82,1,1); b.inputs[1].default_value=.75; W=960
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=W; s.cycles.samples=_N; s.cycles.use_denoising=True; s.cycles.transparent_max_bounces=24; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    box=(0,70,W,round(W/2+math.sin(el)/2*W)); f=_O+'/_t.png'; s.render.filepath=f
    def go(name,mode,w,q): bpy.ops.render.render(write_still=True); i=_I.open(f).convert(mode).crop(box); i.resize((w,round(i.height*w/W)),_I.LANCZOS).save(f'{_O}/{name}.webp',quality=q,method=6)
    go(out,'RGBA',640,80)
    if light:
        for l in list(bpy.data.lights):
            if l.type=='SUN': l.energy=0
        b.inputs[1].default_value=0; s.render.film_transparent=False; go(out+'L','RGB',320,70)
    os.remove(f)
_shot('springlot.py','f_spring',math.pi/4,0); _shot('gdstair.py','f_mgd',math.pi/2,1)
