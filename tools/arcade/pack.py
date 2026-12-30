"""絵を縮めて webp に、書体は使う字だけに。python pack.py（このフォルダで動かす。書体は @fontsource の shippori-mincho-b1 と yuji-boku の files/ を fonts/ に置く）"""
from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import shutil,subprocess,sys,os
O='o/';D='../../arcade/'
def sv(im,n,q=86): im.save(D+n+'.webp',quality=q,method=6); print(n,im.size,os.path.getsize(D+n+'.webp')//1024,'KB')
for n in 'yseven ygold yeye ybell ymoon yfeather ytome'.split():   # 明るいリールの上でも読めるよう、暗いふちと影を足す
    a=Image.open(O+n+'.png').convert('RGBA'); m=a.split()[3]; e=m.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1)); c=Image.new('RGBA',a.size); s=Image.new('L',a.size); s.paste(m,(4,7)); s=s.filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.55))
    c.paste((20,6,4,255),(0,0),s); k=Image.new('RGBA',a.size); k.paste((26,8,5,255),(0,0),e); c.alpha_composite(k); c.alpha_composite(a); sv(c,n)
sv(Image.open(O+'cab.png').convert('RGBA'),'cab',88)
l=Image.open(O+'lamp.png'); r=Image.new('RGB',l.size); r.paste(l,(0,0),l); b=ImageChops.add(r.filter(ImageFilter.GaussianBlur(14)),ImageEnhance.Brightness(r.filter(ImageFilter.GaussianBlur(38))).enhance(1.1)); r=ImageChops.add(r,b); sv(r.resize((560,762),1),'lamp',82)
for n,s in(('lever',(220,300)),('btn0',(200,200)),('btn1',(200,200)),('book',(330,460))): sv(Image.open(O+n+'.png').convert('RGBA').resize(s,1),n)
for i in range(1,6): shutil.copy(f'out/end{i}.webp',D)
t=open('../../index.html',encoding='utf8').read(); t=t[t.index('遊技場「梟ノ刻」'):t.index('今日の1問 =')]; ch=''.join(sorted(set(c for c in t if ord(c)>0x7f)|set(map(chr,range(32,127)))))
for g,n in(('fonts/shippori/*-800-normal*.woff2','shippori3.woff2'),('fonts/yuji/*-400-normal*.woff2','yuji2.woff2')):
    print(n,subprocess.run([sys.executable,'mrg.py',g,ch if 'ship' in n else '梟ノ刻極金眼試練開揃い恩恵0123456789 ',D+n],capture_output=True,text=True).stdout.strip()[-200:],os.path.getsize(D+n)//1024,'KB')
