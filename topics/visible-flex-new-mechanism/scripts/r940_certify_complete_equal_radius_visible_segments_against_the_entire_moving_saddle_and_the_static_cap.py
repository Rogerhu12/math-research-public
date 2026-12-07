"""Certify a central ball visible from every interior ball of the entire moving hard sheet and its stationary separators."""
from functools import lru_cache
from pathlib import Path
import sys,json,math
import numpy as np
import bank
from bank import t,g,s,R,rat,sq,arb
from mounted import v,sc,dot,n2
from support import DATA,O as M
out=Path('star');out.mkdir(exist_ok=True)
Q=100000;O7=np.array([800000,-19650000,5250000],dtype=np.int64)
rw=49000;rh=49000;rate=rw-rh
zero=rat(0); one=rat(1)
h=(1-g.A**4).sqrt()
ep=(one,zero,zero);eq=(-g.A*g.A,h,zero)
def positive(x):
    return max(zero,x.lower()).union(max(zero,x.upper()))
def deviation(k,z):
    cap=arb.pi()/2
    dz=min(z.lower(),cap.lower()).union(min(z.upper(),cap.upper()))
    cc=(1-sq(k*(2*dz).cos())).sqrt()
    w=-2*k*sq(dz.sin())/(cc+(1-sq(k)).sqrt())
    return -2*sq(w)/(1+sq(w)),2*w/(1+sq(w))
@lru_cache(maxsize=200000)
def dir_integrals(ml,mh,xl,xh,way,n):
    m=g.interval(ml,mh);x=g.interval(xl,xh);k=(m if way==0 else -1/m)*g.A
    y=positive(g.L-x);c,d=deviation(k,y);ic=zero;iz=zero
    for i in range(n):
        step=g.box(rat(i,n),rat(i+1,n))
        f,z=deviation(k,y*step)
        ic+=f;iz+=z
    return x-g.L,-y*ic/n,-y*iz/n,c,d
@lru_cache(maxsize=4096)
def frames(ml,mh):
    m=g.interval(ml,mh);p=m*g.A;q=-g.A/m;cp=(1-sq(p)).sqrt();cq=(1-sq(q)).sqrt()
    return (zero,cp*q/h,cq/h),(p*cq,g.A*g.A*p*cq/h,cp/h)
@lru_cache(maxsize=60000)
def actual(raw):
    ml,mh,sl,sh,vl,vh=raw
    xl=sl+vl;xh=sh+vh;yl=sl-vh;yh=sh-vl
    if min(xl,yl)<590000:return g.xyz((ml,mh,xl,xh,yl,yh))[:2]
    pdir,qdir=frames(ml,mh);px,cx,sx,dc,ss=dir_integrals(ml,mh,xl,xh,0,8);py,cy,sy,ec,tt=dir_integrals(ml,mh,yl,yh,1,8)
    P=sc(v(v(v(sc(ep,px+cx),eq,py+cy),pdir,sx),qdir,sy),g.S)
    TX=v(sc(ep,1+dc),pdir,ss);TY=v(sc(eq,1+ec),qdir,tt)
    fx=g.A*g.sine(g.interval(xl,xh));fy=g.A*g.sine(g.interval(yl,yh))
    N=sc(g.cross(TX,TY),-1/(1-sq(fx*fy)).sqrt())
    return P,N

def top_root(x):
    val=np.ceil(np.sqrt(np.maximum(x,0))).astype(np.int64)
    return val+(val*val<x)
def low_root(x):
    val=np.floor(np.sqrt(np.maximum(x,0))).astype(np.int64)
    return val-(val*val>x)
def vec2(x):return np.sum(x*x,axis=-1)
def balls(lo,hi):
    lo=(lo-O7)//100;hi=-((O7-hi)//100)
    c=(lo+hi)//2;e=top_root(vec2(np.maximum(c-lo,hi-c)))
    return c,e
def point_ball(p):
    w=bank.integer_box(p)
    if w is None:return None
    return balls(*w)
def polynomial(a,e,b,d):
    # The exact centers belong to c+B_error. For all 0<=s<=1 their error is d+s*e.
    C=vec2(b)-(rw+rh+d)**2
    B=-2*(np.sum(a*b,axis=-1)+(rw+rh+d)*(rate+e))
    A=vec2(a)-(rate+e)**2
    good=(C>0)&(A+B+C>0);mid=(A>0)&(B<0)&(B> -2*A)
    # The minimum of A s^2+B s+C in the interior has sign 4AC-B^2.
    disc=2*low_root(np.maximum(A,0))*low_root(np.maximum(C,0))
    return good&(~mid|(-B<disc))
def visible(aa,bb,hard):
    a,e=aa;b,d=bb;p=polynomial(a,e,b,d)
    if hard and not np.all(p):
        # q(1-delta)=q(1)+delta*(2d1+delta*H). q(1)>=0 is supplied by the separate hard inequalities.
        x=b-a;l=top_root(vec2(a));dist=top_root(vec2(x))
        lower=np.sum(x*a,axis=-1)-(e+d)*l-e*(dist+e+d)+2*rw*rate
        H=np.maximum(0,low_root(vec2(a))-e)**2-rate*rate
        p=p|(2*lower+np.minimum(0,H)>=0)
    return bool(np.all(p))
raw=np.array(DATA['centers'],dtype=np.int64)
FOCI=balls(raw//10,-((-raw)//10))
def stat_bank(chart):
    w=bank.static_bank(chart);return balls(w[0],w[1]),balls(w[2],w[3])
def positive(z):return max(rat(0),z.lower()).union(max(rat(0),z.upper()))
hc=v(s.O,M,-1);hn=dot(hc,s.normal);hp=v(hc,s.normal,-hn)
def disk_visible(b):
    D=v(b,M,-1);z=dot(D,s.normal);f=v(D,s.normal,-z)
    stack=[(0,1024)]
    while stack:
        l,h=stack.pop();i=g.box(rat(l,1024),rat(h,1024))
        u=max(rat(0),n2(v(f,hp,-i)).lower()).sqrt()
        p=max(rat(0),(u-i*s.radius).lower())
        vertical=z-i*hn
        if sq(vertical)+sq(p)>sq(2*R):continue
        if h-l==1:return False
        c=(l+h)//2;stack.extend(((l,c),(c,h)))
    return True
def fixed_piece(k):
    # Complete static charts versus the 91 foci and the entire first separator disk.
    queue=[[0,1000000,-3000,3000] if k!='arc' else [0,1000000,0,0]];count=0
    while queue:
        b=queue.pop();count+=1;P,N=s.material(k,g.interval(*b[:2]),g.interval(*b[2:]));eb=v(P,N,R)
        bb=point_ball(eb)
        if bb is not None and visible(FOCI,bb,False) and disk_visible(eb):continue
        j=0 if b[1]-b[0]>=b[3]-b[2] else 2
        if b[j+1]-b[j]<=1:raise ArithmeticError((k,b,count))
        queue.extend(t.box_halves(b,j))
    return dict(chart=k,static_parameter_boxes=count)
def moving(kg,i,which):
    bins=[100000,250000,550000,1000000,2000000,4500000,7500000,10000000]
    sd=[-1350000,755000,-50000,50000] if kg=='wide' else [730000,806000,-3000,3000]
    stat=stat_bank(which) if which!='foci' else None
    queue=[(tuple([bins[i],bins[i+1],*sd]),0)];count=deep=0
    while queue:
        b,depth=queue.pop();count+=1;deep=max(deep,depth)
        ml,mh,sl,sh,vl,vh=b;p,n=actual(b)
        a=point_ball(v(p,n,-R));eb=v(p,n,R);bb=point_ball(eb)
        if a is not None and bb is not None:
            if stat is not None:
                if visible(a,stat[1],True) and visible(stat[0],bb,True):continue
            elif visible(FOCI,bb,False) and disk_visible(eb):continue
        if depth>53 or count>5500000:raise ArithmeticError((kg,i,which,b,depth,count))
        near=min(sl+vl,sl-vh) >= 590000
        widths=[(.17e6 if near else 1.5e6)*(mh-ml)/ml,sh-sl,vh-vl]
        j=2*max((j for j in range(3) if b[2*j+1]>b[2*j]+1),key=lambda j:widths[j])
        for c in t.box_halves(list(b),j):queue.append((tuple(c),depth+1))
    return dict(lower=kg,slab=i,stationary=which,boxes=count,depth=deep)
if __name__=='__main__':
    if sys.argv[1]=='static':cases=[('static',k) for k in ('plane','rounding','first','arc')]
    else:cases=[(sys.argv[1],i,sys.argv[2]) for i in map(int,sys.argv[3:])]
    for arg in cases:
        row=fixed_piece(arg[1]) if arg[0]=='static' else moving(*arg)
        print(json.dumps(row),flush=True);(out/('-'.join(map(str,arg))+'.json')).write_text(json.dumps(row,indent=2))
