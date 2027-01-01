"""名所ごとの曲。すべて新しく作曲。音は VSCO 2 CE と VCSL (CC0)。python places.py 名前"""
import sys;sys.path.insert(0,'/tmp/w')
from battle import *
import eng
LENP={}
def chk(name,m,cs,L,strong):
    for t,p,d in bars(m,L)[0]:
        if t%L in strong:
            r,q,_=ch(cs[int(t//L)])
            if (midi(p)-r)%12 not in q:print('  和音の外',name,'小節',int(t//L)+1,'拍',t%L,p,cs[int(t//L)])
def wb(S,t,v,var='claves',pan=.2):S.add(t,note('woodblock',0,.1,v,var),pan,.3,.001)
def tri(S,t,v=.12,pan=.45):S.add(t,note('triangle',0,1.4,v,'hit'),pan,.6,.002)
def fountain():
    """噴水 湧き水の歌: ト長調、軽い8分の6。ハープの水玉とフルート"""
    L=6;u=60/(74*3);A='G Em C D G Em C G'.split();B='Em Bm C G Am Em C D'.split();cs=A+A+B+A
    a='D5:2 B4:1 G4:2 B4:1|E5:2 D5:1 B4:3|C5:1 D5:1 E5:1 G5:2 E5:1|D5:3 A4:3|G5:2 D5:1 B4:2 D5:1|E5:2 G5:1 B5:3|C6:1 B5:1 G5:1 E5:2 D5:1|G5:3 G5:3'
    b='B5:2 G5:1 E5:2 G5:1|F#5:2 D5:1 B4:3|E5:1 F#5:1 G5:1 C6:2 G5:1|B5:3 D5:3|C6:2 B5:1 A5:2 E5:1|G5:2 F#5:1 E5:2 B4:1|C5:1 D5:1 E5:1 G5:2 E5:1|F#5:3 A5:3'
    chk('a',a,A,L,(0,3));chk('b',b,B,L,(0,3));S=Song(32*L*u);LENP['fountain']=32*L*u
    mel(S,'harp',a,L,u,v=.5,pan=-.15,rev=.6);mel(S,'flute',a,L,u,at=8,v=.38,pan=.2,rev=.5,cut=4);mel(S,'violinsPizz',a,L,u,at=8,v=.3,pan=-.35,rev=.4)
    mel(S,'flute',b,L,u,at=16,v=.4,pan=.2,rev=.5,cut=5);mel(S,'clarinet',b,L,u,at=16,v=.2,pan=-.2,rev=.5,oc=-1);mel(S,'harp',a,L,u,at=24,v=.34,pan=-.2,rev=.6);mel(S,'flute',a,L,u,at=24,v=.34,pan=.2,rev=.5,cut=3);mel(S,'glockenspiel',a,L,u,at=24,v=.06,pan=.4,rev=.9,oc=1)
    for i,c in enumerate(cs):
        t=tones(c,67);T=i*L*u;S.add(T,note('celliPizz',near(ch(c)[0],40),.6,.46),0,.3);S.add(T+3*u,note('celliPizz',near(ch(c)[0]+7,40),.5,.3),0,.3)
        for k,n in enumerate([t[0],t[1],t[2],t[0]+12,t[2],t[1]]):S.add(T+k*u,note('harp',n,.8,.2+.05*(k%3==0)),.3-k*.08,.7)
        if i%2==0:tri(S,T,.1)
        for k in range(3):S.add(T+(S.rng.integers(0,12)/2)*u,note('glockenspiel',t[k]+24,.8,.045),S.rng.uniform(-.6,.6),1.2)      # 水のしずく
    pad(S,cs[8:],L,u,8,'violas',55,.07);return S.out('fountain',2.8,5600)
def clock():
    """時計塔 針の踊り: ホ短調のドリア、毎分120拍。拍が秒の刻みと同じ速さ"""
    L=4;u=.5;A='Em D Em A Em G D Em'.split();B='G D Am Em C G Bm Em'.split();cs=A+A+B+A
    a='E5:.5 G5:.5 F#5:.5 E5:.5 B4:1 E5:1|D5:.5 F#5:.5 E5:.5 D5:.5 A4:1 D5:1|E5:.5 G5:.5 F#5:.5 G5:.5 B5:1 G5:1|A5:.5 G5:.5 E5:.5 D5:.5 C#5:2|G5:.5 F#5:.5 E5:.5 B4:.5 E5:1 G5:1|B5:.5 A5:.5 G5:.5 D5:.5 G5:1 B5:1|A5:.5 G5:.5 F#5:.5 E5:.5 D5:.5 E5:.5 F#5:1|E5:2 E5:1 r:1'
    b='B5:1 D5:1 G5:.5 A5:.5 B5:1|A5:1 D5:1 F#5:.5 G5:.5 A5:1|C6:1 A5:1 E5:.5 F#5:.5 A5:1|G5:1.5 F#5:.5 E5:2|E5:.5 G5:.5 C6:1 G5:1 E5:1|D5:.5 G5:.5 B5:1 G5:1 D5:1|F#5:.5 G5:.5 F#5:.5 E5:.5 D5:1 F#5:1|E5:2 B4:1 r:1'
    chk('a',a,A,L,(0,2));chk('b',b,B,L,(0,2));S=Song(32*L*u);LENP['clock']=32*L*u
    mel(S,'marimba',a,L,u,v=.5,pan=-.2,rev=.35);mel(S,'marimba',a,L,u,at=8,v=.38,pan=-.25,rev=.35);line(S,'clarinet',a,L,u,8,.42,.2,.4)
    line(S,'flute',b,L,u,16,.34,.25,.4);mel(S,'violinsPizz',b,L,u,at=16,v=.42,pan=-.3,rev=.4);mel(S,'marimba',a,L,u,at=24,v=.42,pan=-.2,rev=.35);line(S,'violins',a,L,u,24,.3,-.35,.4);line(S,'oboe',a,L,u,24,.26,.2,.4)
    for i,c in enumerate(cs):
        T=i*L*u;t=tones(c,55);lo=near(ch(c)[0],40)
        for k in range(4):wb(S,T+k*u,.22 if k%2==0 else .13,'claves' if k%2==0 else 'hit',-.12 if k%2 else .12)          # こち、こち
        for k in range(8):
            if k%2:S.add(T+k*.5*u,note('violasPizz' if 0 else 'violinsPizz',t[(k//2)%3],.2,.2),.3,.3)
        S.add(T,note('celliPizz',lo,.4,.52),0,.25);S.add(T+2*u,note('celliPizz',lo+7 if lo<48 else lo-5,.4,.4),0,.25)
        if i>=8 and i%8!=7:S.add(T+3.5*u,note('bassoon',lo,.12,.25),-.1,.3)
        if i%8==0:
            for n,v in((76,.10),(88,.16)):S.add(T,note('glockenspiel',n+12 if n<79 else n,3,v),0,1.3)                                      # 時を告げる鐘
    pad(S,cs[16:],L,u,16,'violas',55,.06);return S.out('clock',1.6,5200)
def bridge():
    """橋 石積みの唄: ト調のミクソリディア、掛け声のような4拍子"""
    L=4;u=60/98;A='G F C G G F D G'.split();B='C G Em D C G F G'.split();cs=A+B+A
    a='G4:1 B4:.5 D5:.5 D5:1 B4:1|C5:1 A4:.5 C5:.5 F4:1 A4:1|E4:.5 G4:.5 C5:1 E5:1 D5:.5 C5:.5|D5:1 B4:1 G4:2|G4:1 B4:.5 D5:.5 G5:1 D5:1|F5:1 C5:.5 A4:.5 F4:1 A4:1|D5:1 C5:.5 B4:.5 A4:1 F#4:1|G4:3 r:1'
    b='E5:1.5 D5:.5 C5:1 E5:1|D5:1.5 B4:.5 G4:1 B4:1|E5:1 G5:1 B4:1 E5:1|F#5:1 E5:.5 D5:.5 A4:2|G5:1.5 E5:.5 C5:1 G4:1|B4:1 D5:1 G5:1 D5:1|C5:1 A4:.5 C5:.5 F5:1 C5:1|D5:1 B4:1 G4:2'
    chk('a',a,A,L,(0,2));chk('b',b,B,L,(0,2));S=Song(24*L*u);LENP['bridge']=24*L*u
    line(S,'celli',a,L,u,0,.5,-.2,.35,-1,.03);line(S,'bassoon',a,L,u,0,.4,.15,.35,-1);mel(S,'zither',a,L,u,v=.34,pan=.3,rev=.35)
    mel(S,'horn',b,L,u,at=8,v=.38,pan=-.1,rev=.5,oc=-1);line(S,'violins',b,L,u,8,.46,-.3,.45,0,.035,4);mel(S,'flute',b,L,u,at=8,v=.24,pan=.3,rev=.45,cut=4)
    line(S,'violins',a,L,u,16,.5,-.3,.4,0,.03,5);mel(S,'horn',a,L,u,at=16,v=.34,pan=.1,rev=.5,oc=-1);mel(S,'zither',a,L,u,at=16,v=.34,pan=.3,rev=.35);line(S,'celli',a,L,u,16,.34,.1,.35,-1)
    for i,c in enumerate(cs):
        T=i*L*u;t=tones(c,55);lo=near(ch(c)[0],38);S.add(T,note('celliPizz',lo,.5,.55),0,.25);S.add(T+2*u,note('celliPizz',lo+7,.5,.42),0,.25)
        for k in(1,3):
            for j,n in enumerate(t):S.add(T+k*u+j*.012,note('zither',n,.4,.2),-.25,.3)
        bod(S,T,.62);bod(S,T+2*u,.5);bod(S,T+3.5*u,.22,1)
        for k,v in((1,.20),(3,.20),(3.5,.10)):wb(S,T+k*u,v,'hit',.35)                                         # のみの音
        if i%4==3:wb(S,T+1.5*u,.12,'claves',-.3)
    pad(S,cs[8:],L,u,8,'violas',52,.09);return S.out('bridge',1.8,5000)
def library():
    """図書館 静かな書架: ニ長調、ゆっくりした3拍子。読むじゃまにならない静かな曲"""
    L=3;u=60/70;A='D A Bm F#m G D Em A'.split();B='Bm F#m G D Em Bm G A'.split();cs=A+B+A
    a='F#5:2 E5:1|C#5:2 A4:1|D5:2 F#5:1|C#5:3|B4:1 D5:1 G5:1|F#5:2 D5:1|E5:2 G5:1|E5:3';b='D5:1 F#5:1 B5:1|A5:2 F#5:1|G5:2 D5:1|F#5:3|E5:1 G5:1 B5:1|F#5:2 D5:1|B4:1 D5:1 G5:1|E5:3'
    chk('a',a,A,L,(0,));chk('b',b,B,L,(0,));S=Song(24*L*u);LENP['library']=24*L*u
    mel(S,'clarinet',a,L,u,v=.34,pan=.1,rev=.6,oc=-1);mel(S,'harp',b,L,u,at=8,v=.4,pan=-.1,rev=.7);mel(S,'oboe',b,L,u,at=8,v=.16,pan=.25,rev=.8,oc=-1 if 0 else 0);mel(S,'harp',a,L,u,at=16,v=.38,pan=-.1,rev=.7);mel(S,'clarinet',a,L,u,at=16,v=.2,pan=.2,rev=.7,oc=-1)
    for i,c in enumerate(cs):
        t=tones(c,54);lo=near(ch(c)[0],38)
        for k,n in enumerate([lo,t[0],t[1],t[2],t[0]+12,t[2]]):S.add((i*L+k*.5)*u,note('harp',n,1.8,.34 if k==0 else .2),-.3+k*.1,.55)
    pad(S,cs,L,u,0,'violas',50,.085);pad(S,cs[8:],L,u,8,'violins',62,.04);bass(S,cs,L,u,0,'celli',38,.13);return S.out('library',3.2,4000)
def wheel():
    """観覧車 夜めぐりの灯: イ短調の円舞曲。オルゴールのような鉄琴"""
    L=3;u=60/140;A='Am F C G Am F G Am'.split();B='F G C Am F C G G'.split();cs=(A+A+B)*2
    a='E5:1 A5:1 C6:1|A5:2 F5:1|G5:1 E5:1 C5:1|D5:2 B4:1|C5:1 E5:1 A5:1|F5:1 A5:1 C6:1|B5:2 G5:1|A5:3';b='C6:2 A5:1|B5:2 G5:1|E6:2 C6:1|A5:3|F5:1 A5:1 C6:1|G5:1 E5:1 C5:1|D5:1 G5:1 B5:1|D5:3'
    chk('a',a,A,L,(0,));chk('b',b,B,L,(0,));S=Song(48*L*u);LENP['wheel']=48*L*u
    mel(S,'glockenspiel',a,L,u,v=.17,pan=.15,rev=.9,oc=1);mel(S,'harp',a,L,u,v=.34,pan=-.2,rev=.6)
    mel(S,'clarinet',a,L,u,at=8,v=.38,pan=.1,rev=.55);mel(S,'glockenspiel',a,L,u,at=8,v=.07,pan=.35,rev=1.,oc=1);mel(S,'violins',b,L,u,at=16,v=.34,pan=-.25,rev=.6);mel(S,'flute',b,L,u,at=16,v=.24,pan=.25,rev=.6,cut=4)
    mel(S,'violins',a,L,u,at=24,v=.34,pan=-.25,rev=.55);mel(S,'clarinet',a,L,u,at=24,v=.24,pan=.2,rev=.5,oc=-1);mel(S,'flute',a,L,u,at=32,v=.34,pan=.15,rev=.55,cut=4);mel(S,'harp',a,L,u,at=32,v=.28,pan=-.25,rev=.6);mel(S,'violins',b,L,u,at=40,v=.36,pan=-.25,rev=.6);mel(S,'glockenspiel',b,L,u,at=40,v=.11,pan=.3,rev=1.,oc=1);mel(S,'celli',b,L,u,at=40,v=.18,pan=.1,rev=.5,oc=-2 if 0 else -1)
    for i,c in enumerate(cs):
        T=i*L*u;t=tones(c,57);lo=near(ch(c)[0],40);S.add(T,note('celliPizz',lo if i%2==0 else near(ch(c)[0]+7,40),.5,.46),0,.3)
        for k in(1,2):
            for n in t:S.add(T+k*u,note('harp',n,.35,.16),.25,.4)
            S.add(T+k*u,note('violinsPizz',t[1],.2,.16),-.3,.4)
        if i>=8 and i%4==0:tri(S,T,.09)
    pad(S,cs[16:],L,u,16,'violas',55,.06);return S.out('wheel',2.8,5000)
def castle():
    """城 十の門: ニ短調の行進曲。角笛、小太鼓、ティンパニ"""
    L=4;u=60/100;A='Dm C Bb F Gm Dm A A'.split();B='F C Gm Dm Bb F A Dm'.split();cs=A+B+A
    a='D4:1 A4:1.5 G4:.5 F4:1|E4:1 G4:1 C5:2|D5:1.5 C5:.5 Bb4:1 F4:1|A4:2 C5:2|Bb4:1 A4:.5 G4:.5 D5:1 Bb4:1|A4:1 F4:1 D4:2|E4:1 A4:1 C#5:1.5 E5:.5|A4:3 r:1'
    b='A5:1.5 G5:.5 F5:1 C5:1|E5:1.5 F5:.5 G5:2|D5:1 G5:1 Bb5:1 A5:.5 G5:.5|F5:1 A5:1 D5:2|D5:1 F5:1 Bb5:1.5 A5:.5|C6:2 A5:1 F5:1|E5:1 A5:1 C#5:1 E5:1|D5:3 r:1'
    chk('a',a,A,L,(0,2));chk('b',b,B,L,(0,2));S=Song(24*L*u);LENP['castle']=24*L*u
    mel(S,'horn',a,L,u,v=.46,pan=-.15,rev=.6);line(S,'bassoon',a,L,u,0,.3,.2,.4,-1);line(S,'violins',b,L,u,8,.58,-.3,.5);mel(S,'horn',b,L,u,at=8,v=.26,pan=.15,rev=.6,oc=-1);line(S,'trumpet',b,L,u,8,.16,.2,.7)
    mel(S,'horn',a,L,u,at=16,v=.46,pan=-.15,rev=.6);line(S,'trombone',a,L,u,16,.3,.25,.5,-1);line(S,'violins',a,L,u,16,.44,-.35,.5,1)
    for i,c in enumerate(cs):
        T=i*L*u;r=ch(c)[0];lo=near(r,38);t=tones(c,55)
        for k in range(8):S.add(T+k*.5*u,st('celli',lo if k%4!=3 else lo+7,.3*u,.44 if k%4==0 else .28),-.1,.25,.003)
        for k in(0,2):S.add(T+k*u,st('basses',near(r,28),.8*u,.5),.05,.25,.003)
        for k in(1,1.5,3):
            for j,n in enumerate(t):S.add(T+k*u,st('violas',n,.3*u,.2),.3+j*.1,.35,.003)
        g=.6 if i<8 else .9
        for k,v in((0,.16),(1,.2),(1.5,.1),(1.75,.1),(2,.16),(3,.22),(3.5,.12),(3.75,.13)):sn(S,T+k*u,v*g)
        tim(S,T,r,.4*g+.1)
        if i%2:tim(S,T+3*u,r+7,.3*g)
        if i%8==0:cym(S,T,.16 if i==0 else .24)
    pad(S,cs[8:],L,u,8,'violas',52,.1);return S.out('castle',2.2,5000)
def light():
    """灯台 霧の海: ホ短調、ゆっくりした8分の6。寄せる波と遠くの霧笛"""
    L=6;u=60/(47*3);A='Em D C Em Am Em D D'.split();B='G D Am Em C G D Bm'.split();cs=A+B+A
    a='B4:3 E5:3|D5:2 E5:1 F#5:3|G5:2 E5:1 C5:3|B4:6|C5:2 E5:1 A5:3|G5:2 F#5:1 E5:3|D5:2 A4:1 F#5:2 E5:1|D5:6';b='D5:2 G5:1 B5:3|A5:3 F#5:3|E5:2 A5:1 C6:3|B5:3 G5:3|G5:2 E5:1 C5:3|D5:2 G5:1 B5:3|A5:2 F#5:1 D5:3|F#5:6'
    chk('a',a,A,L,(0,3));chk('b',b,B,L,(0,3));S=Song(24*L*u);LENP['light']=24*L*u
    mel(S,'oboe',a,L,u,v=.38,pan=.15,rev=.7);mel(S,'violins',b,L,u,at=8,v=.36,pan=-.25,rev=.65);mel(S,'horn',b,L,u,at=8,v=.24,pan=.15,rev=.8,oc=-1);mel(S,'flute',a,L,u,at=16,v=.38,pan=.15,rev=.7,cut=4);mel(S,'celli',a,L,u,at=16,v=.24,pan=-.2,rev=.6,oc=-1)
    for i,c in enumerate(cs):
        T=i*L*u;t=tones(c,52);lo=near(ch(c)[0],40)
        for k,n in enumerate([lo,t[0],t[2],t[1]+12,t[2],t[0]]):S.add(T+k*u,note('harp',n,1.8,.38 if k==0 else .22),-.35+k*.12,.6)
        if i%2==0:S.add(T,note('cymbal',0,3.2,.07,'swell'),-.4 if i%4 else .4,.8,0)                        # 波
        if i%8 in(3,7):S.add(T+3*u,note('tuba',near(4 if i%8==3 else 2,38),2.2,.10),.5,1.5)                  # 霧笛
        if i%4==1:[S.add(T+(3+k)*u,note('glockenspiel',n+24 if n+24>=79 else n+36,1.5,.06),.5-k*.3,1.3) for k,n in enumerate(t)]
    pad(S,cs,L,u,0,'violas',52,.1);bass(S,cs,L,u,0,'celli',38,.16);pad(S,cs[8:16],L,u,8,'violins',62,.05);return S.out('light',3.8,4300,u*3)
def shop():
    """お店 梟の店: ヘ長調、少しとぼけた4拍子。ファゴットとクラリネット"""
    L=4;u=60/108;A='F Dm Gm C F Dm Bb C'.split();B='Bb F Gm Dm Bb F C C'.split();cs=A+B+A
    a='C5:.5 A4:.5 F4:.5 A4:.5 C5:1 F5:1|D5:.5 F5:.5 D5:.5 C5:.5 A4:1 D4:1|Bb4:.5 G4:.5 D5:.5 Bb4:.5 G4:1 Bb4:1|C5:1 E5:.5 D5:.5 C5:2|F5:.5 C5:.5 A4:.5 C5:.5 F5:1 A5:1|F5:.5 D5:.5 A4:.5 D5:.5 F5:1 D5:1|Bb4:.5 D5:.5 F5:.5 D5:.5 Bb4:1 D5:1|C5:1 G4:1 C5:1 r:1'
    b='D5:1.5 F5:.5 Bb5:1 F5:1|C5:1.5 A4:.5 F5:2|G5:1 D5:1 Bb4:1 G4:1|A4:1 D5:1 F5:2|Bb5:1 A5:.5 G5:.5 F5:1 D5:1|C5:1 F5:1 A5:2|G5:1 E5:1 C5:1 E5:1|C5:2 r:2'
    chk('a',a,A,L,(0,2));chk('b',b,B,L,(0,2));S=Song(24*L*u);LENP['shop']=24*L*u
    line(S,'bassoon',a,L,u,0,.5,-.1,.3,-1,.02);mel(S,'marimba',a,L,u,v=.2,pan=.3,rev=.35);line(S,'clarinet',b,L,u,8,.5,.15,.35,0,.03,4);mel(S,'violins',b,L,u,at=8,v=.14,pan=-.3,rev=.5,oc=0)
    line(S,'clarinet',a,L,u,16,.46,.15,.35,0,.02,5);line(S,'bassoon',a,L,u,16,.36,-.2,.3,-1,.02);mel(S,'violinsPizz',a,L,u,at=16,v=.3,pan=-.3,rev=.35)
    for i,c in enumerate(cs):
        T=i*L*u;t=tones(c,57);lo=near(ch(c)[0],38);S.add(T,note('celliPizz',lo,.35,.55),0,.22);S.add(T+2*u,note('celliPizz',lo+7 if lo<46 else lo-5,.35,.45),0,.22)
        for k in(1,3):
            for n in t:S.add(T+k*u,note('violinsPizz',n,.18,.2),.3,.3)
        if i>=8:wb(S,T+1.5*u,.08,'hit',.4);wb(S,T+3*u,.1,'claves',.4)
        if i%4==0:tri(S,T,.09)
        if i%4==3:[S.add(T+(3+k*.25)*u,note('harp',n+12,.5,.2),.1,.5) for k,n in enumerate(t)]
    pad(S,cs[8:16],L,u,8,'violas',52,.07);return S.out('shop',1.5,5000)
if __name__=='__main__':
    for k in sys.argv[1:]:globals()[k]();print(k,LENP[k])
