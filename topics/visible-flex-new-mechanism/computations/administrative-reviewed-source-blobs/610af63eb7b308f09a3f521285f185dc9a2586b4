"""High-precision residual solves using the previously certified analytic inverse norm."""
from fractions import Fraction as Q
from math import isqrt
import numpy as np
from numpy.polynomial.chebyshev import chebmul
from r935_dyadic_chebyshev_series_and_regular_polar_division import Space,Series
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import global_green
from r935_analytic_first_three_meridian_position_fields_at_the_exact_ground import Plan
from r935_graded_polar_fourier_series_for_the_lower_threefold_spatial_fields import Ring


def rounded(a,b):
    return (2*a+b)//(2*b)


def reciprocal(g,mid):
    # Exact verification below. This nominal Poisson-kernel trial only generates coefficients.
    D=g.D
    delta=isqrt(mid.numerator*D*D//mid.denominator)
    root=Q(delta,D)
    theta=-(1-mid)/(1+mid+2*root)
    t=rounded(theta.numerator*D,theta.denominator)
    v=rounded(D*D,delta)
    a=[v]
    for _ in range(g.degree//2):
        v=rounded(v*t,D)
        a.extend((0,2*v))
    return Series(g,a)


def potential(g,lo,hi,k):
    b=g.scalar(lo,hi);z=g.z();v=z*z;S=1-v
    U=b+(1-b)*v
    ir=U.inverse(reciprocal(g,(lo+hi)/2))
    n=b*(1-b)*(1-3*v)-2*(1-b)*(1-b)*v*v
    nd=(1-2*b)*(1-3*v)+4*(1-b)*v*v
    v0=n*ir*ir*(k*k-1)
    return v0,nd*ir*ir*(k*k-1)-2*v0*ir*S


def nominal_green(k,coeff):
    n=len(coeff);ret=[0.]*n
    for parity in (0,1):
        acc=0.
        for i in range(n-1-((n-1-parity)%2),-1,-2):
            d=(i+k)*(i+k+1);a=(1 if i==0 else 2)*(2*k+1)
            ret[i]=(coeff[i]-a*acc)/d
            acc=acc*(d-a*i)/d+coeff[i]*i/d
    return ret


def green(g,k,y,bound):
    # Backward recurrence carried out in units D^-1. The a posteriori error of
    # each scalar division enters an explicit recurrence for both coefficients.
    # The common Fourier accumulator has |1-a*n/d|<=1 for all n>=0.
    D=g.D;n=len(y.c);out=[0]*n;err=0
    for parity in (0,1):
        acc=0;ae=0
        for i in range(n-1-((n-1-parity)%2),-1,-2):
            d=(i+k)*(i+k+1);a=(1 if i==0 else 2)*(2*k+1)
            numer=y.c[i]-a*acc;v=rounded(numer,d);out[i]=v
            local=(abs(v*d-numer)+a*ae+d-1)//d
            err+=local*g.weight(i)
            numer=(d-a*i)*acc+i*y.c[i];val=rounded(numer,d)
            ae=(abs(val*d-numer)+abs(d-a*i)*ae+d-1)//d
            acc=val
    return Series(g,out,(err+D-1)//D).rad(Q(y.e,D)*bound)


class Solver:
    def __init__(self,g,k,lo,hi,report,section,repeat):
        self.g=g;self.k=k;self.norm=Q(report['augmented_inverse_upper']);self.repeat=repeat
        if not report['verified'] or Q(report['ellipse'])!=g.r or report['k']!=k:
            raise ValueError('incompatible saved analytic norm')
        self.T=global_green(k,g.r)
        self.V,self.Vb=potential(g,lo,hi,k)
        self.V0=self.V.nominal()
        self.err=[];self.R=self.preconditioner(section)
    def preconditioner(self,deg):
        # Floating point only selects the dyadic Richardson preconditioner.
        g=self.g;k=self.k;ids=list(range(0,deg+1,2));n=len(ids)
        v=np.array([float(Q(x,g.D)) for x in self.V.c[:2*deg+2]])
        K=np.empty((n,n));weight=float(g.r)**np.array(ids)
        for j,J in enumerate(ids):
            basis=np.r_[np.zeros(J),1.]
            c=nominal_green(k,chebmul(v,basis))
            col=np.array([-c[i] if i<len(c) else 0. for i in ids])
            col[j]+=1.
            if k==3:col[0]+=(-1)**j
            K[:,j]=col*weight/weight[j]
        B=np.linalg.inv(K)
        return [[int(round(float(B[i,j]*weight[j]/weight[i])*(1<<78))) for j in range(n)] for i in range(n)]
    def left(self,s):
        h=self.g;N=len(self.R);n=2*N-1
        a=s.c+[0]*max(0,n-len(s.c));v=a[:n:2]
        p=a.copy()
        for i,row in enumerate(self.R):
            p[2*i]=rounded(sum(c*t for c,t in zip(row,v)),1<<78)
        return Series(h,p).nominal()
    def residual(self,y,a,V):
        out=y-a+green(self.g,self.k,V*a,self.T)
        if self.k==3:out=out-a.at0()[0]
        return out
    def solve(self,y):
        # The even meridional equations are invariant under z -> -z.
        # The even projection has norm one and preserves their exact right hand side.
        if y.g is not self.g:raise ValueError('wrong input ellipse')
        y=Series(self.g,[v if i%2==0 else 0 for i,v in enumerate(y.c)],y.e)
        y0=y.nominal();a=self.left(y0);r=self.residual(y0,a,self.V0);last=r.normi()
        for _ in range(self.repeat):
            if last==0:break
            b=(a+self.left(r)).nominal()
            rr=self.residual(y0,b,self.V0);val=rr.normi()
            if val>=last:break
            a,r,last=b,rr,val
        res=self.residual(y,a,self.V)
        e=self.norm*res.norm()
        self.err.append(dict(rhs_tail=str(Q(y.e,self.g.D)),potential_tail=str(Q(self.V.e,self.g.D)),
                             nominal_equation_error=str(r.norm()),trial_residual=str(res.norm()),solution_error=str(e)))
        return a.rad(e)
    def apply(self,rhs,center=0):
        y=-green(self.g,self.k,rhs,self.T)
        return self.solve(y+center if self.k==3 else y)
