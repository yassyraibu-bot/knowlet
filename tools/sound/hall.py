"""冒険者ギルドの中の曲「ギルドの灯り」。新しく作曲。ニ調のドリア旋法、ゆったりした8分の6。音は VSCO 2 CE (CC0) を編集した tiny-orchestra 0.2.0"""
import sys;sys.path.insert(0,'/tmp/w')
from battle import *
u=60/(76*3);L=6;BARS=40;LEN['guild']=BARS*L*u
A='Dm C Dm Am Dm C Am Dm'.split();B='F C G Dm F C Am Dm'.split();C_='Dm G Dm C F G Am Dm'.split();cs=A+B+A+C_+B
a='D5:2 F5:1 A5:2 G5:1|E5:2 D5:1 C5:2 G4:1|A4:1 D5:1 E5:1 F5:2 E5:1|C5:2 B4:1 A4:3|D5:2 F5:1 A5:1 B5:1 C6:1|G5:2 E5:1 C5:2 D5:1|E5:1 D5:1 C5:1 A4:2 C5:1|D5:3 D5:3'
b='A5:2 G5:1 F5:2 G5:1|E5:2 G5:1 C6:3|B5:2 A5:1 G5:2 D5:1|F5:2 E5:1 D5:3|C6:2 A5:1 F5:2 A5:1|G5:2 E5:1 C5:2 E5:1|A5:1 G5:1 E5:1 C5:2 E5:1|D5:6'
c='D4:3 F4:2 A4:1|B4:3 G4:3|A4:3 F4:2 D4:1|E4:3 G4:3|F4:2 G4:1 A4:3|B4:2 C5:1 D5:3|C5:2 B4:1 A4:3|D5:6'
def guild():
    S=Song(BARS*L*u)
    mel(S,'harp',a,L,u,v=.5,pan=-.1,rev=.5);mel(S,'flute',a,L,u,v=.26,pan=.25,rev=.5,cut=4)
    line(S,'violins',b,L,u,8,.5,-.25,.45,0,.04,5);mel(S,'harp',b,L,u,at=8,v=.26,pan=.2,rev=.5)
    mel(S,'flute',a,L,u,at=16,v=.42,pan=.15,rev=.45,cut=3);line(S,'violins',a,L,u,16,.3,-.3,.5,-1,.05)
    mel(S,'oboe',c,L,u,at=24,v=.36,pan=.15,rev=.6);mel(S,'celli',c,L,u,at=24,v=.3,pan=-.2,rev=.5,oc=-1)
    line(S,'violins',b,L,u,32,.56,-.25,.45,0,.035,4);mel(S,'flute',b,L,u,at=32,v=.34,pan=.25,rev=.45,cut=5)
    for i,c0 in enumerate(cs):
        T=i*L*u;r,q,_=ch(c0);lo=near(r,38);t=tones(c0,55);s=i//8
        S.add(T,note('celliPizz',lo,.6,.5),0,.3);S.add(T+3*u,note('celliPizz',lo+7 if lo+7<55 else lo-5,.5,.34),0,.3)
        for k,n in enumerate([t[0],t[1],t[2],t[0]+12,t[2],t[1]]):S.add(T+k*u,note('harp',n,1,.2 if k%3 else .28),.3,.45)
        if s in(1,2,4):
            for k,v in((0,.5),(2,.16),(3,.34),(5,.2)):bod(S,T+k*u,v*.7,k in(2,5))
        if s==4 and i%2==0:S.add(T,note('triangle',0,1.4,.08,'hit'),.5,.6)
    pad(S,cs[8:],L,u,8,'violas',53,.085);bass(S,cs[8:],L,u,8,'celli',38,.11)
    return S.out('guild',2.2,4600)
if __name__=='__main__':
    for m,cc in((a,A),(b,B),(c,C_)):
        for t,p,d in bars(m,L)[0]:
            if t%3==0:
                r,q,_=ch(cc[int(t//L)]);assert (midi(p)-r)%12 in q,(t,p)
    guild();print(LEN['guild'])
