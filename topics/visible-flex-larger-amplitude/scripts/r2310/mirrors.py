from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2222/arc.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10643]
print(prefix+r'''import sys
from fractions import Fraction
from flint import arb,arb_mat,ctx
src=sys.modules[__name__]
def loaded():
    def unpack(n,sha,mem):
        p=src.get_file(n,sha).read(mem)
        with np.load(io.BytesIO(p),allow_pickle=False) as z:return {k:z[k] for k in z.files}
    cs=unpack(16567381659,"7f31054ada06236aa203c5cd5dbae3db5b5651669caa11344d3593d2e7e98865","geometry-spaces.npz")
    fine=unpack(16564689306,"a47856ee74ce7b3d821fb64fd51acd26f9f6844bb4baee0ed6b137afd264fd9a","coupled-state.npz")
    cfg=[(src.d,src.m,src.k),(src.Do,src.Mo,src.Ko),(59,57,32)]
    bases=[[cs[f"g{i}_m{m}"] for m in range(M+1)] for i,(D,M,K) in enumerate(cfg)]
    zs=[(src.zinit.reshape(1,-1),src.told,"first"),(src.zold,src.told,"later"),(fine["U"],fine["t"],"all")]
    return cfg,bases,zs


from flint import nmod_poly
from functools import lru_cache
p=10000019
assert all(p%j for j in range(2,math.isqrt(p)+1))
def inv(a):return pow(int(a)%p,-1,p)
@lru_cache(None)
def denom(z):return inv(1<<z)
def ex(x):
    n,d=float(x).as_integer_ratio()
    return (n%p)*denom(d.bit_length()-1)%p
def array(x):return np.frompyfunc(ex,1,1)(np.asarray(x)).astype(np.int64)
def inverse(A):
    n=len(A)
    Y=np.column_stack([A,np.eye(n,dtype=np.int64)])%p
    for i in range(n):
        j=i+np.flatnonzero(Y[i:,i])[0]
        Y[[j,i]]=Y[[i,j]]
        Y[i]=Y[i]*inv(Y[i,i])%p
        v=Y[:,i].copy();v[i]=0
        Y=(Y-v[:,None]*Y[i])%p
    assert np.array_equal((A@Y[:,n:])%p,np.eye(n))
    return Y[:,n:]
sx=inv(ex(X));rr=inv(ex(geom.R))
rx,rxx=map(ex,seam)
def ch(l,s,d):
    if d==0:return pow(s,l,p)
    if d==1:return 2*s**(l+1)*l*l*sx%p
    return 4*s**l*l*l*(l*l-1)*inv(3)*sx*sx%p
J=inverse(np.array([[ch(l,s,d) for l in range(6)] for s in (-1,1) for d in range(3)],dtype=np.int64))
def repair(L,D,K,m):
    d1=[(m+2*j*(j+m+1))*rr%p for j in range(K)]
    d2=[(m*(m-1)+(4*m+2)*j*(j+m+1)+2*j*(j-1)*(j+m+1)*(j+m+2))*rr*rr%p for j in range(K)]
    A=[]
    for side in (-1,1):
        for d in range(3):
            active=side==1 or (m%2==0 and d in (0,2)) or (m%2==1 and d==1)
            target=([1]*K,[rx*v%p for v in d1],[(rx*rx*v+rxx*u)%p for u,v in zip(d1,d2)])[d] if side==1 else [0]*K
            A.append([ch(l,side,d) if active else 0 for l in range(D+1)]+[-v for v in target])
    T=array(L)
    T[:6]=(T[:6]-J@((np.array(A)@T)%p))%p
    return T

def radial(D,K,m):
    x=(2*array(xk[1:])*sx-1)%p
    one=np.ones_like(x)
    v=[one,x];a=[0*one,one];b=[0*one,0*one]
    for j in range(2,D+1):
        b.append((4*a[-1]+2*x*b[-1]-b[-2])%p)
        a.append((2*v[-1]+2*x*a[-1]-a[-2])%p)
        v.append((2*x*v[-1]-v[-2])%p)
    basis=[np.asarray(v).T,np.asarray(a).T*(2*sx%p)%p,np.asarray(b).T*(4*sx*sx%p)%p]
    y=array(yk[1:])*rr%p
    # P_j^(0,m)(2y^2-1) y^m = sum_l (-1)^(j-l) C(j,l) C(j+m+l,j) y^(2l+m)
    z=np.array([[(-1)**(j-l)*math.comb(j,l)*math.comb(j+m+l,j)%p if l<=j else 0 for l in range(K)] for j in range(K)],dtype=np.int64)
    powy=[np.ones_like(y)]
    for j in range(2*K+m):powy.append(powy[-1]*y%p)
    for d in range(3):
        A=np.array([powy[max(0,u-d)]*(1 if d==0 else u if d==1 else u*(u-1))%p for u in range(m,m+2*K,2)])
        cap=(z@A)%p*pow(rr,d,p)%p
        h=np.zeros((len(x)+len(y),D+K+1),dtype=np.int64)
        h[:len(x),:D+1]=basis[d];h[len(x):,D+1:]=cap.T
        basis[d]=h
    return basis
def angular(m,h,j):
    if not j:return ((0,m) if h==1 else (1,0))
    co=[1,0,-1,0][m%4];si=[0,1,0,-1][m%4]
    return (si,m*co) if h==1 else (co,-m*si)
def add(A,w,m,h):
    for j in range(2):
        u,v=angular(m,h,j)
        if u:
            if h==2:cols=(1,3,5)
            else:
                assert h==j
                cols=(0,2,4)
            for k,x in zip(cols,(w[1]*u,w[2]*u,-m*m*u*w[0])):A[j,:,:,k]+=x
        if v:
            assert h==1-j
            A[j,:,:,6]+=v*w[0];A[j,:,:,7]+=v*w[1]
def spatial(cfg,bases,zs):
    n=len(xk)+len(yk)-2
    V=array(V0[:,:,1:]);U=array(U0[:,:,1:])
    U[:,:,-1,0]=V[:,:,-1,0];U[:,:,-1,1]=rx*V[:,:,-1,1]%p
    U[:,:,-1,2]=((rx*rx%p)*V[:,:,-1,2]+rxx*V[:,:,-1,1])%p
    old=np.concatenate([U,V],axis=2).reshape(78,n,3,26,3)
    first=np.zeros((2,78,n,8),dtype=np.int64)
    for h in range(3):
        for m in range(int(h!=2),26,2):add(first,[old[:,:,d,m,h] for d in range(3)],m,h)
    out=[]
    for ig,((D,M,K),basis,(raw,t,mode)) in enumerate(zip(cfg,bases,zs)):
        U=array(raw);off=0
        A=np.zeros((2,len(U),n,8),dtype=np.int64)
        R=[repair(z,D,K,m) for m,z in enumerate(basis)]
        T=[radial(D,K,m) for m in range(M+1)]
        for h in range(3):
            for m in range(int(h!=2),M+1,2):
                size=R[m].shape[1]
                H=(U[:,off:off+size]@R[m].T)%p;off+=size
                add(A,[(H@V.T)%p for V in T[m]],m,h)
        assert off==U.shape[1]
        out.append(A%p)
        print("BLOCK",ig,D,M,K,len(U),flush=True)
    return first%p,np.concatenate(out,axis=1)

def cardinal(x,t):
    y=array(t)
    assert len(np.unique(y))==len(y)
    dif=(x[:,None]-y)%p;pre=np.ones_like(dif);suf=np.ones_like(dif)
    for j in range(1,len(y)):
        pre[:,j]=pre[:,j-1]*dif[:,j-1]%p
        suf[:,-1-j]=suf[:,-j]*dif[:,-j]%p
    w=(pre*suf)%p;w[:,1::2]*=-1;w[:,1:-1]*=2
    return w%p
def basis(i,x,ts):
    a,b=[0,1,3,4][i:i+2]
    t=(a+(b-a)*x)*inv(4)%p
    R=np.array([[math.comb(25,l)*ex(w)*pow(int(u),l,p)*pow(1-int(u),25-l,p)%p for l,w in enumerate(wt[i])] for u in x],dtype=np.int64)
    A=cardinal(t,ts[0]);C=cardinal(t,ts[1])
    u,v,w=[T.sum(axis=1,keepdims=True)%p for T in (R,A,C)]
    return np.concatenate((R*((v*w)%p)%p,A*((u*w)%p)%p,C*((u*v)%p)%p),axis=1)
def test():
    cfg,bases,zs=loaded()
    base,additions=spatial(cfg,bases,zs)
    ts=[zs[0][1],zs[2][1]]
    n=24+sum(len(t)-1 for t in ts);degree=2*n
    x=np.arange(degree+1,dtype=np.int64)
    V=np.ones((len(x),len(x)),dtype=np.int64)
    for j in range(degree):V[:,j+1]=V[:,j]*x%p
    J=inverse(V)
    bad=[];summary=[]
    for i in range(3):
        Y=np.concatenate((base[:,26*i:26*(i+1)],additions),axis=1)
        W=basis(i,x,ts)
        assert W.shape[1]==Y.shape[1]
        assert W.shape[1]<50000
        jets=np.moveaxis((W@Y.reshape(2,len(Y[0]),-1)%p).reshape(2,len(x),-1,8),3,0)
        u,v,a,b,c,d,e,f=jets
        E=(u*u+v*v)%p;D=(a*u+b*v)%p
        L=(u*b-v*a)%p;N=(u*d-v*c)%p
        if i==0:
            E0,D0,L0,N0,e0,f0=[arr[:,0:1].copy() for arr in (E,D,L,N,e,f)]
            assert np.all(E0!=0) and np.all(e0!=0)
            print("NONFLAT",np.count_nonzero(np.all((N0==0)|(L0==0),axis=0)))
        obs=[(L*N0-N*L0)%p,(D*E0-E*D0)%p,(f*e0-e*f0)%p]
        pairs=[]
        for b0,v0 in enumerate(obs):
            c0=(J@v0)%p
            if i==0:
                assert not c0[:,0,:].any()
                c0=c0[:,1:,:]
            pairs.append([[nmod_poly(v.tolist(),p) for v in plane.T] for plane in c0])
        for k in range(E.shape[-1]):
            for j,h in [(0,0),(0,2),(2,0),(1,1),(1,2),(2,1),(2,2)]:
                F=pairs[j][0][k];G=pairs[h][1][k]
                top=max(int(F.degree())-(degree if j!=2 else n),int(G.degree())-(degree if h!=2 else n))+int(i==0)
                good=top==0 and int(F.gcd(G).degree())==0
                if not good:bad.append([i,k,j,h,int(F.degree()),int(G.degree()),int(F.gcd(G).degree())])
        summary.append([int(i),int(n),int(E.shape[-1]),len(bad)])
        print("REDUCED",summary[-1],bad[:8],flush=True)
    Path("coupled-report.json").write_text(json.dumps(dict(prime=p,n=n,counts=summary,exceptions=bad))+'\n')
    np.savez_compressed("coupled-state.npz",prime=p,count=summary)
    print("FINISHED_COUPLED",len(summary),hashlib.sha256(Path("coupled-state.npz").read_bytes()).hexdigest(),flush=True)
test()
''',end="")
