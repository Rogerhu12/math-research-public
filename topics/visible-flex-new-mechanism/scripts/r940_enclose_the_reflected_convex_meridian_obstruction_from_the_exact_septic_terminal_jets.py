"""Directed seven-spline rim jets and exact rational outer polygons for the .18 ellipsoidal terminal ring. The unknown cap is varied over all allowable pole heights and true centered radii."""
import hashlib,json,math,sys
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from flint import arb,ctx
ctx.prec=160
Q=2**36
def A(x):
    if isinstance(x,F):return arb(x.numerator)/x.denominator
    return arb(x)
def up(x):
    y=math.ceil(float(x.upper())*Q)+2
    while not A(y)/Q>x:y+=1
    return F(y,Q)
def down(x):return -up(-x)
def near(x):return F(round(float(x.mid())*Q),Q)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def norm(v):return sum(x*x for x in v).sqrt()
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def normals(y):
    n=len(y);ids=np.arange(n);ref=[(ids,[1,1,1]),(-ids%n,[1,-1,1]),((n//2-ids)%n,[-1,1,1]),((ids+n//2)%n,[-1,-1,1])]
    fields=[]
    for j in [2,8]:
        fields.append([[sum(F.from_float(float(y[k[i],j+a]))*sign[a] for k,sign in ref)/4 for a in range(3)] for i in ids])
    points,v=fields
    # M is the cardinal septic nodal interpolation matrix. Its symbol multiplied by 5040
    # is 2176+2376 t+480 t^2+8 t^3, increasing for -1<=t<=1; the minimum is 272.
    # M times the derivative in unit-knot coordinates equals the centered sampled derivative convolution.
    p=np.array([[float(q) for q in f] for f in points])
    modes=np.arange(n//2+1);fo=np.fft.rfft(p,axis=0);fo[-1]=0;ud=np.fft.irfft((2j*np.pi/n*modes[:,None])*fo,n=n,axis=0)
    exact=[[F.from_float(float(t)) for t in u] for u in ud];errs=[]
    for a in range(3):
        mx=F(0)
        for i in ids:
            v0=2416*exact[i][a]
            der=F(0)
            for j,m,d in [(1,1191,245),(2,120,56),(3,1,1)]:
                l=(i-j)%n;r=(i+j)%n
                v0+=m*(exact[l][a]+exact[r][a]);der+=d*(points[r][a]-points[l][a])
            mx=max(mx,abs(v0/5040-der/720))
        errs.append(A(mx)*(A(n).sqrt()*5040/272))
    balls=[arb(0,float(up(e))*1.01) for e in errs]
    assert all(v.rad()>e for v,e in zip(balls,errs))
    N=[]
    for i in ids:
        u=[A(t)+v for t,v in zip(exact[i],balls)]
        w=cross(u,[A(t) for t in v[i]]);z=norm(w);N.append([t/z for t in w])
    return [[A(x) for x in p] for p in points],N,[float(up(e)) for e in errs]

def fixed_plane(normal,c,B):
    n=tuple(near(x) for x in normal);err=sum(abs(x-A(v)) for x,v in zip(normal,n))
    return (*n,up(c+A(B)*err))
def clip(P,v):
    if not P:return []
    nx,ny,h=v;ds=[nx*x+ny*y-h for x,y in P]
    if max(ds)<=0:return P
    if min(ds)>0:return []
    out=[]
    for i,(pt,s) in enumerate(zip(P,ds)):
        j=(i+1)%len(P);q=P[j];t=ds[j]
        if s<=0:out.append(pt)
        if (s<0<t) or (t<0<s):
            l=s/(s-t);out.append(tuple(a+l*(b-a) for a,b in zip(pt,q)))
    return out
@lru_cache(maxsize=250000)
def hypot_hi(dx,dy):
    z=(dx*dx+dy*dy)*Q**2
    return F(math.isqrt(z.numerator//z.denominator)+1,Q)
def perimeter(P):
    return sum(hypot_hi(x-P[i-1][0],y-P[i-1][1]) for i,(x,y) in enumerate(P))
class Section:
    def __init__(self,ps,ns,i,B,r,nc,skip):
        j=len(ps)*i//4;self.B=B;self.r=r
        x,z=ps[j][i],ps[j][2];cs,ss=ns[j][i],-ns[j][2];m=(cs*cs+ss*ss).sqrt();c,s=cs/m,ss/m
        self.x=x-A(r)*c;self.z=z+A(r)*s;assert self.x>0 and c>0 and s>=0
        self.t=A(r)*(arb.pi()/2+(s/c).atan());bb=B-r
        P=[(-bb,-bb),(bb,-bb),(bb,bb),(-bb,bb)]
        for k in range(nc):
            a=2*arb.pi()*k/nc;P=clip(P,fixed_plane([a.cos(),a.sin()],A(bb),B))
        P=clip(P,(F(-1),F(0),F(0)))
        P=clip(P,fixed_plane([c,-s],c*self.x-s*self.z,B))
        sel=0
        for k in range(0,len(ps),skip):
            w=[ns[k][i],ns[k][2]]
            if w[0]>0 and w[1]*c+w[0]*s>0:
                h=dot(ps[k],ns[k])-A(r)*norm(w);P=clip(P,fixed_plane(w,h,B));sel+=1
        self.P=P;self.count=sel
    def price(self,lo,hi):
        r,B=self.r,self.B
        minz=A(lo-r)-self.z
        if not minz>0:minz=A(0)
        d=down((self.x*self.x+minz*minz).sqrt())
        L=down(self.t)+d
        P=clip(self.P,(F(0),F(1),hi-r))
        n=[self.z-A(lo-r),-self.x]
        extra=A(hi-lo)*(A(B-r)-self.x)
        if not extra>0:extra=A(0) if extra<0 else abs(extra)
        P=clip(P,fixed_plane(n,n[0]*self.x+n[1]*self.z+extra,B))
        U=up(self.t)+perimeter(P)-d
        return L,U

def main():
    conf=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    fs={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')}
    y=np.load(fs[conf['member']])['world'];P,N,err=normals(y)
    blo=max(down(norm(p)) for p in P);bhi=F(1769,1200);nb=conf['bins'];nh=conf['heights'];rows=[]
    for t in range(nb):
        bl=blo+(bhi-blo)*t/nb;bh=blo+(bhi-blo)*(t+1)/nb;r=bl/5
        arcs=[Section(P,N,i,bh,r,conf['circle'],conf['stride']) for i in range(2)]
        h0=max(down(s.z+A(r)) for s in arcs);top=F(-100);worst=None
        for k in range(nh):
            lo=h0+(bh-h0)*k/nh;hi=h0+(bh-h0)*(k+1)/nh
            lim=[s.price(lo,hi) for s in arcs];gap=min(v[1] for v in lim)-max(v[0] for v in lim)
            if gap>top:top=gap;worst=[float(lo),float(hi)]
        row=dict(B=[float(bl),float(bh)],r=float(r),negative_gap_upper=float(up(A(top))),positive_certificate=top<0,worst_height=worst,planes=[s.count for s in arcs])
        rows.append(row);print(json.dumps(row),flush=True)
    result=dict(rows=rows,derivative_errors=err,all_negative=all(x['positive_certificate'] for x in rows));(out/'exact-rim-outer-polytope-meridian-certificate.json').write_text(json.dumps(result))
    print(json.dumps(dict(all_negative=result['all_negative'],worst=max(q['negative_gap_upper'] for q in rows),derivative_errors=err)),flush=True)
if __name__=='__main__':main()
