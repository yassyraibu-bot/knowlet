# BGM を作る。楽器の音は VSCO-2-CE (CC0) を編集した tiny-orchestra 0.2.0 と、VCSL (CC0) の zither
import json,subprocess,re,numpy as np
SR=44100
T='/tmp/np/tiny-orchestra_0.2.0/x/package/samples/'
Z='/tmp/np/_kition_resource-instruments-zither_1.0.0/x/package/instruments/zither/'
def dec(f,ch=1):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(b,'f4').astype(float);return x if ch==1 else x.reshape(-1,ch)
M=json.load(open(T+'manifest.json'))['instruments'];_c={}
def wav(f):
    if f not in _c:_c[f]=dec(T+f)
    return _c[f]
_z=json.load(open(Z+'zither.json'));_zw=None
def zone(n,v):
    global _zw
    if _zw is None:_zw=dec(Z+'zither.opus')*1.0
    q=min(_z['zones'],key=lambda z:(abs(z['root']-n),abs(z['velocity']-v)));k=SR/48000
    return _zw[int(q['start']*k):int(q['end']*k)]*q['gain'],q['root']
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(s):
    m=re.match(r'([A-G])([#b]?)(\d)$',s);return N[m[1]]+{'#':1,'b':-1,'':0}[m[2]]+12*(int(m[3])+1)
def note(ins,n,d,v=.7,var=None,rate=1):
    """1音。d は秒。戻り値はモノラル"""
    if ins=='zither':
        x,r=zone(n,v);rt=2**((n-r)/12);m=None;off=0;tail=1.2;sus=False
    else:
        I=M[ins];S=I['samples'];sus=I['sustain'];tail=I['release']
        if I['pitched']:s=min(S,key=lambda q:(abs(q['midi']-n),abs(q['vel']-v)));rt=2**((n-s['midi']-s.get('tune',0)/100)/12)
        else:
            c=[q for q in S if q.get('variant')==(var or I.get('defaultVariant'))];s=c[int(v*997)%len(c)];rt=rate
        x=wav(s['file'])*I['gain']*s.get('gain',1);m=s;off=s.get('offset',0)*SR
        if not sus and not I.get('damp'):tail=2.8
    n_=int((d+tail)*SR);p=off+np.arange(n_)*rt
    if sus and 'loopEnd' in m:
        a,b=m['loopStart']*SR,m['loopEnd']*SR;p=np.where(p>=b,a+(p-a)%(b-a),p)
    y=np.interp(p,np.arange(len(x)),x,right=0.)
    e=np.ones(n_)
    if sus:
        a=int(.05*SR if ins in('flute','oboe') else .12*SR);e[:a]=np.linspace(0,1,a)**.7
        r=int(d*SR);e[r:]=np.cos(np.linspace(0,np.pi/2,n_-r))**2;t=np.arange(n_)/SR
        e*=1+.10*np.sin(np.pi*np.minimum(t/max(d,.3),1))      # ふくらみ
    else:
        r=int(d*SR);k=np.arange(n_-r)/SR;e[r:]=np.exp(-k/(tail*.32));e[-400:]*=np.linspace(1,0,400)
        k=2.5+v*9;                                              # 弱い音はやわらかく
    return y*e*v
def lp(x,fc,axis=0):
    X=np.fft.rfft(x,axis=axis);f=np.fft.rfftfreq(x.shape[axis],1/SR);H=1/(1+(f/fc)**2);return np.fft.irfft(X*(H[:,None] if x.ndim==2 else H),x.shape[axis],axis=axis)
class Song:
    def __init__(s,sec):s.n=int(round(sec*SR));s.dry=np.zeros((s.n,2));s.wet=np.zeros((s.n,2));s.rng=np.random.default_rng(7)
    def add(s,t,y,pan=0,rev=.3,hum=.007):
        t+=s.rng.normal(0,hum) if hum else 0
        i=(int(t*SR)+np.arange(len(y)))%s.n;a=(pan+1)*np.pi/4;st=np.stack([y*np.cos(a),y*np.sin(a)],1)
        np.add.at(s.dry,i,st) if len(y)>s.n else s.dry.__setitem__(i,s.dry[i]+st);s.wet[i]+=st*rev
    def out(s,name,decay=2.6,bright=5200,echo=0):
        rng=np.random.default_rng(3);L=int(decay*1.6*SR);t=np.arange(L)/SR
        ir=rng.normal(0,1,(L,2))*np.exp(-6.9*t/decay)[:,None];ir=lp(ir,bright*.8);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
        w=s.wet
        if echo:
            e=np.zeros_like(w)
            for k in range(1,5):e+=np.roll(w,int(k*echo*SR),0)[:, ::(-1 if k%2 else 1)]*.5**k
            w=w+e*.8
        R=np.fft.irfft(np.fft.rfft(w,axis=0)*np.fft.rfft(np.resize(np.vstack([ir,np.zeros((max(0,s.n-L),2))]),(s.n,2)),axis=0),s.n,axis=0)
        x=s.dry+R*1.5;X=np.fft.rfft(x,axis=0);f=np.fft.rfftfreq(s.n,1/SR);X*=(f**2/(f**2+45**2)/(1+(f/11000)**4))[:,None];x=np.fft.irfft(X,s.n,axis=0)
        save(name,x,-20);return x
def lufs(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.inf]+) dBFS',r)[-1])
def wr(f,x):
    import soundfile as sf;sf.write(f,x,SR,subtype='FLOAT')
PRE=int(.3*SR)
def save(name,x,target,loop=True):
    if loop:x=np.vstack([x[-PRE:],x,x[:PRE]])
    x=x/abs(x).max()*.5;wr('out/t_'+name+'.wav',x);l,_=lufs('out/t_'+name+'.wav');x=x*10**((target-l)/20)
    a=abs(x);x=np.where(a>.6,np.sign(x)*(.6+.32*np.tanh((a-.6)/.32)),x);wr('out/'+name+'.wav',x)
    subprocess.run(['ffmpeg','-v','error','-y','-i','out/'+name+'.wav','-c:a','libmp3lame','-b:a','96k','-map_metadata','-1','out/'+name+'.mp3'],check=True)
    print(name,'%.2fs'%((len(x)-(2*PRE if loop else 0))/SR),lufs('out/'+name+'.mp3'))
