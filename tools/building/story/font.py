"""物語の場面の書体。index.html の「物語」と「困りごとから建つ名所」の節に出る字だけを Kaisei Decol Bold（OFL）から抜き出す。
pip install fonttools brotli ; python font.py KaiseiDecol-Bold.ttf の場所 → town/st_kn13.woff2。せりふの字が増えたら作り直す（ファイル名も変える）"""
import sys,os,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'); s=open(os.path.join(R,'index.html'),encoding='utf8').read()
t=s[s.index('const LS_STORY="dq_story_v1"'):s.index('\nfunction renderHome(){')]+s[s.index('const GD_PLACE='):s.index('/* 開いている名所に、いつまで入れるか')]+s[s.index('const RS={'):s.index('const HD_POS=')]
subprocess.check_call([sys.executable,'-m','fontTools.subset',sys.argv[1],'--unicodes='+','.join('U+%04X'%ord(c) for c in sorted({c for c in t if ord(c)>31})),'--flavor=woff2','--output-file='+os.path.join(R,'town','st_kn13.woff2')])
