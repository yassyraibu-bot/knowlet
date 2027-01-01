# コインの一覧と出題画面の、ギルドの入口の絵。主人公の姿ごとに1枚。 python3 go5.py index.html townフォルダ
import json,re,sys
from PIL import Image
G=json.loads('{'+re.search(r'GD_SP=\{(.*?)\};',open(sys.argv[1]).read())[1]+'}');T=sys.argv[2]+'/'
for w in('deer','squirrel','wolf','human'):
    h=Image.open(T+'gd_field.webp').convert('RGB');s=Image.open(T+f'gd_spr_{w}.webp').convert('RGBA')
    for n,x,y,k,dy in(('b1',665,985,2.75,13),('h00',400,1046,2.75,4)):
        q=G[n];i=s.crop((q[0],q[1],q[0]+q[2],q[1]+q[3])).resize((round(q[2]*k),round(q[3]*k)),0);h.paste(i,(round(x+q[4]*k),round(y+(q[5]+dy)*k)),i)
    h.crop((0,640,900,1026)).resize((840,360),1).save(T+f'go_gd_{w}.webp',quality=82,method=6)
