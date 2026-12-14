"""Directed whole-area upper bounds on both original calibrated spindle branches."""
import math
import os
from functools import lru_cache
import numpy as np
from flint import arb,ctx
from r940_certify_the_full_two_parameter_family_of_long_and_short_spindle_receivers import height,N

ctx.prec=144
def q(n,d=1000):
    return arb(n)/d

PI=arb.pi()
V=q(1030)
R=q(225)
CUT=q(204)
GOAL=12.1555

def lo(v):
    return math.nextafter(float(v.lower()),-math.inf)
def hi(v):
    return math.nextafter(float(v.upper()),math.inf)
def ap(i):
    return q(660)+q(340)*i/N
def endpoints(a,b):
    return a.union(b)

def subpart(i,j):
    a=ap(i).union(ap(j));G=a*V.sin()
    d=a*V.cos()/(1-G**2).sqrt()
    z=arb(height(j,N)[0]).union(height(i,N)[1])
    xa=a*(q(1700)/a).cos()
    b=a*(q(1700)/a).sin()
    h=(q(1120)**2-b*b).sqrt()-R
    return a,G,d,z,xa,h

def negative(i,j):
    a,G,d,z,xa,h=subpart(i,j)
    A=4*PI*(G+d*d*(1-G))
    if A<q(121555,10000):
        return hi(A)
    # The complete spherical part before a first clip contact already
    # excludes high-a motions unless the clipping plane is sufficiently far forward.
    if not ap(i)*PI-q(1700)>q(11142,10000):
        return 50.
    al=ap(i);ah=ap(j)
    # Find an upper rational for the angular threshold. Only strict lower
    # tests update the proved upper endpoint.
    left=1.8;right=2.5
    def test(t):
        tt=arb(t)
        return al*(tt+tt.sin())-q(1700)>q(11142,10000)
    if not test(right):
        return 50.
    for k in range(25):
        mid=(left+right)/2
        if test(mid):right=mid
        else:left=mid
    phi=arb(right)
    cut=(ah-CUT)*phi.cos()
    # The other possible minimum of the spherical leg is t=0; even
    # allowing phi through pi, acos(-cos alpha0)=pi-alpha0 suffices.
    T=(z+d*(1-G)).upper()
    B=T-CUT
    def lost(x):
        yy=(B*B-x*x).sqrt()
        beta=(-x/B).acos()
        return 2*PI*T*T*(1+x/B)-PI*yy*yy-2*PI*CUT*yy*(beta+CUT*(beta/2).tan()/B)
    val=4*PI*T*T-lost(cut)
    high=ah-CUT
    if high<B:
        val-=lost(-high)
    return min(hi(A),hi(val))

class I:
    def __init__(self,l,h=None):
        self.l=np.asarray(l);self.h=self.l if h is None else np.asarray(h)
    @staticmethod
    def cast(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,x):
        x=I.cast(x)
        return I(np.nextafter(self.l+x.l,-np.inf),np.nextafter(self.h+x.h,np.inf))
    __radd__=__add__
    def __neg__(self):
        return I(-self.h,-self.l)
    def __sub__(self,x):
        return self+(-I.cast(x))
    def __rsub__(self,x):
        return I.cast(x)+(-self)
    def __mul__(self,x):
        x=I.cast(x)
        p=(self.l*x.l,self.l*x.h,self.h*x.l,self.h*x.h)
        return I(np.nextafter(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3])),-np.inf),
                 np.nextafter(np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3])),np.inf))
    __rmul__=__mul__
    def sq(self):
        return I(np.nextafter(np.maximum(np.maximum(self.l,-self.h),0.)**2,-np.inf),
                 np.nextafter(np.maximum(self.h,-self.l)**2,np.inf))
    def rt(self):
        return I(np.nextafter(np.sqrt(np.maximum(self.l,0.)),-np.inf),
                 np.nextafter(np.sqrt(np.maximum(self.h,0.)),np.inf))
    def positive(self):
        return I(np.maximum(self.l,0.),np.maximum(self.h,0.))

def F(x):
    return I(lo(x),hi(x))

def ivory(xs,vertical):
    a=np.array([lo(x) for x in xs])
    b=np.array([hi(x) for x in xs])
    return I(a[:,None],b[:,None]) if vertical else I(a[None,:],b[None,:])

@lru_cache(maxsize=16)
def cells(n):
    nv=n;nt=2*n
    v=[V*k/nv for k in range(nv+1)]
    az=[PI*k/nt for k in range(nt+1)]
    th=[PI*k/(2*nv) for k in range(nv+1)]
    def angles(x,vertical):
        u=[a.union(b) for a,b in zip(x,x[1:])]
        return ivory([a.cos() for a in u],vertical),ivory([a.sin() for a in u],vertical)
    cv,sv=angles(v,True)
    ca,sa=angles(az,False)
    ct,st=angles(th,True)
    u=ivory([arb(k)/nv for k in range(nv)],True)
    uh=ivory([arb(k+1)/nv for k in range(nv)],True)
    uv=I(u.l,uh.h)
    return (cv,sv,ca,sa,ct,st,uv,uh.sq()-u.sq(),
            ivory([b.sin()-a.sin() for a,b in zip(v,v[1:])],True),
            ivory([b.sin()-a.sin() for a,b in zip(th,th[1:])],True),F(PI/nt))

@lru_cache(maxsize=2000)
def prepare(i,j,n):
    a,G,d,z,xa,h=subpart(i,j)
    az,gg,dd,zz=map(F,(a,G,d,z))
    cv,sv,ca,sa,ct,st,u,du2,ds,dst,dphi=cells(n)
    z1=ivory([arb(height(j,N*k//n)[0]).union(height(i,N*(k+1)//n)[1]) for k in range(n)],True)
    radial=az*cv
    nzt=gg+(1-gg)*u
    z2=zz+dd*(nzt-gg)
    radial2=dd*(1-nzt.sq()).rt()
    # Inner horizontal radii from true contained circular sections at fixed heights.
    # Monotonicity of the solid of revolution includes the cylinder below each ring.
    zzs=[];rrs=[]
    for k in range(2*n+1):
        t=arb(k)/(2*n)
        zzs.append(lo(arb(height(j,N*k//(2*n))[0])))
        rrs.append(lo(a*(V*t).cos()))
        nt=G+(1-G)*t
        zzs.append(lo(z+d*(nt-G)))
        rrs.append(lo(d*(1-nt*nt).sqrt()) if (1-nt*nt)>0 else 0.)
    order=np.argsort(zzs)
    levels=np.array(zzs)[order]
    radii=np.maximum.accumulate(np.array(rrs)[order][::-1])[::-1]
    rays=[(radial*ca,radial*sa,z1,F(4*PI*a)*ds*(1/(2*n))),
          (radial2*ca,radial2*sa,z2,F(4*PI*d*d*(1-G)/(2*n*n)))]
    return rays,levels,np.append(radii,0.),F(xa),F(h)

def upper(i,j,l,m,n):
    a,G,d,z,xa,h=subpart(i,j)
    if ap(i)*PI-q(1700)>q(11142,10000):
        return 0.
    rays,levels,radii,x0,h0=prepare(i,j,n)
    cv,sv,ca,sa,ct,st,u,du2,ds,dst,dphi=cells(n)
    sig=F(arb(l)/N).l,F(arb(m)/N).h
    sig=I(*sig);cx=sig*x0;rad=sig*h0;Rr=F(R)
    def inside1(x,y,z):
        maxz=np.maximum(z.h,-z.l)
        cutoff=radii[np.searchsorted(levels,maxz,side='left')]
        return (x.sq()+y.sq()).rt().h < cutoff
    def inside2(x,y,z):
        excess=(((x-cx).sq()+z.sq()).rt()-rad).positive()
        return (y.sq()+excess.sq()).h < lo(R*R)
    total=0.
    for x,y,z,w in rays:
        total+=np.sum(np.where(inside2(x,y,z),0.,w.h))
    # Both flat faces of the disk offset, including both signs of z.
    radial=rad*u
    wf=F(2*PI)*rad.sq()*du2*(1/(2*n))
    total+=np.sum(np.where(inside1(cx+radial*ca,Rr,radial*sa),0.,wf.h))
    # The round edge, with both face and equatorial reflections.
    radial=rad+Rr*ct
    wr=4*Rr*dphi*(rad*F(PI/(2*n))+Rr*dst)
    total+=np.sum(np.where(inside1(cx+radial*ca,Rr*st,radial*sa),0.,wr.h))
    return total+1.e-7

def main():
    part=int(os.environ.get('SECTION_ID','0'))
    low=N*part//8;high=N*(part+1)//8
    stack=[(low,high,0,N,0)]
    neg=[(low,high)]
    peak=0.;visited=leaves=0;mp=0.;nc=0
    while neg:
        i,j=neg.pop();v=negative(i,j)
        if v<GOAL:mp=max(mp,v);nc+=1
        else:
            if j-i<=4:raise AssertionError(('clip',i,j,v))
            m=(i+j)//2;neg.extend([(i,m),(m,j)])
    while stack:
        i,j,l,m,depth=stack.pop()
        visited+=1
        n=32 if depth<5 else (64 if depth<10 else (128 if depth<16 else 256))
        v=upper(i,j,l,m,n)
        if v<12.14:
            peak=max(peak,v);leaves+=1;continue
        if depth>=23:
            raise AssertionError(('union',i,j,l,m,v))
        if (j-i)*5>=m-l:
            z=(i+j)//2
            stack.extend(((i,z,l,m,depth+1),(z,j,l,m,depth+1)))
        else:
            z=(l+m)//2
            stack.extend(((i,j,l,z,depth+1),(i,j,z,m,depth+1)))
    print('TRUE_BASELINE_WHOLE_AREA',part,nc,mp,visited,leaves,peak,flush=True)

if __name__=='__main__':
    main()
