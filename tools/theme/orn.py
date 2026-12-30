# 組みひも・三つの渦・丘の絵を SVG で作る
import math,urllib.parse
def knot(W,H,wall=lambda x,y:None,per=False,s=10,line="#1b2b26",gold="#c79a45",mid=None,w=.98,view=None,skip=lambda x,y:False,rot=0):
    """W,H は半マス単位。x+y が奇数の点で交わる。wall(x,y) が 'h' なら上下に、'v' なら左右に折り返す"""
    def refl(x,y):
        a=wall(x,y)
        if a: return a
        if y in(0,H): return 'h'
        if not per and x in(0,W): return 'v'
    U=[];O=[];seen=set()
    for x in range(0,W+1):
        for y in range(0,H+1):
            if (x+y)%2==0 or skip(x,y): continue
            r=refl(x,y)
            P=lambda dx,dy:((x+dx*.5)*s,(y+dy*.5)*s)
            f=lambda p:"%g %g"%(round(p[0],2),round(p[1],2))
            c=f((x*s,y*s))
            def ins(dx,dy):
                nx,ny=x+dx,y+dy
                return 0<=ny<=H and (per or 0<=nx<=W) and not skip(nx,ny)
            if r=='h':
                for dy in(-1,1):
                    if ins(-1,dy) and ins(1,dy): O.append(f"M{f(P(-1,dy))}Q{c} {f(P(1,dy))}")
            elif r=='v':
                for dx in(-1,1):
                    if ins(dx,-1) and ins(dx,1): O.append(f"M{f(P(dx,-1))}Q{c} {f(P(dx,1))}")
            else:
                a=f"M{f(P(-1,-1))}L{f(P(1,1))}";b=f"M{f(P(-1,1))}L{f(P(1,-1))}"
                (O if x%2 else U).append(a);(U if x%2 else O).append(b)
    def lay(d):
        d="".join(d);o=f'<path d="{d}" stroke="{line}" stroke-width="{w*s*.92:g}"/>'
        o+=f'<path d="{d}" stroke="{gold}" stroke-width="{w*s*.62:g}" stroke-linecap="square"/>' if 0 else f'<path d="{d}" stroke="{gold}" stroke-width="{w*s*.6:g}"/>'
        if mid:o+=f'<path d="{d}" stroke="{mid}" stroke-width="{w*s*.13:g}"/>'
        return o
    v=view or(-s*.6,-s*.0,W*s+s*1.2,H*s)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{v[0]:g} {v[1]:g} {v[2]:g} {v[3]:g}" width="{v[2]:g}" height="{v[3]:g}" fill="none">{lay(U)}{lay(O)}</svg>'
def band(n=8,H=4,s=10,brk=True,**k):
    """横に繰り返せる帯。n(偶数) が1周期"""
    def wall(x,y):
        if brk and H==4 and x%n==0 and y==1 or (brk and H==4 and x%n==0 and y==3): return 'v'
        if brk and H==4 and x%n==n//2+1 and y==2: return 'h'
        if brk and H==4 and x%n==n//2-1 and y==2: return 'h'
    return knot(n*3,H,wall,True,s,view=(n*s,-s*.32,n*s,H*s+s*.64),**k)
def ring(N=12,T=4,s=10,**k):
    """border-image 用の四角い枠。外周 N 半マス、厚み T"""
    ins=lambda x,y:T<x<N-T and T<y<N-T
    def wall(x,y):
        if y in(T,N-T) and T<=x<=N-T: return 'h'
        if x in(T,N-T) and T<=y<=N-T: return 'v'
    return knot(N,N,wall,False,s,skip=ins,view=(-s*.32,-s*.32,N*s+s*.64,N*s+s*.64),**k)
def tri(c="#c79a45",w=5,turn=2.1,sz=100):
    p=""
    for k in range(3):
        a=math.radians(-90+120*k);d=23;cx,cy=50+d*math.cos(a),54+d*math.sin(a)
        n=54*(4 if sz>200 else 1);q=[]
        for i in range(n+1):
            t=i/n;r=d*(1-t*.93);b=a+math.pi+t*turn*2*math.pi
            q.append("%.1f %.1f"%(cx+r*math.cos(b),cy+r*math.sin(b)))
        p+="M"+"L".join(q)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{sz}" height="{sz}"><path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def uri(s): return 'url("data:image/svg+xml,'+urllib.parse.quote(s,safe=" =:/,.'()-;").replace('"',"'")+'")'

if __name__=="__main__":
    # index.html の --band と --tri に入れた模様を書き出す
    print("--band:"+uri(band(n=12,line="#0f2a25",gold="#c79a45")))
    print("--tri:"+uri(tri("#c79a45",6)))
