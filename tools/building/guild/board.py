"""依頼板。正面から見た立体。紙、画びょう、板、灯りまで描き、字だけは画面側で重ねる。python3 board.py [大きさ] [回数]"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bg; from bg import *
Q=float(sys.argv[1]) if len(sys.argv)>1 else 1; N=int(sys.argv[2]) if len(sys.argv)>2 else 40; ONLY=sys.argv[3] if len(sys.argv)>3 else ''
def paper(pal,w,h,seed,edge=None,stain=1):
    """羊皮紙のドット。ふちは焦げて欠ける"""
    g=np.random.default_rng(seed); P=hx(*pal); a=np.ones((h,w,4)); n=g.normal(size=(h//6+2,w//6+2)).repeat(6,0).repeat(6,1)[:h,:w]; a[...,:3]=P[0]*(1+.035*n[...,None]+.02*g.normal(size=(h,w))[...,None])
    y,x=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)); j=g.integers(0,3,size=(h,w)); a[d+j<5,:3]*=.86; a[d+j<3,:3]*=.8
    for _ in range(4*stain): cx,cy,r=g.uniform(0,w),g.uniform(0,h),g.uniform(4,13); m=np.hypot(x-cx,y-cy)+g.normal(size=(h,w))*1.2<r; a[m,:3]*=.955
    for _ in range(9): # ふちの欠け
        s=g.integers(4); k=int(g.integers(4,(h if s<2 else w)-8)); z=int(g.integers(2,5)); q=int(g.integers(1,3))
        if s==0:a[k:k+z,:q,3]=0
        elif s==1:a[k:k+z,w-q:,3]=0
        elif s==2:a[:q,k:k+z,3]=0
        else:a[h-q:,k:k+z,3]=0
    for cx,cy in((0,0),(w-1,0),(0,h-1),(w-1,h-1)): a[(abs(x-cx)+abs(y-cy))<g.integers(2,6),3]=0
    if edge:
        E=hx(*edge)
        for t,c in((6,0),(7,1),(10,0)): m=d==t; a[m,:3]=E[c]*(1+.1*g.normal(size=(h,w))[m][:,None])
    return a.clip(0,1)
def sheet(m,c,w,h,rot,curl,seed,z0=.05):
    """端の反った紙。c は中心(x,z)"""
    g=random.Random(seed); nx,ny=18,20; V=[];U=[];M=Matrix.Rotation(rot,3,'Y'); cs=[g.uniform(.3,1)*curl for _ in range(4)]; cs[0]*=.25; cs[1]*=.25
    for j in range(ny+1):
        for i in range(nx+1):
            u,v=i/nx,j/ny; o=z0+.02*sin(u*5+seed)+.03*v*sin(u*3+seed)
            for (a,b),k in zip(((0,1),(1,1),(0,0),(1,0)),cs): d=max(0,.42-math.hypot(u-a,(v-b)))/.42; o+=k*d**1.7
            p=M@Vector(((u-.5)*w,0,(v-.5)*h)); V.append(Vector((c[0]+p.x,-o,c[1]+p.z))); U.append((u,v))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; o=add(V,f,m); uv=o.data.uv_layers.new()
    for p in o.data.polygons:
        for l,v in zip(p.loop_indices,p.vertices): uv.data[l].uv=U[v]
    return o
def pin(c,rot,h,col,x=0,z0=.05):
    p=Matrix.Rotation(rot,3,'Y')@Vector((x,0,h/2-.28)); q=Vector((c[0]+p.x,-z0,c[1]+p.z)); m=mat(col,.1,.3); tube(m,[q,q+Vector((0,-.12,0)),q+Vector((0,-.2,0))],[.05,.05,.1],10); ell(m,q+Vector((0,-.24,0)),(.125,.08,.125)); ell(mat('ffffff',.8),q+Vector((-.04,-.31,.04)),.028)
def ppm(a,n): return tmat(a,n,alpha=True,proj='UV',rough=.85)
def ortho(W,H,cx,cz,name,transp=False):
    w=cam((cx,-20,cz),(cx,0,cz),50,(cx,0,cz),64,name,int(W*100*Q),int(H*100*Q),N,transp); s=bpy.context.scene; s.camera.data.type='ORTHO'; s.camera.data.ortho_scale=max(W,H); s.camera.data.dof.use_dof=False; s.view_settings.exposure=.25 if not transp else .0; go()
NORM=['ecdcb0']; 
# 貼り紙 6枚: 中心x,z,傾き(度)、紙の色、ふち、画びょう
SL=[(-1.92,3.62,-2.4,['efd28c'],None,'5f9a3a'),(1.98,3.44,1.8,['f2d898'],None,'e0a03a'),(-1.86,-.72,1.6,['e8c882'],None,'b8483a'),(1.94,-.86,-2.2,['f0d494'],None,'8a5ad0'),(-1.96,-5.06,-1.2,['f4dd9c'],('b88a3a','8a6020'),'e8c050'),(1.9,-5.2,2.0,['26345e'],('c8d8f4','7fa0e0'),'9fe6ff')]
PW,PH=3.5,3.95
if __name__=='__main__':
    reset()
    if not ONLY:
        W,H=9,17; wall=tmat(bricks(['6c6862','7a756c','5e5a54','726c62'],'2c2a28',64,64,16,8,10),'w',1.5); wd=tmat(planks(['5e3c26','6c472e','523420','643f28'],pw=16),'wd',1.25); fr=tmat(planks(['4a2e1e','563624','40281a'],pw=16),'fr',1.7); gd=mat('c89a3e',.12,.35,.7); ir=mat('2c2a28',0,.5,.5)
        box(wall,(0,1.2,0),(12,1,20))
        rr=random.Random(3)
        for i in range(6): box(wd,(-3.33+i*1.333,.3+.03*rr.random(),-.9),(1.32,.5,13.9))      # 板
        for x in(-4.05,4.05): box(fr,(x,.05,-.9),(.5,1.1,14.9)); [(tube(ir,[(x,-.5,z),(x,-.6,z)],.11,8)) for z in(5.9,1.4,-3.1,-7.6)]
        for z,hh in((6.15,.62),(-8.0,.6)): box(fr,(0,-.02,z),(8.9,1.2,hh))
        box(wd,(0,-.25,7.02),(6.4,.5,1.3)); box(gd,(0,-.52,7.6),(6.2,.05,.06)); box(gd,(0,-.52,6.44),(6.2,.05,.06))   # 看板
        for s in(-1,1):
            tube(ir,[(s*2.9,-.1,7.6),(s*2.9,-.1,8.6)],.05,6)
            for k in range(3): a=pi/2+k*2*pi/3; tube(gd,[(s*2.55+.15*cos(a)+.13*(1-t*.9)*cos(a+pi+t*8),-.54,7.02+.15*sin(a)+.13*(1-t*.9)*sin(a+pi+t*8)) for t in[i/30 for i in range(31)]],.025,6)
            # ランタン
            x=s*3.95; tube(ir,[(x,-.1,7.3),(x,-1.1,7.35),(x,-1.1,7.1)],.045,6); tube(ir,[(x,-1.1,7.1),(x,-1.1,6.95)],[.1,.3],10); ell(mat('ffbe62',14),(x,-1.1,6.68),(.16,.16,.22)); tube(ir,[(x,-1.1,6.4),(x,-1.1,6.32)],.28,10); [tube(ir,[(x+.25*cos(a),-1.1+.25*sin(a),6.95),(x+.25*cos(a),-1.1+.25*sin(a),6.4)],.025,5) for a in(.5,2.1,3.7,5.3)]; area((x*.9,-1.9,6.5),300,.3,col=(1,.6,.28),t='POINT')
        # 下に残る古い紙と切れはし
        for i,(x,z,w,h,r) in enumerate(((-.1,5.2,1.6,1.3,9),(3.2,1.35,1.5,1.2,-8),(.05,1.4,1.7,1.5,-5),(-3.3,-2.95,1.2,1.3,7),(.1,-2.95,1.5,1.6,6),(-3.2,1.2,1.3,1.2,-7),(3.3,-3.1,1.3,1.1,5),(0,-7.25,1.9,.9,-4),(3.4,5.3,1.1,.9,6))): sheet(ppm(paper(['c4b284','b8a678','cbb98c'][i%3:i%3+1],int(w*18),int(h*18),i+50,stain=2),f'o{i}'),(x,z),w,h,rd(r),.12,i,.02); pin((x,z),rd(r),h,'6a6a70',0,.02)
        for i,(x,z,r,p,e,c) in enumerate(SL): sheet(ppm(paper(p,68,77,i+9,e,0 if i==5 else 1),f'p{i}'),(x,z),PW,PH,rd(r),.42,i+1,.09); pin((x,z),rd(r),PH,c,0,.09)
        # つた
        for s,z0,n in((-1,6.1,22),(1,-7.9,14)):
            P=[Vector((s*(3.95+.18*sin(i*.9)),-.62,z0-(.28*i if s<0 else -.28*i))) for i in range(n)]; tube(mat('4d7a30'),P,.035,6)
            for i,p in enumerate(P):
                for q in(-1,1): ell(mat(('6a9a3c','4f8034','86b44a')[(i+q)%3]),p+Vector((q*.13,-.06,rr.uniform(-.08,.08))),(.13,.04,.09),Matrix.Rotation(q*.5,3,'Y'),8)
        box(fr,(0,-.9,-8.25),(9,1.2,.18)) # 下の棚
        for x,h in((-3.2,.55),(-2.7,.34)): tube(mat('efe3c6',.1),[(x,-1.1,-8.16),(x,-1.1,-8.16+h)],.15,12); ell(mat('ffc062',16),(x,-1.1,-8.0+h),(.06,.06,.13)); area((x,-1.5,-7.9+h),60,.2,col=(1,.58,.26),t='POINT')
        tube(mat('1f2a40',0,.2),[(2.7,-1.1,-8.16),(2.7,-1.1,-7.9),(2.7,-1.1,-7.75)],[.25,.22,.1],12); tube(mat('e8e4da'),[(2.72,-1.1,-7.8),(2.95,-1.15,-7.2),(3.3,-1.1,-6.75)],[.02,.1,.01],8,.3)
        world((.12,.14,.2),.75); area((0,-9,3),760,5,(0,1,-.12),(1,.83,.62)); area((0,-9,-6),420,5,(0,1,.1),(1,.76,.52)); sun((.35,.75,-.55),1.0,(1,.85,.65),.02)
        ortho(W,H,0,-.1,'board')
        u=lambda x,z:[round((x+4.5)/9,4),round((8.4-z)/17,4)]; print('SLOT',json.dumps([[*u(x,z),r] for x,z,r,*_ in SL]),PW/9,PH/17)
    else: # 手に取った1枚。普通と蒼
        p=dict(a=(['f2d898'],None,'b8483a'),b=(['f4dd9c'],('b88a3a','8a6020'),'e8c050'),c=(['26345e'],('c8d8f4','7fa0e0'),'9fe6ff'))[ONLY]; sheet(ppm(paper(p[0],108,168,5,p[1],0 if ONLY=='c' else 1),'big'),(0,0),7.2,11.2,0,.5,3,.09); pin((0,-.1),0,11.2,p[2],0,.09)
        world((.35,.33,.34),1.0); area((-2,-9,5),900,6,(.2,1,-.4),(1,.88,.7)); ortho(7.8,11.8,0,0,'big_'+ONLY,True)
