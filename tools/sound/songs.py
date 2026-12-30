import sys;sys.path.insert(0,'/tmp/w')
from eng import *
def bars(s,L):
    o=[];
    for i,b in enumerate(s.split('|')):
        t=0
        for k in b.split():
            p,d=k.split(':');d=float(d)
            if p!='r':o.append((i*L+t,p,d))
            t+=d
        assert abs(t-L)<1e-6,(i,b,t)
    return o,i+1
C={'':(0,4,7),'m':(0,3,7),'5':(0,7,12)}
def ch(c):
    c,_,b=c.partition('/');m=re.match(r'([A-G][#b]?)(m?)',c);r=(N[m[1][0]]+m[1].count('#')-m[1].count('b'))%12;return r,C[m[2]],(N[b[0]]+b.count('#'))%12 if b else r
def near(pc,lo):return lo+(pc-lo)%12
def tones(c,lo):
    r,q,b=ch(c);return sorted(near(r+k,lo) for k in q)
def mel(S,ins,s,L,u,at=0,v=.6,pan=0,rev=.5,oc=0,cut=0,leg=1.0):
    ev,_=bars(s,L)
    for i,(t,p,d) in enumerate(ev):
        n=midi(p)+12*oc;acc=1.08 if t%L==0 else 1;tt=(at*L+t)*u
        if cut and d*u>.28 and i%cut==0:                      # ケルト風の装飾音（上の音を一瞬だけ）
            S.add(tt,note(ins,n+2 if (n%12) in(2,4,7,9,0,5) else n+1,.045,v*.55),pan,rev,0);tt+=.055
        S.add(tt,note(ins,n,max(.08,d*u*leg-.02),v*acc*S.rng.uniform(.94,1.04)),pan,rev)
def pad(S,cs,L,u,at,ins,lo,v,pan=0,rev=.6,every=1):
    for i in range(0,len(cs),every):
        for k,n in enumerate(tones(cs[i],lo)):S.add((at+i)*L*u,note(ins,n,every*L*u+.12,v),pan+(k-1)*.18,rev)
def bass(S,cs,L,u,at,ins,lo,v,d=None):
    for i,c in enumerate(cs):S.add((at+i)*L*u,note(ins,near(ch(c)[2],lo),d or L*u*.95,v),0,.25)

def kiri():
    u=60/76;L=3;S=Song(32*L*u)
    A='D D G D Bm G A A'.split();A2='D Bm G D Em A D D'.split();B='G D A Bm G D Em A'.split();cs=A+A2+B+A2
    m1='A4:1 D5:1.5 E5:.5|F#5:2 E5:.5 D5:.5|B4:2 D5:1|A4:3|B4:1 D5:1.5 E5:.5|G5:1.5 F#5:.5 E5:.5 D5:.5|E5:3|r:2 A4:1'
    m2='D5:1.5 E5:.5 F#5:1|B5:2 A5:1|G5:.5 F#5:.5 E5:1 D5:1|A4:2 B4:1|E5:1.5 F#5:.5 G5:1|E5:2 C#5:1|D5:3|'
    m3='B5:2 A5:.5 G5:.5|A5:1 F#5:1 D5:1|E5:1.5 F#5:.5 E5:1|D5:2 F#5:1|G5:1 B5:1 D6:1|A5:2 F#5:1|G5:1 E5:1.5 D5:.5|E5:2 A4:1'
    mel(S,'flute',m1+'|'+m2+'r:2 D5:.5 E5:.5|'+m3+'|'+m2+'r:3',L,u,v=.42,pan=.12,cut=5)
    mel(S,'violins',m3+'|'+m2+'r:3',L,u,at=16,v=.2,pan=-.3,oc=-1)
    for i,c in enumerate(cs):
        r,q,b=ch(c);lo=near(b,38);t=tones(c,57);pt=[lo,lo+7 if c!='Em' else lo+7,t[0],t[1],t[2],t[1]]
        for k,n in enumerate(pt):S.add((i*L+k*.5)*u,note('harp',n,1.6,.5 if k==0 else .34),-.25+k*.07,.45)
    for i in range(0,16,4):S.add(i*L*u,note('celli',38,4*L*u+.2,.16),0,.6);S.add(i*L*u,note('violas',57,4*L*u+.2,.09),.2,.6)
    pad(S,cs[16:],L,u,16,'violas',55,.10);bass(S,cs[16:],L,u,16,'celli',38,.2)
    return S.out('kiri',2.8)
def tsuki():
    u=60/150;L=6;S=Song(32*L*u)
    I='Am Am G G D D Am Am'.split();A='Am C G D Am G Am Am'.split();B='C G D Am C G Em Em'.split();cs=I+A+B+A
    m='E5:3 D5:2 C5:1|E5:2 G5:1 E5:3|D5:3 B4:2 G4:1|A4:1 B4:1 D5:1 F#5:3|E5:3 C5:2 A4:1|B4:2 D5:1 B4:2 G4:1|A4:6|r:6'
    b='G5:3 E5:2 G5:1|B5:3 A5:1 G5:2|F#5:3 D5:2 F#5:1|E5:6|E5:1 G5:1 A5:1 C6:3|B5:2 A5:1 G5:2 D5:1|E5:6|r:3 B4:1 C5:1 D5:1'
    mel(S,'oboe',m,L,u,at=8,v=.44,pan=.15,rev=.7);mel(S,'flute',b+'|'+m,L,u,at=16,v=.4,pan=.1,rev=.7,cut=4);mel(S,'oboe',m,L,u,at=24,v=.14,pan=-.3,rev=.8,oc=-1 if 0 else 0)
    for i,c in enumerate(cs):
        t=tones(c,52);lo=near(ch(c)[0],40);p=[lo,t[0],t[2],t[1]+12,t[2],t[0]]
        for k,n in enumerate(p):S.add((i*L+k)*u,note('harp',n,1.8,.46 if k==0 else .3),-.3+k*.1,.6)
    pad(S,cs[8:],L,u,8,'violas',52,.085);bass(S,cs[:],L,u,0,'celli',40,.13)
    pad(S,cs[16:24],L,u,16,'violins',64,.06)
    for b_,p in [(1,'E6'),(3,'D6'),(5,'A6'),(7,'E6'),(7.5,'C6'),(15,'A6'),(15.5,'E6'),(19.5,'E6'),(23,'B5'),(31,'E6'),(31.5,'A6')]:S.add(b_*L*u,note('glockenspiel',midi(p),2,.16),.4,1.0)
    return S.out('tsuki',3.4,4600,u*3)
def bod(S,t,v,hi=0):S.add(t,note('bassdrum',0,.12,v,'soft',1.5+hi*.7)[:int(.5*SR)],-.1,.18,.004)
def machi():
    u=60/(98*3);L=6;S=Song(64*L*u)
    A='G G C D G Em Am G'.split();B='G D C G Em C D G'.split()
    a='G4:2 B4:1 D5:1 B4:1 G4:1|B4:1 D5:1 E5:1 D5:2 B4:1|C5:1 B4:1 C5:1 E5:1 D5:1 C5:1|A4:1 B4:1 C5:1 D5:2 F#5:1|G5:2 E5:1 D5:1 B4:1 G4:1|E5:1 D5:1 B4:1 G4:2 B4:1|C5:1 B4:1 A4:1 F#4:1 G4:1 A4:1|G4:3 G4:3'
    b='G5:2 F#5:1 G5:1 B5:1 G5:1|F#5:2 D5:1 A4:1 D5:1 F#5:1|E5:1 F#5:1 G5:1 E5:1 D5:1 C5:1|B4:1 D5:1 G5:1 D5:3|E5:2 B4:1 E5:1 F#5:1 G5:1|A5:1 G5:1 E5:1 C5:1 D5:1 E5:1|D5:1 E5:1 F#5:1 A5:1 F#5:1 D5:1|G5:3 G5:3'
    F=lambda s,at,v=.4:mel(S,'flute',s,L,u,at=at,v=v,pan=.15,rev=.35,cut=3,leg=.92)
    Zt=lambda s,at,v=.4:mel(S,'zither',s,L,u,at=at,v=v,pan=-.3,rev=.35)
    V=lambda s,at,v=.2:mel(S,'violins',s,L,u,at=at,v=v,pan=-.2,rev=.4,leg=.95)
    F(a,0);F(a,8);Zt(a,8,.3);F(b,16);V(b,16,.17);F(b,24);V(b,24,.17);Zt(b,24,.25)
    Zt(a,32,.5);mel(S,'harp',a,L,u,at=40,v=.42,pan=.2,rev=.4);Zt(a,40,.3);V(b,48,.26);F(b,56);V(b,56,.2);Zt(b,56,.28)
    cs=(A+A+B+B)*2
    for i,c in enumerate(cs):
        t=tones(c,55);lo=near(ch(c)[0],43);T0=i*L*u
        if i==len(cs):break
        S.add(T0,note('celliPizz',lo,.5,.5),0,.25);S.add(T0+3*u,note('celliPizz',lo+7 if lo+7<60 else lo-5,.4,.38),0,.25)
        for k in(2,5):
            for n in t:S.add(T0+k*u,note('harp',n,.35,.2),.3,.3)
        if 8<=i<32 or i>=40:
            for k,vv in enumerate([.6,.14,.28,.45,.14,.3]):bod(S,T0+k*u,vv*.8,k in(2,5))
    pad(S,cs[16:32],L,u,16,'violas',55,.07);pad(S,cs[48:],L,u,48,'violas',55,.08)
    return S.out('machi',1.7)
def tabi():
    u=60/88;L=4;S=Song(24*L*u)
    A='Em D Em A Em G D Em'.split();B='G D C G A Em Bm Bm'.split();cs=A+B+A
    a='E4:1 B4:1.5 A4:.5 B4:1|D5:1.5 B4:.5 A4:1 F#4:1|G4:1 B4:1 E5:1.5 D5:.5|C#5:2 A4:2|B4:1.5 C#5:.5 D5:1 B4:1|G4:1 B4:1 D5:2|A4:1.5 B4:.5 A4:1 F#4:1|E4:4'
    b='B4:1 D5:1 G5:1.5 F#5:.5|A5:2 F#5:1 D5:1|E5:1 G5:1 C6:1.5 B5:.5|B5:2 G5:2|A5:1.5 B5:.5 A5:1 E5:1|G5:1 F#5:1 E5:1 B4:1|D5:1.5 C#5:.5 B4:1 D5:1|F#5:4'
    mel(S,'horn',a,L,u,v=.42,pan=-.1,rev=.6);mel(S,'flute',a,L,u,at=0,v=.2,pan=.25,rev=.6,oc=1,cut=4)
    mel(S,'violins',b,L,u,at=8,v=.55,pan=-.2,rev=.55);mel(S,'flute',b,L,u,at=8,v=.22,pan=.25,rev=.6,cut=4)
    mel(S,'horn',a,L,u,at=16,v=.4,pan=-.1,rev=.6);mel(S,'violins',a,L,u,at=16,v=.46,pan=-.25,rev=.5,oc=1)
    for i,c in enumerate(cs):
        t=tones(c,52);lo=near(ch(c)[0],40);p=[lo,t[0],t[1],t[2],t[0]+12,t[2],t[1],t[0]]
        for k,n in enumerate(p):S.add((i*L+k*.5)*u,note('harp',n,1.2,.42 if k==0 else .28),.2-k*.05,.4)
        g=.7 if i<8 else 1
        for t0,vv,h in[(0,.7,0),(1,.2,1),(1.5,.35,0),(2,.55,0),(3,.25,1),(3.5,.3,1)]:bod(S,(i*L+t0)*u,vv*g*.85,h)
        if i in(8,12,16,20):S.add(i*L*u,note('timpani',near(ch(c)[0],41),2,.45),0,.5)
    pad(S,cs,L,u,0,'violas',52,.13);bass(S,cs,L,u,0,'celli',40,.28);bass(S,cs[8:],L,u,8,'basses',28,.2)
    return S.out('tabi',2.4)
def yousei():
    u=60/264;L=9;S=Song(32*L*u)
    a='F#5:2 D5:1 A4:2 D5:1 F#5:1 G5:1 A5:1|G5:2 E5:1 C5:2 E5:1 G5:3|F#5:2 D5:1 A4:2 D5:1 F#5:1 E5:1 D5:1|E5:2 C#5:1 A4:3 A4:1 B4:1 C#5:1|F#5:2 D5:1 A4:2 D5:1 F#5:1 G5:1 A5:1|G5:2 E5:1 C5:2 E5:1 G5:3|F#5:1 G5:1 F#5:1 E5:2 D5:1 C#5:1 D5:1 E5:1|D5:3 D5:3 r:3'
    b='B5:2 A5:1 G5:2 A5:1 B5:3|A5:2 F#5:1 D5:2 F#5:1 A5:3|G5:2 F#5:1 E5:2 F#5:1 G5:1 F#5:1 E5:1|C#5:2 E5:1 A5:3 A5:3|B5:2 A5:1 G5:2 A5:1 B5:3|A5:2 F#5:1 D5:2 F#5:1 A5:3|G5:1 F#5:1 E5:1 F#5:1 E5:1 D5:1 E5:1 D5:1 C#5:1|D5:3 D5:3 r:3'
    A='D C D A D C A D'.split();B='G D Em A G D A D'.split();cs=(A+B)*2
    mel(S,'harp',a+'|'+b,L,u,v=.5,pan=-.1,rev=.5);mel(S,'glockenspiel',a+'|'+b,L,u,v=.07,pan=.35,rev=.8,oc=1)
    mel(S,'flute',a+'|'+b,L,u,at=16,v=.36,pan=.1,rev=.5,cut=4,leg=.93);mel(S,'harp',a+'|'+b,L,u,at=16,v=.24,pan=-.3,rev=.5)
    for i,c in enumerate(cs):
        t=tones(c,57);lo=near(ch(c)[0],38)
        for k,(n,vv) in {0:(lo,.5),3:(t[0],.3),6:(t[2],.3)}.items():S.add((i*L+k)*u,note('celliPizz',n,.6,vv),0,.35)
        for k in(2,5,8):S.add((i*L+k)*u,note('violinsPizz',t[1]+(12 if t[1]<60 else 0),.3,.2),.35,.4)
        if i%2==0:S.add(i*L*u,note('triangle',0,1.5,.12,'hit'),.5,.6)
        if i>=16:
            for k,vv in {0:.4,2:.14,3:.26,5:.14,6:.3,8:.18}.items():bod(S,(i*L+k)*u,vv*.7,k%3==2)
    pad(S,cs[8:],L,u,8,'violas',57,.06)
    return S.out('yousei',2.4)
def mizu():
    u=60/54;L=4;S=Song(16*L*u)
    cs='D D Bm Bm G G A5 A5 D/F# D/F# Em Em G G A5 A5'.split()
    m='F#5:1 A5:1 r:2|E5:1 D5:1 A4:2|r:1 D5:.5 F#5:.5 B5:2|A5:1 F#5:3|r:1 B4:1 D5:1 G5:1|F#5:1 D5:3|E5:1.5 D5:.5 B4:2|A4:4|r:1 F#5:1 A5:1 D6:1|B5:1 A5:3|G5:1 E5:1 B4:2|r:2 E5:1 F#5:1|D5:1 B4:1 G4:2|r:1 D5:1 G5:1 B5:1|A5:2 E5:2|r:4'
    mel(S,'harp',m,L,u,v=.42,pan=.1,rev=.8)
    for i in range(0,16,2):
        c=cs[i];r,q,b=ch(c);lo=near(b,38)
        for k,n in enumerate([lo,near(r+7,45),near(r,50)]):S.add(i*L*u+k*.09,note('harp',n,4,.4),-.3,.6)
    pad(S,cs,L,u,0,'violas',50,.12,every=2);pad(S,cs,L,u,0,'violins',62,.055,every=2)
    for i in range(0,16,2):S.add(i*L*u,note('celli',near(ch(cs[i])[2],38),2*L*u+.3,.17),0,.6)
    mel(S,'flute','r:1 A5:3|F#5:4|r:4|r:4|B5:2 A5:1 F#5:1|E5:4|r:4|r:4',L,u,at=8,v=.15,pan=.3,rev=1.1)
    return S.out('mizu',4.2,4200,u*.75)
if __name__=='__main__':
    for k in sys.argv[1:] or 'kiri tsuki machi tabi yousei mizu'.split():globals()[k]()
