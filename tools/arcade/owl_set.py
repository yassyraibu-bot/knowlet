"""梟ノ刻の音。sfx-skill（MIT、コミット acad15e = 0.5.3）の部品で組む。録音は使わず、すべて合成。
SFX=<sfx-skill>/skills/sound-effects/scripts python owl_set.py 出力.sfx.json
かわいらしくしないための決まり: 澄んだ高い音を裸で出さない、長三和音を使わない、上がったまま終わらせず必ず一撃で落とす、
重さは音程のない打撃と地鳴りで出す、金属は不協和な響きを短く止める。"""
import os,sys
sys.path.insert(0,os.environ['SFX'])
from sfxkit import *
hz=lambda n:round(440*2**((n-69)/12),2)
IRON=[1,1.31,1.73,2.09,2.61,3.17,3.71,4.43,5.27,6.13,7.31,8.69,10.7,13.1,17.3,23.9]; PLATE=[1,1.19,1.47,1.83,2.23,2.51,3.07,3.67,4.09,4.91,5.83,7.07,8.3,10.1,12.7,15.9]
def dr(l,d,**k): l['drive']=d; l.update(k); return l
def two(f,p=.75): return [dict(f(0),pan=-p),dict(f(1),pan=p)]
def metal(t,z=1,f=92,td=55,g=0,ln=1.3): return two(lambda i:dr(modal(t,ln,f*(1.5+.12*i),td*z*1.1,hardness=1,detune=45,ratios=IRON if i else PLATE,gain=g+6+8*(z-1)),.3,filter=hp(260),env=[[0,1,'db'],[ln*.35,.28,'db'],[ln,0]]),.6)
def fire(t,z=1,g=0): return two(lambda i:dr(noise(t+.002*i,.9*z,'pink',decay(.9*z,.003),lp([[0,4200],[.12,1500],[.9*z,240]]),gain=g+7),.7))+[noise(t+.05,.8*z,'white',[[0,0],[.02,.5,'db'],[.8*z,0]],bp([[0,2600],[.8*z,900]],2),g-9)]
def quake(t,ln,g=0): return [dr(noise(t,ln,'brown',[[0,0],[.02,1,'db'],[ln*.3,.32,'db'],[ln*.7,.08,'db'],[ln,0]],lp(170),g-3,spread=.7),.6,tremolo={'rate_hz':11,'depth':.55})]
def hit(t,z,k,m=1):
    """型 k: A 鉄 B 炎 C 地鳴り。z 大きさ"""
    g=9*(z-1)+(3 if m else 0); L=[dr(thump(t,150,46 if k!='C' else 38,.42*z,gain=g-1),.55),dr(noise(t,.17*z,'pink',decay(.17*z,.001),lp([[0,5200],[.03,1300],[.17*z,300]]),g+9),.8),crack(t,g+1,3200,.007)]
    if m: L+=metal(t,z,g=g+{'A':0,'B':-9,'C':-10}[k])+(fire(t,z,g+{'A':-10,'B':0,'C':-7}[k]))+quake(t,1.1*z,g+{'A':-9,'B':-5,'C':0}[k])
    return L
def horn(t,ln,ns,g=0,op=2600,rough=37,rd=.4,a=.012,fall=1.0):
    e=[[0,0],[a,1,'db'],[ln*.25,.6,'db'],[ln*.6,.25,'db'],[ln,0]]; return [dr(dict(tone(t,ln,[[0,hz(n)*c],[ln*.5,hz(n)*c],[ln,hz(n-fall)*c]],'saw',e,g+1-3*(i>0),lp([[0,op*.5],[.05,op],[ln*.5,op*.45],[ln,240]],.9)),pan=(-1)**(i+j)*.55),.85,tremolo={'rate_hz':rough+j,'depth':rd}) for i,n in enumerate(ns) for j,c in enumerate((.994,1.007))]
def scream(t,ln,f0,f1,g=0,hold=.3,rough=66,pan=.7):
    """ギュイーン。FMと歪みで濁らせ、荒く震わせて突き抜ける。最後は少し落ちる"""
    u=ln*(1-hold); e=[[0,0],[.02,.5],[u,1],[ln,0]]; p=lambda c:[[0,f0*c],[u,f1*c],[ln,f1*c*.84]]
    g+=2.5; return [dr(dict(fm(t,ln,p(c),r,[[0,5.5],[u,2.2],[ln,3.5]],e,g-4,lp([[0,1800],[u,4600],[ln,1500]],1.1)),pan=q),.95,tremolo={'rate_hz':rough+7*q,'depth':.65}) for c,r,q in((.25,1.41,-pan),(.253,.707,pan))]+[dr(dict(tone(t,ln,p(.5),'saw',e,g-7,lp([[0,1500],[u,3800],[ln,1200]])),pan=0),.9,tremolo={'rate_hz':rough*.5,'depth':.5}),noise(t,ln,'white',e,bp(p(1),3),g-1)]
def kyui(t,n,gap,g=0,f=620):
    """キュイキュイ。上がって落ちる荒い電子音の連なり"""
    L=[]; g+=2
    for i in range(n):
        q=t+i*gap; F=f*(1+.05*i); L+=[dr(dict(fm(q,gap*1.05,[[0,F*.55],[gap*.5,F*1.6],[gap*1.05,F*.7]],1.73,[[0,3],[gap*.5,1.6],[gap*1.05,4]],[[0,0],[.006,1],[gap*.8,.8],[gap*1.05,0]],g-3+i*.3,lp(3900)),pan=.6*(-1)**i),.95,tremolo={'rate_hz':83,'depth':.5}),thump(q,120,55,gap*.9,g-3)]
    return L
def blade(t,ln,g=0): return two(lambda i:noise(t+.004*i,ln,'white',[[0,0],[ln*.22,1,'db'],[ln,0]],bp([[0,2200],[ln*.22,6800],[ln,1100-200*i]],2.4),g+11),.8)+[dr(modal(t+ln*.2,ln*1.6,1130,260,hardness=1,detune=60,ratios=PLATE,gain=g-14),.9,tremolo={'rate_hz':73,'depth':.6})]
def suck(t,ln,g=0): return two(lambda i:noise(t,ln,'pink',swell(ln,.97),lp([[0,240],[ln,4200+500*i]]),g+7))+[dr(dict(tone(t,ln,[[0,hz(n)],[ln,hz(n+5)]],'saw',swell(ln,.97),g-8,lp([[0,300],[ln,2200]])),pan=p),.8,tremolo={'rate_hz':41,'depth':.6}) for n,p in((26,-.5),(27,.5),(38,0))]
def monks(t,ln,ns,g=0): return [dict(tone(t,ln,hz(n)*c,'saw',[[0,0,'cos'],[ln*.12,1,'db'],[ln*.5,.4,'db'],[ln,0]],g+q-2*i,bp(b,3),vibrato={'rate_hz':4.4+i*.3,'depth_cents':16}),pan=(-1)**i*p) for i,n in enumerate(ns) for c,b,q,p in((.996,360,8,.6),(1.005,720,5,-.6))]
HALL=lambda mix,dec=2.2,size=2.2,**k:dict({'eq':{'low_cut_hz':32,'high_shelf':{'hz':5500,'gain_db':-5}},'saturation':{'drive':.45,'mix':.6},'compressor':{'threshold_db':-8,'ratio':2.2,'attack_ms':18,'release_ms':90},'room':{'size':size,'decay':dec,'mix':mix}},**k)
LOW={'A':[26,33,38],'B':[26,32,38],'C':[21,26,33]}; EG={'A':0,'B':-3,'C':-6}
S=[]; add=lambda i,n,l,c,t=0,**k:S.append(sound(i,'impact',n,l,chain=c,trim_db=t,variants=1,**k))
for k in 'ABC':
    K=k.lower(); e=EG[k]
    L=hit(0,.85,k)+blade(0,.3,-3)+scream(.07,.90,300,3500,-2+e,.06)+suck(.09,.86,-2)+hit(.95,1.2,k)+horn(.95,.9,LOW[k],-3)+kyui(1.38,7,.128,-3+e)+suck(1.55,.73,-3)
    for i in range(7): L+=hit(1.38+i*.128,.55+.05*i,k,0)+metal(1.38+i*.128,.5,120+i*9,16,-7,.3)
    L+=hit(2.4,1.5,k)+hit(2.455,1.0,'B')+horn(2.4,2.5,LOW[k]+[39],-1,3200,31,.35,.01,1.5)+scream(2.42,1.1,900,2900,-8+e,.75,59)+monks(2.45,2.6,[38,45,50],-3)+quake(2.4,2.6,1)
    add(f'zone_{K}','追加8ゲーム確定。一撃、突き抜ける上昇、連打、一瞬のため、最大の一撃と長い余韻',L,HALL(.2,3.0,2.8),2,peak_at=2.41)
    add(f'cut_{K}','カットイン。刃と一撃',blade(0,.36,0)+hit(.045,1.0,k)+scream(.05,.55,500,2700,-3+e,.35)+horn(.045,.7,[26,32],-6),HALL(.14,1.5,1.8),0)
    L=[]
    for i in range(5): L+=hit(i*.042,.42+.07*i,k,0)+metal(i*.042,.5,130+i*14,14,-5,.25)
    L+=hit(.21,1.35,k)+blade(.19,.4,-2)+scream(.22,.75,500,4000,-1+e,.42)+horn(.21,1.15,LOW[k],-2,2800)+metal(.6,1,74,90,-6,1.6)+quake(.21,1.3,-2)
    add(f'seven_{K}','7揃い。高速の連打から斬り裂く一撃',L,HALL(.16,1.9,2.2),1,peak_at=.215)
    L=[]
    for i in range(8): L+=hit(i*.04,.4+.05*i,k,0)+metal(i*.04,.5,120+i*11,14,-6,.25)
    L+=hit(.32,1.3,k)+horn(.32,.95,LOW[k],-3)
    for i in range(3): L+=scream(.42+i*.22,.52,360+i*140,2500+i*600,-4+e,.25,66,.9)
    for i in range(6): L+=horn(.62+i*.15,.16,[45+(i%2),51+(i%2)],-5,3600,58,.6,.004,0)+hit(.62+i*.15,.55,k,0)
    L+=suck(.95,.6,-3)+hit(1.56,1.5,k)+blade(1.54,.4,-4)+horn(1.56,1.9,LOW[k]+[39],-1,3200,32)+monks(1.6,2.0,[38,44,50],-4)+quake(1.56,1.9,0)
    add(f'prem_{K}','特別な7揃い。連打、荒い警報、二度目の大きな一撃',L,HALL(.18,2.6,2.6),2,peak_at=1.57)
D=HALL(.10,.9,1.2)
add('lever','鉄のレバー',metal(0,.5,160,9,-6,.2)+[thump(.07,120,48,.14,-1),noise(.07,.05,'pink',decay(.05),lp(1800),6)]+metal(.07,.6,96,14,-4,.4),D,-7)
add('stop','停止ボタン',[thump(0,130,52,.12,-2),crack(0,0,2600),noise(0,.05,'pink',decay(.05),lp(1500),7)]+metal(0,.5,118,10,-5,.3),D,-8)
add('navi','合図。鉄の枠を低く2回',[x for i in(0,1) for x in metal(i*.11,.5,104,20,-5,.4)+[thump(i*.11,90,50,.12,-6)]],D,-10)
add('bell','そろった音。重い鎖のように3つ',[x for i in range(3) for x in metal(i*.085,.7,138-i*14,34,-4+i,.8)+[thump(i*.085,110,50,.14,-5)]],HALL(.16,1.3,1.6),-7)
add('beat','鼓動',[dr(thump(0,82,38,.22,0),.7),dr(thump(.23,72,34,.24,-4),.7),noise(0,.05,'brown',decay(.05),lp(500),6)],D,-8)
add('miss','崩れ落ちる',hit(0,1.1,'C')+[dr(dict(tone(.03,1.3,[[0,82*c],[1.3,34*c]],'saw',decay(1.3,.01),-4,lp([[0,1100],[1.3,160]])),pan=p),.8,tremolo={'rate_hz':23,'depth':.5}) for c,p in((1,-.5),(1.06,.5))],HALL(.18,1.8,2.2),-3)
r=suck(0,.85,0)+scream(.1,.75,150,900,-7,.03,48); x,g=0,.19
while x<.8: r+=[thump(x,110,48,.14,-6+7*x),noise(x,.05,'pink',decay(.05),lp(1200),-2+6*x)]; x+=g; g*=.82
add('rise','3つ目のリールのため',r,HALL(.05,.6,1.0),-4)
add('roar','目が燃える',hit(0,1.4,'C')+hit(.11,1,'B')+horn(0,2.2,[21,26,33,39],-1,2600,29)+quake(0,2,0),HALL(.2,2.6,2.6),0)
add('slam','題字の一撃',hit(0,1.05,'A')+quake(0,1,-4),HALL(.18,1.8,2.2),-3)
add('kin','金眼ノ試練',hit(.38,1.2,'A')+monks(.42,2.3,[33,38,39],0)+horn(.38,2.0,[21,33],-7,900,27,.5,.2),HALL(.24,2.8,2.8),-3)
L=hit(0,1.2,'C')+monks(.2,4.4,[26,33,38,41],0)+horn(.1,4,[21,28],-9,600,23,.3,.8)
for t,f in((1.0,88),(2.3,78),(3.6,66)): L+=metal(t,1,f,150,-6,2.2)+[thump(t,95,40,.35,-4)]
add('end','終わり。低い鉄を3度',L,HALL(.26,3.0,3.0),-3)
for n in(0,1): add(f'lock{n}','7が止まる',hit(0,.8+.18*n,'A')+scream(.02,.3,260+90*n,1200+350*n,-10,.4)+horn(.0,.4,[26+n,33+n],-8,2000),HALL(.14,1.2,1.8),-4+n)
def music(lv):
    q=.34 if lv==1 else .46; bars=2 if lv==1 else 4; T=bars*8*q; L=[noise(0,T,'brown',1,lp(110),-15,spread=.8),tone(0,T,hz(21),'saw',.5,-19,lp(300)),tone(0,T,hz(21)*1.008,'saw',.5,-20,lp(260 if lv!=2 else 600),tremolo={'rate_hz':6 if lv==1 else 3,'depth':.6})]
    for i in range(bars):
        o=i*8*q
        for j,p in enumerate(range(8) if lv==1 else ([0,2.5,3,4,6.5] if lv==0 else [0,1.5,2.5,3,4,5.5,6.5,7])): a=0 if j%4==0 else -6; L+=[dr(thump(o+p*q,105,44,.3,a-2),.6),noise(o+p*q,.09,'pink',decay(.09),lp(900),a)]
        L+=metal(o+(6*q if lv==1 else 4*q),.8,86 if i%2 else 74,60,-13,1.4)
        if lv!=1:
            for p,n in zip((1,4,6),[[38,39,36],[33,34,32],[38,41,39],[31,32,33]][i]): L+=[dict(l,filter=lp(1100 if lv==2 else 750)) for l in horn(o+p*q,q*2.3,[n]+([n+12] if lv==2 else []),-13,900,6,.2,.1,0)]
    S.append(sound(f'bgm{lv}','ambience','繰り返しの曲',L,chain=HALL(.14,1.8,2.2),use='loop',loop={'seconds':round(T,4)},trim_db=-9,variants=1))
for i in(0,1,2): music(i)
P=os.environ.get('PART'); S=[s for i,s in enumerate(S) if not P or i%4==int(P)]; O=os.environ.get('ONLY'); S=[s for s in S if not O or s['id'] in O.split(',')]
save(sys.argv[1],'梟ノ刻',S,variants=1,channels=2,level={'mode':'match','ceiling_dbtp':-1,'limit_db':6,'target_lufs':-13})
