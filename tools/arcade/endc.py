"""終了画面を重ねて仕上げる。python endc.py → out/end1..5.webp。先に end.py で o/k2..k5.png（後ろ）と o/f1..f5.png（前）、owld.py で o/ow1 ow2 ow4.png を描く"""
from PIL import Image,ImageFilter,ImageChops,ImageEnhance,ImageDraw
import math,random,colorsys,os
os.makedirs('out',exist_ok=True); o='o/'; W,H=1080,810
def rad(c,r,cx=.5,cy=.42,p=1.6):
    m=Image.new('L',(108,81)); m.putdata([int(255*max(0,1-math.hypot((x/108-cx)*1.33,(y/81-cy))/r)**p) for y in range(81) for x in range(108)]); m=m.resize((W,H),3); return Image.composite(Image.new('RGB',(W,H),c),Image.new('RGB',(W,H)),m)
def rays(n,cols,cy=.42):
    s=2; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for i in range(n): a=2*math.pi*i/n; w=math.pi/n*.55; d.polygon([(W/2,H*cy)]+[(W/2+1200*math.cos(a+k),H*cy+1200*math.sin(a+k)) for k in(-w,w)],fill=cols(i/n))
    return im.filter(ImageFilter.GaussianBlur(9))
for g,ow,bg,gl in((1,'ow1',(26,12,12),0),(2,'ow2',(34,52,104),.25),(3,'ow2',(128,46,12),.45),(4,'ow4',(170,84,10),.6),(5,'ow4',(210,130,30),.8)):
    im=rad(bg,.95)
    if g==4: im=ImageChops.add(im,ImageEnhance.Brightness(ImageChops.multiply(rays(24,lambda t:(255,170,60)),rad((255,255,255),.95))).enhance(.35))
    if g==5: im=ImageChops.add(im,ImageEnhance.Brightness(ImageChops.multiply(rays(36,lambda t:tuple(int(255*v) for v in colorsys.hsv_to_rgb((t*2)%1,.80,1))),rad((255,255,255),1.15,p=.8))).enhance(.36))
    im=im.convert('RGBA')
    if g>1:
        k=Image.open(f'{o}k{g}.png').convert('RGBA')
        if g==2:   # 月の海
            r=random.Random(4); n=Image.new('L',(W,H),255); q=ImageDraw.Draw(n)
            for _ in range(46): x,yy,s=W/2+r.gauss(0,150),H*.40+r.gauss(0,130),r.random()*46+10; q.ellipse((x-s,yy-s*.8,x+s,yy+s*.8),fill=int(150+r.random()*70))
            n=n.filter(ImageFilter.GaussianBlur(14)); k=Image.merge('RGBA',(*ImageChops.multiply(k.convert('RGB'),Image.merge('RGB',(n,n,n))).split(),k.split()[3]))
        im.alpha_composite(k)
    a=Image.open(f'{o}{ow}.png').convert('RGBA'); sc={1:.98,2:.86,3:.86,4:.84,5:.82}[g]; a=a.resize((int(760*sc),int(700*sc)),1)
    if g==1: a=Image.merge('RGBA',(*ImageEnhance.Color(ImageEnhance.Brightness(a.convert('RGB')).enhance(.36)).enhance(.6).split(),a.split()[3]))
    y={1:112,2:150,3:150,4:160,5:182}[g]
    sh=Image.new('RGBA',(W,H)); sh.paste((0,0,0,200),((W-a.width)//2,y),a.split()[3]); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    im.alpha_composite(a,((W-a.width)//2,y)); im.alpha_composite(Image.open(f'{o}f{g}.png').convert('RGBA'))
    im=im.convert('RGB')
    if gl:  # 明るい所のにじみ
        b=im.point(lambda v:max(0,v-150)*2).filter(ImageFilter.GaussianBlur(16)); im=ImageChops.add(im,ImageEnhance.Brightness(b).enhance(gl))
    if g==5:
        r=random.Random(2); d=Image.new('RGB',(W,H)); q=ImageDraw.Draw(d)
        for _ in range(70): x,yy,s=r.random()*W,r.random()*H*.8,r.random()*2.4+.6; q.ellipse((x-s,yy-s,x+s,yy+s),fill=(255,220,140))
        im=ImageChops.add(im,ImageChops.add(d,d.filter(ImageFilter.GaussianBlur(5))))
    v=rad((255,255,255),1.25,p=.55); im=ImageChops.multiply(im,v); im.save(f'out/end{g}.webp',quality=84)
c=Image.new('RGB',(1640,820))
for i in range(5): c.paste(Image.open(f'out/end{i+1}.webp').resize((540,405)),(i%3*547,i//3*410))
c.save('ends.png')
