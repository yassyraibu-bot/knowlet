"""冒険者ギルドの戦闘曲3曲。新しく作曲。音は VSCO 2 CE (CC0) を編集した tiny-orchestra 0.2.0"""
import sys;sys.path.insert(0,'/tmp/w')
from songs import *
import eng
def st(ins,n,d,v,a=.014,skip=.07,rel=.09):
    """弓や息を短く当てた音。弦の音の立ち上がりを飛ばして、刻みをはっきりさせる"""
    I=M[ins];s=min(I['samples'],key=lambda q:(abs(q['midi']-n),abs(q['vel']-v)));rt=2**((n-s['midi']-s.get('tune',0)/100)/12)
    x=wav(s['file'])*I['gain']*s.get('gain',1);k=int((d+rel)*SR);p=(s.get('offset',0)+skip)*SR+np.arange(k)*rt
    if 'loopEnd' in s:
        A,B=s['loopStart']*SR,s['loopEnd']*SR;p=np.where(p>=B,A+(p-A)%(B-A),p)
    y=np.interp(p,np.arange(len(x)),x,right=0.);e=np.ones(k);q=int(a*SR);e[:q]=np.linspace(0,1,q);r=int(d*SR);e[r:]*=np.cos(np.linspace(0,np.pi/2,k-r))**2
    e*=.62+.38*np.exp(-np.arange(k)/SR/.11);return y*e*v*1.25
def line(S,ins,s,L,u,at=0,v=.5,pan=0,rev=.4,oc=0,a=.03,cut=0):
    ev,_=bars(s,L)
    for i,(t,p,d) in enumerate(ev):
        n=midi(p)+12*oc;tt=(at*L+t)*u;acc=1.12 if t%(L/2)==0 else .96
        if cut and i%cut==0 and d*u>.2:S.add(tt,st(ins,n+2 if n%12 in(2,4,7,9) else n+1,.04,v*.5),pan,rev,0);tt+=.05
        S.add(tt,st(ins,n,max(.09,d*u*.94),v*1.25*acc*S.rng.uniform(.95,1.04),a,.05,.12),pan,rev,.004)
def drum(S,t,v,var='hit'):S.add(t,note('bassdrum',0,.5,v,var),0,.3,.002)
def sn(S,t,v):S.add(t,note('snare',0,.12,v),.1,.3,.003)
def tim(S,t,n,v):S.add(t,note('timpani',near(n,41),.5,v),.12,.4,.002)
def cym(S,t,v,var='crash'):S.add(t,note('cymbal',0,2.2,v,var),.25,.5,0)

def saidan():
    """A 祭壇の決戦: ニ短調、速い4拍子。低い弦の刻みと金管"""
    u=60/152;L=4;S=Song(48*L*u)
    A='Dm Dm Bb C Dm Bb Gm A'.split();B='F C Dm Bb F C Gm A'.split();C_='Dm Dm Bb Bb Gm Gm A A'.split();cs=A+A+B+C_+B+A
    a='D5:1.5 A4:.5 D5:1 E5:1|F5:1.5 E5:.5 D5:2|Bb4:1.5 D5:.5 F5:1 D5:1|E5:1.5 D5:.5 C5:2|D5:1.5 E5:.5 F5:1 A5:1|F5:1.5 E5:.5 D5:1 Bb4:1|Bb4:1 D5:1 G5:1 F5:1|E5:2 C#5:2'
    b='A5:2 F5:1 C6:1|G5:1.5 F5:.5 E5:1 G5:1|F5:1 A5:1 D6:1.5 C6:.5|Bb5:2 F5:1 D5:1|A5:1.5 Bb5:.5 C6:1 A5:1|G5:1.5 A5:.5 G5:1 E5:1|D5:1 G5:1 Bb5:1 D6:1|C#6:2 A5:1 E5:1'
    c='D4:3 F4:1|A4:2 G4:1 F4:1|Bb3:3 D4:1|F4:2 E4:1 D4:1|G4:3 A4:1|Bb4:2 A4:1 G4:1|A4:3 G4:1|E4:2 C#4:2'
    for at,x in((0,0),(8,1),(40,1)):
        line(S,'horn',a,L,u,at,.5,-.25,.5,0);line(S,'trombone',a,L,u,at,.4,.25,.45,-1)
        if x:line(S,'trumpet',a,L,u,at,.34,.15,.5,0);line(S,'violins',a,L,u,at,.34,-.35,.5,1)
    for at in(16,32):
        line(S,'violins',b,L,u,at,.62,-.3,.55);line(S,'violas',b,L,u,at,.4,.2,.5,-1);line(S,'horn',b,L,u,at,.34,-.1,.6,-1)
        if at==32:line(S,'flute',b,L,u,at,.3,.35,.5,0)
    line(S,'trombone',c,L,u,24,.5,.2,.5,-1);line(S,'bassoon',c,L,u,24,.45,-.2,.4,0);line(S,'horn',c,L,u,24,.36,-.1,.5,0)
    for i,c0 in enumerate(cs):
        T=i*L*u;r,q,_=ch(c0);lo=near(r,38);f=lo+7;sec=i//8;t=tones(c0,55)
        for k,n in enumerate([lo,lo,lo+12,lo,f,lo,lo+12,f]):S.add(T+k*.5*u,st('celli',n,.36*u,.62 if k%4==0 else .46),-.1,.22,.003)
        for k in(0,1.5,3):S.add(T+k*u,st('basses',near(r,28),.55*u,.6),.05,.2,.003)
        for k in(0,1.5,3):
            for j,n in enumerate(t):S.add(T+k*u,st('violas',n,.4*u,.26),.3+j*.1,.35,.003)
        if sec in(1,3,5):  # 高い弦の速い分散和音
            g=[t[0]+12,t[1]+12,t[2]+12,t[1]+12]
            for k in range(16):S.add(T+k*.25*u,st('violins',g[k%4]+(0 if k<8 else 0),.19*u,(.3 if sec==3 else .17)*(1.2 if k%4==0 else .9)),-.45,.35,.002)
        for k,v in((0,.8),(1.5,.5),(3,.6)) if sec!=3 else((0,.85),(3.5,.5)):drum(S,T+k*u,v)
        tim(S,T,r,.6);tim(S,T+3*u,r+7 if i%2 else r,.4)
        for k,v in((1,.34),(3,.38),(2.5,.14),(3.5,.17),(3.75,.14)) if sec!=3 else((k*.5,.1+.03*k*(i%8>5)) for k in range(8)):sn(S,T+k*u,v)
        if i%8==0:cym(S,T,.4 if sec else .32)
        if i%8==7:
            for k in range(8):tim(S,T+(2+k*.25)*u,r,.2+.05*k)
    return S.out('saidan',1.5,5600)
def oikaze():
    """B 追い風の剣: ホ短調系、とても速い8分の6。フィドルと太鼓のケルト風"""
    L=6;u=.8/6;S=Song(64*L*u)
    A='Em Em D D Em Em Bm Em'.split();B='G D Em Bm C D Bm Em'.split();C_='Em C D Em Em C Bm Bm'.split();cs=A+A+B+B+C_+C_+A+B
    a='E5:1 F#5:1 G5:1 B5:2 A5:1|G5:1 F#5:1 E5:1 B4:3|D5:1 E5:1 F#5:1 A5:2 F#5:1|D5:1 F#5:1 E5:1 D5:1 B4:1 A4:1|E5:1 F#5:1 G5:1 B5:2 G5:1|E6:1 B5:1 A5:1 G5:2 E5:1|F#5:1 D5:1 B4:1 F#5:1 G5:1 F#5:1|E5:3 E5:2 D5:1'
    b='B5:2 D6:1 B5:1 A5:1 G5:1|A5:2 F#5:1 D5:3|G5:2 B5:1 E6:2 D6:1|B5:3 F#5:3|G5:1 A5:1 B5:1 C6:2 B5:1|A5:1 B5:1 C6:1 D6:3|B5:2 A5:1 F#5:2 D5:1|E5:3 E5:3'
    c='E4:4 B4:2|C5:4 G4:2|D5:3 A4:3|B4:6|E5:4 D5:2|C5:3 G4:3|D5:3 B4:3|F#4:6'
    for at,s,x in((0,a,0),(8,a,1),(16,b,0),(24,b,1),(48,a,1),(56,b,1)):
        line(S,'violins',s,L,u,at,.86 if not x else .66,-.25,.32,0,.012,4)
        if x:line(S,'flute',s,L,u,at,.42,.3,.35,0,.02,3);line(S,'horn','|'.join('%s%d:6'%(n,4) for n in [c0[0]+('#' if '#' in c0 else '') for c0 in cs[at:at+8]]),L,u,at,.24,.1,.5)
    for at in(32,40):
        line(S,'horn',c,L,u,at,.52,-.2,.5);line(S,'trombone',c,L,u,at,.42,.25,.5,-1)
        if at==40:line(S,'violins',c,L,u,at,.46,-.3,.5,1);line(S,'trumpet',c,L,u,at,.26,.2,.5)
    for i,c0 in enumerate(cs):
        T=i*L*u;r,q,_=ch(c0);lo=near(r,38);t=tones(c0,55);sec=i//8
        for k,n in enumerate([lo,lo+7,lo+12,lo,lo+7,lo+12]):S.add(T+k*u,st('celli',n,.8*u,.5 if k%3==0 else .3),-.05,.2,.003)
        for k in(0,3):S.add(T+k*u,st('basses',near(r,28),1.6*u,.5),0,.2,.003)
        for k in(2,5):
            for j,n in enumerate(t):S.add(T+k*u,note('violinsPizz',n if n>54 else n+12,.2,.24),.4-j*.1,.3,.004)
        for k,n in enumerate([t[0],t[1],t[2],t[0]+12,t[2],t[1]]):S.add(T+k*u,note('harp',n,.5,.2),.35,.35,.004)
        for k,v,h in((0,.85,0),(1,.2,1),(2,.42,1),(3,.62,0),(4,.24,1),(5,.46,1)):bod(S,T+k*u,v*.8,h)
        if sec in(1,3,4,5,7):drum(S,T,.55)
        if sec in(4,5):tim(S,T,r,.55);tim(S,T+4*u,r,.35);[sn(S,T+k*u,v) for k,v in((0,.2),(2,.14),(3,.26),(4,.12),(5,.18))]
        if i%8==0 and sec:cym(S,T,.3)
    return S.out('oikaze',1.4,5600)
def ashioto():
    """C 巨人の足音: ハ短調、重く遅い4拍子。太鼓と低い金管"""
    u=.6;L=4;S=Song(32*L*u)
    A='Cm Cm Ab G'.split()*2;B='Cm Ab Fm G Cm Ab Fm G'.split();C_='Eb Bb Cm G Ab Eb Fm G'.split();cs=A+B+C_+B
    r1='C3:1.5 C3:.5 Eb3:1 D3:1|C3:1.5 G2:.5 C3:2|Ab2:1.5 C3:.5 Eb3:1 C3:1|B2:1.5 D3:.5 G2:2';rf=r1+'|'+r1
    b='G4:2 C5:1.5 D5:.5|Eb5:3 D5:.5 C5:.5|Ab4:2 C5:1 F5:1|D5:4|G5:2 Eb5:1 C5:1|C5:1.5 Eb5:.5 Ab5:2|F5:1.5 Eb5:.5 C5:1 Ab4:1|B4:4'
    c='G5:3 F5:.5 Eb5:.5|D5:2 F5:2|Eb5:3 D5:.5 C5:.5|B4:2 D5:2|C5:2 Eb5:2|G5:3 Bb5:1|Ab5:2 F5:1 C5:1|D5:2 G5:1 B5:1'
    for at in(0,):line(S,'trombone',rf,L,u,at,.62,.15,.5);line(S,'tuba',rf,L,u,at,.5,-.1,.4);line(S,'celli',rf,L,u,at,.5,-.3,.4)
    for at in(8,24):
        line(S,'horn',b,L,u,at,.56,-.2,.6)
        if at==24:line(S,'trumpet',b,L,u,at,.36,.2,.6);line(S,'violins',b,L,u,at,.5,-.35,.6,1)
        line(S,'bassoon',b,L,u,at,.3,.3,.5,-1)
    line(S,'violins',c,L,u,16,.62,-.3,.65);line(S,'violas',c,L,u,16,.42,.2,.6,-1);line(S,'horn',c,L,u,16,.3,0,.6,-1)
    for i,c0 in enumerate(cs):
        T=i*L*u;r,q,_=ch(c0);t=tones(c0,52);sec=i//8
        for k,v in((0,1),(1,.35),(2,.85),(3.5,.4)):drum(S,T+k*u,v)
        tim(S,T,r,.75);tim(S,T+2*u,r,.6)
        for k in range(8):S.add(T+k*.5*u,st('celli' if sec else 'violas',near(r,38) if sec else t[k%3],.34*u,.44 if k%2==0 else .3),-.1,.3,.003)
        if sec:
            for k in(0,2):S.add(T+k*u,st('basses',near(r,28),1.4*u,.6),0,.25,.003);S.add(T+k*u,st('tuba',near(r,34),1.3*u,.4),0,.3,.003)
            for j,n in enumerate(t):S.add(T,note('trombone',n if n<66 else n-12,L*u*.9,.15),.1*j,.5)
        for k in range(16):S.add(T+k*.25*u,st('violins',(t[2] if i%2 else t[0])+24,.2*u,.1+.06*(k%4==0)+(.04 if sec==0 else 0)),-.4,.5,.004)  # 震える高い弦
        for k,v in((1,.3),(3,.32),(3.5,.14),(3.75,.18)):sn(S,T+k*u,v*(1 if sec else .5))
        if i%8==0:cym(S,T,.4)
        if i%4==3:S.add(T+2*u,note('timpaniRoll',near(r,41),2*u,.35),.1,.4,0)
    return S.out('ashioto',2.3,5000)
LEN=dict(saidan=48*4*60/152,oikaze=51.2,ashioto=76.8)
if __name__=='__main__':globals()[sys.argv[1]]()
