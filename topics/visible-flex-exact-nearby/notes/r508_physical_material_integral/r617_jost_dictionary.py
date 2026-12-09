"""Certified real beta samples and polynomial rectangles for the R607 Jost wave."""
from decimal import Decimal, localcontext
import math
import numpy as np

NU=1/6
RULE_MASS=2761.377+49.906141+.000012005
PI_DEC=Decimal("3.1415926535897932384626433832795028841971693993751058209749445923")


def cos_decimal(t):
    value=term=Decimal(1)
    for k in range(1,53):
        term *= -t*t/((2*k-1)*(2*k))
        value += term
    return value


def nodes(n):
    with localcontext() as ctx:
        ctx.prec=78
        return np.array([float(cos_decimal(PI_DEC*(2*k+1)/(2*n))) for k in range(n)])


def sinc_rule():
    with localcontext() as ctx:
        ctx.prec=78
        y=[(Decimal(k)/5).exp() for k in range(-180,21)]
        w=[(-v+Decimal(5)/6*v.ln()).exp()/5 for v in y]
        return np.array([float(v) for v in y]),np.array([float(v) for v in w])


def cotangent(s):
    with localcontext() as ctx:
        ctx.prec=78
        result=[]
        for row in s:
            out=[]
            for value in row:
                w=Decimal.from_float(float(value))
                if not 0<w<1:raise ValueError("endpoint sampling")
                u=min(w,1-w)*PI_DEC
                term=sine=u
                for k in range(1,53):
                    term *= -u*u/((2*k)*(2*k+1))
                    sine += term
                out.append(float((1 if w<Decimal(".5") else -1)*cos_decimal(u)/sine))
            result.append(out)
        return np.array(result)


def probability(kappa,y,base):
    t=y[None,:]/(kappa[:,None]+NU)
    if np.max(t)>328 or np.min(t)<=0:raise ValueError("beta abscissa")
    steps=int(max(0,math.ceil(math.log2(np.max(t)/.125))))
    h=t/(2**steps);u=np.ones_like(t);term=u.copy()
    for k in range(1,17):
        term *= -h/(k+1)
        u += term
    e=h*u
    for _ in range(steps):e=e*(2-e)
    u=e/t;phi=u**(-NU)
    if np.min(u)<=0 or np.max(abs(u*phi**6-1))>3e-13:raise ValueError("real sixth root")
    wt=phi*base
    wt/=np.sum(wt,axis=1)[:,None]
    return e,wt


def jost_samples(kappa,cot,y,base):
    e,p=probability(kappa,y,base)
    out=np.empty((len(kappa),len(cot)),dtype=np.complex128)
    residual=0.
    for k in range(0,len(kappa),32):
        ee=e[k:k+32,None,:];pp=p[k:k+32,None,:]
        for j in range(0,len(cot),32):
            # Positive carrier has the negative southern slow phase.
            z=(1-ee/2)+.5j*ee*cot[None,j:j+32,None]
            f=z**(-NU)
            if np.min(f.real)<=0 or np.max(abs(f.imag)/f.real)>.35:
                raise ValueError("incorrect sixth-root branch")
            r=float(np.max(abs(z*(f*f*f)**2-1)))
            if r>3e-12:raise ValueError("complex sixth-root residual")
            residual=max(r,residual)
            out[k:k+32,j:j+32]=np.sum(pp*f,axis=2)
    return out,residual


def cos_basis(n):
    with localcontext() as ctx:
        ctx.prec=78
        t=np.empty((n,n))
        for k in range(n):
            for j in range(n):
                r=(k*(2*j+1))%(4*n);r=min(r,4*n-r)
                t[k,j]=float(cos_decimal(PI_DEC*r/(2*n)))
    m=t*(2/n);m[0]*=.5
    return m


def shells(first,last,ratio=1.2):
    out=[];lo=int(first)
    while lo<=last:
        hi=min(int(last),int(math.floor(ratio*lo)))
        out.append((lo,hi));lo=hi+1
    return np.asarray(out,dtype=np.int64)


def compression(width_ratio,ns,nk):
    q=(width_ratio-1)/(width_ratio+1)/.8
    if not 0<=q<1:raise ValueError("wide time cell")
    h=q/(1+math.sqrt(1-q*q))
    qk=5/22;k=qk/(1+math.sqrt(1-qk*qk))
    tail=8*13.27*(h**ns+k**nk)/((1-h)*(1-k))
    return float(np.nextafter(1.153*(tail+4*ns*nk*1e-10)*(1+1e-10),np.inf))


def form_tables(inward,orientation,bins,period,nf,nk):
    y,base=sinc_rule()
    xn,xk=nodes(nf),nodes(nk)
    tf,tk=cos_basis(nf),cos_basis(nk)
    tnodes=inward[:,0,None]+(inward[:,1]-inward[:,0])[:,None]*(1+xn[None,:])/2
    j=bins[:,0,None]+(bins[:,1]-bins[:,0])[:,None]*(1+xk[None,:])/2
    cot=cotangent(tnodes)*orientation[:,None]
    full,res=jost_samples(3*(period/math.pi)*j.reshape(-1),cot.reshape(-1),y,base)
    samples=full.reshape(len(bins),nk,len(inward),nf)
    return np.einsum("aj,xjbi,ki->bxka",tk,samples,tf,optimize=True),res


def polys(x,n):
    p=np.ones((n,len(x)))
    if n>=2:p[1]=x
    for k in range(2,n):p[k]=2*x*p[k-1]-p[k-2]
    return p
