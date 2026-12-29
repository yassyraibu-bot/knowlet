"""描画結果を WebP に。b=大(仰角30) s=小(仰角30) t=見下ろし(仰角50)、名前の末尾 L は明かりだけの絵"""
import glob,os
import numpy as np
from PIL import Image
os.makedirs('out',exist_ok=True)
for d,ks in(('30',(('b',400),)),('50',(('t',170),))):
    for kind in'dl':
        for f in glob.glob(f'/tmp/{kind}{d}/*.png'):
            n=os.path.basename(f)[:-4]
            if kind=='d' or 1:
                a=np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)
                if kind=='d':a[...,:3]=np.clip(a[...,:3]*1.08+2,0,255)
                im=Image.fromarray(a.astype(np.uint8))
                if kind=='l':b=Image.new('RGB',im.size);b.paste(im,mask=im.getchannel('A'));im=b
                for k,w in ks:
                    if n[0]=='M':w=240
                    im.resize((w,w),3).save(f'out/{k}{n}{"L" if kind=="l" else ""}.webp',quality=78 if kind=='d' else 60,method=6)
print(sum(os.path.getsize(f) for f in glob.glob('out/*'))>>10,'KB')
