# 遊技場の台の絵を、箱庭に貼るドットの絵にする。 python3 pixmach.py 台の画面 出力
import sys
from PIL import Image,ImageEnhance
i=Image.open(sys.argv[1]).convert('RGB');W=132;H=round(W*i.height/i.width)
j=ImageEnhance.Contrast(i.resize((W,H),Image.BOX)).enhance(1.15).quantize(40,method=Image.MEDIANCUT,dither=0).convert('RGBA');j.save(sys.argv[2])
