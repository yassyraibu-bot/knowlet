"""終了画面の飾り。python end.py 等級(2-5) 出力 [サンプル] 。梟は owle.py で別に描き、間にはさむ"""
import sys,os; sys.path.insert(0,sys.path[0]); from base import *
G=int(sys.argv[1]); LAY=sys.argv[2]; OUT=sys.argv[3]; SPP=int(sys.argv[4]) if len(sys.argv)>4 else 40
sc=start(1080,810,SPP,2); rd=random.Random(9)
gold=M('f0a838',.16,1,0,.3,bump=.05,bs=.8,wear=1.6); gold2=M('ffc95a',.12,1,0,.3,bump=.03,bs=1.2); brz=M('a8652c',.28,1,0,.2,bump=.12,bs=.8,wear=2); sil=M('b9c4d8',.22,1,0,.2,bump=.05,bs=.8,wear=1.5); iron=M('2b2a30',.4,.9,0,.1,bump=.1,bs=1)
ruby=M('d00418',.03,.1,.5,1); sap=M('0b3cc8',.03,.1,.5,1); eme=M('04904a',.03,.1,.5,1); wax=M('e8d6b0',.5,0,.10,.2); fl=M('ffb040',.3,0,9); lac=M('2a0508',.12,.2,0,1)
circ=lambda r,n=96,cx=0,cz=0:[(cx+r*math.cos(2*math.pi*i/n),cz+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def ring(r0,r1,y,ext,bev,m): shape([circ(r1,128,0,6),circ(r0,128,0,6)],y,ext,bev,m,4)
def coin(x,y,z,rx,ry):
    bpy.ops.mesh.primitive_cylinder_add(radius=2.3,depth=.5,vertices=40,location=(x,y,z),rotation=(rx,ry,0)); o=bpy.context.object; o.data.materials.append(gold2 if rd.random()<.6 else gold); b=o.modifiers.new('b','BEVEL'); b.width=.14; b.segments=2
def candle(x,z,h,m):
    lathe([(2.2,0),(2.2,.1)],(x,-8,z),m) if 0 else None
    tube([(x,z),(x,z+h)],1.25,wax,-9); tube([(x,z-9),(x,z)],.45,m,-9); ball((x,-9,z),1,m,(2.1,1.2,.5)); ball((x,-9,z-9),1,m,(2.6,1.2,.6)); ball((x,-9.4,z+h+2.0),1,fl,(.62,.5,1.9),24)
if LAY=='back':
    if G==2:
        ball((0,18,8),29,M('cfd8ea',.8,0,.22,0,bump=.5,bs=.12),(1,.2,1),96); ring(33,34.2,14,.4,.3,sil)
        for i in range(12): a=math.radians(30*i+15); ball((33.6*math.cos(a),12,6+33.6*math.sin(a)),.9,sil)
    if G==3:
        ring(27,30,10,.6,.8,brz); ring(33.5,34.8,12,.4,.4,brz)
        for i in range(36): a=10*i; r=math.radians(a); leaf(30*math.cos(r),6+30*math.sin(r),a,7 if i%3 else 12,1.5,brz,10,1.1,0)
    if G>=4:
        n=2 if G==5 else 1
        for s in(-1,1):   # 大きな翼
            for r,(k,L,w,y,m) in enumerate(((13,47,3.3,8,gold),(11,33,2.7,5,gold2 if G==5 else brz),(9,20,2.2,2,gold))):
                for i in range(k): t=i/(k-1); a=90-s*(18+88*t); leaf(s*(7+4*t),2-8*t,a,L*(.62+.38*math.sin(math.pi*(.15+.7*t))),w,m,y-.15*i,1.6,s*.13,20)
        ring(23,25.5,12,.6,.7,gold); ring(28,29,13,.4,.3,gold2)
        for i in range(48): a=7.5*i; r=math.radians(a); leaf(25.5*math.cos(r),6+25.5*math.sin(r),a,(6,10,6,15)[i%4] if G==5 else (4,8)[i%2],1.1,gold2,12.5,.9,0)
        if G==5:
            for i in range(24): a=math.radians(15*i); ball((24.2*math.cos(a),10.4,6+24.2*math.sin(a)),1.0,(ruby,sap,eme)[i%3],(1,.6,1))
            for s in(-1,1):
                x=s*45.2; tube([(x,-38),(x,30)],3.6,lac,6); 
                for k in range(60): z=-38+68*k/59; 
                tube([(x+3.9*math.cos(t*.5),-38+68*t/90,6-3.9*abs(math.sin(t*.5))-.2) for t in range(91)],.55,gold2)
                for z in(-36,31): shape([rr(x-5.4,z-2,x+5.4,z+2,.8)],3,3,.6,gold)
                ball((x,2,35.5),2.6,ruby)
else:
    if G==1: tube([(-52,-30),(-25,-31.5),(0,-31),(28,-32.5),(52,-29)],2.0,iron,-8,taper=lambda t:1-.35*t)
    if G==2:
        tube([(-52,-31),(52,-31)],1.5,sil,-8)
        for s in(-1,1): ball((s*25,-8,-31),2.6,sil); ball((s*36,-8,-31),1.7,sil)
    if G==3:
        tube([(-52,-32),(52,-32)],1.5,brz,-8)
        for s in(-1,1):
            for x,z,h in((43,-15,9),(35.5,-20,8),(28,-24,7)): candle(s*x,z,h,brz)
    if G>=4:
        shape([rr(-54,-46,54,-31,2)],-9,1.5,.8,lac); tube([(-54,-31),(54,-31)],1.0,gold2,-10.6)
        for s in(-1,1):
            for k in range(9): leaf(s*(6+5.2*k),-34.6,90-s*(90+(9 if k%2 else -9)),8,1.6,gold,-11.4,1.0,s*(.1 if k%2 else -.1))
        ball((0,-12,-34.6),2.8,ruby,(1,.5,1)); lathe([(3.9,0),(3.9,.8),(2.9,1.3)],(0,-11,-34.6),gold2)
        for s in(-1,1):
            for x,z,h in(((37,-17,9),(29.5,-21,7)) if G==5 else((41,-16,9),(33,-20,7))): candle(s*x,z,h,gold2)
    if G==5:   # 冠と金貨の山
        zc=14.2; shape([[(-9.6,zc),(9.6,zc),(11.4,zc+8.4),(6.2,zc+4.6),(3.6,zc+10.6),(0,zc+5.4),(-3.6,zc+10.6),(-6.2,zc+4.6),(-11.4,zc+8.4)]],-9,.7,.5,gold2); shape([rr(-10.4,zc-1.6,10.4,zc+1.4,.9)],-10.2,.8,.5,gold)
        for x,z,m in((-11.4,zc+9.4,ruby),(-3.6,zc+11.8,sap),(3.6,zc+11.8,sap),(11.4,zc+9.4,ruby)): ball((x,-9.4,z),1.35,m)
        for x,m in((-6.6,eme),(0,ruby),(6.6,eme)): ball((x,-11.2,zc-.1),1.25 if x else 1.6,m,(1,.6,1))
        for i in range(420):
            s=rd.choice((-1,1)); u=rd.random()**1.5; x=s*(54-44*u); top=-24-15*u**.8; coin(x,-14-rd.random()*7,top-rd.random()*(top+42),rd.uniform(-.7,1.2),rd.uniform(-.7,.7))
        for i in range(14): s=rd.choice((-1,1)); u=rd.random(); ball((s*(50-30*u),-23,-31-8*u-rd.random()*3),1.3,rd.choice((ruby,sap,eme)))
world(k={1:.10,2:.30,3:.32,4:.42,5:.55}[G]); light((-60,-90,70),{1:9000,2:30000,3:40000,4:70000,5:100000}[G],50,(.75,.85,1) if G==2 else (1,.88,.68)); light((70,-60,-20),{1:4000,2:9000,3:26000,4:36000,5:46000}[G],40,(.5,.6,1) if G==2 else(1,.5,.25))
cam(100,at=(0,0,0)); render(OUT)
