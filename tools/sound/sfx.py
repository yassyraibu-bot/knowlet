import sys;sys.path.insert(0,'/tmp/w')
from eng import *;import os
G='/tmp/np/game-sound-effects_0.2.6/x/package/public/sounds/'
K=lambda f,g=1,rate=1:(lambda x:np.interp(np.arange(0,len(x),rate),np.arange(len(x)),x)*g)(dec(G+f+'.mp3'))
def mix(*p,rev=.25,dec_=1.1,cut=None):
    n=max(int(t*SR)+len(y) for t,y,_ in p)+int(SR*dec_);d=np.zeros((n,2))
    for t,y,pan in p:
        i=int(t*SR);a=(pan+1)*np.pi/4;d[i:i+len(y)]+=np.stack([y*np.cos(a),y*np.sin(a)],1)
    if rev:
        rng=np.random.default_rng(3);L=int(dec_*SR);ir=rng.normal(0,1,(L,2))*np.exp(-6.9*np.arange(L)/SR/dec_)[:,None];ir=lp(ir,4500);ir/=np.sqrt((ir**2).sum(0))
        m=n+L;d=d+np.fft.irfft(np.fft.rfft(d,m,axis=0)*np.fft.rfft(ir,m,axis=0),m,axis=0)[:n]*rev
    return d[:int(cut*SR)] if cut else d
H=lambda p,d=.5,v=.6:note('harp',midi(p),d,v)
P=lambda p,v=.6:note('violinsPizz',midi(p),.3,v)
Gk=lambda p,v=.2:note('glockenspiel',midi(p),1,v)
def roll(ps,st,d=1.2,v=.6,t0=0,f=H):return [(t0+i*st,f(p,d,v*(.8+.2*i/len(ps))),-.3+.6*i/len(ps)) for i,p in enumerate(ps)]
FL=lambda p,d,v:note('flute',midi(p),d,v);VN=lambda p,d,v:note('violins',midi(p),d,v);HN=lambda p,d,v:note('horn',midi(p),d,v)
D=(lambda ps:ps)
S={
'harp':{
 'tap':mix((0,H('D5',.06,.5),0),rev=.12,cut=.5),'tab':mix((0,P('A5'),0),rev=.15,cut=.5),'select':mix((0,H('A4',.12,.6),0),(0,note('woodblock',0,.1,.12),0),rev=.15,cut=.6),
 'next':mix((0,H('A4',.2),-.1),(.07,H('D5',.3),.1),rev=.2,cut=.9),'open':mix(*roll(['D5','F#5','A5'],.05,.3),rev=.3,cut=1),'close':mix(*roll(['A5','F#5','D5'],.05,.2,.5),rev=.25,cut=.9),
 'ok':mix(*roll(['D5','F#5','A5','D6'],.065,.9,.7),(.2,Gk('D7',.16),.3),rev=.35,cut=1.8),
 'ng':mix((0,note('celliPizz',midi('C3'),.4,.6),0),(.13,note('celliPizz',midi('A2'),.6,.6),0),(0,H('E4',.3,.3),-.2),(.13,H('C4',.5,.3),.1),rev=.25,cut=1.3),
 'coin':mix((0,Gk('A6',.3),-.1),(.07,Gk('D7',.35),.15),(.07,note('triangle',0,.2,.15,'muted'),.2),rev=.2,cut=1.1),
 'goal':mix(*roll('D4 F#4 A4 B4 D5 E5 F#5 A5 B5 D6'.split(),.045,1.6,.6),(.45,FL('A5',.28,.5),.1),(.75,FL('B5',.14,.45),.1),(.9,FL('D6',1.2,.55),.1),(.45,VN('F#4',1.6,.3),-.3),(.45,VN('A4',1.6,.3),.3),(.9,Gk('D7',.15),.4),(.45,note('bassdrum',0,.5,.6,'hit',1.2),0),rev=.45,dec_=2,cut=3.4),
 'finish':mix(*roll('A3 D4 F#4 A4'.split(),.05,1,.6),(.0,HN('A4',.35,.45),-.1),(.4,HN('B4',.18,.45),-.1),(.6,HN('D5',1.5,.5),-.1),(.6,VN('F#4',1.5,.35),-.3),(.6,VN('A4',1.5,.35),.3),(.6,note('celli',midi('D3'),1.5,.4),0),*roll('D4 A4 D5 F#5 A5'.split(),.05,1.4,.5,.6),(.6,note('timpani',midi('D3'),1.2,.45),0),rev=.45,dec_=2,cut=3.6)},
'wood':{
 'tap':mix((0,K('impact-sounds/impactWood_light_000'),0),rev=0,cut=.3),'tab':mix((0,K('rpg-audio/bookFlip3'),0),rev=0,cut=.3),'select':mix((0,K('casino-audio/card-place-1'),0),(.0,K('impact-sounds/impactWood_light_003',.5),0),rev=.05,cut=.5),
 'next':mix((0,K('rpg-audio/bookFlip2'),0),rev=0,cut=.5),'open':mix((0,K('rpg-audio/bookOpen'),0),rev=.05,cut=.4),'close':mix((0,K('rpg-audio/bookClose'),0),rev=.05,cut=.4),
 'ok':mix((0,note('marimba',midi('A5'),.3,.6),-.1),(.1,note('marimba',midi('D6'),.6,.7),.1),(0,K('impact-sounds/impactWood_light_004',.25),0),rev=.2,cut=1.1),
 'ng':mix((0,K('impact-sounds/impactSoft_heavy_000'),0),(.12,K('impact-sounds/impactSoft_heavy_003',.8),0),rev=.05,cut=.8),
 'coin':mix((0,K('rpg-audio/handleCoins2'),0),rev=.05,cut=.6),
 'grow':mix((0,K('impact-sounds/impactPlank_medium_000'),-.1),(.2,K('impact-sounds/impactPlank_medium_002'),.1),(.42,K('impact-sounds/impactWood_heavy_003'),0),(.42,note('marimba',midi('D5'),.6,.3),0),rev=.1,cut=1.4),
 'goal':mix((0,K('music-jingles/jingles_PIZZI10'),0),rev=.15,cut=1.6),'finish':mix((0,K('music-jingles/jingles_PIZZI02'),0),rev=.15,cut=1.8)},
'glass':{
 'tap':mix((0,K('interface-sounds/glass_002'),0),rev=0,cut=.2),'tab':mix((0,K('interface-sounds/drop_002'),0),rev=0,cut=.3),'select':mix((0,K('interface-sounds/glass_006'),0),rev=.05,cut=.3),
 'next':mix((0,K('interface-sounds/pluck_001'),0),rev=.05,cut=.3),'open':mix((0,K('interface-sounds/maximize_008'),0),rev=.05,cut=.5),'close':mix((0,K('interface-sounds/minimize_008'),0),rev=.05,cut=.5),
 'ok':mix((0,K('interface-sounds/confirmation_001'),0),rev=.15,cut=.9),'ng':mix((0,K('interface-sounds/error_006'),0),rev=0,cut=.6),
 'coin':mix((0,K('interface-sounds/glass_001'),0),(.09,K('interface-sounds/glass_005'),0),rev=.1,cut=.6),'grow':mix((0,K('interface-sounds/maximize_006'),0),rev=.2,cut=1),
 'goal':mix((0,K('interface-sounds/confirmation_004'),0),rev=.25,cut=1.4),'finish':mix((0,K('music-jingles/jingles_STEEL10'),0),rev=.15,cut=1.7)}}
LV=dict(tap=-27,tab=-27,select=-25,next=-25,open=-26,close=-27,ok=-19,ng=-23,coin=-22,grow=-20,goal=-18,finish=-18)
os.makedirs('sfx',exist_ok=True)
for s,q in S.items():
    for k,x in q.items():
        h=np.fft.irfft(np.fft.rfft(x,axis=0)*(lambda f:(f**2/(f**2+150**2)))(np.fft.rfftfreq(len(x),1/SR))[:,None],len(x),axis=0)
        w=int(.05*SR);e=np.convolve((h**2).mean(1),np.ones(w)/w,'same').max();x=x*10**(LV[k]/20)/np.sqrt(e)
        on=max(0,np.argmax(abs(x).max(1)>.02*abs(x).max())-60);x=x[on:]
        n=min(len(x)//3,int(.25*SR));x[-n:]*=np.linspace(1,0,n)[:,None]**2;a=abs(x);x=np.where(a>.7,np.sign(x)*(.7+.25*np.tanh((a-.7)/.25)),x)
        f=f'sfx/{s}_{k}';wr(f+'.wav',x);subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-c:a','libmp3lame','-b:a','80k','-map_metadata','-1',f+'.mp3'],check=True);os.remove(f+'.wav')
        print(s,k,'%.2f'%(len(x)/SR),'pk %.2f'%abs(x).max(),end=' | ')
