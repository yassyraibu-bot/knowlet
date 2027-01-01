"""ギルドの新しい敵5体。spr.py の部品だけで作る。外の素材は使わない"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from spr import *
F=Matrix.Rotation(rd(-30),3,'Z'); W=lambda x,y,z:F@Vector((x,y,z)); R=random.Random(4)
def eyes(m,x,y,z,r,sq=1.0): [ell(m,W(s*x,y,z),(r,r*.5,r*sq),F) for s in(-1,1)]
def moss(b,arm=0):
    g=mat('5f9a3a',0,.95,0,'8cc650'); d=mat('3f7030'); k=mat('1c2018',0,.3); wh=mat('ffffff',1.2)
    ell(g,W(0,0,.72+b),(.78,.72,.66),F,26)
    for i in range(95):
        a=R.uniform(0,2*pi); h=R.uniform(-.35,1); q=(1-h*h)**.5; p=Vector((.76*q*cos(a),.7*q*sin(a),.72+b+.64*h)); 
        if p.y<-.35 and abs(p.x)<.46 and .45<p.z-b<1.05: continue
        ell(mat(('6fae42','83c04e','4f8834','9ad060')[i%4]),F@p,R.uniform(.09,.16),None,8)
    for s in(-1,1): ell(k,W(s*.25,-.68,.8+b),(.115,.06,.15),F); ell(wh,W(s*.25-.03,-.74,.86+b),(.04,.03,.045),F); ell(mat('e88a7a'),W(s*.43,-.6,.62+b),(.09,.04,.05),F)
    tube(k,[W(-.07,-.72,.6+b),W(0,-.74,.56+b),W(.07,-.72,.6+b)],.022,6)
    for s in(-1,1): ell(mat('7a5a3a'),W(s*.32,-.25,.1),(.2,.26,.12),F)
    tube(d,[W(0,0,1.3+b),W(.03,0,1.62+b)],.04,6)
    for s in(-1,1): ell(mat('a6dc5c'),W(s*.2,-.02,1.7+b+.03*s),(.2,.08,.09),F@Matrix.Rotation(-s*.5,3,'Y'))
    for x,z,c in((-.55,1.05,'f4d6e8'),(.5,1.2,'fff0c0'),(.62,.6,'f4d6e8')): ell(mat(c,.4),W(x,-.42,z+b),.085)
def shroom(b,arm=0):
    st=mat('e8d8b6'); k=mat('2a1c18',0,.3); cap=mat('e0603a',.25); gl=mat('ffdf8a',5)
    tube(st,[W(0,0,.08),W(0,0,.5+b*.5),W(0,0,1.05+b)],[.5,.42,.34],20); ell(st,W(0,0,.3),(.56,.5,.34),F)
    n=24;V=[];f=[];H=8  # かさ
    for i in range(H+1):
        t=i/H; r=1.12*sin(t*pi/2)**.8; z=1.05+.78*cos(t*pi/2)+b
        for j in range(n): a=2*pi*j/n; V.append(W(r*cos(a),r*sin(a)*.95,z-.06*(i==H)))
    for i in range(H):
        for j in range(n): f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    f.append(tuple(range(n))); add(V,f,cap); tube(mat('ffcf86',1.6),[W(0,0,.98+b),W(0,0,1.06+b)],[.9,1.1],24)
    for an,t,r in((-2.0,.5,.17),(-1.25,.62,.19),(-.6,.45,.14),(-1.55,.22,.15),(-2.5,.72,.14),(-1.7,.86,.12),(-.75,.8,.13),(.6,.5,.14),(2.4,.45,.15)):
        q=1.12*sin(t*pi/2)**.8; ell(mat('ffe7a0',1.6),W(q*cos(an),q*sin(an)*.95,1.06+.78*cos(t*pi/2)+b),(r,r,r*.75),F)
    eyes(k,.17,-.43,.66+b*.6,.075,1.5); tube(k,[W(-.06,-.45,.46+b*.5),W(0,-.47,.43+b*.5),W(.06,-.45,.46+b*.5)],.02,6)
    for s in(-1,1): ell(st,W(s*.27,-.28,.08),(.19,.24,.1),F); tube(st,[W(s*.4,-.1,.62),W(s*.68,-.28,.5)],[.11,.09],8)
    L=W(-.95,-.45,.25); tube(mat('5a3c28'),[W(-.7,-.35,.1),W(-.72,-.35,1.15+b),W(-.95,-.45,1.2+b)],.04,6); tube(mat('3a3a40',0,.5,.5),[W(-.95,-.45,1.16+b),W(-.95,-.45,.98+b)],.02,5); ell(mat('ffc860',9),W(-.95,-.45,.82+b),(.14,.14,.17)); tube(mat('3a3a40',0,.5,.5),[W(-.95,-.45,.96+b),W(-.95,-.45,1.02+b)],[.16,.05],10); tube(mat('3a3a40',0,.5,.5),[W(-.95,-.45,.64+b),W(-.95,-.45,.68+b)],.15,10)
def vine(P,r,thorn=1,c='3f5a2c'):
    tube(mat(c),P,r,7)
    if thorn:
        for i in range(1,len(P)-1,2):
            p=Vector(P[i]); d=(Vector(P[i+1])-Vector(P[i-1])).normalized(); a=R.uniform(0,6.28); q=(d.cross(Vector((cos(a),.3,sin(a))))).normalized(); tube(mat('c8b88a'),[p,p+q*(r*3.4)],[r*.6,.008],5)
def knight(b,arm=0):
    ar=mat('4a5064',.02,.35,.55); dk=mat('2b2f40',0,.45,.5); gd=mat('b88a3a',.1,.4,.6); gl=mat('ff3f5c',8); ck=mat('5a1e30')
    add([W(-.62,.3,1.95+b),W(.62,.3,1.95+b),W(.95,.62,.18),W(.3,.7,.3),W(-.1,.72,.12),W(-.55,.68,.32),W(-.95,.6,.15)],[(0,1,2,3,4,5,6)],ck,False)
    for s in(-1,1):
        tube(dk,[W(s*.3,0,.95+b),W(s*.33,-.02,.5),W(s*.36,0,.12)],[.24,.2,.19],12); ell(ar,W(s*.34,-.12,.56),(.2,.2,.17),F); tube(ar,[W(s*.34,0,.48),W(s*.37,0,.1)],[.2,.23],10); ell(ar,W(s*.38,-.18,.09),(.2,.34,.12),F)
    tube(ar,[W(0,0,.92+b),W(0,0,1.15+b),W(0,0,1.6+b),W(0,0,1.95+b)],[.5,.42,.62,.42],18,.72); tube(gd,[W(0,0,1.05+b),W(0,0,1.14+b)],.47,18,.75)
    for s in(-1,1): [ell(ar,W(s*(.68+.06*i),0,1.86-.16*i+b),(.36-.05*i,.34,.2),F@Matrix.Rotation(s*.35,3,'Y')) for i in range(3)]; tube(gd,[W(s*.5,-.28,2.03+b),W(s*.98,-.24,1.78+b)],.035,6)
    # 兜
    tube(ar,[W(0,0,2.0+b),W(0,-.02,2.2+b),W(0,-.02,2.46+b),W(0,.02,2.66+b)],[.27,.33,.31,.08],14); box(mat('08060a'),W(0,-.3,2.29+b),(.46,.1,.13),F); eyes(gl,.11,-.35,2.29+b,.055,.7); tube(gd,[W(0,-.33,2.42+b),W(0,-.37,2.16+b)],.035,6)
    for s in(-1,1): vine([W(s*.2,-.05,2.5+b),W(s*.42,-.05,2.62+b),W(s*.56,-.02,2.86+b),W(s*.5,0,3.06+b)],.045)
    # 腕と剣
    tube(dk,[W(.78,0,1.75+b),W(.98,-.15,1.38+b),W(.82,-.45,1.1+b)],[.19,.17,.16],10); ell(ar,W(.82,-.48,1.08+b),.2)
    HD=[(-1.02,-.5,1.25),(-.85,-.3,2.35),(-1.25,-.75,1.0)][arm]; DR=[(-.42,-.1,1),(.35,.1,1),(-.85,-.3,-.45)][arm]
    tube(dk,[W(-.78,0,1.75+b),W((-.78+HD[0])/2-.14,-.2,(1.75+HD[2])/2-.05+b),W(HD[0],HD[1],HD[2]+b)],[.19,.17,.16],10); ell(ar,W(HD[0],HD[1]-.02,HD[2]-.01+b),.2)
    h=W(HD[0],HD[1]-.06,HD[2]-.01+b); d=W(*DR).normalized(); tube(mat('1f2230',0,.4,.4),[h-d*.34,h+d*.2],.06,8); sd=d.cross(Vector((0,1,0))).normalized(); tube(gd,[h+d*.2-sd*.32,h+d*.2+sd*.32],.055,8); tube(mat('3a3f52',.1,.25,.6),[h+d*.2,h+d*1.55,h+d*1.8],[.15,.13,.01],8,.35); tube(gl,[h+d*.3+W(0,-.07,0),h+d*1.45+W(0,-.07,0)],.02,6)
    for k in range(3): vine([W((.58+.04*sin(t*3))*cos(t*2.1+k*2.1),(.46)*sin(t*2.1+k*2.1),.98+b+t*.48) for t in[i*.17 for i in range(13)]],.042,1,('3f5a2c','53702f','2f4a2a')[k])
    vine([W(-.6-.1*i,-.3-.03*i,2.0-.13*i+b+.05*(i%2)) for i in range(6)],.035); vine([W(.34+.2*sin(i*1.4),-.25*cos(i*1.4),.15+.14*i) for i in range(7)],.035)
    for p in((.34,-.5,1.62),(-.62,-.38,1.98),(.1,-.28,2.62)):
        c=W(*p)+Vector((0,0,b)); ell(mat('c8283c',.25),c,(.13,.11,.12)); ell(mat('ee5a64',.4),c+W(-.02,-.07,.02),.065)
def ent(b,arm=0):
    bk=mat('5c4230',0,.95,0,'566e2e'); dk=mat('3a2a20'); lf=('6a8a34','86a640','4c6c2a','a8b848'); gl=mat('8dffe0',7); sap=mat('ffb43c',3)
    tube(bk,[W(0,0,.05),W(0,0,.5),W(.03,0,1.3+b*.5),W(-.03,0,2.1+b),W(.05,.05,2.75+b)],[.95,.68,.6,.66,.4],18)
    for i in range(8): a=i*pi/4+.2; tube(bk,[W(.5*cos(a),.45*sin(a),.35),W(.95*cos(a),.85*sin(a),.12),W(1.35*cos(a+.15),1.15*sin(a+.15),.03)],[.24,.15,.03],8)
    # 顔
    for s in(-1,1):
        ell(mat('140c0a'),W(s*.25,-.56,1.86+b),(.17,.14,.2),F@Matrix.Rotation(s*.35,3,'Y')); ell(gl,W(s*.24,-.68,1.83+b),(.07,.04,.08),F); tube(bk,[W(s*.06,-.7,2.0+b),W(s*.3,-.7,2.16+b),W(s*.52,-.5,2.06+b)],[.06,.09,.05],8)
        tube(gl,[W(s*.25,-.72,1.72+b),W(s*.27,-.68,1.45+b),W(s*.25,-.64,1.25+b)],[.035,.03,.01],6)
    ell(mat('140c0a'),W(0,-.56,1.3+b),(.2,.14,.24),F); tube(bk,[W(0,-.6,1.9+b),W(-.02,-.82,1.72+b),W(0,-.66,1.56+b)],[.07,.11,.06],8)
    for s in(-1,1):
        q_=[1.0+(.5 if s<0 else 0),3.0,.75][arm]; h=W(s*(1.6 if arm<2 else 1.35),-.45-(.5 if arm==2 else 0),q_+b); tube(bk,[W(s*.45,0,2.05+b),W(s*1.15,-.05,2.15+b),W(s*1.55,-.3,(2.15+q_)/2+.08+b),h],[.3,.22,.17,.14],10)
        for j in range(4): a=-.8+j*.5; tube(dk,[h,h+F@Vector((.18*sin(a)+s*.05,-.12,-.22)),h+F@Vector((.3*sin(a)+s*.05,-.25,-.42))],[.08,.055,.01],6)
    B=[(-.9,.1,3.25),(.0,.1,3.65),(.9,.1,3.3),(-.45,-.2,3.05),(.5,-.2,3.1),(-1.3,.1,2.75),(1.3,.1,2.8),(0,.4,3.1)]
    for x,y,z in B: tube(bk,[W(x*.2,y,2.5+b),W(x*.7,y,z-.45+b),W(x,y,z+b)],[.2,.12,.05],8)
    for i in range(120): x,y,z=B[i%8]; ell(mat(lf[i%4]),W(x+R.gauss(0,.24),y+R.gauss(0,.2)-.1,z+R.gauss(0,.17)+b),(R.uniform(.12,.22),.14,R.uniform(.09,.16)),F,8)
    for x,z in((.42,1.0),(-.5,.8),(.5,2.4)): ell(sap,W(x,-.5,z),(.07,.05,.11),F)
def dragon(b,arm=0):
    sc=mat('2f5fae',.05,.5); be=mat('a8d4f4',.15); gl=mat('9fe6ff',6); dk=mat('1c2f66'); gd=mat('e8d9a0',.5,.3,.3)
    P=[];Rr=[];n=90
    for i in range(n+1):
        t=i/n
        if t<.68: u=t/.68; a=-2.3+u*4.1*pi; r=1.5-.55*u; p=Vector((r*cos(a),r*.72*sin(a),.3+u*1.15)); q=.1+.34*min(1,u*1.7)
        else: u=(t-.68)/.32; a=-2.3+4.1*pi; p0=Vector((.95*cos(a),.95*.72*sin(a),1.45)); p=p0.lerp(Vector([(-.25,-.55,3.0),(.35,-.2,3.25),(-1.0,-.95,2.0)][arm]),u)+Vector((.75*sin(u*pi),.35*sin(u*pi),.35*sin(u*pi)+b*u)); q=.44-.14*u
        P.append(F@p);Rr.append(q)
    tube(sc,P,Rr,16)
    for i in range(6,n-2,3): # 背びれと光る斑
        d=(P[i+1]-P[i-1]).normalized(); up=(Vector((0,0,1))-d*d.z).normalized(); o=P[i]+up*Rr[i]*.85; tube(dk,[o,o+up*Rr[i]*.75-d*.1],[Rr[i]*.34,.01],6)
        s=d.cross(up).normalized(); s=s if s.y<0 else -s
        ell(gl if i%2 else be,P[i]+(s*.93+Vector((0,0,-.25)))*Rr[i],Rr[i]*.17,None,8)
    for i in range(4,n,2): d=(P[i]-P[i-1]).normalized(); s=d.cross(Vector((0,0,1))).normalized(); s=s if s.y<0 else -s; ell(be,P[i]+(s*.62+Vector((0,0,-.66))).normalized()*Rr[i]*.82,(Rr[i]*.36,)*3,None,8)
    h=P[-1]; G=F@Matrix.Rotation(rd(-8),3,'Z'); q=lambda x,y,z:h+G@Vector((x,y,z))
    ell(sc,q(0,-.08,.12),(.4,.46,.34),G); ell(sc,q(0,-.55,.02),(.25,.42,.18),G); ell(be,q(0,-.5,-.12),(.22,.4,.1),G); ell(dk,q(0,-.92,.08),(.14,.07,.06),G)
    for s in(-1,1):
        ell(gl,q(s*.24,-.4,.22),(.085,.07,.07),G); tube(dk,[q(s*.1,-.52,.3),q(s*.34,-.32,.36)],.05,6)
        tube(gd,[q(s*.2,.1,.38),q(s*.4,.3,.72),q(s*.36,.28,1.12),q(s*.14,.2,1.4)],[.1,.085,.06,.015],8)  # 三日月の角
        tube(gl,[q(s*.16,-.85,.02),q(s*.48,-.98,-.1),q(s*.72,-.8,.12),q(s*.92,-.86,.02)],[.035,.03,.022,.008],6)
        for j in range(3): tube(dk,[q(s*.3,.12,.05-.12*j),q(s*(.62-.05*j),.3,.16-.2*j)],[.1,.01],6)
        tube(mat('ffffff',.6),[q(s*.15,-.8,-.08),q(s*.15,-.82,-.25)],[.04,.006],6)
    ell(mat('dff6ff',7),q(0,-.33,.47),(.1,.06,.1),G)
M=dict(moss=(moss,110,104,36,1.15),shroom=(shroom,128,112,36,1.15),knight=(knight,250,170,38,1.9),ent=(ent,176,160,33,2.05),dragon=(dragon,210,190,35,2.35))
# 待つ2枚、力をためる、襲う、ひるむ、倒れる。 (沈み, 傾き°, 横, 縦, 腕)
POSE=dict(moss=[(0,0,1,1,0),(-.05,0,1.02,.97,0),(-.1,9,1.16,.78,0),(.12,-16,.9,1.14,0),(0,15,1.08,.9,0),(-.1,10,1.25,.58,0)],
 shroom=[(0,0,1,1,0),(-.05,0,1.01,.98,0),(-.1,10,1.1,.82,0),(.05,-20,.96,1.08,0),(0,15,1.04,.94,0),(-.1,20,1.15,.66,0)],
 knight=[(0,0,1,1,0),(-.05,0,1,1,0),(0,7,1,1,1),(-.1,-14,1,1,2),(0,13,1,1,0),(-.2,-6,1.06,.74,2)],
 ent=[(0,0,1,1,0),(-.05,0,1,1,0),(0,6,1,1.02,1),(-.05,-13,1,.98,2),(0,9,1,1,0),(-.1,-8,1.06,.78,2)],
 dragon=[(0,0,1,1,0),(-.07,0,1,1,0),(0,4,1,1.03,1),(0,-8,1.02,.98,2),(0,10,1,1,1),(-.1,-4,1.12,.66,2)])
def bend(l,sx,sz):
    L=Matrix.Rotation(rd(l),3,'Y')@Matrix.Diagonal((sx,1,sz))
    for o in list(bpy.data.objects):
        if o.type!='MESH': continue
        for v in o.data.vertices: p=o.matrix_world@v.co; v.co=L@p
        o.matrix_world=Matrix.Identity(4)
if __name__=='__main__':
    import json; OUT2='/home/user/gq/out/p'
    for k in sys.argv[1:] or M:
        f,w,h,p,cz=M[k];L=[]
        for b,l,sx,sz,arm in POSE[k]: R.seed(4); reset(); f(b,arm); bpy.context.view_layer.update(); bend(l,sx,sz); lights(3.3,3.2); L.append(shoot(k,w,h,p,cz))
        finish(L,[f'p/{k}{i}' for i in range(6)],44)
