import glob,json,os
from PIL import Image
J={};x=y=rh=0;W=1100;P=[]
F=[f for f in glob.glob('out3/*.png') if 'raw' not in f]+glob.glob('out/i_*.png')
for f in sorted(F,key=lambda f:(-Image.open(f).height,f)):
    im=Image.open(f).convert('RGBA'); b=im.getbbox(); c=im.crop(b)
    if x+c.width+1>W: x=0;y+=rh+1;rh=0
    J[os.path.basename(f)[:-4]]=[x,y,c.width,c.height,b[0]-im.width//2,b[1]-im.height]; P.append((c,x,y)); x+=c.width+1; rh=max(rh,c.height)
S=Image.new('RGBA',(W,y+rh)); [S.paste(c,(a,b)) for c,a,b in P]; S.save('site3/sprites.png',optimize=True); open('site3/sprites.json','w').write(json.dumps(J,separators=(',',':')))
