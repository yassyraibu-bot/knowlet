"""晦（つごもり）。spr.py の部品だけで作る。外の素材は使わない"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','guild'))
import spr
from spr import *
spr.OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'out'); os.makedirs(spr.OUT,exist_ok=True)
R=random.Random(7)
def tsugo(b,arm=0,small=0):
    ck=mat('2a2f5c',.03,.9); ci=mat('12142c'); ed=mat('7f86c8',.12); ring=mat('fff0c0',7); gd=mat('c9a24a',.12,.4,.6); pale=mat('c8cfe8',.25); st=mat('ffffff',6); vd=mat('040308')
    # 衣。裾はちぎれて宙に浮く
    n=30;V=[];f=[];H=9
    for i in range(H+1):
        t=i/H
        for j in range(n):
            a=2*pi*j/n; r=(.3+.95*t**1.25)*(1+.09*sin(a*6+t*2)*t); z=2.75-2.3*t+b; 
            if i==H: z-=.22*abs(sin(a*4.5+1))
            V.append(Vector((r*cos(a),r*.72*sin(a),z)))
    for i in range(H):
        for j in range(n): f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    add(V,f,ck)
    for s in(-1,1): tube(ed,[(s*.1,-.3,2.6+b),(s*.2,-.52,1.9+b),(s*.3,-.72,1.1+b),(s*.42,-.9,.35+b)],[.035,.045,.05,.03],6)
    for i in range(46):  # 衣の星
        t=R.uniform(.25,.98); a=R.uniform(pi+.25,2*pi-.25); r=(.3+.95*t**1.25)*1.02; ell(st,(r*cos(a),r*.72*sin(a)-.02,2.75-2.3*t+b),R.choice((.018,.022,.034)),None,6)
    # 肩と頭巾、顔のあるはずの所は暗い穴
    ell(ck,(0,0,2.72+b),(.62,.42,.34)); ell(ck,(0,.06,3.22+b),(.44,.42,.52)); ell(vd,(0,-.2,3.2+b),(.33,.24,.4)); tube(ed,[(.33*sin(k*pi/10)*1.02,-.34,3.2+b+.41*cos(k*pi/10)) for k in range(21)],.035,6)
    for s in(-1,1): ell(ring,(s*.11,-.43,3.2+b),(.035,.03,.07))
    # 背に負う、食われた月の輪
    c=Vector((0,.5,3.3+b)); P=[c+Vector((1.12*sin(k*2*pi/48),0,1.12*cos(k*2*pi/48))) for k in range(49)]; tube(ring,P,[.035+.085*(.5+.5*cos(2*pi*k/48-2.3))**2 for k in range(49)],8)
    for k in range(12):
        a=k*pi/6; q=c+Vector((1.36*sin(a),0,1.36*cos(a))); tube(gd,[q,q+Vector((sin(a),0,cos(a)))*(.26 if k%3==0 else .13)],[.05,.02],6)
    # 腕と、時計の針の杖
    HD=[((-1.05,-.5,1.95),(.95,-.5,1.7)),((-1.25,-.3,2.9),(1.1,-.4,2.3))][arm]
    for s,h in zip((-1,1),HD):
        h=Vector(h)+Vector((0,0,b)); tube(ck,[(s*.45,0,2.72+b),(s*.85,-.15,(2.72+h.z)/2+.05),h],[.22,.27,.3],12); ell(ci,h+Vector((0,-.03,-.03)),(.25,.25,.2)); 
        for j in range(4): a=-.55+j*.37; tube(pale,[h,h+Vector((s*.1+.12*sin(a),-.16,-.2)),h+Vector((s*.1+.24*sin(a),-.24,-.42))],[.05,.04,.012],6)
    h=Vector(HD[0])+Vector((0,-.18,b)); d=Vector([(-.12,0,1),(.5,0,1)][arm]).normalized(); sd=Vector((d.z,0,-d.x)); tube(gd,[h-d*1.75,h+d*1.3],.045,8)
    tip=h+d*1.3; add([tip-d*.05,tip+sd*.2+d*.28,tip+d*1.0,tip-sd*.2+d*.28,tip+Vector((0,-.07,0))+d*.28,tip+Vector((0,.07,0))+d*.28],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(0,5,1),(1,5,2),(2,5,3),(3,5,0)],gd,False); tube(gd,[tip+sd*.2*sin(k*pi/8)+d*(-.12+.2*cos(k*pi/8)) for k in range(17)],.03,6)
    # まわりを回る、日付の石
    for k in range(7):
        a=pi*1.02+k*pi/6.2; p=Vector((1.55*cos(a),1.0*sin(a),.95+b*1.6+.12*sin(k*2.1))); ell(mat('d8cfb4',.12),p,(.15,.1,.11),None,10); ell(mat('8f8668'),p+Vector((0,-.085,0)),(.05,.03,.06),None,8)
if __name__=='__main__':
    L=[]
    for b,arm in((0,0),(-.06,0),(.05,1)): R.seed(7); reset(); tsugo(b,arm); lights(2.6,3.4,(1,.9,.8),(.55,.65,1)); L.append(shoot('t',150,178,35,2.35))
    finish(L,['tsugo0','tsugo1','tsugo2'],40)
    o=Image.new('RGBA',(300,178))
    for i,n in enumerate(('tsugo0','tsugo2')): o.paste(Image.open(os.path.join(spr.OUT,n+'.png')),(150*i,0))
    o.save(os.path.join(spr.OUT,'st_tsugo.webp'),lossless=True,quality=100,method=6)
