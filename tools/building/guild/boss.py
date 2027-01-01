import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from spr import *
def spiral(m,c,r,rad,F,a0=0,s=1,turn=1.7):
    P=[]
    for i in range(46): t=i/45; a=a0+s*t*turn*2*pi; q=r*(1-t*.88); P.append(Vector(c)+F@Vector((q*cos(a),0,q*sin(a))))
    tube(m,P,rad,8)
def boss(p):
    g=lambda k,d:p.get(k,d); F=Matrix.Rotation(rd(-34),3,'Z'); b=g('bob',0); ln=Matrix.Rotation(rd(g('lean',0)),3,'Y')
    st=mat('7d8288',rough=.95,moss='5f8a34'); sd=mat('5e646d',rough=.95,moss='4d7630'); ru=mat('ffc24a',g('glow',5)); 
    W=lambda q,l=1:(ln@(F@Vector(q)) if l else F@Vector(q))+Vector((0,0,b if l else 0)); Z=rd(-34)
    L=rd(g('lean',0))
    for s in(-1,1): # 脚
        rock(sd,W((s*.5,.0,.28),0),(.62,.72,.55),3+s,(0,0,Z)); rock(st,W((s*.46,0,.72),0),(.5,.5,.5),8+s,(0,0,Z+.3))
    rock(sd,W((0,0,1.02)),(1.05,.8,.5),21,(0,L,Z)); rock(st,W((0,.05,1.72)),(1.75,1.15,1.25),5,(0,L,Z),.13,4)
    rock(st,W((.1,.25,2.3)),(1.2,.9,.55),12,(.1,L,Z))
    # 背の立石
    for x,y,z,h,r in((-.5,.5,2.55,1.15,-.22),(.08,.62,2.8,1.45,.03),(.6,.48,2.5,.95,.25)): rock(sd,W((x,y,z)),(.34,.26,h),int(h*40),(0,r+L,Z),.1,3)
    # 頭
    hx=g('head',0); rock(st,W((0,-.62,2.2+hx)),(.78,.66,.62),31,(0,L,Z),.12); rock(sd,W((0,-.82,2.42+hx)),(.84,.42,.2),33,(.15,L,Z),.1); rock(sd,W((0,-.8,1.95+hx)),(.6,.46,.2),35,(0,L,Z),.1)
    for s in(-1,1): ell(ru,W((s*.17,-1.0,2.24+hx)),(.085,.05,.055),F)
    for s in(-1,1): # 枝の角
        h=mat('5a4230'); B=W((s*.3,-.5,2.5+hx)); q=lambda x,y,z:B+ln@(F@Vector((s*x,y,z)))
        tube(h,[B,q(.25,.02,.28),q(.3,0,.62),q(.52,-.04,.92)],[.075,.06,.05,.02],8); tube(h,[q(.29,0,.5),q(.1,-.03,.82)],[.045,.015],8); tube(h,[q(.27,0,.36),q(.58,-.05,.5)],[.045,.015],8)
        for a,c in(((.52,-.04,.95),'7fae3e'),((.1,-.03,.85),'6a9a38'),((.6,-.05,.53),'7fae3e')): ell(mat(c),q(*a),(.13,.11,.1))
    # 胸の三つ渦
    c=W((0,-.66,1.55)); F2=ln@F
    for k in range(3): a=pi/2+k*2*pi/3; spiral(ru,c+F2@Vector((.2*cos(a),-.02,.2*sin(a))),.19,.032,F2,a+pi)
    # 腕
    for s,k,d in((-1,'ar',(-1.3,-.35,.62)),(1,'al',(1.3,-.35,.62))):
        h=Vector(g(k,d)); sh=Vector((s*1.0,.02,2.02)); e=(sh+h)/2+Vector((s*.16,.1,0))
        rock(st,W(sh),(.72,.72,.66),41+s,(0,L,Z)); rock(sd,W(sh.lerp(e,.62)),(.42,.42,.5),45+s,(0,s*.3,Z)); rock(st,W(e.lerp(h,.5)),(.56,.56,.66),51+s,(0,s*.1,Z)); rock(sd,W(h),(.68,.72,.56),57+s,(0,0,Z))
        for j in(-1,0,1): rock(st,W(h+Vector((j*.2,-.32,-.1))),(.2,.3,.3),61+j,(0,0,Z),.08,2)
        tube(ru,[W(e.lerp(h,.5)+Vector((-.16,-.3,.06))),W(e.lerp(h,.5)+Vector((0,-.33,-.05))),W(e.lerp(h,.5)+Vector((.16,-.3,.06)))],.025,6)
    for i in range(7): # 花とつた
        random.seed(i); x=random.uniform(-.8,.8); z=random.uniform(2.3,2.45); tube(mat('4d7a30'),[W((x,-.45,z)),W((x+.05,-.62,z-.3)),W((x,-.64,z-.55-.2*random.random()))],[.035,.04,.015],6)
if __name__=='__main__':
    P=[dict(),dict(bob=-.05,head=-.03,glow=6.5),dict(ar=(-1.2,-.3,3.1),al=(1.3,-.25,.75),lean=7,glow=10,bob=.03),dict(ar=(-1.0,-1.1,.5),al=(1.25,.1,.9),lean=-13,glow=10,bob=-.12),dict(lean=14,head=.08,ar=(-1.45,-.3,1.0),al=(1.4,-.1,1.1),glow=1.5,bob=-.02),dict(bob=-.3,head=-.45,lean=-6,ar=(-1.15,-.5,.62),al=(1.15,-.5,.62),glow=.15)]
    L=[]
    for p in P: reset(); boss(p); lights(3.2,3.2); L.append(shoot('boss',156,150,33,1.86))
    finish(L,[f'boss{i}' for i in range(len(P))],44)
