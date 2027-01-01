import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from spr import *
def flask(c,big=0):
    g=mat(c,.9,.3); w=mat('cfe0e0',.2,.3); r=.5 if big else .42
    ell(w,(0,0,-.18),(r+.05,r+.05,r+.02)); ell(g,(0,-.1,-.24),(r,r,r*.86)); tube(w,[(0,0,.15),(0,0,.5)],[.17,.15]); tube(mat('8a5a34'),[(0,0,.5),(0,0,.72)],[.17,.14]); tube(mat('d9b04a',.2),[(0,0,.2),(0,0,.28)],[.2,.2]); ell(mat('ffffff',1),(-.18,-.52,0),(.06,.03,.1))
def blade(c,w,em,g='d9b04a',L=1.15,grip='4a2c1c',hk=1):
    d=Vector((.7,0,.72)).normalized(); s=Vector((.72,0,-.7)).normalized(); h=Vector((-.42,0,-.45)); tube(mat(c,em,.3,.2),[h,h+d*(L-.18),h+d*L],[w,w,.01],8,.35); tube(mat('ffffff',em+.2),[h+Vector((0,-.07,0)),h+d*(L-.3)+Vector((0,-.07,0))],.018,6)
    tube(mat(g,.2),[h-s*.24,h+s*.24],.065,8); tube(mat(grip),[h-d*.3,h],.055,8); ell(mat(g,.2),h-d*.34,.08*hk)
def shield(c,r,rn):
    tube(mat(r,.15),[(0,0,0),(0,-.12,0)],[.68,.66],28); tube(mat(c),[(0,-.1,0),(0,-.18,0)],[.56,.54],28)
    for k in range(3):
        a=pi/2+k*2*pi/3; P=[(.22*cos(a)+.2*(1-t*.9)*cos(a+pi+t*9),-.22,.22*sin(a)+.2*(1-t*.9)*sin(a+pi+t*9)) for t in[i/30 for i in range(31)]]; tube(mat(rn,1),P,.035,6)
def armor(c,t,m):
    b=mat(c,.05,.5,m); tube(b,[(0,0,-.6),(0,0,-.2),(0,0,.3),(0,0,.45)],[.5,.42,.5,.3],20,.6)
    for s in(-1,1): ell(b,(s*.5,0,.28),(.22,.22,.2)); ell(mat(t,.2),(s*.5,-.1,.38),(.1,.12,.07))
    tube(mat(t,.2),[(0,0,-.62),(0,0,-.5)],[.52,.5],20,.62); tube(mat(t,.2),[(0,-.3,-.45),(0,-.32,.3)],.04,8)
def coin():
    tube(mat('e2a93a',.25),[(0,0,0),(0,-.14,0)],[.62,.62],28); tube(mat('ffd977',.3),[(0,-.14,0),(0,-.17,0)],[.5,.5],28); ell(mat('a8741e'),(0,-.2,0),(.2,.04,.26)); ell(mat('a8741e'),(-.14,-.2,.2),.1); ell(mat('a8741e'),(.14,-.2,.2),.1)
def shard():
    rock(mat('8b9098',moss='6f9a3c'),(0,0,-.1),(1.0,.7,.8),4,(.2,.3,.3)); rock(mat('6c727b',moss='5f8a34'),(.42,-.25,-.42),(.5,.4,.4),9); tube(mat('ffc24a',4),[(-.25,-.47,.0),(-.1,-.5,-.18),(.1,-.48,-.02)],.045,6)

def moss(): ell(mat('6fae42'),(0,0,-.1),(.52,.5,.46)); [ell(mat(('8cc650','5a9438','a6dc5c')[j%3]),(.48*cos(j*2.4)*(1-abs(j-12)/16),-.3-.15*(1-abs(j-12)/12),-.1+.42*(j-12)/13),.12,None,8) for j in range(25)]; ell(mat('fff0c0',.4),(.15,-.52,.12),.09)
def cloak():
    g=mat('4f7f3a'); tube(g,[(0,0,-.68),(0,0,-.1),(0,0,.35),(0,0,.5)],[.66,.5,.34,.2],20,.6); ell(g,(0,.05,.52),(.27,.22,.24)); ell(mat('1c2a18'),(0,-.16,.5),(.15,.08,.17)); [ell(mat('8cc650'),(-.5+.25*j,-.34+.1*abs(j-2),-.6),(.15,.1,.1)) for j in range(5)]; ell(mat('d9b04a',.3),(0,-.3,.28),.08)
def clover():
    for k in range(4):
        a=pi/4+k*pi/2; 
        for s in(-.35,.35): ell(mat('58c060',.25),(.3*cos(a+s),-.05*k,.12+.3*sin(a+s)),(.2,.07,.2))
    tube(mat('3f8a3c'),[(0,0,.1),(.08,0,-.35),(.2,0,-.62)],.045,6); ell(mat('ffe08a',1),(0,-.3,.12),.07); tube(mat('d9b04a',.2),[(.66*cos(t),.1,.05+.66*sin(t)) for t in[j*pi/16 for j in range(33)]],.035,6)
def spore(): [ell(mat(c,e),(x,-.1*j,z),r) for j,(x,z,r,c,e) in enumerate(((-.2,-.25,.34,'ffb84a',.7),(.3,-.05,.27,'ffd87a',1),(-.05,.35,.2,'ffe9b0',1.3),(.45,.42,.11,'ffe9b0',1.5),(-.5,.25,.12,'ffd87a',1.2),(.2,-.55,.13,'ffe9b0',1.2)))]
def staff():
    d=Vector((.66,0,.75)).normalized(); h=Vector((-.5,0,-.58)); tube(mat('6a4a30'),[h,h+d*.55+Vector((.04,0,-.04)),h+d*1.1],[.06,.075,.06],8); t=h+d*1.1
    ell(mat('e0603a',.3),t+Vector((0,0,.06)),(.36,.3,.24)); [ell(mat('ffe7a0',1.8),t+Vector((x,-.26,z)),(.08,.05,.07)) for x,z in((-.14,.14),(.1,.2),(.16,.0))]; ell(mat('ffc860',2),t+Vector((-.22,-.1,-.26)),.1)
def lampc():
    ir=mat('5a5f6a',.05,.4,.5); tube(ir,[(0,0,-.58),(0,0,-.46)],[.36,.32],12); tube(mat('ffcf6a',2),[(0,0,-.46),(0,0,.16)],[.24,.24],12); ell(mat('ffffff',3),(0,-.25,-.15),(.09,.05,.14)); tube(mat('e0603a',.2),[(0,0,.14),(0,0,.28),(0,0,.44)],[.44,.36,.08],14); [ell(mat('ffe7a0',1.5),(x,-.36,.26),.06) for x in(-.15,.12)]; tube(ir,[(.2*cos(t),0,.52+.17*sin(t)) for t in[j*pi/8 for j in range(17)]],.035,6); [tube(ir,[(x,-.2,-.46),(x,-.2,.16)],.03,5) for x in(-.2,.2)]
def thorn(): [tube(mat(c),[(x,0,-.6),(x+.06+a*.4,-.05,-.1),(x+a,-.1,z)],[.17,.13,.01],8) for x,a,z,c in((-.15,-.35,.55,'4a3a52'),(.1,.18,.72,'5c4864'),(.3,.45,.3,'3c2f44'))]; tube(mat('3f5a2c'),[(-.5,-.1,-.5),(0,-.2,-.42),(.55,-.1,-.52)],.09,8); ell(mat('c8283c',.3),(-.3,-.25,-.42),.13)
def crown():
    P=[(.55*cos(t),.28*sin(t),-.15+.05*sin(t*5)) for t in[j*pi/20 for j in range(41)]]; tube(mat('4a5c30'),P,.07,7); tube(mat('5c4630'),[(p[0]*1.02,p[1],p[2]+.09*sin(j*.9)) for j,p in enumerate(P)],.05,6)
    for j in range(9): a=-pi*j/8; tube(mat('8a7a58'),[(.55*cos(a),.28*sin(a),-.1),(.62*cos(a),.3*sin(a),.3+.14*(j%2))],[.06,.008],6)
    for x in(-.33,0,.33): ell(mat('e03048',.5),(x,-.3,-.12),(.11,.09,.11))
def resin(): ell(mat('ffae34',.8,.2),(0,0,-.16),(.4,.36,.42)); tube(mat('ffae34',.8,.2),[(0,0,.12),(.02,0,.42),(.04,0,.66)],[.3,.13,.02],12); ell(mat('fff0c0',2),(-.14,-.36,0),(.07,.04,.13)); ell(mat('8a5a1e'),(.12,-.34,-.2),(.09,.03,.06))
def ring_shield():
    tube(mat('4a3222'),[(0,0,0),(0,-.1,0)],[.68,.68],28)
    for r,c in((.6,'b98a5a'),(.46,'8a6038'),(.34,'c89a66'),(.22,'8a6038'),(.11,'d8ae78')): tube(mat(c),[(0,-.1,0),(0,-.13-(.6-r)*.1,0)],[r,r],24)
    [ell(mat('7aa840'),(.56*cos(a),-.16,.56*sin(a)),(.14,.07,.1)) for a in(.5,.9,3.6,4.0)]
def tear(): g=mat('7fe8d0',.9,.1); ell(g,(0,0,-.2),(.34,.3,.34)); tube(g,[(0,0,.0),(0,0,.28),(0,0,.5)],[.28,.11,.02],12); ell(mat('ffffff',2.5),(-.12,-.3,-.1),(.06,.03,.12)); tube(mat('d9b04a',.3),[(.5*cos(t),.05,.3+.38*sin(t)) for t in[j*pi/12-.35 for j in range(18)]],.03,6)
def scale(): 
    for x,z,r,c in((-.22,.2,.36,'2f5fae'),(.26,.12,.36,'3f78c8'),(0,-.22,.42,'5f9ce4')): tube(mat(c,.2,.3,.2),[(x,-.06,z),(x,-.14,z)],[r,r*.8],6); tube(mat('a8d4f4',.6),[(x-r*.4,-.2,z+r*.3),(x+r*.1,-.2,z+r*.5)],.03,5)
def armor5():
    armor('3a6cc0','e8d9a0',.3); [ell(mat('9fe6ff',1.8),(x,-.36,z),(.06,.04,.06)) for x,z in((-.2,.1),(.2,.1),(0,-.1),(-.17,-.3),(.17,-.3))]
J=dict(moss=moss,cloak=cloak,clover=clover,spore=spore,staff=staff,lampc=lampc,thorn=thorn,sword4=lambda:blade('5a6078',.16,.15,'b88a3a',1.28,'1f2230',1.1),crown=crown,resin=resin,shield3=ring_shield,tear=tear,scale=scale,armor5=armor5,sword5=lambda:blade('7fe0ff',.21,1.6,'e8d9a0',1.34,'1c2f66',1.6))
if __name__=='__main__':
    for n,f in J.items(): reset(); f(); lights(3.4,2.4); finish([shoot('ic',36,36,22,0,tilt=8)],['i_'+n],20)
