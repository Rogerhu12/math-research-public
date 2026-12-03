"""Fit a single positive meridian clock, test its curvature on all spans, and retain its definition."""
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import lsq_linear


def dyadic(value):
    return F.from_float(float(value))


def split(b,x):
    a=list(b);left=[a[0]];right=[a[-1]]
    while len(a)>1:
        a=[(1-x)*v+x*w for v,w in zip(a[:-1],a[1:],strict=True)]
        left.append(a[0]);right.append(a[-1])
    return left,right[::-1]


def restrict(b,l,r):
    a=split(b,l)[1] if l else b
    return split(a,(r-l)/(1-l))[0] if r<1 else a


def bprod(a,b):
    n,m=len(a)-1,len(b)-1
    return [sum(F(comb(n,i)*comb(m,k-i),comb(n+m,k))*a[i]*b[k-i]
                for i in range(max(0,k-m),min(n,k)+1)) for k in range(n+m+1)]


def elevate(a,n):
    return bprod(a,[F(1)]*(n-len(a)+2))


def derivative(b,h):
    return [(len(b)-1)*(b[i+1]-b[i])/h for i in range(len(b)-1)]


def deboor(knots,c,x):
    from bisect import bisect_right
    j=min(len(c)-1,bisect_right(knots,x)-1)
    v=c[j-3:j+1].copy()
    for r in range(1,4):
        for z in range(3,r-1,-1):
            s=j-3+z;f=(x-knots[s])/(knots[s+4-r]-knots[s]);v[z]=(1-f)*v[z-1]+f*v[z]
    return v[-1]


def cubic_controls(ys):
    a,b,c,d=ys
    h=27*b-8*a-d;k=27*c-a-8*d
    return [a,(2*h-k)/18,(2*k-h)/18,d]


def exact_curvature(p,knots,c,L,diam,depth=8):
    # All signs concern the mathematical Bernstein/B-spline graph of these exact coefficients.
    # The negative and positive Cauchy endpoints have separately stated approximation errors.
    knots=list(map(dyadic,knots));c=list(map(dyadic,c));L=dyadic(L);B2=100/dyadic(diam)**2
    cuts=sorted(set(knots));rows=[];overall='pass'
    for l,r in zip(cuts[:-1],cuts[1:],strict=True):
        W=cubic_controls([deboor(knots,c,l+(r-l)*F(j,3)) for j in range(4)])
        P=restrict(p,l,r);h=(r-l)*L
        dp=derivative(P,h);ddp=derivative(dp,h);dw=derivative(W,h)
        I=bprod(W,ddp);J=bprod(dw,dp)
        N=[2*x-y for x,y in zip(I,J,strict=True)];T=bprod(bprod(W,W),P)
        big=elevate(N,len(T)-1)
        hi=[2*B2*a-b for a,b in zip(T,big,strict=True)];lo=[2*B2*a+b for a,b in zip(T,big,strict=True)]
        stack=[(l,r,W,P,hi,lo,0)];code='pass';leaves=0;witness=None
        while stack:
            a,b,*data,j=stack.pop();leaves+=1
            if min(min(z) for z in data)>0:continue
            mid=[split(z,F(1,2)) for z in data]
            if any(z[0][-1]<=0 for z in mid):
                code='violated';witness=str((a+b)/2);break
            if j==depth:code='unresolved';continue
            m=(a+b)/2
            stack.extend(((a,m,*[z[0] for z in mid],j+1),(m,b,*[z[1] for z in mid],j+1)))
        rows.append(dict(x=[float(l),float(r)],status=code,nodes=leaves,witness_x=witness))
        if code=='violated' or (code=='unresolved' and overall=='pass'):overall=code
    return dict(status=overall,diameter_used=float(diam),K_squared_curvature_budget=str(B2),spans=rows)


class Reference:
    def __init__(self,template,x,meanE,diam):
        self.model=template
        col=template.p_ends;L=dyadic(template.L)
        (p,v,a),(P,V,A)=[list(map(dyadic,row)) for row in col]
        self.pcontrols=[p,p+L*v/5,p+2*L*v/5+L**2*a/20,P-2*L*V/5+L**2*A/20,P-L*V/5,P]
        B=template.basis(x)
        # Only the interior clock coefficients move; all three endpoint coefficients are fixed to one.
        obj=lsq_linear(B,np.asarray(meanE)-1,bounds=(-.65,2.),lsq_solver='exact',tol=1.e-12)
        if not obj.success:raise ArithmeticError('Unable to choose the meridian clock')
        self.proposals=[]
        for f in (1.,.75,.5,.25,0.):
            c=np.r_[np.ones(3),1+f*obj.x,np.ones(3)]
            audit=exact_curvature(self.pcontrols,template.knots,c,template.L,diam)
            self.proposals.append(dict(clock_fraction=f,assessment=audit))
            if audit['status']=='pass':break
        if audit['status']!='pass':raise ArithmeticError('No curvature-compatible reference on this span')
        self.coeff=c;self.spline=BSpline(template.knots,c,3)
        self.fraction=f

    def values(self,x):
        W=self.spline(x);Wx=self.spline(x,nu=1)/self.model.L
        p,pt,ptt=self.model.radius(x)
        K=-(2*W*ptt-Wx*pt)/(2*W**2*p)
        return W,p,K

    def record(self,x):
        W,p,K=self.values(x)
        return dict(speed_squared_cubic=self.coeff.tolist(),knots=self.model.knots.tolist(),length=self.model.L,
                    radius_bernstein_exact=[str(v) for v in self.pcontrols],exact_curvature_checks=self.proposals,
                    chosen_clock_fraction=self.fraction,sampled_K_min=float(K.min()),sampled_K_max=float(K.max()))
