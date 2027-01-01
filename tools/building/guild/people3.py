"""頭身を上げた主人公。3頭身ほどで、装備を細かくした"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import spr; from spr import *
def hero(p,o={}):
    g=lambda k,d:p.get(k,d); F=Matrix.Rotation(rd(g('face',48)),3,'Z'); ln=Matrix.Rotation(rd(g('lean',0)),3,'Y'); b=g('bob',0)
    def W(q,l=1):
        q=F@Vector(q); q=ln@q if l else q; return q+Vector((0,0,b if l else 0))
    st_=o.get('style','hero'); sk=mat(o.get('skin','e6b48c')); ha=mat(o.get('hair','7a3a1e')); tu=mat(o.get('tun','2f6a4c')); td=mat(o.get('tund','1f4a38')); tr=mat('d9b04a',.15); lg=mat('4a3a32'); bt=mat('33241e'); le=mat('6a4430'); ca=mat('8a2a30'); st=mat('a9b4c0',.05,.4,.3)
    for s,k in((-1,'fr'),(1,'fl')):
        f=Vector(g(k,(s*.13,0,0))); hip=W((s*.1,0,.82)); ft=W(f+Vector((0,0,.08)),0); kn=(hip+ft)/2+F@Vector((0,-.07,.02))
        tube(lg,[hip,kn,ft],[.115,.095,.07]); ell(bt,ft+F@Vector((0,-.06,-.02)),(.08,.16,.075),F); tube(bt,[ft,ft+(kn-ft)*.75],[.085,.11]); tube(le,[ft+(kn-ft)*.68,ft+(kn-ft)*.84],[.122,.122])
    tube(td,[W((0,0,.6)),W((0,0,.85)),W((0,0,.98))],[.25,.2,.165],16,.8); tube(tu,[W((0,0,.68)),W((0,0,.9)),W((0,0,1.0)),W((0,0,1.25)),W((0,0,1.38))],[.235,.185,.165,.215,.11],16,.78)
    tube(tr,[W((0,0,.67)),W((0,0,.7))],[.243,.238],16,.8); tube(le,[W((0,0,.94)),W((0,0,1.01))],[.185,.185],16,.84); ell(tr,W((0,-.16,.975)),.045); box(le,W((.15,-.1,.88)),(.1,.09,.13),F)
    if st_=='hero': tube(le,[W((-.17,-.1,1.3)),W((0,-.185,1.14)),W((.15,-.13,.98))],.028,8)
    for s,k,df in((-1,'hr',(-.28,-.12,.85)),(1,'hl',(.28,-.12,.85))):
        sh=W((s*.22,0,1.27)); h=W(g(k,df)); el=(sh+h)/2+F@Vector((s*.06,.06,-.04)); big=1.35 if st_=='smith' else 1; tube(sk if st_=='smith' else tu,[sh,el],[.085*big,.07*big]); tube(le if st_!='guide' else tu,[el,h],[.075*big,.06*big]); ell(sk,h,.065*big)
        if st_=='hero': ell(st,sh+Vector((0,0,.03)),(.115,.115,.085)); tube(tr,[sh+Vector((0,0,-.04)),sh+Vector((0,0,-.015))],[.12,.118],12)
    H=W((0,-.03,1.58)); hp=lambda q:H+ln@(F@Vector(q)); ell(sk,H,(.2,.195,.215),F,24); tube(sk,[W((0,0,1.34)),W((0,0,1.45))],.07)
    ell(ha,hp((0,.045,.05)),(.222,.2,.215),F,24)
    if st_=='hero':
        for x,y,z,r in((-.14,-.14,.13,.085),(-.04,-.185,.145,.085),(.07,-.18,.14,.08),(.16,-.11,.1,.08),(-.19,-.04,.0,.07),(.19,0,-.02,.08),(-.18,.06,-.1,.07)): ell(ha,hp((x,y,z)),(r,r*.7,r*1.15),F)
        for a in range(7): q=rd(-75+a*25); tube(ha,[hp((.13*sin(q),.08,.1+.1*cos(q))),hp((.27*sin(q),.23,.1+.2*cos(q)))],[.085,.008])
    elif st_=='guide':
        for x in(-.14,-.05,.05,.14): ell(ha,hp((x,-.16,.12)),(.075,.06,.09),F)
        for s in(-1,1): tube(ha,[hp((s*.19,.02,.02)),hp((s*.23,-.02,-.16)),hp((s*.2,-.1,-.4)),hp((s*.18,-.12,-.5))],[.07,.075,.06,.02]); tube(tr,[hp((s*.2,-.1,-.4)),hp((s*.2,-.1,-.36))],.065)
        tube(tr,[hp((-.215,0,.11)),hp((-.12,-.16,.16)),hp((.12,-.16,.16)),hp((.215,0,.11))],.02)
    elif st_=='smith':
        for x in(-.12,0,.12): ell(ha,hp((x,-.15,-.13)),(.09,.075,.12),F)
        ell(ha,hp((0,-.15,-.25)),(.12,.08,.12),F); tube(le,[hp((0,0,.09)),hp((0,0,.14))],[.235,.232],20)
    elif st_=='herb':
        c=mat('3e3364'); ell(c,hp((0,.07,.06)),(.25,.215,.23),F,24); tube(c,[hp((0,.1,.2)),hp((.06,.22,.34))],[.14,.012]); tube(c,[W((0,0,1.22)),W((0,0,1.42))],[.25,.17],16,.85)
        for s in(-1,1): ell(ha,hp((s*.14,-.15,.03)),(.06,.05,.13),F)
    if st_ in('smith','herb'): box(mat(o['apron']),W((0,-.17,.86)),(.3,.05,.62),F@Matrix.Rotation(rd(-3),3,'X'))
    for s in(-1,1): ell(mat('20161a',rough=1),hp((s*.078,-.186,-.02)),(.026,.016,.045),F); ell(mat('5a2c18'),hp((s*.08,-.19,.045)),(.04,.014,.012),F)
    if st_!='hero': return
    fl=g('flare',0); v=[];f=[];n=12
    for i in range(n+1):
        t=i/n
        for j in range(11): u=j/10-.5; v.append(W((u*(.4+.42*t),.15+.13*t+fl*t*t+.04*sin(j*1.9+g('ph',0)+t*2)*t,1.36-1.0*t+fl*t*t*.45)))
    for i in range(n):
        for j in range(10): f.append((i*11+j,i*11+j+1,(i+1)*11+j+1,(i+1)*11+j))
    add(v,f,ca); tube(ca,[W((0,-.01,1.31)),W((0,-.01,1.42))],[.2,.13],14); tube(tr,[W((-.1,-.17,1.34)),W((.1,-.17,1.34))],.02,6)
    h=W(g('hr',(-.28,-.12,.85))); d=(ln@(F@Vector(g('sword',(-.1,-.75,.5))))).normalized(); s=d.cross(Vector((0,1,0))).normalized()
    kd=p.get('kind',0); kl=(1,1.08,1.12,1.3)[kd]; kw=(.045,.05,.085,.09)[kd]; tube(mat(('b6bfca','e4ebf2','93a78c','9ad6ff')[kd],(.15,.35,.25,1.6)[kd],.25,.3),[h+d*.1,h+d*.85*kl,h+d*kl],[kw,kw*.9,.006],8,.35); tube(tr,[h+d*.09-s*.14,h+d*.09+s*.14],.028,8); ell(tr,h-d*.1,.038)
    c=W(g('hl',(.28,-.12,.85)))+F@Vector((.03,-.09,0)); tube(st,[c,c+F@Vector((.02,-.04,0))],[.22,.22],18); tube(mat('24506a'),[c,c+F@Vector((.025,-.055,0))],[.18,.18],18); ell(tr,c+F@Vector((.03,-.065,0)),.06)
idle=dict(hr=(-.3,-.24,.88),sword=(-.12,-.8,.42),hl=(.26,-.24,.98),fr=(-.17,.16,0),fl=(.16,-.14,0),flare=.12)
POSE=[idle,{**idle,'bob':-.03,'ph':1.3,'flare':.2},dict(hr=(-.26,.16,1.6),sword=(0,.5,.8),hl=(.26,-.3,1.05),fr=(-.17,.34,0),fl=(.16,-.28,0),lean=-9,flare=.2,bob=-.05),dict(hr=(-.1,-.6,.95),sword=(.15,-1,-.15),hl=(.32,.12,1.1),fr=(-.17,.46,0),fl=(.16,-.44,0),lean=17,flare=.95,bob=-.14)]
# 場面ごとの光: 主光の色と強さ、縁の光、空の色
LIT=dict(a=((.95,-.3,-.35),(1,.55,.25),4.2,(-.5,-.75,-.3),(1,.68,.32),6.5,(.34,.3,.55),.62),
 b=((-.8,.55,-.25),(1,.55,.24),3.0,(.5,-.8,-.55),(.42,.62,1),5.0,(.1,.16,.36),.75),
 c=((.5,.75,-.25),(1,.5,.2),2.3,(-.15,-.45,-1),(.75,.95,1),6.5,(.1,.17,.2),.7),
 h=((-.7,.6,-.35),(1,.62,.32),2.6,(.35,-.75,-.6),(1,.6,.3),4.2,(.16,.2,.26),.8),
 d=((.85,.35,-.35),(1,.74,.62),3.4,(-.6,-.7,-.4),(.72,.86,1),3.6,(.5,.62,.85),.95))
def light(k):
    d1,c1,e1,d2,c2,e2,wc,we=LIT[k]
    for d,c,e in((d1,c1,e1),(d2,c2,e2),((.25,1,-.35),dict(a=(1,.66,.42),b=(.72,.8,1),c=(1,.8,.6),d=(.95,.95,1),h=(1,.82,.64))[k],dict(a=1.5,b=1.0,c=1.0,d=1.0,h=1.1)[k])):
        l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c; l.angle=.05; o=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    b=next(n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=(*wc,1); b.inputs[1].default_value=we
if __name__=='__main__':
    import boss; spr.OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out3'); w=sys.argv[1]
    PS=POSE+[dict(hr=(-.34,.14,.8),sword=(-.2,-.3,-.9),hl=(.2,-.3,1.2),fr=(-.17,.1,0),fl=(.16,-.28,0),lean=-20,flare=-.1,bob=-.06),dict(hr=(-.28,-.08,1.95),sword=(0,-.1,1),hl=(.3,-.08,.85),fr=(-.15,.08,0),fl=(.15,-.08,0),face=28,flare=.25)]
    def many(k,pre,items,f,W_,H_,cz,cols):
        L=[]
        for it in items: reset(); f(it); light(k); L.append(shoot(pre+w,W_,H_,36,cz))
        finish(L,[n for n in NAMES],cols,(14,12,22))
    if w=='hero': NAMES=[f'h{k}{i}' for k in range(4) for i in range(6)]; many('c','h',[{**q,'kind':k} for k in range(4) for q in PS],hero,116,112,1.44,56)
    if w=='hall': NAMES=[f'g{k}{i}' for k in range(4) for i in range(2)]; many('h','g',[{**q,'kind':k,'face':-28} for k in range(4) for q in PS[:2]],hero,104,92,1.16,52)
    if w=='boss':
        P=[dict(),dict(bob=-.05,head=-.03,glow=6.5),dict(ar=(-1.2,-.3,3.1),al=(1.3,-.25,.75),lean=7,glow=10,bob=.03),dict(ar=(-1.0,-1.1,.5),al=(1.25,.1,.9),lean=-13,glow=10,bob=-.12),dict(lean=14,head=.08,ar=(-1.45,-.3,1.0),al=(1.4,-.1,1.1),glow=1.5,bob=-.02),dict(bob=-.3,head=-.45,lean=-6,ar=(-1.15,-.5,.62),al=(1.15,-.5,.62),glow=.15)]
        NAMES=[f'b{i}' for i in range(6)]; many('c','b',P,boss.boss,170,164,1.86,60)
    if w=='npc':
        n=dict(face=10)
        for nm,o,q in(('guide',dict(style='guide',skin='f0c8a4',hair='c08a3a',tun='2b5a4a',tund='1f4438'),dict(hr=(-.14,-.26,1.02),hl=(.14,-.26,1.02))),('smith',dict(style='smith',skin='c08660',hair='3c3632',tun='6a4836',tund='3c3430',apron='40342e'),dict(hr=(-.34,-.2,.95),hl=(.34,-.2,.95))),('herb',dict(style='herb',skin='ecccb0',hair='d6d2cc',tun='54447a',tund='3e3364',apron='cfc4a8'),dict(hr=(-.14,-.27,.98),hl=(.14,-.27,.98)))):
            NAMES=[nm+'0',nm+'1']; many('h','n',[{**n,**q},{**n,**q,'bob':-.028}],lambda p:hero(p,o),64,92,1.16,40)
