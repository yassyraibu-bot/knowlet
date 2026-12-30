"""分かれて配られている書体から、使う字だけを1つにまとめる。python mrg.py 'ファイルの型' '字' 出力"""
import glob,sys
from fontTools.ttLib import TTFont
from fontTools import subset,merge
want=set(sys.argv[2]);out=[]
for f in sorted(glob.glob(sys.argv[1])):
    t=TTFont(f);h=want&{chr(c) for c in t.getBestCmap()}
    if not h: continue
    want-=h;o=subset.Options();o.layout_features=[];o.drop_tables+=['GSUB','GPOS','vhea','vmtx','VORG'];s=subset.Subsetter(o);s.populate(text=''.join(h));s.subset(t);t.flavor=None;p=f's{len(out)}.ttf';t.save(p);out.append(p)
m=merge.Merger().merge(out) if len(out)>1 else TTFont(out[0])
if sys.argv[3].endswith('woff2'):m.flavor='woff2'
m.save(sys.argv[3]);print('足りない字',want)
