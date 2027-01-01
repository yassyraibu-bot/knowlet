"""住人7人とギルドの3人の、持ち場でのしぐさ。1人12枚: 0 話す 1 息 2 まばたき 3 手を動かして話す 4 5 向きを変える途中 6〜11 仕事
 python3 npc.py 名前 出力先 → 名前_0〜11.png。../guild/ の kemo.py、spr.py と res.py を使う。まとめるのは npcpack.py"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/../guild'];import spr,res;from res import *
ST=dict(fr=(-.13,0,0),fl=(.13,0,0))
def prop(W,hp,F,p):
    k=p.get('prop')
    if k=='sword':                                                                                          # 横にした剣を布でみがく
        a,b=W((.36,-.3,1.06)),W((-.52,-.36,1.2));d=(b-a).normalized();tube(mat('c8d2dc',.3,.25,.3),[a+d*.16,b-d*.1,b],[.05,.045,.006],8,.4);tube(mat('6a4430'),[a-d*.06,a+d*.12],.03,8);tube(G(),[a+d*.14-V3(0,0,.1),a+d*.14+V3(0,0,.1)],.026,8);ell(mat('e8dcc0'),W(p['hr'])+V3(0,-.03,.03),(.09,.05,.06))
    if k=='mortar':                                                                                         # 薬をまぜる
        c=W((.02,-.36,1.06));tube(mat('d8d2c4'),[c+V3(0,0,-.1),c,c+V3(0,0,.09)],[.06,.12,.15],14);ell(mat('7fd08a',.7),c+V3(0,0,.085),(.13,.13,.012));h=W(p['hr']);tube(mat('a06a38'),[h+V3(0,0,.05),c+(h-c)*.25+V3(0,0,.06)],[.022,.03],8)
    if k=='paper':                                                                                          # 台帳に書く
        c=W((.02,-.36,1.1));M=F@Matrix.Rotation(rd(-50),3,'X');box(mat('6a4430'),c,(.4,.03,.3),M);box(mat('f2e8cc',.2),c+F@V3(0,.02,.02),(.36,.03,.27),M);h=W(p['hr']);tube(mat('ffffff',.3),[h+V3(-.02,-.03,-.03),h+V3(.07,0,.2)],[.008,.03],6,.4)
def T(f,q,g):
    """話すとき。f=主人公のほうの向き、q=ふだんの手、g=手を動かすとき"""
    return [dict(q,face=f),dict(q,face=f,bob=-.02),dict(q,face=f,j='b'),dict(q,**g,face=f)]
def mk(f,q,g,f0,W6):
    a=[f+((f0-f+180)%360-180)*t for t in(1/3,2/3)];return T(f,q,g)+[dict(q,face=a[0]),dict(q,face=a[1])]+W6
t2=dict(hr=(-.14,-.28,1.0),hl=(.14,-.28,1.0));op=dict(hl=(.4,-.24,1.18))
def lw(z,**k):return dict(hr=(-.14,-.28,1.0+z),hl=(.14,-.28,1.0+z),pp=(0,0,z),face=-125,**k)
def gw(z=0,**k):return {**dict(hr=(-.1,-.34,1.0+z),hl=(.12,-.34,1.0+z),pp=(0,0,z),face=12),**k}
bq=dict(hr=(-.34,-.24,.98),hl=(.3,-.2,.95),stone=1)
def bw(hr,hd,**k):return dict(hr=hr,hd=hd,hl=(.2,-.3,.95),face=46,stone=1,**k)
def fw(o=1,**k):return {**dict(hr=(-.16,-.3,.98),hl=(.16,-.3,.98),open=o,face=14,ht=20),**k}
rq=dict(hr=(-.16,-.27,.95),hl=(.36,-.28,1.2))
def rw(z,x=.4,**k):return {**dict(hr=(-.28,-.08,.86),hl=(x,-.3,z),face=-150,ht=-18),**k}
kq=dict(hr=(-.32,-.26,1.0),hl=(.28,-.22,.98))
def mw(**k):return {**dict(hr=(-.02,-.4,1.52),hl=(.12,-.3,1.48),scope=1,face=128),**k}
def nw(**k):return {**dict(hr=(-.14,-.28,1.0),hl=(.3,-.34,1.05),pp=(.27,0,.06),face=18),**k}
H2=dict(hr=(-.16,-.27,1.02),hl=(.16,-.27,1.02))
P=dict(
 lin=mk(-42,t2,op,-125,[lw(0,ht=14),lw(.18,ht=4),lw(.36,ht=-14),lw(.36,ht=-20,bob=-.02),lw(-.12,ht=22,bob=-.1),lw(.0,ht=14,bob=-.02)]),
 guran=mk(-42,t2,op,12,[gw(ht=18),gw(ht=18,hr=(.0,-.4,1.13)),gw(ht=18,hr=(.1,-.42,1.1)),gw(.2,ht=6),gw(face=168,ht=-24,back=1),gw(face=168,ht=-14,back=1,bob=-.02)]),
 brok=mk(-42,bq,dict(hl=(.42,-.22,1.25)),46,[bw((-.12,-.2,1.62),(0,.35,.9),lean=0),bw((-.08,-.42,1.35),(0,-.6,.8)),bw((-.04,-.48,.98),(0,-1,-.3),bob=-.07,ht=14),bw((-.3,-.2,.95),(-.85,.1,.62),ht=22,bob=-.05),bw((-.3,-.2,.95),(-.85,.1,.62),hy=-20,ht=16),{**bw((-.3,-.2,.95),(-.85,.1,.62)),'hl':(.1,-.26,1.5),'ht':-4}]),
 fin=mk(-42,t2,op,14,[fw(),fw(hl=(.05,-.36,1.14),o=2),fw(hl=(-.08,-.34,1.1)),fw(bob=-.02,hy=-12),fw(ht=-6,hy=20),fw(j='b')]),
 rua=mk(-42,rq,dict(hr=(-.42,-.24,1.2)),-150,[rw(1.25,ht=0),rw(1.5),rw(1.68),rw(1.68,.34,bob=-.02),rw(1.68,.46,bob=-.02),rw(1.3,ht=-26)]),
 ku=mk(-42,kq,dict(hl=(.4,-.24,1.22)),8,[dict(kq,face=8),dict(kq,face=8,hy=42),dict(kq,face=8,hy=-42),dict(kq,face=8,hr=(-.14,-.4,1.3),ht=14),dict(kq,face=8,hr=(-.1,-.4,1.36),ht=14),dict(kq,face=8,bob=-.02)]),
 mara=mk(-42,t2,op,128,[mw(),mw(face=112,bob=-.01),mw(face=144),dict(t2,face=128,ht=-6),dict(t2,face=128,ht=-6,bob=-.02),dict(t2,face=128,hl=(.07,-.3,1.62),ht=-4)]),
 nev=mk(-42,t2,op,18,[nw(),nw(coin=.34,edge=1,ht=-10),nw(coin=.62,ht=-20),nw(coin=.3,edge=1,ht=-8),dict(hr=(-.2,-.2,.92),hl=(.12,-.42,1.34),rag=1,face=150,ht=-4),dict(hr=(-.2,-.2,.92),hl=(.3,-.4,1.34),rag=1,face=150,ht=-4)]),
 guide=mk(-24,H2,dict(hl=(.4,-.24,1.2)),8,[dict(prop='paper',face=8,ht=22,hl=(.18,-.3,1.06),hr=h,**k) for h,k in(((-.12,-.4,1.16),{}),((-.02,-.4,1.16),{}),((.08,-.4,1.17),{}),((.0,-.4,1.1),{}),((-.1,-.3,1.34),dict(hy=14,)),((-.06,-.4,1.13),dict(j='b')))]),
 smith=mk(34,dict(hr=(-.34,-.2,.95),hl=(.34,-.2,.95)),dict(hr=(-.44,-.24,1.22)),6,[dict(prop='sword',face=6,ht=18,hl=(.34,-.3,1.07),hr=(x,-.4,1.1+.05*(-x)),**k) for x,k in((.1,{}),(-.08,{}),(-.26,{}),(-.42,{}))]+[dict(prop='sword',face=6,ht=4,hy=-26,hl=(.34,-.3,1.12),hr=(.05,-.36,1.1)),dict(prop='sword',face=6,ht=18,j='b',hl=(.34,-.3,1.07),hr=(-.08,-.4,1.1))]),
 herb=mk(-30,H2,dict(hl=(.4,-.24,1.2)),8,[{**dict(prop='mortar',face=8,ht=20,hl=(.17,-.34,1.02),hr=h),**k} for h,k in(((-.1,-.36,1.34),{}),((.0,-.44,1.33),{}),((.1,-.36,1.34),{}),((.0,-.3,1.35),{}),((-.04,-.34,1.5),dict(ht=6)),((.0,-.4,1.33),dict(j='b')))]))
GN=dict(guide=dict(style='guide',sp='hare',skin='f0c8a4',hair='c08a3a',fur='d8b27a',tun='2b5a4a',tund='1f4438'),smith=dict(style='smith',sp='bear',skin='c08660',hair='4a3022',fur='5a3a26',tun='6a4836',tund='3c3430',apron='40342e'),herb=dict(style='herb',sp='goat',skin='ecccb0',hair='e2ded4',fur='e2ded4',tun='54447a',tund='3e3364',apron='cfc4a8'))
if __name__=='__main__':
    w=sys.argv[1];spr.OUT=sys.argv[2];L=[]
    for q in P[w]:
        q=dict(q);j=q.pop('j',0);reset()
        if w in GN:hero({**ST,**q},{**GN[w],'extra':prop,**({'joy':j} if j else {})});light('h');L.append(shoot('n'+w,96,104,36,1.33))
        else:hero({**ST,**q},{**Q[w][0],'big':1,'joy':j});light('h');L.append(shoot('n'+w,112,112,37,1.351))
    finish(L,[f'{w}_{i}' for i in range(12)],44,(14,12,22) if w in GN else (20,16,24))
