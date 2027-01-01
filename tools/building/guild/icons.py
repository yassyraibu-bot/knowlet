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
I=dict(potion=lambda:flask('57c07a'),hipotion=lambda:flask('e0574a',1),shard=shard,coin=coin,sword0=lambda:blade('b9c2cc',.09,.1,'b08a4a'),sword1=lambda:blade('e2e8ee',.12,.25),sword2=lambda:blade('8fa08a',.17,.1,'6f9a3c',1.2),sword3=lambda:blade('8fd0ff',.19,1.3,'e9edf5',1.28,'2a2f5a',1.5),shield2=lambda:shield('6c727b','8b9098','ffc24a'),armor0=lambda:armor('8a5a34','5a3a22',0),armor1=lambda:armor('a9b4c0','d9b04a',.2))
for n,f in I.items(): reset(); f(); lights(3.4,2.4); L=[shoot('ic',36,36,22,0,tilt=8)]; finish(L,['i_'+n],20)
