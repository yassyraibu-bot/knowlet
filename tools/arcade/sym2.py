"""リールの図柄（横長）。python sym2.py 出力先 [名前...]"""
import sys,os; sys.path.insert(0,sys.path[0]); from base import *
OUT=sys.argv[1]; W,H=480,264
def go(name,f,**k):
    if sys.argv[2:] and name not in sys.argv[2:]: return
    start(W,H,96); world(k=k.get('k',.62)); light((-5,-8,7),k.get('e',430),3,(1,.93,.82)); light((6,-5,1),260,3,(1,.8,.6)); light((0,-6,-6),120,4,(1,.5,.35)); f(); cam(4.0,off=(0,-30,2.2)); render(f'{OUT}/{name}.png')
S7=[(-1.36,.90),(1.42,.90),(1.42,.44),(.34,-.94),(-.62,-.94),(.36,.28),(-.62,.28),(-.80,.02),(-1.36,.02)]
S7b=[(-1.24,.79),(1.30,.79),(1.30,.47),(.28,-.83),(-.38,-.83),(.60,.39),(-.56,.39),(-.74,.13),(-1.24,.13)]
S7c=[(-1.15,.71),(1.21,.71),(1.21,.50),(.235,-.755),(-.21,-.755),(.76,.47),(-.52,.47),(-.70,.21),(-1.15,.21)]
def seven():
    g=M('d79a35',.2,1,wear=.25,bump=.06,bs=5); r=M('a80610',.16,.35,.05,1,bump=.10,bs=3.5); r2=M('d4060e',.10,.35,.05,1,bump=.10,bs=2.6)
    shape([S7],0,.14,.07,g); shape([S7b],-.20,.05,.03,M('2a0204',.3)); shape([S7c],-.24,.04,.085,r2,2)
def gold7():
    g=M('ffb52a',.10,1); d=M('8a5208',.25,1); p=M('ffd24a',.14,.75,.16,1,bump=.05,bs=4); ru=M('d80420',.03,.1,.25,1)
    shape([S7],0,.14,.08,g); shape([S7b],-.21,.04,.03,d); shape([S7c],-.26,.05,.08,p,2)
    for x,z,s in((.98,.60,.12),(-.92,.46,.12),(.50,.02,.10),(.12,-.46,.09)): ball((x,-.40,z),s,ru,(1,.5,1)); lathe([(s*1.35,0),(s*1.35,.06),(s*1.02,.09)],(x,-.36,z),g)
def eye():
    n=40; e=lambda a,b:[(-a+2*a*i/n,b*math.sin(math.pi*i/n)**.85+.1*(1-i/n)*0) for i in range(n+1)]+[(a-2*a*i/n,-b*.8*math.sin(math.pi*i/n)**.85) for i in range(1,n)]
    g=M('d79a35',.18,1,wear=.2,bump=.05,bs=5); shape([e(1.72,.98),e(1.38,.66)],0,.14,.06,g); shape([e(1.45,.72)],.05,.08,.02,M('120404',.15,.2,0,1))
    ball((0,.02,.03),.62,M('ff9a00',.12,.1,.35,1,bump=.2,bs=9),(1,.42,1)); ball((0,-.10,.03),.40,M('ff3c00',.1,.1,.45,1),(1,.42,1)); ball((0,-.18,.03),.24,M('050202',.05,0,0,1),(.55,.5,1.25)); ball((-.22,-.33,.28),.08,M('ffffff',.1,0,3))
    for i in range(24): a=math.radians(i*15); tube([(.33*math.cos(a),.03+.33*math.sin(a),-.24),(.57*math.cos(a),.03+.57*math.sin(a),-.10)],.014,M('6a2400',.4))
    for s in(-1,1):
        for i in range(3): leaf(s*(1.05+.12*i),.45-.32*i,90-s*(35+22*i),.62-.06*i,.10,g,-.02,.10,-s*.15)
def bell():
    g=M('ffc02a',.13,1,bump=.02,bs=4); d=M('a86410',.22,1); pr=[(.02,.92),(.16,.88),(.34,.70),(.44,.42),(.52,.02),(.66,-.34),(.86,-.58),(.90,-.66),(.84,-.72)]; N=72; v=[(q*1.12*math.cos(2*math.pi*i/N),q*math.sin(2*math.pi*i/N),z) for q,z in pr for i in range(N)]
    me=bpy.data.meshes.new('b'); me.from_pydata(v,[],[(a*N+i,a*N+(i+1)%N,(a+1)*N+(i+1)%N,(a+1)*N+i) for a in range(len(pr)-1) for i in range(N)]); me.materials.append(g)
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new('b',me); bpy.context.scene.collection.objects.link(o); o.scale=(.92,.92,.92); o.location=(0,0,-.05); s=o.modifiers.new('s','SUBSURF'); s.render_levels=2
    ball((0,-.1,-.76),.17,d); 
    for z,q in((-.40,.80),(-.10,.605)): tube([(q*math.cos(2*math.pi*i/48),z,q*.92*math.sin(2*math.pi*i/48)) for i in range(48)],.035,d,cyc=True)
    red=M('b0101a',.35,.1,0,.6)
    for s in(-1,1): leaf(s*.15,.42,90-s*80,1.40,.22,red,.15,.07,s*.10); leaf(s*.2,.20,90-s*108,1.25,.18,red,.2,.06,s*.08)
def moon():
    s=M('dfe6f5',.22,.35,.10,1,bump=.03,bs=5); b=M('0a3fae',.1,.2,.18,1,bump=.12,bs=3); o=[(1.62*math.cos(2*math.pi*i/64),.92*math.sin(2*math.pi*i/64)) for i in range(64)]; shape([o,[(x*.9,z*.86) for x,z in o]],0,.14,.05,s); shape([[(x*.93,z*.9) for x,z in o]],.04,.08,.01,b)
    n=40; R1,R2,dx=.70,.56,.30; ix=(R1*R1-R2*R2+dx*dx)/(2*dx); iz=math.sqrt(R1*R1-ix*ix); A1=math.atan2(iz,ix); A2=math.atan2(iz,ix-dx); q=lambda r,o,t:(-.30+o+r*math.cos(t),r*math.sin(t))
    shape([[q(R1,0,A1+(2*math.pi-2*A1)*i/n) for i in range(n+1)]+[q(R2,dx,-A2-(2*math.pi-2*A2)*i/n) for i in range(1,n)]],-.16,.05,.06,s)
    for x,z,q in((.72,.30,.10),(1.02,-.02,.07),(.66,-.32,.06)): ball((x,-.12,z),q,M('ffffff',.2,0,1.5),(1,.5,1))
def feather():
    m=[M(c,.2,.6,.03,.9) for c in('0b7d5a','0f9a6a','0a6a50')]; g=M('e0a63c',.16,1); ball((0,-.12,-.30),.26,g,(1,.5,1)); ball((0,-.26,-.30),.15,M('d4060e',.05,.1,.2,1),(1,.5,1))
    for q in(-1,1):
        for i in range(7): t=i/6; a=90-q*(24+66*t); L=1.10+.62*math.sin(math.pi*(.25+.6*t)); leaf(q*.12,-.36+.03*i,a,L,.17,m[i%3],-.02*i,.10,q*.10,24)
        for i in range(5): t=i/4; leaf(q*.10,-.34,90-q*(30+58*t),.62+.18*t,.11,g,-.18-.01*i,.08,q*.08,16)
def tome():
    k=M('0b0a0c',.12,.3,0,1); g=M('e0a63c',.16,1,wear=.15,bump=.03,bs=5); shape([rr(-1.66,-.84,1.66,.84,.22),rr(-1.50,-.68,1.50,.68,.14)],0,.14,.05,g); shape([rr(-1.54,-.72,1.54,.72,.14)],.04,.08,.01,k)
    text('梟',0,.0,1.25,-.10,.05,.022,M('ffc04a',.2,.6,.45))
    for s in(-1,1):
        for i in range(4): leaf(s*.68,.30-.17*i,90-s*(58+17*i),.74-.07*i,.085,g,-.08,.09,-s*.1)
for n,f in dict(yseven=seven,ygold=gold7,yeye=eye,ybell=bell,ymoon=moon,yfeather=feather,ytome=tome).items(): go(n,f)
