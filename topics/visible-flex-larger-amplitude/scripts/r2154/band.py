from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2146/higher.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:11319]
print(prefix+r'''
from flint import arb,arb_mat,ctx
import sys,ctypes,subprocess
src=sys.modules[__name__]
ctx.prec=256
def dyadic(x):
    p,q=float(x).as_integer_ratio()
    return arb(p)/q


def corrected(basis,D,K):
    X,R=dyadic(src.X),dyadic(src.geom.R)
    rx,rxx=map(dyadic,src.seam)
    def cheb(l,side,d):
        if d==0:return arb(side**l)
        if d==1:return 2*side**(l+1)*l*l/X
        return 4*side**l*l*l*(l*l-1)/(3*X*X)
    J=arb_mat([[cheb(l,s,h) for l in range(6)] for s in (-1,1) for h in range(3)]).inv()
    result=[]
    for m,L in enumerate(basis):
        assert L.shape[0]==D+K+1
        d1=[(m+2*j*(j+m+1))/R for j in range(K)]
        d2=[(m*(m-1)+(4*m+2)*j*(j+m+1)+2*j*(j-1)*(j+m+1)*(j+m+2))/(R*R) for j in range(K)]
        rows=[]
        for side in (-1,1):
            for d in range(3):
                active=side==1 or (m%2==0 and d in (0,2)) or (m%2==1 and d==1)
                target=([arb(1)]*K,[rx*v for v in d1],[rx*rx*e+rxx*v for e,v in zip(d2,d1)])[d] if side==1 else [arb(0)]*K
                rows.append([cheb(l,side,d) if active else arb(0) for l in range(D+1)]+[-v for v in target])
        C=J*(arb_mat(rows)*arb_mat([[dyadic(v) for v in row] for row in L]))
        A=L.copy()
        for j in range(6):
            for k in range(A.shape[1]):
                v=dyadic(L[j,k])-C[j,k]
                a=float(v)
                assert abs(v-dyadic(a))<arb(1)/10**13*(1+abs(v))
                A[j,k]=a
        result.append(A)
    return result


def load_inputs():
    frozen=src.get_file(16567381659,"7f31054ada06236aa203c5cd5dbae3db5b5651669caa11344d3593d2e7e98865")
    raw=frozen.read("geometry-spaces.npz")
    assert hashlib.sha256(raw).hexdigest()=="244d228fa488a0916809c4bc3fa90e51de36609ea71279b5443eb98f0492b668"
    cfgs=[(src.d,src.m,src.k),(src.Do,src.Mo,src.Ko),(59,57,32)]
    with np.load(io.BytesIO(raw),allow_pickle=False) as f:
        src.L0,src.Lo,src.Lprev=[corrected([f[f"g{g}_m{m}"] for m in range(M+1)],D,K) for g,(D,M,K) in enumerate(cfgs)]

load_inputs()
from scipy.sparse import csr_matrix,hstack
from scipy.linalg import cholesky_banded,cho_solve_banded
from scipy.interpolate import BSpline
PACK=r"""
#include <stdint.h>
#include <stdlib.h>
void scatter(int N,int L,int f,int g,double *D,double *T,int32_t *M,double *S){
    int K=3*L,nw=6*K;
    for(int n=0;n<N;n++) for(int d=0;d<6 && n+d<N;d++){
        for(int i=0;i<L;i++){
            int r=(n+d)*K+f*L+i;
            if(!S[r])continue;
            for(int j=0;j<L;j++){
                int c=n*K+g*L+j;
                if(r<c || !S[c])continue;
                int a=M[r],b=M[c];
                if(b>a){int z=a;a=b;b=z;}
                if(a-b>=nw || b<0 || a>=N*K)abort();
                D[(long)b*nw+(a-b)]+=S[r]*S[c]*T[(((long)n*6+d)*L+i)*L+j]*(a==b && r!=c ? 2.:1.);
            }
        }
    }
}
"""
def build():
    Path('pack.c').write_text(PACK)
    subprocess.run(['gcc','-O3','-std=c11','-march=native','-fPIC','-shared','pack.c','-o','pack.so'],check=True)
    f=ctypes.CDLL('./pack.so').scatter
    f.argtypes=[ctypes.c_int]*4+[ctypes.c_void_p]*4;f.restype=None
    return f
scatter=build()
def geom_knots(n,R):
    s=np.arange(n+1)/n
    x=(s-.38*np.sin(2*np.pi*s)/(2*np.pi))*R
    x[[0,-1]]=0.,R
    return x
def new_grid(nx,ny,L,p,shift):
    xx=geom_knots(nx,X);yy=geom_knots(ny,geom.R)
    def nodes(x):
        v=(np.arange(p)+shift)/p
        return np.r_[0.,(x[:-1,None]+np.diff(x)[:,None]*v).ravel(),x[-1]]
    a=L*3+5 if shift==.5 else L*4+9
    return nodes(xx),nodes(yy)/geom.R,np.r_[0.,(np.arange(a)+shift)/a,1.]*np.pi/2
def spline(e):return BSpline(np.r_[np.zeros(5),e,np.full(5,e[-1])],np.eye(len(e)+4),5)
def rawbasis(nx,ny,L,grid):
    x,y,q=grid;R=geom.R
    ex=geom_knots(nx,X);ey=geom_knots(ny,R)
    S=spline(ex);D=spline(ey)
    def J(F,t):return np.stack([F(t,nu=u) for u in range(3)])
    a,b=seam
    A=np.array([[1,0,0],[0,a,0],[0,b,a*a]])
    J1=J(S,X)[:,-3:];J2=J(D,R)[:,::-1][:,:3]
    M=np.linalg.solve(J1,A@J2)
    N=nx+ny+7
    I=np.arange(N*3*L,dtype=np.int32).reshape(N,3,L)
    loc=I.copy();mult=np.ones_like(I,dtype=float)
    # Collapse the two endpoint jets towards the interior of the band.
    loc[0,:2]=I[1,:2]
    mult[0,2]=0.;loc[1,2]=I[2,2];mult[1,2]=ex[1]/(ex[1]+ex[2])
    mult[-3:]=0.
    mult[-3,:2,0]=1.;mult[-2,:2,0]=ey[1]/(ey[1]+ey[2])
    loc[-2,:2,0]=I[-3,:2,0]
    mult[-1,2,0]=mult[-2,2,0]=mult[-3,2,0]=mult[-3,2,1]=1.
    loc[-1,2,0]=I[-2,2,0]
    funcs=[]
    for h in range(3):
        t=S(x,nu=h);out=np.zeros((len(x)+len(y),N))
        out[:len(x),:nx+2]=t[:,:-3]
        out[:len(x),nx+2:nx+5]=t[:,-3:]@M
        out[len(x):,nx+2:]=D(y*R,nu=h)[:,::-1]
        funcs.append(out)
    return funcs,loc.ravel(),mult.ravel()
class Band:
    def __init__(self,cfg,grid):
        self.grid=grid
        nx,ny,L=cfg
        self.L=L
        U,self.loc,self.mult=rawbasis(nx,ny,L,grid)
        x,y,q=grid
        self.N=U[0].shape[1];self.n=self.N*3*L
        self.raw=U
        s=len(x)
        V=U[0].copy()
        V[s+1:]/=(y[1:,None]*geom.R)
        V[s]=U[1][s]
        self.D=[csr_matrix(e) for e in [U[1],V]]
        self.Q=[];self.mm=[]
        for h in range(3):
            m=np.arange(int(h!=2),2*L,2)[:,None];w=m*q
            self.Q.append([np.sin(w) if h==1 else np.cos(w),m*np.cos(w) if h==1 else -m*np.sin(w)])
            self.mm.append(m)
        self.b=self.reduce(np.outer(U[0][0],np.r_[np.ones(L),np.zeros(2*L)]).ravel())
        self.O=higher(grid,L0,d,k)
    def reduce(self,g):
        return np.bincount(self.loc,weights=self.mult*g,minlength=self.n)
    def real(self,z,full=False):
        x,y,q=self.grid
        Z=(z[self.loc]*self.mult).reshape(self.N,3,self.L)
        out=np.zeros((len(x)+len(y),len(q),6,3))
        for h in range(3):
            b,c=self.Q[h]
            m=self.mm[h].T
            d,e=[T@Z[:,h] for T in self.D]
            out[:,:,1,h]=d@b;out[:,:,2,h]=e@c
            if full:
                U,_,W=self.raw
                p=U@Z[:,h];v=W@Z[:,h]
                s=len(x);u=d.copy();w=-p*m*m
                r=y[1:,None]*geom.R
                u[s+1:]=(d[s+1:]-e[s+1:])/r
                w[s+1:]=(d[s+1:]-m*m*e[s+1:])/r
                u[s]=v[s]/2;w[s]=(1.-m*m/2)*v[s]
                out[:,:,0,h]=p@b;out[:,:,3,h]=v@b
                out[:,:,4,h]=u@c;out[:,:,5,h]=w@b
        return out
    def adj(self,V):
        rhs=np.zeros((self.N,3,self.L))
        for h in range(3):
            for l in range(2):
                rhs[:,h]+=self.D[l].T@(V[:,:,h,l]@self.Q[h][l].T)
        return self.reduce(rhs.ravel())
    def blocks(self):
        # Four radial products per entry on each of the six subdiagonals.
        I=np.arange(self.N)[:,None]+np.arange(6)[None,:]
        bases=[]
        for a in self.D:
            for b in self.D:
                left=a[:,np.minimum(I.ravel(),self.N-1)]
                right=b[:,np.repeat(np.arange(self.N),6)]
                bases.append(left.multiply(right).T)
        return hstack(bases,format='csr')
    def form(self,V):
        W=self.blocks()
        L=self.L
        ab=np.zeros((self.n,18*L))
        for f in range(3):
            for g in range(3):
                n=V.shape[0];mom=np.empty((4,n,L,L))
                for u in range(2):
                    for v in range(2):
                        k=np.einsum("ijr,ijr->ij",V[:,:,:,f,u],V[:,:,:,g,v])
                        for j in range(0,n,96):
                            h=k[j:j+96,None,:]
                            mom[2*u+v,j:j+96]=(self.Q[f][u]*h)@self.Q[g][v].T
                R=np.ascontiguousarray(W@mom.reshape(4*n,-1))
                scatter(self.N,L,f,g,ab.ctypes.data,R.ctypes.data,self.loc.ctypes.data,self.mult.ctypes.data)
                del R,mom
        return ab.T
    def solve(self,V,mu):
        H=self.form(V)
        diag=np.maximum(H[0],1.e-6)
        H[0]+=mu*diag
        chol=cholesky_banded(H,lower=True,overwrite_ab=True,check_finite=False)
        def inv(z):return cho_solve_banded((chol,True),z,check_finite=False)
        s=inv(self.b)
        def project(x):return x-s*((self.b@x)/(self.b@s))
        return lambda r:project(inv(-self.adj(np.einsum('ijr,ijrhl->ijhl',r,V))))

def stats(r):
    a,b,c=r.transpose(2,0,1)
    z=.5*(abs(a+c)+np.hypot(a-c,np.sqrt(2)*b))
    ix=np.unravel_index(z.argmax(),z.shape)
    return [float(z.max()),float(np.sqrt(np.mean(dot(r,r)))),int(ix[0]),int(ix[1])]
def train(A,B,itmax=6):
    O=A.O
    steps=[(2,1.,3e-12),(2,1.,3.e-13),(3,.8,2e-13),(4,.6,3e-13),(6,.4,7e-13),(9,.22,1.e-12)]
    z=np.zeros(A.n);U=B;Z=[z.copy()];hist=[];start=time.monotonic()
    print('BEFORE_TRAIN',stats(O.residual(B)),flush=True)
    for i,(p,h,mu) in enumerate(steps[:itmax]):
        r,J=O.residual(U,True)
        w=dot(r,r);s=w.mean()+1.e-24
        beta=np.minimum(5.e3,(1.+w/s)**(.25*p-.5))
        W=J*beta[:,:,None,None,None]
        solve=A.solve(W,mu)
        y=solve(r*beta[:,:,None])
        d=A.real(y)
        linear=np.einsum('ijrhl,ijlh->ijr',J,d[:,:,1:3])
        q=O.residual(U+d)-r-linear
        u=solve(q*beta[:,:,None])
        del solve
        z+=h*y+h*h*u
        Z.append(z.copy())
        U=B+A.real(z)
        hist.append([p,h,mu,stats(r+linear),stats(O.residual(U)),float(abs(z@A.b))])
        assert abs(z@A.b)<1.e-11
        print('TRAINED',i,hist[-1],time.monotonic()-start,flush=True)
        np.savez_compressed('coupled-state.npz',Z=Z)
        Path('coupled-progress.json').write_text(json.dumps(hist)+'\n')
    return Z,hist
def one(cfg,t):
    print("BAND",cfg,t,flush=True)
    A=Band(cfg,new_grid(*cfg,4,.5))
    B=A.O.baseline(t)
    del A.O.baseline
    Z,hist=train(A,B)
    del B,A
    T=Band(cfg,new_grid(*cfg,6,.237))
    ref=T.O.baseline(t)
    del T.O.baseline
    records=[]
    for i,z in enumerate(Z):
        diff=T.real(z,True)
        u=T.O.inspect(ref+diff,ref)
        records.append(u)
        print('PHYSICAL',i,json.dumps(u),flush=True)
    data=dict(cfg=cfg,t=t,hist=hist,audit=records)
    Path('coupled-report.json').write_text(json.dumps(data)+'\n')
    np.savez_compressed('coupled-state.npz',cfg=cfg,t=t,Z=Z)
    print('FINISHED_COUPLED',len(records),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest())
if __name__=="__main__":
    j=int(os.environ["SECTION"])
    cfg=[(90,62,35),(140,96,51),(214,144,70),(276,180,88)][j%4]
    t=[.015225383132953851,.51953125][j//4]
    one(cfg,t)
''',end="")
