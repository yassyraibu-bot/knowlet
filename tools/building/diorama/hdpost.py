"""箱庭の絵の仕上げ。光のにじみ、色の対比、ふちの暗さ。下1/8は切る"""
import numpy as np,json,os,sys
from PIL import Image,ImageFilter
H='/tmp/w/bt/hd/';S='/tmp/w/bt/h/';os.makedirs(S,exist_ok=True);K='/tmp/k/'
#      対比 にじみ 明るさ 影の色 光の色
G=dict(spring=(1.12,.5,.95,(.94,1,1.1),(1.08,1.02,.92)),spring0=(1.12,.5,.95,(.94,1,1.1),(1.08,1.02,.92)),spring1=(1.12,.5,.95,(.94,1,1.1),(1.08,1.02,.92)),shore=(1.14,.55,.97,(.94,1,1.1),(1.1,1.02,.9)),fountain=(1.14,.5,.95,(.92,1,1.1),(1.08,1.02,.9)),clock=(1.16,.34,.9,(.86,1,1.1),(1.1,1,.86)),bridge=(1.2,1.05,1.12,(.94,.94,1.14),(1.12,1,.9)),library=(1.14,.42,.93,(.96,.96,1.08),(1.08,1.01,.9)),wheel=(1.18,1.25,1.15,(.86,.96,1.2),(1.12,1,.86)),castle=(1.18,1.1,1.1,(.9,.94,1.16),(1.12,1,.88)),light=(1.12,1.1,1.45,(.84,1,1.16),(1.08,1.01,.92)),shop=(1.16,1.05,1.0,(.94,.96,1.1),(1.1,1,.86)),arcade=(1.2,1.0,1.05,(.98,.92,1.06),(1.12,.98,.86)),town=(1.1,.8,1.0,(.9,.98,1.12),(1.1,1.02,.88)))
def fin(im,k,out):
    ct,bl,br,sh,hl=G[k];im=im.convert('RGB').filter(ImageFilter.UnsharpMask(1.4,60,2));w,h=im.size;a=np.asarray(im).astype(float)/255
    l=a.max(-1,keepdims=True);hi=Image.fromarray((a*np.clip((l-.66)/.34,0,1)**1.3*255).astype('uint8'))
    for r,s in((w/110,.5),(w/34,.45),(w/11,.32)):a=1-(1-a)*(1-np.asarray(hi.filter(ImageFilter.GaussianBlur(r))).astype(float)/255*s*bl)
    a=np.clip(((a*br)-.4)*ct+.4,0,1);g=a.mean(-1,keepdims=True);a=g+(a-g)*1.18;t=np.clip(g*1.5-.2,0,1);a*=np.array(sh)*(1-t)+np.array(hl)*t
    y,x=np.mgrid[0:h,0:w];d=np.hypot((x/w-.5)*1.05,(y/h-.47)*1.0);a*=(1-np.clip((d-.36)/.42,0,1)**1.6*.55)[...,None]
    Image.fromarray((a.clip(0,1)*255).astype('uint8')).save(S+out+'.webp',quality=90,method=6)
if __name__=='__main__':
    P={}
    for k in sys.argv[1:]:
        if k=='town':
            i=Image.open(K+'s_f1_town.png').convert('RGB');i=i.crop((6,6,i.width-6,i.height-6));w,h=i.size;b=np.asarray(i.filter(ImageFilter.GaussianBlur(4))).astype(float);c=np.asarray(i).astype(float);y=np.linspace(0,1,h)[:,None,None];m=np.clip((.05-y)/.05,0,1)+np.clip((y-.72)/.1,0,1);i=Image.fromarray((c*(1-m)+b*m).astype('uint8'));fin(i.crop((0,0,w,min(h,int(w*7/6)))),k,k);continue
        i=Image.open(H+k+'raw.png');w,h=i.size;c=int(h*.875);fin(i.crop((0,0,w,c)),k,k);j=json.load(open(H+k+'.json'));P[k]={q:(v if q=='u' else [v[0],round(v[1]/.875,4)]) for q,v in j.items()}
    f=S+'../../hdpts.json';o=json.load(open(f)) if os.path.exists(f) else {};o.update(P);json.dump(o,open(f,'w'));print(P)
