from PIL import Image
import json
h=Image.open('/home/user/guild/site3/hall.webp').convert('RGB');print(h.size)
sp=json.load(open('/home/user/guild/site3/sprites.json'));sh=Image.open('/home/user/guild/site3/sprites.png').convert('RGBA')
def put(n,x,y,k,dy=0,cut=None):
    q=sp[n];i=sh.crop((q[0],q[1],q[0]+q[2],q[1]+q[3])).resize((round(q[2]*k),round(q[3]*k)),0);X=round(x+q[4]*k);Y=round(y+(q[5]+dy)*k)
    if cut:i=i.crop((0,0,i.width,max(1,cut-Y)))
    h.paste(i,(X,Y),i)
put('guide0',450,880,2.2,4,806);put('smith0',153,938,2.35,4,856);put('herb0',747,938,2.35,4,856);put('g00',450,1038,2.8,4)
h.save('/tmp/hall.png');c=h.crop((0,650,900,1036));c.save('/tmp/go.png')
h=Image.open('/home/user/guild/site3/field.webp').convert('RGB')
def sm(n):return n
put('b1',665,985,2.75,13);put('h00',400,1046,2.75,4)
c=h.crop((0,640,900,1026)).resize((840,360),1);c.save('/tmp/go2.png');c.save('/home/user/knowlet/town/go_gd.webp',quality=82,method=6)
sh.save('/home/user/knowlet/town/gd_spr.webp',lossless=True,method=6)
