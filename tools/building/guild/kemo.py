"""頭身を上げた主人公。3頭身ほどで、装備を細かくした"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import spr; from spr import *
def hero(p,o={}):
    g=lambda k,d:p.get(k,d); F=FB=Matrix.Rotation(rd(g('face',48)),3,'Z'); ln=Matrix.Rotation(rd(g('lean',0)),3,'Y'); b=g('bob',0)
    def W(q,l=1):
        q=FB@Vector(q); q=ln@q if l else q; return q+Vector((0,0,b if l else 0))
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
    H=W((0,-.03,1.58)); F=FB@Matrix.Rotation(rd(g('hy',0)),3,'Z')@Matrix.Rotation(rd(g('ht',0)),3,'X') # 頭だけの向き（hy=左右、ht=上下）
    hp=lambda q:H+ln@(F@Vector(q)); ell(sk,H,(.2,.195,.215),F,24); tube(sk,[W((0,0,1.34)),W((0,0,1.45))],.07)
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
        c=mat('3e3364'); [tube(ha,[hp((x,.06,.0)),hp((x*1.25,.06,-.22)),hp((x*1.15,.04,-.38))],[.1,.09,.03]) for x in(-.17,.17)]; tube(c,[W((0,0,1.22)),W((0,0,1.42))],[.25,.17],16,.85)
        for s in(-1,1): ell(ha,hp((s*.14,-.15,.03)),(.06,.05,.13),F)
    sp=o.get('sp'); ip=mat('d99a88'); fc=mat(o['fur']) if 'fur' in o else ha; dk=mat(o.get('dk','2a1a14')); lt=mat(o.get('lt','f2e6d0'))
    def ear(p,q,r,c,i=None,tip=None,flat=.6):
        P=[Vector(p).lerp(Vector(q),t) for t in(0,.3,.65,1)]; tube(c,[hp(x) for x in P],[r,r*.95,r*.55,r*.08],12)
        if i: tube(i,[hp(x+Vector((0,-r*.55,0))) for x in P[:3]],[r*.55,r*.6,r*.2],10)
        if tip: tube(tip,[hp(x) for x in P[2:]],[r*.6,r*.1],12)
    for s in(-1,1):
        if sp=='deer':
            ear((s*.17,.02,.12),(s*.42,.06,.17),.07,fc,ip); an=mat('c9ab78'); k=o.get('ant',1); tube(an,[hp((s*.09,.02,.22)),hp((s*.15,.06,.22+.17*k)),hp((s*.25,.03,.22+.34*k))],[.036,.03,.012]); tube(an,[hp((s*.15,.06,.22+.17*k)),hp((s*.07,-.05,.22+.29*k))],[.026,.01])
            if k>1.2: tube(an,[hp((s*.2,.05,.22+.25*k)),hp((s*.34,.0,.22+.27*k))],[.024,.01])
        if sp=='squirrel': ear((s*.14,.0,.17),(s*.2,.03,.45),.085,fc,ip,dk)
        if sp=='wolf': ear((s*.13,.0,.17),(s*.2,.02,.48),.105,fc,ip)
        if sp=='hare': ear((s*.08,.0,.2),(s*.15,.06,.56),.08,fc,ip)
        if sp=='bear': ell(fc,hp((s*.17,.0,.2)),(.085,.05,.085),F); ell(ip,hp((s*.17,-.04,.2)),(.05,.025,.05),F)
        if sp=='goat': ear((s*.2,.0,.04),(s*.4,-.02,-.06),.06,fc,ip); tube(mat('9a8a70'),[hp((s*.1,-.04,.2)),hp((s*.15,.04,.4)),hp((s*.25,.16,.44)),hp((s*.3,.2,.3))],[.055,.048,.032,.01])
        if sp=='cat': ear((s*.13,-.02,.17),(s*.2,.0,.43),.105,fc,ip)
        if sp=='fox': ear((s*.13,-.02,.17),(s*.22,.0,.52),.115,fc,lt,dk)
        if sp=='hound': ear((s*.17,-.02,.17),(s*.43,-.08,-.1),.11,fc,mat('a07c6c'))
        if sp=='hedge': ell(fc,hp((s*.19,-.05,.12)),(.065,.04,.065),F); ell(ip,hp((s*.19,-.08,.12)),(.04,.02,.04),F)
        if sp=='badger': ell(mat('1d1917'),hp((s*.21,-.02,.24)),(.09,.05,.085),F); ell(lt,hp((s*.22,-.04,.3)),(.055,.04,.035),F)
    TL=dict(wolf=([(.16,.78,.08),(.34,.74,.12),(.5,.64,.15),(.64,.52,.14),(.78,.4,.06)],fc,lt),fox=([(.16,.78,.09),(.34,.76,.14),(.52,.7,.19),(.68,.68,.2),(.84,.74,.17),(.96,.84,.08)],fc,lt),deer=([(.18,.82,.08),(.27,.84,.06)],lt,lt),squirrel=([(.22,.72,.1),(.36,.74,.14),(.48,.84,.17),(.54,.98,.2),(.54,1.14,.215),(.52,1.3,.215),(.52,1.45,.2),(.58,1.58,.17),(.68,1.64,.13),(.77,1.6,.08)],fc,fc),hound=([(.18,.8,.07),(.34,.86,.08),(.48,.98,.07),(.56,1.1,.04)],fc,fc))
    if sp in TL and o.get('tail',1):
        q,c1,c2=TL[sp]
        for i,(y,z,r) in enumerate(q): ell(c2 if i>=len(q)-2 else c1,W((o.get('tx',0)*min(1,i/3),y,z)),(r*.8,r,r))
    if sp=='cat': tube(fc,[W((0,.16,.75)),W((.2,.34,.62)),W((.42,.36,.8)),W((.46,.36,1.1)),W((.38,.36,1.25))],[.05,.055,.055,.05,.03])
    if st_ in('smith','herb'): box(mat(o['apron']),W((0,-.17,.86)),(.3,.05,.62),F@Matrix.Rotation(rd(-3),3,'X'))
    for s in(-1,1):
        jy=o.get('joy')
        if jy in('h','b'): g=1 if jy=='h' else -.6; tube(mat('2a1712'),[hp((s*.082-.034,-.192,-.016-.016*g)),hp((s*.082,-.2,-.016+.018*g)),hp((s*.082+.034,-.185,-.016-.016*g))],.009,6); continue
        if jy=='s': tube(mat('5a2c18'),[hp((s*.05,-.198,.075)),hp((s*.12,-.19,.045))],.011,6)
        ell(mat(o.get('eye','20161a') if not o.get('big') else '20161a',rough=1),hp((s*.082,-.186,-.02)),(.03,.016,.05),F); ell(mat('5a2c18'),hp((s*.08,-.19,.05)),(.042,.014,.012),F)
        if o.get('big'): ell(mat(o['eye'] if isinstance(o['eye'],str) else o['eye'][(s+1)//2],.25),hp((s*.082,-.196,-.032)),(.022,.014,.032),F); ell(mat('ffffff',1.2),hp((s*.082-.01,-.21,-.002)),(.009,.006,.011),F)
    if o.get('big'): (ell(mat('7a2a22'),hp((0,-.192,-.112)),(.03,.012,.022),F) if o.get('joy')=='h' else tube(mat('8a4434'),[hp((-.03,-.196,-.11-(.014 if o.get('joy')=='s' else 0))),hp((0,-.2,-.118+(.012 if o.get('joy')=='s' else 0))),hp((.03,-.196,-.11-(.014 if o.get('joy')=='s' else 0)))],.007,6)); [ell(mat('e8a088'),hp((s*.125,-.16,-.085)),(.03,.01,.016),F) for s in(-1,1)]
    F=FB
    if 'extra' in o: o['extra'](W,hp,F,p)
    if st_!='hero': return
    fl=g('flare',0); v=[];f=[];n=12
    for i in range(n+1):
        t=i/n
        for j in range(11): u=j/10-.5; v.append(W((u*(.4+.42*t),.15+.13*t+fl*t*t+.04*sin(j*1.9+g('ph',0)+t*2)*t,1.36-1.0*t+fl*t*t*.45)))
    for i in range(n):
        for j in range(10): f.append((i*11+j,i*11+j+1,(i+1)*11+j+1,(i+1)*11+j))
    add(v,f,ca); tube(ca,[W((0,-.01,1.31)),W((0,-.01,1.42))],[.2,.13],14); tube(tr,[W((-.1,-.17,1.34)),W((.1,-.17,1.34))],.02,6)
    if g('sheath',0): # 街の中の姿。剣は鞘に入れて背負い、盾も背中に掛ける
        q=.3*fl; a,b_=W((.25,.34+q,.62)),W((-.2,.24,1.38)); d=(b_-a).normalized(); s=(FB@Vector((1,0,.5))).normalized()
        tube(le,[a,a.lerp(b_,.5),b_],[.04,.05,.055],8,.6); tube(tr,[a-d*.03,a+d*.05],.046,8); tube(tr,[b_-d*.02,b_+d*.03],.06,8); tube(tr,[b_+d*.05-s*.11,b_+d*.05+s*.11],.024,8); tube(le,[b_+d*.05,b_+d*.19],.028,8); ell(tr,b_+d*.21,.036)
        c=W((.02,.33+q,.98)); n=FB@Vector((0,1,0)); tube(st,[c,c+n*.045],[.21,.21],18); tube(mat('24506a'),[c,c+n*.06],[.17,.17],18); ell(tr,c+n*.065,.055)
        if g('book',0):
            c=W((0,-.36,1.06)); M=FB@Matrix.Rotation(rd(-22),3,'X'); [(box(mat('2b5f8a'),c+FB@Vector((s*.085,0,0)),(.19,.03,.25),M@Matrix.Rotation(rd(s*12),3,'Z')),box(mat('f2e8cc',.15),c+FB@Vector((s*.085,.02,.02)),(.165,.03,.235),M@Matrix.Rotation(rd(s*12),3,'Z'))) for s in(-1,1)]
        return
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
    spr.OUT=os.environ.get('OUT','/home/user/bt/out5'); w=sys.argv[1]; T=dict(tun='2f6a4c',tund='1f4a38')
    SP=dict(deer=dict(sp='deer',hair='8a5228',fur='a8713f',**T),squirrel=dict(sp='squirrel',hair='a8401a',fur='b4501f',dk='5a2412',**T),wolf=dict(sp='wolf',hair='6a7482',fur='6a7482',**T))
    PS=POSE+[dict(hr=(-.34,.14,.8),sword=(-.2,-.3,-.9),hl=(.2,-.3,1.2),fr=(-.17,.1,0),fl=(.16,-.28,0),lean=-20,flare=-.1,bob=-.06),dict(hr=(-.28,-.08,1.95),sword=(0,-.1,1),hl=(.3,-.08,.85),fr=(-.15,.08,0),fl=(.15,-.08,0),face=28,flare=.25)]
    def many(k,items,f,W_,H_,cz,cols,NAMES):
        L=[]
        for it in items: reset(); f(it); light(k); L.append(shoot('u'+w,W_,H_,36,cz))
        finish(L,NAMES,cols,(14,12,22))
    if w in SP: many('c',[{**q,'kind':k} for k in range(4) for q in PS],lambda p:hero(p,SP[w]),136,120,1.55,56,[f'{w}_h{k}{i}' for k in range(4) for i in range(6)]); many('h',[{**q,'kind':k,'face':-28} for k in range(4) for q in PS[:2]],lambda p:hero(p,SP[w]),124,104,1.33,52,[f'{w}_g{k}{i}' for k in range(4) for i in range(2)])
    else:
        n=dict(face=10)
        for nm,o,q in(('guide',dict(style='guide',sp='hare',skin='f0c8a4',hair='c08a3a',fur='d8b27a',tun='2b5a4a',tund='1f4438'),dict(hr=(-.14,-.26,1.02),hl=(.14,-.26,1.02))),('smith',dict(style='smith',sp='bear',skin='c08660',hair='4a3022',fur='5a3a26',tun='6a4836',tund='3c3430',apron='40342e'),dict(hr=(-.34,-.2,.95),hl=(.34,-.2,.95))),('herb',dict(style='herb',sp='goat',skin='ecccb0',hair='e2ded4',fur='e2ded4',tun='54447a',tund='3e3364',apron='cfc4a8'),dict(hr=(-.14,-.27,.98),hl=(.14,-.27,.98)))):
            many('h',[{**n,**q},{**n,**q,'bob':-.028}],lambda p:hero(p,o),72,104,1.33,40,[nm+'0',nm+'1'])
