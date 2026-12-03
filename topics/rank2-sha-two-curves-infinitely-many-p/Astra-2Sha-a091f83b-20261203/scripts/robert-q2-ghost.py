import sys, math, time
from functools import lru_cache
import numpy as np
from pathlib import Path
p=int(sys.argv[1]);workdir=Path(sys.argv[2]);assert p in (7,11)
q=p*p;N=q-1
def red(a):
    r=np.rint(np.real(a)); i=np.rint(np.imag(a))
    if np.max(np.abs(a-r-1j*i),initial=0)>0.00001:raise ArithmeticError('roundoff')
    return r%p+1j*(i%p)
def arr(n):return np.zeros(n,dtype=complex)
def pad(x,n):
    y=arr(n);h=min(len(x),n);y[:h]=x[:h];return y
def one(n):x=arr(n);x[0]=1;return x
def var(n):x=arr(n);x[1]=1;return x
def exact_int_convolution(x,y):
    x=np.asarray(x,dtype=np.int64);y=np.asarray(y,dtype=np.int64)
    if len(x)*len(y)<=35000:
        return np.convolve(x,y)
    count=len(x)+len(y)-1
    assert min(len(x),len(y))*int(x.max())*int(y.max())<2**32
    enc1=lambda a:int.from_bytes(a.astype('<u4').tobytes(),'little')
    out=(enc1(x)*enc1(y)).to_bytes(4*count,'little')
    return np.frombuffer(out,dtype='<u4').astype(np.int64)
def exact_mm(a,b):
    ar=a.real.astype(np.int64);ai=a.imag.astype(np.int64)
    br=b.real.astype(np.int64);bi=b.imag.astype(np.int64)
    return (ar@br-ai@bi)+1j*(ar@bi+ai@br)
def mul(a,b,n):
    a=a[:n];b=b[:n]
    nn=np.flatnonzero(a);mm=np.flatnonzero(b)
    if not len(nn) or not len(mm):return arr(n)
    i,j=nn[0],mm[0]
    if i+j>=n:return arr(n)
    x=a[i:nn[-1]+1];y=b[j:mm[-1]+1]
    xr=x.real.astype(np.int64);xi=x.imag.astype(np.int64)
    yr=y.real.astype(np.int64);yi=y.imag.astype(np.int64)
    ac=exact_int_convolution(xr,yr);bd=exact_int_convolution(xi,yi)
    xy=exact_int_convolution(xr+xi,yr+yi)
    z=((ac-bd)%p)+1j*((xy-ac-bd)%p)
    out=arr(n);lim=min(n-i-j,len(z));out[i+j:i+j+lim]=z[:lim];return out
def iv(a,n):
    assert a[0]==1
    x=np.array([1.0+0j])
    while len(x)<n:
        t=min(n,len(x)*2)
        h=-mul(a,x,t);h[0]+=2;x=mul(x,red(h),t)
    return x
def sqrt1(a,n):
    x=one(1)
    while len(x)<n:
        m=min(2*len(x),n);x=red(((p+1)//2)*(pad(x,m)+mul(a,iv(x,m),m)))
    return x
def deriv(a,n):
    return pad(red(a[1:]*np.arange(1,len(a))),n)
def compose(f,g,n):
    if n<=1:return pad(f,n)
    f=pad(f,n);g=pad(g,n);assert g[0]==0
    r=int(math.sqrt(n))+1
    b=[one(n)]
    for _ in range(r):b.append(mul(b[-1],g,n))
    mat=np.zeros(((n+r-1)//r,r),dtype=complex);mat.flat[:n]=f
    blocks=red(exact_mm(mat,np.stack(b[:-1])));z=blocks[-1]
    for v in blocks[-2::-1]:z=red(mul(z,b[-1],n)+v)
    return z
def rev(f,n):
    h=var(2)
    while len(h)<n:
        m=min(2*len(h)-1,n);hh=pad(h,m);t=var(m)
        fh=compose(f,hh,m);fh1=compose(deriv(f,m),hh,m)
        h=red(hh-mul(red(fh-t),iv(fh1,m),m))
    return h
def ga(x,y,m):return (x[0]*y[0]-x[1]*y[1])%m,(x[0]*y[1]+x[1]*y[0])%m
def gp(x,n,m):
    y=(1,0)
    while n:
        if n%2:y=ga(y,x,m)
        x=ga(x,x,m);n//=2
    return y
def cinv(z):
    a,b=int(z.real),int(z.imag);f=pow((a*a+b*b)%p,-1,p)
    return (a*f%p)+1j*(-b*f%p)
def charts(D):
    n=D+3;t=var(n);o=one(n);m=p
    while m*m<=D+4:m*=p
    def addition(u,v):
        uu=mul(u,u,n);vv=mul(v,v,n)
        su=sqrt1(red(o+4*mul(uu,uu,n)),n);sv=sqrt1(red(o+4*mul(vv,vv,n)),n)
        return mul(red(mul(u,sv,n)+mul(v,su,n)),iv(red(o-4*mul(uu,vv,n)),n),n)
    @lru_cache(None)
    def mult(j):
        if j<0:return red(-mult(-j))
        if j==0:return arr(n)
        if j==1:return t
        a=mult(j//2);a=addition(a,a)
        return addition(a,t) if j%2 else a
    def end(ab):
        a,b=[(x+m//2)%m-m//2 for x in ab]
        return addition(mult(a),red(1j*mult(b)))
    wt=arr(n)
    for a in range(p):
        for b in range(p):
            if a or b:wt=red(wt+cinv(a+1j*b)*end(gp((a,b),m*m,m)))
    wt=red(-wt)
    tw=rev(wt,n)
    assert np.all(compose(wt,tw,n)==t)
    k=pow(1+p*p,-1,m)
    hs=[compose(wt,compose(end(g),tw,n),n) for g in [(1+p,0),((1-p*p)*k,2*p*k)]]
    for h in hs:assert h[1]==1 and all(h[j]==0 for j in range(2,n) if (j-1)%N)
    return tw,hs
muls=np.zeros((q,q),dtype=np.int16);adds=np.zeros_like(muls)
def enc(x):return (np.rint(x.real).astype(np.int64)%p+p*(np.rint(x.imag).astype(np.int64)%p)).astype(np.int16)
def dec(x):return (x%p)+1j*(x//p)
for x in range(q):
 for y in range(q):
    muls[x,y]=enc(np.array(dec(x)*dec(y)));adds[x,y]=enc(np.array(dec(x)+dec(y)))
negs=np.array([enc(np.array(-dec(x))) for x in range(q)])
invs=np.array([0]+[np.flatnonzero(muls[x]==1)[0] for x in range(1,q)])
def mm(a,b):return enc(exact_mm(dec(a),dec(b)))
def sub(a,b):return adds[a,negs[b]]
def rref(A):
    A=A.copy();piv=[];i=0
    for j in range(A.shape[1]):
        zz=np.flatnonzero(A[i:,j])
        if len(zz)==0:continue
        b=i+zz[0];A[[i,b]]=A[[b,i]];A[i]=muls[invs[A[i,j]],A[i]]
        scale=A[:,j].copy();scale[i]=0
        A=sub(A,muls[scale[:,None],A[i,None,:]])
        piv.append(j);i+=1
        if i==A.shape[0]:break
    return A[:i],piv
def quotient_basis(cols):
    rr,piv=rref(cols.T);n=cols.shape[0]
    free=[j for j in range(n) if j not in piv]
    def proj(x):
        x=x.copy()
        for i,j in enumerate(piv):x=sub(x,muls[x[j],rr[i]])
        return x[free]
    return free,proj
def powers(u,m,L):
    z=one(L)
    while m:
        if m%2:z=mul(z,u,L)
        u=mul(u,u,L);m//=2
    return z
def action(D,ls,h):
    n=len(ls);g=np.zeros((n,n),dtype=np.int16)
    pol=h[1:D+1:N];lim=len(pol);hs=[pol,red(np.conj(pol))]
    for col,(n0,b) in enumerate(ls):
        m=n0
        while m<=D:
            dp=red(hs[b]*(1+N*np.arange(lim))); cs=mul(powers(hs[b],m-1,lim),dp,lim)
            for row,(a,k) in enumerate(ls):
                if b==k and a>=m and (a-m)%N==0:
                    g[row,col]=adds[g[row,col],enc(np.array(cs[(a-m)//N]))]
            m*=p;b=1-b
    return sub(g,np.eye(n,dtype=np.int16))
def quotient(D):
    tw,hs=charts(D)
    ls=[(n,0 if n%N==1 else 1) for n in range(1,D+1) if n%p and n%N in (1,p)]
    tc,ta=[action(D,ls,h) for h in hs];n=len(ls);assert np.all(mm(tc,ta)==mm(ta,tc))
    tc2,ta2,tca=mm(tc,tc),mm(ta,ta),mm(tc,ta)
    cubes=np.concatenate([mm(tc2,tc),mm(tc2,ta),mm(ta2,tc),mm(ta2,ta)],axis=1)
    free,Q=quotient_basis(cubes);print('cutoff',D,'ghosts',n,'quotient',len(free),flush=True)
    assert len(free)<=12
    if len(free)<12:return None
    basis,_=quotient_basis(np.concatenate([tc,ta],axis=1));assert len(basis)==2
    M=np.stack([Q(g[:,j]) for j in basis for g in (np.eye(n,dtype=np.int16),tc,ta,tc2,tca,ta2)],axis=1)
    rr,piv=rref(np.concatenate([M,np.eye(12,dtype=np.int16)],axis=1))
    assert piv==list(range(12))
    return tw,ls,Q,rr[:,12:]
def read_raw(d,D,tw):
    n=D+2;groups=[[],[]]
    for line in open(workdir / ('q2marks-%d-%d.txt'%(p,d))):
        vals=list(map(int,line.split()));s,m=vals[:2];f=dec(np.array(vals[2:]))
        for _ in range(m):groups[s==-1].append(f)
    def product(xs):
        while len(xs)>1:
            ys=[]
            for j in range(0,len(xs)-1,2):
                ys.append(mul(xs[j],xs[j+1],min(n,len(xs[j])+len(xs[j+1])-1)))
            if len(xs)%2:ys.append(xs[-1])
            xs=ys
        return pad(xs[0],n)
    g,h=[product(xs) for xs in groups];F=mul(g,iv(h,n),n)
    negt=np.ones(n);negt[1::2]=-1
    R=mul(red(F*negt),iv(F,n),n)
    R=compose(R,tw,n);f=mul(deriv(R,n),iv(R,n),n)
    return f
def main():
    D=4*N;res=None
    while D<=16*p**3:
        res=quotient(D)
        if res:break
        D*=2
    if res is None:raise ArithmeticError('cutoff too small')
    tw,ls,Q,Mi=res;obs=[];allcols=[]
    for d in (137,219):
        f=read_raw(d,D,tw);values=enc(np.array([np.conj(f[n-1]) if b else f[n-1] for n,b in ls]))
        a=mm(Mi,Q(values));print('d',d,'module coordinates',a,flush=True)
        assert a[0]==a[6]==a[2]==a[8]==0
        allcols.append(a);obs.append((a[[1,7]],a[[5,11]]))
    (b1,a1),(b2,a2)=obs
    determinant=lambda x,y:sub(muls[x[0],y[1]],muls[x[1],y[0]])
    assert determinant(b1,b2)==0 and determinant(a1,a2)==0
    mixed=sub(determinant(b1,a2),determinant(b2,a1));print('three degree-3 wedge coefficients',[(j,dec(sub(determinant(allcols[0][[1,7]],allcols[1][[j,6+j]]),determinant(allcols[1][[1,7]],allcols[0][[j,6+j]])))) for j in (3,4,5)],flush=True);print('mixed determinant encoded',mixed,'in residue field',dec(mixed),flush=True)
    mons=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    # Degree four is known from two-jets only if both inputs begin in degree two.
    if not any(allcols[d][u] for d in (0,1) for u in (1,2,7,8)):
        coeffs=[0]*5
        for u in range(3,6):
            for v in range(3,6):
                exponent=mons[u][1]+mons[v][1]
                term=determinant(allcols[0][[u,u+6]],allcols[1][[v,v+6]])
                coeffs[exponent]=adds[coeffs[exponent],term]
        print('five degree-4 wedge coefficients', [dec(x) for x in coeffs],flush=True)
if __name__=='__main__':main()

