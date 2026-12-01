"""Directed inverse of the pole-normalized meridian equation in a weighted Chebyshev series space."""
from fractions import Fraction as Q
from math import ceil
import numpy as np
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN,ZERO,ONE


def upper(x):
    return Q(x.mag(),DEN) if isinstance(x,Box) else abs(Q(x))


def polynomial_product(x,y):
    out=[ZERO]*(len(x)+len(y)-1)
    for m,a in enumerate(x):
        if not a.mag():continue
        for n,b in enumerate(y):
            if not b.mag():continue
            w=a*b/2
            out[m+n]=out[m+n]+w
            out[abs(m-n)]=out[abs(m-n)]+w
    return out


def times_mode(coeff,n):
    out=[ZERO]*(len(coeff)+n)
    for m,a in enumerate(coeff):
        if a.mag():
            w=a/2
            out[m+n]=out[m+n]+w
            out[abs(m-n)]=out[abs(m-n)]+w
    return out


def potential(b,k,r,cut):
    # Exact cosine coefficients of (A+B cos 2t)^-2 by differentiating its Poisson kernel.
    one=ONE;A=(1+b)/2;B=(1-b)/2;d=b.sqrt();g=-B/(A+d)
    q=upper(g)*r*r
    if q>=1:raise ValueError('ellipse exceeds the reciprocal expansion')
    h0=A/(b*d);h1=1/b
    ip=[ZERO]*(2*cut+1);ip[0]=h0;power=ONE
    for n in range(1,cut+1):
        power=power*g;ip[2*n]=2*power*(h0+n*h1)
    v=[ONE/2,ZERO,ONE/2];v2=polynomial_product(v,v)
    num=[ZERO]*5;u=b*(1-b)
    num[0]=u
    for j,x in enumerate(v):num[j]=num[j]-3*u*x
    for j,x in enumerate(v2):num[j]=(num[j]-2*(1-b)*(1-b)*x)*(k*k-1)
    M=sum(upper(a)*r**n for n,a in enumerate(num))
    rem=2*M*q**(cut+1)*(upper(h0)/(1-q)+upper(h1)*((cut+1)/(1-q)+q/(1-q)**2))
    vals=polynomial_product(num,ip)
    return vals,rem


def green(k,y):
    # Exact finite inverse of -J_k. The tail accumulator is multiplied by a nonnegative number.
    f=[ZERO]*len(y)
    for parity in (0,1):
        acc=ZERO
        for n in range(len(y)-1-((len(y)-1-parity)%2),-1,-2):
            d=(n+k)*(n+k+1);a=(2 if n else 1)*(2*k+1)
            f[n]=(y[n]-a*acc)/d
            acc=acc*Q(d-a*n,d)+y[n]*Q(n,d)
    return f


def tail_green(k,n,r):
    # Uniform norm on all input indices >= n, splitting lower output modes at half of the input.
    if n<2:raise ValueError('tail threshold too small')
    d=(n+k)*(n+k+1);g=Q(2*(2*k+1),1)/(1-r**-2)
    # m<n/2 contributes n/d_n <= 1/n, with r^(m-n)<=r^(-floor(n/2)).
    return 1/Q(d)+g*(Q(4,n**3)+r**(-(n//2))/Q(n*k*(k+1)))


def global_green(k,r):
    n=24
    lo=max(sum(upper(a)*r**(j-i) for j,a in enumerate(green(k,[ZERO]*i+[ONE]))) for i in range(n))
    return max(lo,tail_green(k,n,r))


def column(k,n,V):
    v=green(k,times_mode(V,n));v=[-x for x in v]
    v[n]=v[n]+1
    if k==3:v[0]=v[0]+((-1)**(n//2))
    return v


def proof(k,b,r,N,cut=43,margin=Q(7,8),max_columns=3300,with_solver=False):
    if N%2 or N<8 or r<=1:raise ValueError('positive ellipse and even truncation required')
    coeff,eps=potential(b,k,r,cut);idx=list(range(0,N+1,2));d0=len(idx)
    cols={n:column(k,n,coeff) for n in idx};weights=[r**n for n in range(N+len(coeff)+1)]
    # The numerical matrix only chooses a candidate left inverse. All checks below use exact dyadics.
    mat=np.array([[float(Q(cols[n][m].a+cols[n][m].b,2*DEN)*r**(m-n))
                  if m<len(cols[n]) else 0. for n in idx] for m in idx])
    cand=np.linalg.inv(mat)
    R=[[Box.exact(Q.from_float(float(cand[i,j]))*r**(n-m)) for j,n in enumerate(idx)] for i,m in enumerate(idx)]
    rnorm=max(Q(1),max(sum(upper(R[i][j])*r**(m-n) for i,m in enumerate(idx)) for j,n in enumerate(idx)))
    tnorm=global_green(k,r)
    vnorm=sum(upper(v)*r**m for m,v in enumerate(coeff))
    common=rnorm*tnorm*eps;high=N+len(coeff)+1
    while high<max_columns:
        other=tail_green(k,high-(len(coeff)-1),r)*vnorm
        if k==3:other+=r**(-high)
        if common+rnorm*other<margin:break
        high+=32
    tail=common+rnorm*(tail_green(k,high-(len(coeff)-1),r)*vnorm+(r**(-high) if k==3 else 0))
    worst=Q(0);worstn=0
    # Below high one can bound the high-to-low correction without multiplying dense intervals
    # once the whole original column already falls inside the requested defect.
    for n in range(0,high,2):
        col=cols[n] if n in cols else column(k,n,coeff)
        if n>N:
            err=sum(upper(v-(1 if m==n else 0))*r**(m-n) for m,v in enumerate(col) if m%2==0)
            if rnorm*err+common<margin:
                g=rnorm*err
                if g>worst:worst=g;worstn=n
                continue
        x=[col[m] if m<len(col) else ZERO for m in idx];g=Q(0)
        for i,m in enumerate(idx):
            entry=sum((a*v for a,v in zip(R[i],x) if a.mag() and v.mag()),ZERO)
            g+=upper(entry-(1 if m==n else 0))*r**(m-n)
        g+=sum(upper(col[m]-(1 if m==n else 0))*r**(m-n) for m in range(N+2,len(col),2))
        if g>worst:worst=g;worstn=n
    eta=max(worst+common,tail)
    # Invertibility follows from a strict left defect and Fredholm index zero, since T_k is compact.
    def rounded(x):
        den=1<<103
        return str(Q(-((-x.numerator*den)//x.denominator),den))
    report=dict(k=k,ellipse=str(r),N=N,reciprocal_cut=cut,finite_columns=(high+1)//2,
                worst_finite_column=worstn,left_inverse_norm=rounded(rnorm),left_defect=rounded(eta),
                verified=eta<1,solution_norm_upper=rounded(rnorm*tnorm/(1-eta)) if eta<1 else None,
                augmented_inverse_upper=rounded(rnorm/(1-eta)) if eta<1 else None,
                gauge='W(0)=0 on compatible forcing for k=3; even regular branch')

    return (report, R, coeff, eps, tnorm) if with_solver else report


def analytic_green(k,f,tnorm):
    from r935_dyadic_chebyshev_series_and_regular_polar_division import Series,ceildiv
    h=f.g.D;c=[Q(x,h) for x in f.c];out=[Q(0)]*len(c)
    for p in (0,1):
        acc=0
        for n in range(len(c)-1-((len(c)-1-p)%2),-1,-2):
            d=(n+k)*(n+k+1);a=(2 if n else 1)*(2*k+1)
            out[n]=(c[n]-a*acc)/d
            acc=acc*Q(d-a*n,d)+c[n]*Q(n,d)
    return f.g.polynomial(out).rad(Q(f.e,h)*tnorm)


class PolarInverse:
    def __init__(self,space,k,b,options):
        hist=[]
        for N in options['sizes']:
            row,R,V,eps,T=proof(k,b,space.r,N,options['reciprocal_cut'],Q(options['margin']),
                                options['max_columns'],True)
            hist.append(row)
            if row['verified']:break
        self.report=hist;self.ready=row['verified'];self.space=space;self.k=k
        if not self.ready:return
        self.R=R;self.T=T;self.norm=Q(row['augmented_inverse_upper'])
        self.V=space.polynomial([Q(v.a+v.b,2*DEN) for v in V]).rad(
            eps+sum(Q(v.b-v.a,2*DEN)*space.r**j for j,v in enumerate(V)))
    def apply(self,rhs,center=0):
        if not self.ready:raise ArithmeticError(('unresolved analytic inverse',self.k))
        g,k=self.space,self.k
        if rhs.g is not g:raise ValueError('wrong analytic forcing radius')
        y=-analytic_green(k,rhs,self.T)
        if k==3:y=y+center
        N=len(self.R);d=g.D
        def left(h):
            c=[Q(t,d) for t in h.c]+[Q(0)]*max(0,2*N-1-len(h.c))
            x=[c[2*i] for i in range(N)];base=c[:]
            for i,row in enumerate(self.R):
                base[2*i]=sum(Q(v.a+v.b,2*DEN)*t for v,t in zip(row,x))
            return g.polynomial(base).nominal()
        a=left(y)
        def debt(a):
            out=y-a+analytic_green(k,self.V*a,self.T)
            if k==3:out=out-a.at0()[0]
            return out
        residual=debt(a);last=residual.norm()
        for j in range(7):
            b=(a+left(residual)).nominal();r=debt(b);m=r.norm()
            if m>=last:break
            a=b;residual=r;last=m
        return a.rad(self.norm*last)
