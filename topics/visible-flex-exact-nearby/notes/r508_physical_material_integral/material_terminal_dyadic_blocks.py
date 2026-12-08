"""Dyadic witnesses and backward enclosures for symmetric block elimination."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve,ldl,lu_factor,lu_solve

U=2.0**-53
def pair(a):
    x=np.asarray(a,dtype=np.float64)
    return (x,np.asarray(np.asarray(a,dtype=np.longdouble)-x,dtype=np.float64))
def tr(a):return (a[0].T,a[1].T)
def sl(a,i,j):return (a[0][i,j],a[1][i,j])
def sgn(a):return (-a[0],-a[1])
def scale(a,s):return (s*a[0],s*a[1])
def twosum(a,b):
    h=a+b;v=h-a
    return h,(a-(h-v))+(b-v)
def plus(a,b):
    h,e=twosum(a[0],b[0])
    h,e=twosum(h,(e+a[1])+b[1])
    return h,e
def mag(a):return (abs(a[0])+abs(a[1]))*(1+4*U)+1e-275
def sym(a):
    # Freeze one triangle after the twofold sum: opposite operand orders
    # can differ in the last low bit, already covered by the addition fee.
    v=scale(plus(a,tr(a)),.5);i,j=np.tril_indices(len(v[0]),-1)
    for x in v:x[i,j]=x[j,i]
    return v
def slices(a,k):
    # One exact power of two per row. Every partial integer dot, including
    # each below-sign diagonal sum, has magnitude < 5*355*2^40 < 2^53.
    R=np.frexp(np.max(abs(a),axis=1))[1];z=np.ldexp(a,-R[:,None]);out=[]
    for j in range(k):
        z*=1048576.;d=np.trunc(z);z-=d;out.append(np.ascontiguousarray(d))
    return R,out

def dot(a,b,k=4):
    n=a[0].shape[1]
    if n>355 or n!=b[0].shape[0] or k not in (3,4,5):
        raise ValueError("unsupported exact-dot dimensions")
    p,x=slices(a[0],k);q,y=slices(b[0].T,k);ex=p[:,None]+q[None,:]
    if np.max(ex)>700:raise ArithmeticError("unexpected exponents")
    hi=np.zeros((len(p),len(q)));lo=np.zeros_like(hi)
    for d in range(k):
        z=x[0]@y[d].T
        for i in range(1,d+1):z+=x[i]@y[d-i].T
        term=np.ldexp(z,ex-20*(d+2));hi,e=twosum(hi,term);lo+=e
    am=mag(a);bm=mag(b)
    a1=np.max(abs(a[1]),axis=1);b1=np.max(abs(b[1]),axis=0)
    ap=np.max(am,axis=1);bp=np.max(bm,axis=0)
    for term in (a[0]@b[1],a[1]@b[0]):
        hi,e=twosum(hi,term);lo+=e
    result=twosum(hi,lo)
    # All integer products with r+s<k are included exactly. Omitted
    # diagonal pairs cost at most k^2 leading-scale units 2^(-20k).
    bound=np.ldexp(np.full(ex.shape,(k*k+4)*n*2.**(-20*k)),ex)
    bound+=4*n*n*U*(ap[:,None]*b1[None,:]+a1[:,None]*bp[None,:])
    bound+=n*a1[:,None]*b1[None,:]+400*n*U**2*ap[:,None]*bp[None,:]
    return result,bound*(1+1e-10)+1e-260

def inverse_certificate(A,solve,positive):
    a=A[0];n=len(a);G=solve(np.eye(n));i=np.eye(n)
    norm=lambda m:np.max(np.sum(abs(m),axis=1))*(1+1e-11)
    err=norm(i-a@G)+norm((3*n*U*abs(a)+2*abs(A[1]))@abs(G))+2e-13
    if not err<.9:raise ArithmeticError(("inverse residual",err))
    gi=norm(G)/(1-err)*(1+1e-11)
    if positive:
        T=np.linalg.cholesky(a);t=T@T.T
        defect=norm(a-t)+norm((4*n*U*abs(T))@abs(T).T)+norm(A[1]);neg=0
    else:
        L,D,_=ldl(a,lower=True,check_finite=False)
        t=L@D;defect=norm(a-t@L.T)+norm((8*n*U*abs(L)@abs(D))@abs(L).T)+norm(A[1])
        neg=0;j=0
        while j<n:
            if j+1<n and D[j,j+1]:
                from fractions import Fraction as Q
                x,y,z=map(Q,map(float,(D[j,j],D[j,j+1],D[j+1,j+1])))
                det=x*z-y*y
                if not det:raise ArithmeticError("singular exact pivot")
                neg+=1 if det<0 else 2*int(x<0);j+=2
            else:
                if D[j,j]==0:raise ArithmeticError("zero pivot")
                neg+=int(D[j,j]<0);j+=1
    cert=gi*(defect*(1+1e-10)+1e-230)
    if not cert<1:raise ArithmeticError(("local inertia enclosure",cert))
    return neg,cert

def eliminate(A,B,C,positive,weight,k=4):
    """R is the componentwise defect in the ORIGINAL unreduced coordinates."""
    if not np.array_equal(A[0],A[0].T) or not np.array_equal(A[1],A[1].T):
        raise ValueError("nonsymmetric pivot")
    if positive:
        F=cho_factor(A[0],lower=True,check_finite=False)
        solve=lambda b:cho_solve(F,b,check_finite=False)
    else:
        F=lu_factor(A[0],check_finite=False)
        solve=lambda b:lu_solve(F,b,check_finite=False)
    neg,cert=inverse_certificate(A,solve,positive)
    Y=pair(solve(B[0]))
    for j in range(2):
        ay,ey=dot(A,Y,k);r=plus(B,sgn(ay))
        if j==0:Y=plus(Y,pair(solve(r[0]+r[1])))
    er=mag(r)+ey+20*U**2*(mag(B)+mag(ay))
    ytB,ep=dot(tr(Y),B,k);S=sym(plus(C,sgn(ytB)))
    e22=ep+80*U**2*(mag(C)+mag(ytB))+(mag(Y).T@er)*(1+2e-11)
    e22=(e22+e22.T)*(.5+4*U)+1e-250
    inv=1/np.sqrt(weight);n=len(A[0]);v,u=inv[:n],inv[n:]
    rows=np.r_[v*(er@u),u*(er.T@v+e22@u)]*(1+1e-9)+1e-245
    if not np.all(np.isfinite(rows)):raise ArithmeticError("nonfinite congruence charge")
    return S,rows,neg,cert
