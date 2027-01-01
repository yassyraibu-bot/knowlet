"""街の中の主人公（剣と盾は背中）。歩く8方向、立つ、しぐさ。 python3 walk.py 姿 出力先 → 姿_*.png、そのあと python3 walkpack.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import spr;from kemo import *
T=dict(tun='2f6a4c',tund='1f4a38')
SP=dict(deer=dict(sp='deer',hair='8a5228',fur='a8713f',**T),squirrel=dict(sp='squirrel',hair='a8401a',fur='b4501f',dk='5a2412',**T),wolf=dict(sp='wolf',hair='6a7482',fur='6a7482',**T),human=dict(**T))
A=.2 # 片足の前後の幅。1周で A×4 進む（index.html の WALK と合わせる）
def foot(p):
    p%=1
    if p<.5:return -A+4*A*p,0
    u=(p-.5)*2;return A-2*A*(u*u*(3-2*u)),.16*sin(pi*u)
def step(i,n=6):
    p=i/n;ry,rz=foot(p);ly,lz=foot(p+.5);s=.26*cos(2*pi*p)
    return dict(fr=(-.1,ry,rz),fl=(.1,ly,lz),hr=(-.28,-.06+s,.84+.05*abs(s)),hl=(.28,-.06-s,.84+.05*abs(s)),bob=-.035*abs(cos(2*pi*p)),flare=.22+.05*sin(4*pi*p),ph=2*pi*p)
ST=dict(fr=(-.12,.02,0),fl=(.12,-.03,0),hr=(-.28,-.08,.84),hl=(.28,-.08,.84),flare=.02)
B={**ST,'bob':-.022,'ph':1.2,'flare':.04}
P={}
for d in range(8):
    for i in range(6):P[f'w{d}{i}']={**step(i),'face':d*45}
    P[f's{d}0']={**ST,'face':d*45};P[f's{d}1']={**B,'face':d*45}
def ge(n,ds,q):
    for d in ds:P[f'{n}{d}']={**ST,**q,'face':d*45}
ge('n',(1,3,5,7),dict(ht=26,bob=-.03,hr=(-.24,-.16,.84),hl=(.24,-.16,.84)))           # おじぎ、うなずき
ge('v',(1,7),dict(hr=(-.52,-.2,1.56)));ge('V',(1,7),dict(hr=(-.4,-.22,1.72)))             # 手をふる
ge('u',(3,4,5),dict(ht=-30,bob=.0))                                                          # 見上げる
ge('t',(0,1,7),dict(hr=(-.05,-.27,1.34),hl=(.06,-.25,1.06),ht=8))                       # 考える
ge('r',(3,4,5),dict(hr=(-.16,-.48,1.3),ht=-4))                                                 # 手をのばす
ge('c',(3,5),dict(bob=-.3,ht=18,hr=(-.16,-.42,.72),hl=(.2,-.2,.72),fr=(-.14,.16,0),fl=(.14,-.12,0))) # かがむ
ge('L',(0,),dict(hy=42));ge('R',(0,),dict(hy=-42))                                            # 見回す
ge('b',(0,),dict(book=1,ht=20,hr=(-.16,-.31,.95),hl=(.16,-.31,.95)));ge('B',(0,),dict(book=1,ht=20,hr=(-.16,-.31,.95),hl=(.02,-.36,1.06))) # 本を読む
ge('a',(0,),dict(hr=(-.2,.0,1.98),hl=(.2,.0,1.98),ht=-14,bob=.02))                         # のびをする
if __name__=='__main__':
    w=sys.argv[1];spr.OUT=sys.argv[2];K=sys.argv[3].split(',') if len(sys.argv)>3 else list(P);L=[]
    for k in K:reset();hero({**P[k],'sheath':1},SP[w]);light('h');L.append(shoot('w'+w,104,112,36,1.4))
    finish(L,[f'{w}_{k}' for k in K],56,(14,12,22))
