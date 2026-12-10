"""Prove simultaneous subspaces from both 357-dimensional nodal terminals."""
import hashlib
import io
from pathlib import Path
import sys
import zipfile
import numpy as np

N=357
def load(path):
    data=Path(path).read_bytes()
    if path.endswith('.npz'): raw=data
    else:
        if hashlib.sha256(data).hexdigest()!='5443fa5e4c56733f3ee5806ff5eae5e0b5811b3ca9495c66c636959538d67cdb':
            raise ValueError('expected the joint output of 48569350294')
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            raw=z.read(next(p for p in z.namelist() if p.endswith('common-nodal-spectrum.npz')))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:a,b=z['corners']
    for m in (a,b):
        assert m.dtype==np.float64 and m.shape==(N,N) and np.array_equal(m,m.T)
        assert abs(m).max()<32
    return a,b

# For each product split integers into three signed digits. Each dot is
# exact in int64: 357 * (2**24-1)**2 < 2**57. Truncating nine digit
# products separately after the dot loses <9 units per entry.
S=1<<55
R=1<<24
def fix(x):
    assert np.all(np.isfinite(x)) and abs(x).max()<128
    return (x*S).astype(np.int64)

def parts(x):
    return (x%R,(x//R)%R,x//(R*R))

def prod(x,y):
    aa,bb=parts(x),parts(y)
    # floor of each digit pair separately, add in Python integers
    r=np.zeros(x.shape,object)
    for i,v in enumerate(aa):
        for j,w in enumerate(bb):
            u=v@w
            shift=55-24*(i+j)
            r+=((u>>shift).astype(object) if shift>=0 else u.astype(object)*(1<<(-shift)))
    return r

def bound(x):
    y=abs(x.astype(object))
    return max(int(y.sum(axis=0).max()),int(y.sum(axis=1).max()))

def spectrum(x):
    d,q=np.linalg.eigh(x)
    X,Q,D=map(fix,(x,q,d))
    # The trial X/S differs from x by at most N/S in operator norm.
    # Keep all bounds below as integer multiples of S**(-1).
    e=bound(prod(Q,Q.T)-S*np.eye(N,dtype=np.int64))+9*N
    r=bound(prod(X,Q)-Q.astype(object)*D.astype(object)//S)+10*N
    assert e<S//100
    ma=bound(X);dd=max(abs(int(k)) for k in D)
    err=N+1+((ma*e*S+r*(S+e)*S+dd*e*(2*S+e))//(S*S))
    return D.astype(object),err

# Unit-rounding of the original exact rational corners to binary64 costs
# <2**-48 per entry by |x|<32. The next truncation costs <1/S.
conv=129*N
def sandwich(a,b,y,u,v,sign):
    Y=fix(y)
    def gap(x,w):
        z=fix(w).astype(object)
        return bound((fix(x).astype(object)-Y)*S-sign*2*np.outer(z,z))//S+1
    return max(gap(a,u),gap(b,v))+conv

lev=[1.,.20,.1,.01,.001,.0001,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,0.]
def main(path):
    a,b=load(path)
    m=(a+b)/2
    d,V=np.linalg.eigh((a-b)/2)
    u=V[:,-1]*np.sqrt(d[-1]); v=V[:,0]*np.sqrt(-d[0])
    def record(label,y,cost):
        assert np.array_equal(y,y.T)
        d,r=spectrum(y);r+=cost
        lo=[int(i)-r for i in d]; hi=[int(i)+r for i in d]
        p=next((j for j in range(N) if lo[j]>0),N)
        q=next((j for j in range(N) if hi[j]>=0),N)
        def counts(w):
            return [sum(i>int(t*S) for i in w) for t in lev]
        print(label,'error',r,'firstPositive',p,'firstPossible',q,
              'bracket',lo[max(0,q-1):p+1],hi[max(0,q-1):p+1],
              'extreme',lo[0],hi[-1],lo[-1],'lower',counts(lo),'upper',counts(hi),flush=True)
    print('scale',S,'levels',lev,flush=True)
    record('A',a,conv-N);record('B',b,conv-N)
    record('middle',m,conv+N*256)
    for t in (0.,-.25,.25,-.75,.75,-1.5,1.5):
        U=np.cosh(t)*u+np.sinh(t)*v
        W=np.sinh(t)*u+np.cosh(t)*v
        pen=np.outer(U,U)+np.outer(W,W)
        record('low:'+str(t),m-pen,sandwich(a,b,m-pen,U,W,1))
        record('up:'+str(t),m+pen,sandwich(a,b,m+pen,W,U,-1))

if __name__=='__main__':main(sys.argv[1])
