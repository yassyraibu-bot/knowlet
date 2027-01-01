"""名所の7人を、人に耳やしっぽを付けた姿で描く。python res.py 名前"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
SM=os.environ.get('SM');import kemo,spr;from kemo import *
V3=lambda *a:Vector(a)
def fringe(c,w,hp,F,xs=(-.15,-.05,.05,.15),z=.11,r=.08,d=1.2):
    for x in xs:ell(mat(c),hp((x,-.17+.3*x*x,z)),(r,r*.6,r*d),F)
def locks(c,hp,l=.3,r=.07,out=.03):
    for s in(-1,1):tube(mat(c),[hp((s*.2,-.02,.06)),hp((s*(.215+out),-.06,-.1)),hp((s*(.2+out),-.07,-l))],[r,r,.015])
def cape(c,W,ed='d9b04a',z0=1.4,z1=.35,r0=.2,r1=.5,gap=.75):
    v=[];n=40;h=10
    for i in range(h+1):
        t=i/h;r=r0+(r1-r0)*t**.7
        for j in range(n+1):a=-pi/2+gap*(.5+.5*t)+(2*pi-gap*(1+t))*j/n;q=r*(1+.05*t*sin(j*1.3));v.append(W((q*cos(a),.03+q*.8*sin(a),z0+(z1-z0)*t)))
    add(v,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(h) for j in range(n)],mat(c))
    for j in(0,n):tube(mat(ed,.15),[v[i*(n+1)+j] for i in range(h+1)],.016,6)
def ringz(m,c,r,t,F=None,k=24):tube(m,[Vector(c)+V3(r*cos(2*pi*i/k),0,r*sin(2*pi*i/k)) for i in range(k+1)],t,6)
G=lambda:mat('d9b04a',.15)
def H(p,k,d):return p.get(k,d)
def lin_(W,hp,F,p):
    c=mat('4f8f3a');ell(c,hp((0,.06,.06)),(.255,.22,.245),F,24)                                        # カエルの目のついた頭巾
    for s in(-1,1):ell(c,hp((s*.14,-.02,.27)),(.09,.085,.09),F);ell(mat('f0b83a',.2),hp((s*.14,-.085,.285)),(.055,.035,.055),F);ell(mat('1a120a'),hp((s*.14,-.118,.285)),(.036,.012,.018),F)
    fringe('6b4a2e',W,hp,F,z=.09,r=.065);locks('6b4a2e',hp,.3,.06);cape('3a7a4a',W,z1=.42,gap=.9);ell(G(),W((0,-.2,1.36)),.045)
    for a in range(6):q=a*pi/3;ell(mat('f8dbe6',.2),hp((.2+.05*cos(q),-.1,.2+.05*sin(q))),(.032,.02,.032),F)
    ell(mat('f2c23a',.3),hp((.2,-.13,.2)),.022)
    c=W(V3(0,-.36,.98)+V3(*p.get('pp',(0,0,0))));tube(mat('b4b2a2'),[c+V3(0,0,-.05),c,c+V3(0,0,.07)],[.05,.11,.14],14);ell(mat('7fd0e0',.5),c+V3(0,0,.07),(.12,.12,.012))
def guran(W,hp,F,p):
    R=random.Random(3)
    for i in range(150):                                                                                 # 針のような髪
        a=R.uniform(-.25,pi+.25);b=R.uniform(-.3,1.35);d=V3(cos(a)*cos(b),.75*sin(a)*cos(b)+.15,sin(b)).normalized();q=V3(d.x*.2,d.y*.18+.03,d.z*.19+.05);e=q+d*R.uniform(.16,.24);m_=q.lerp(e,.55);tube(mat('4a3222'),[hp(q),hp(m_)],[.022,.017],6);tube(mat('ead9b6'),[hp(m_),hp(e)],[.017,.002],6)
    fringe('6a4a30',W,hp,F,z=.13,r=.06)
    for s in(-1,1):ringz(mat('c8923a',.1,.3,.3),hp((s*.085,-.21,.17)),.062,.018);ell(mat('a8dcd4',.4),hp((s*.085,-.2,.17)),(.05,.015,.05),F)
    box(mat('6a4028'),W((0,-.17,.86)),(.32,.05,.62),F);c=W(V3(.02,-.38,1.0)+V3(*p.get('pp',(0,0,0))));k=-1 if p.get('back') else 1;ell(G(),c,(.11,.03,.11));ell(mat('f6eeda',.2),c+V3(0,-.03*k,0),(.085,.01,.085));tube(mat('1a1410'),[c+V3(0,-.045*k,0),c+V3(0,-.045*k,.06)],.01,6);tube(mat('1a1410'),[c+V3(0,-.045*k,0),c+V3(.045,-.045*k,-.01)],.01,6);ell(G(),c+V3(0,0,.13),.025)
def brok(W,hp,F,p):
    for s in(-1,1):[ell(mat('1d1917'),hp((s*x,y,z)),(.07,.075,.1),F) for x,y,z in((.12,-.13,.13),(.2,-.03,.08),(.2,.06,-.02))]
    for y,z in((-.17,.14),(-.1,.22),(.0,.26),(.1,.24)):ell(mat('f2ede2'),hp((0,y,z)),(.062,.09,.07),F)                  # 白い筋
    tube(mat('4c7a68'),[W((0,0,.95)),W((0,0,1.22)),W((0,0,1.37))],[.21,.245,.13],16,.8);box(mat('7a4b2a'),W((0,-.19,.86)),(.32,.06,.62),F)
    h=W(p['hr']);d=V3(-.15,-.1,1).normalized();M=Matrix.Rotation(rd(-9),3,'Y')
    if 'hd' in p:d=(F@V3(*p['hd'])).normalized();a=(F@V3(1,0,0)).normalized();b=d.cross(a).normalized();M=Matrix((b,a,d)).transposed() # 槌をふる向き。頭の長いほうが、ふり下ろす向き
    tube(mat('a06a38'),[h-d*.25,h+d*.55],.035,8);box(mat('7a4c28'),h+d*.6,(.34,.2,.2),M);[box(mat('50545c',.1),h+d*.6+M@V3(s*.14,0,0),(.04,.22,.22),M) for s in(-1,1)]
    if p.get('stone'):box(mat('8f8a82',moss='6f8a4a'),V3(.62,-.6,.2),(.5,.42,.4),Matrix.Rotation(rd(18),3,'Z'));box(mat('a39d92'),V3(.62,-.6,.41),(.46,.38,.04),Matrix.Rotation(rd(18),3,'Z'))
def fin(W,hp,F,p):
    fringe('f4f0e8',W,hp,F);locks('f4f0e8',hp,.36,.065);tube(mat('1f5a44'),[W((0,0,.2)),W((0,0,.6)),W((0,0,.98))],[.33,.27,.19],18,.8);tube(G(),[W((0,0,.2)),W((0,0,.24))],[.335,.333],18,.8);tube(G(),[W((0,-.2,1.3)),W((0,-.19,1.0)),W((0,-.24,.6)),W((0,-.27,.24))],.014,6);[ell(mat('a82a34'),W((s*.07,-.19,1.34)),(.07,.03,.045),F) for s in(-1,1)]
    if p.get('open'):                                                                                      # 開いた本
        c=W((0,-.36,1.06));M=F@Matrix.Rotation(rd(-28),3,'X')
        for s in(-1,1):R_=M@Matrix.Rotation(rd(s*12),3,'Z');box(mat('8a2430'),c+F@V3(s*.095,0,0),(.19,.03,.27),R_);box(mat('efe4c6',.15),c+F@V3(s*.09,.02,.02),(.165,.03,.25),R_)
        if p['open']>1:box(mat('fffaf0',.3),c+F@V3(0,.03,.13),(.02,.12,.24),M)
        return
    c=W((0,-.34,1.0));M=Matrix.Rotation(rd(-6),3,'X');box(mat('8a2430'),c,(.3,.07,.36),M);box(mat('efe4c6'),c+V3(.012,0,0),(.3,.05,.33),M);ringz(G(),c+V3(0,-.045,0),.07,.014);box(G(),c+V3(0,-.03,.14),(.22,.03,.015),M);box(G(),c+V3(0,-.045,-.14),(.22,.03,.015),M)
def rua(W,hp,F,p):
    fringe('d2601c',W,hp,F,z=.12);locks('d2601c',hp,.26,.07);[ell(mat('f6ead4'),hp((s*.215,-.08,-.22)),(.035,.035,.06),F) for s in(-1,1)];cape('24356a',W,z1=.3,gap=.85);tube(mat('2c4080'),[W((0,0,1.3)),W((0,0,1.42))],[.24,.17],16,.85);ell(G(),W((0,-.2,1.34)),.04)
    h=W(p['hl']);m=mat('4a3620',.05);ringz(m,h+V3(0,-.02,-.05),.05,.014);c=h+V3(0,-.02,-.3);tube(m,[c+V3(0,0,.12),c+V3(0,0,.2)],[.12,.03],8);tube(m,[c+V3(0,0,-.13),c+V3(0,0,-.1)],[.11,.11],8);ell(mat('ffc860',2.2),c,(.07,.07,.095));[tube(m,[c+V3(x,-.07,-.1),c+V3(x,-.07,.12)],.012,6) for x in(-.08,.08)]
    l=bpy.data.lights.new('p','POINT');l.energy=14;l.color=(1,.6,.25);l.shadow_soft_size=.1;o=bpy.data.objects.new('p',l);bpy.context.collection.objects.link(o);o.location=c+V3(-.1,-.35,.1)
def ku(W,hp,F,p):
    for x,y,z,r in((-.14,-.14,.13,.085),(-.04,-.185,.14,.08),(.07,-.18,.13,.08),(.16,-.11,.1,.08),(-.2,.0,-.05,.07),(.2,.0,-.05,.07)):ell(mat('8f8b86'),hp((x,y,z)),(r,r*.7,r*1.3),F)
    locks('8f8b86',hp,.28,.075,.02);cape('1f6a68',W,z1=.25,gap=1.1);st=mat('a9b4c0',.08,.35,.4);tube(st,[W((0,0,.98)),W((0,0,1.25)),W((0,0,1.38))],[.19,.235,.13],16,.82);tube(mat('1f6a68'),[W((0,0,.62)),W((0,0,.95))],[.25,.19],16,.82)
    for s in(-1,1):ell(st,W((s*.25,0,1.31)),(.13,.13,.1))
    tube(G(),[W((-.1,-.17,1.36)),W((0,-.2,1.33)),W((.1,-.17,1.36))],.018,6);[ringz(G(),W((.06*cos(a),-.215,1.14+.06*sin(a))),.035,.011) for a in(pi/2,pi*7/6,-pi/6)]
    h=W(p['hr']);ringz(G(),h+V3(0,-.06,-.1),.11,.018)
    for k in(-1,0,1):a=h+V3(k*.06,-.07,-.2);tube(G() if k else mat('b8c0c8',.1),[a,a+V3(k*.04,0,-.17)],.014,6);box(G(),a+V3(k*.04+.03,0,-.16),(.05,.02,.03))
def mara(W,hp,F,p):
    fringe('20222a',W,hp,F,z=.07,r=.06);locks('20222a',hp,.26,.07);[ell(mat('f3f0ea'),hp((s*.225,-.07,-.06)),(.04,.05,.1),F) for s in(-1,1)]
    for s in(-1,1):                                                                                      # くちばしの縞の髪飾り
        for k,c in enumerate(('52606e','f0c34a','e2521c')):tube(mat(c),[hp((s*(.235+.05*k),-.06,.03-.012*k)),hp((s*(.285+.05*k),-.06,.018-.012*k))],[.095-.022*k,.073-.022*k],10)
    nv=mat('26386a');tube(nv,[hp((0,.02,.15)),hp((0,.02,.23)),hp((0,.03,.3)),hp((0,.03,.36))],[.235,.24,.3,.25],20);tube(G(),[hp((0,.02,.17)),hp((0,.02,.2))],[.246,.246],20);ell(mat('11141d',.05,.2),hp((0,-.2,.14)),(.19,.1,.025),F);ell(G(),hp((0,-.25,.24)),(.04,.02,.05),F)
    tube(nv,[W((0,0,.5)),W((0,0,.95)),W((0,0,1.25)),W((0,0,1.39))],[.28,.2,.23,.13],16,.82);tube(mat('f3f0ea'),[W((0,-.14,1.36)),W((0,-.2,1.12))],[.07,.02],8);[ell(G(),W((s*.08,-.235+.02*(z>.9),z)),.022) for s in(-1,1) for z in(.7,.85,1.0)];tube(mat('e8b23a'),[W((0,0,1.35)),W((0,0,1.42))],[.15,.13],14)
    for s in(-1,1):tube(mat('20222a'),[W((s*.14,.16,.8)),W((s*.2,.3,.5)),W((s*.2,.4,.3))],[.1,.09,.02],10,.5)          # 尾羽
    c=W((-.26,-.34,.94));d=V3(1,-.1,.42).normalized()
    if p.get('scope'):c=hp((.08,-.2,-.01));d=(F@V3(0,-1,.12)).normalized()                                 # 望遠鏡をのぞく
    tube(mat('c8923a',.1),[c,c+d*.2],.05,10);tube(mat('5a2c1c'),[c+d*.2,c+d*.38],.06,10);tube(mat('c8923a',.1),[c+d*.38,c+d*.56],.072,10)
def nev(W,hp,F,p):
    R=random.Random(5);bl=mat('1b1c2a',.0,.4,.2);b2=mat('34406a',0,.35,.3)
    fringe('1b1c2a',W,hp,F,z=.1,r=.07);locks('1b1c2a',hp,.34,.07)
    for s in(-1,1):                                                                                      # 耳の上にはねた黒い羽
        for k in range(4):q=V3(s*(.17+.01*k),.0+.045*k,.1+.03*k);e=q+V3(s*(.2+.02*k),.12+.02*k,.17+.05*k);tube(b2 if k==1 else bl,[hp(q),hp(q.lerp(e,.55)+V3(0,0,-.02)),hp(e)],[.05,.045,.004],8,.45)
        ringz(G(),hp((s*.205,-.07,-.13)),.03,.011)
    cape('1b1c2a',W,ed='d9b04a',z1=.34,r1=.47,gap=1.25)                                                       # 羽の外套
    for i in range(16):a=-pi/2+1.0+(2*pi-2.0)*i/15;tube(b2 if i%3==1 else bl,[W((.2*cos(a),.03+.17*sin(a),1.38)),W((.36*cos(a),.03+.3*sin(a),1.2)),W((.42*cos(a),.03+.36*sin(a),1.02))],[.06,.065,.006],8,.4)
    tube(mat('6a1418'),[W((0,0,.66)),W((0,0,.98)),W((0,0,1.25)),W((0,0,1.38))],[.245,.19,.22,.12],16,.8);[ell(G(),W((0,-.2+.01*k,1.22-.1*k)),.02) for k in range(4)];box(mat('f0e6d0'),W((0,-.15,1.36)),(.12,.07,.07),F)
    c=W(V3(0,-.36,1.02)+V3(*p.get('pp',(0,0,0))))
    if p.get('rag'):ell(mat('d8ccb4'),W(p['hl'])+V3(0,-.03,0),(.1,.05,.08));return
    if p.get('coin',0) is not None:z=p.get('coin',0);e=p.get('edge',0);tube(mat('e8b83a',.5,.3,.6),[c+V3(0,-.0,z)+V3(0,-.018,0),c+V3(0,.018,z)],[.085,.085],16,(.3 if e else 1));
two=dict(hr=(-.14,-.28,1.0),hl=(.14,-.28,1.0));up=dict(hr=(-.14,-.28,1.0),hl=(.42,-.12,1.6));low=dict(fr=(-.13,0,0),fl=(.13,0,0),face=8)
Q=dict(
 lin=(dict(sp='frog',style='res',skin='f2cfae',hair='6b4a2e',tun='e6dcb4',tund='cfc08c',eye='4a8a34',extra=lin_),two,up),
 guran=(dict(sp='hedge',style='res',skin='ecc4a0',hair='5a3e28',fur='b98d62',tun='6f9088',tund='46605a',eye='8a5428',extra=guran),two,dict(hr=(-.05,-.3,1.0),hl=(.42,-.12,1.6))),
 brok=(dict(sp='badger',style='res',skin='c99068',hair='1d1917',lt='f2ede2',tun='4c7a68',tund='35574a',eye='6a3a1c',extra=brok),dict(hr=(-.34,-.24,.98),hl=(.3,-.2,.95)),dict(hr=(-.42,-.14,1.5),hl=(.3,-.2,.95))),
 fin=(dict(sp='cat',style='res',skin='f6dcc8',hair='f4f0e8',fur='f4f0e8',tun='1f5a44',tund='1f5a44',eye=('58b0d8','e0a82a'),extra=fin),two,up),
 rua=(dict(sp='fox',style='res',skin='f2c8a2',hair='d2601c',fur='d2601c',lt='f6ead4',dk='2a1712',tx=-.38,tun='e8dcc0',tund='5a3a28',eye='d88a18',extra=rua),dict(hr=(-.16,-.27,.95),hl=(.36,-.28,1.2)),dict(hr=(-.16,-.27,.95),hl=(.4,-.24,1.62))),
 ku=(dict(sp='hound',style='res',skin='d6a680',hair='8f8b86',fur='3e3937',tail=0,tun='6f7a86',tund='1f6a68',eye='a86a24',extra=ku),dict(hr=(-.32,-.26,1.0),hl=(.28,-.22,.98)),dict(hr=(-.42,-.14,1.58),hl=(.28,-.22,.98))),
 nev=(dict(sp='raven',style='res',skin='ecc8ac',hair='1b1c2a',tun='6a1418',tund='241a22',eye='e0a020',extra=nev),two,up),
 mara=(dict(sp='puffin',style='res',skin='eec39c',hair='20222a',tun='26386a',tund='26386a',eye='6a4a30',extra=mara),two,up))
if __name__=='__main__':
    spr.OUT='/home/user/bt/out4';w=sys.argv[1];o,a,b=Q[w];L=[]
    for q,joy in((a,0),(a,'b'),(b,'h'),({**a,'bob':-.03,'lean':3},'s')):reset();hero({**low,**q},{**o,'big':1,'joy':joy});light('h');L.append(shoot('r'+w,64,96,37,1.13) if SM else shoot('r'+w,96,164,68,1.13))
    finish(L,[('m_' if SM else '')+w+'_'+k for k in 'nbhs'],40 if SM else 56,(20,16,24))
