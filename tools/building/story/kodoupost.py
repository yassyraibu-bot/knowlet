"""kodougu.py の仕上げ。python kodoupost.py 出力先 [名前…]。透ける絵は色だけ整えて、そのままの透け方で出す"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));exec(open(D+'/hdpost.py').read().split("if __name__")[0])
H=D+'/hd/';S=sys.argv[1]+'/';day=(1.14,.4,.95,(.94,1,1.1),(1.08,1.02,.92));nt=(1.16,.5,.95,(.9,.97,1.1),(1.04,1.02,.96))
G.update({'um%d'%i:day for i in range(12)},mg=(1.1,.3,.95,(.95,1,1.08),(1.06,1.02,.94)),s0=day,s1=day,a0=nt,mi=day,dr0=nt,dr1=nt,dr2=nt)
N_={'um%d'%i:'st_un%d'%i for i in range(12)};N_.update(mg='st_gg',md='st_gd',mw='st_gw',dr0='st_dr0',dr1='st_dr1',dr2='st_dr2',s0='st_si0',s1='st_si1',t0='st_wt0',t1='st_wt1',t2='st_wt2',t3='st_wt3',lid='st_lid',n0='st_nt0',n1='st_nt1',tag='st_tag',ran='st_ran',p0='st_pl0',p1='st_pl1',a0='st_ar0',a1='st_ar2',fn='st_fm',fo='st_fo',ff='st_ff',fg='st_fg',fl='st_fl',mi='st_mi')
CUT=dict(md=(.27,.55,.73,.9),mw=(.26,.083,.74,.495)) # 板と輪は、まわりの余白を切る（割合）
for k in sys.argv[2:] or N_:
    i=Image.open(f'{H}{k}raw.png')
    if k in G:
        fin(i,k,N_[k]); f=f'{S}{N_[k]}.webp'; i=Image.open(f).convert('RGB'); i.save(f,quality=80,method=6); continue
    i=i.convert('RGBA');a=np.asarray(i).astype(float)/255;c,al=a[...,:3],a[...,3:]
    if k=='a1':g=c.mean(-1,keepdims=True);c=(g+(c-g)*.8)*1.0
    else:c=np.clip((c-.45)*1.1+.45,0,1);g=c.mean(-1,keepdims=True);c=g+(c-g)*1.12
    o=Image.fromarray((np.dstack([c,al]).clip(0,1)*255).astype('uint8'),'RGBA')
    if k in CUT:w,h=o.size;q=CUT[k];o=o.crop((round(w*q[0]),round(h*q[1]),round(w*q[2]),round(h*q[3])))
    o.save(f'{S}{N_[k]}.webp',quality=86,alpha_quality=90,method=6)
