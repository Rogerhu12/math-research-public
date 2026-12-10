"""Entire lateral surface of a plate including both circular-to-flat joins."""
import hashlib,os,math,json
import numpy as np
from pathlib import Path
from scipy.special import betainc,beta
from scipy.linalg import null_space
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import brentq
from scipy.sparse import csr_matrix,diags,kron,vstack,hstack,block_diag,eye
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
word=int(os.environ["OPEN_SIDE"])
a,b=1.4,.005
S=.5*beta(.75,.5)
h=1+b+b*S
L=4.4
W=.035
def weight(beta):
    s=np.sin(beta)
    return 1+b/np.sqrt(np.maximum(1.e-300,s))+(a*b)**2/np.hypot(a*s,b*np.cos(beta))**3
def arclen(r,y):
    return [2*r*weight(r*r)] if r else [2*b]
arc=solve_ivp(arclen,[0,np.sqrt(np.pi/2)],[0.],method='DOP853',rtol=8e-14,atol=1.e-14,max_step=.012,dense_output=True)
D=2*arc.y[0,-1]
assert arc.success and D>5.94
def profile(t):
    v=np.minimum(t,D-t)
    beta=np.array([brentq(lambda r:arc.sol(r)[0]-max(0.,x),0.,np.sqrt(np.pi/2)+1.e-9,xtol=5.e-15)**2 for x in v])
    c=np.cos(beta)
    s=np.sin(beta)
    G=np.hypot(a*s,b*c)
    Y=W+s+.01*np.sqrt(s)+a*a*s/G
    Z=c+b*S*(1-betainc(.75,.5,np.minimum(1.,s*s)))+b*b*c/G
    k=np.where(v<1.e-11,0.,1/weight(beta))
    sg=np.sign(.5*D-t)
    return Y,Z*sg,c*sg,-s,-s*k,-c*sg*k

def angle(s,f):
    def ramp(x):
        t=(x+b)/(2*b)
        p=np.clip(t,0.,1.)
        z=betainc(5,5,p)
        return np.stack([(x+b)*z-b*betainc(6,5,p),z])
    t=.49*(ramp(s-.02)-2*ramp(s-L/2)+ramp(s-L+.02))
    p=.005*(1-f*f)
    u=f+p*np.cos(np.pi*s/L)
    return t[0]*u,t[1]*u-t[0]*p*np.pi/L*np.sin(np.pi*s/L)

def vec(*x):return np.stack(np.broadcast_arrays(*x),-1)
def dot(x,y):return (x*y).sum(-1)
def col(x):return x[:,None]
def hard(u,t,f):
    Y,Z,dY,dZ,rY,rZ=profile(t)
    Y,Z,dY,dZ,rY,rZ=[v[None,:] for v in (Y,Z,dY,dZ,rY,rZ)]
    X=u[:,None];s=X+np.zeros_like(Z)
    for _ in range(18):
        p,k=angle(s,f)
        s-=(s-Z*p-X)/(1-Z*k)
    p,k=angle(s,f)
    assert abs(s-Z*p-X).max()<1.e-11
    k=k/(1-Z*k)
    U=vec(np.cos(p),0,np.sin(p));N=vec(-np.sin(p),0,np.cos(p))
    def axis(s,y):
        q,_=angle(s,f)
        return np.array([np.cos(q),np.sin(q)])
    g=solve_ivp(axis,[0.,L],[0.,0.],method='DOP853',max_step=.009,rtol=5.e-13,atol=3.e-14,dense_output=True)
    assert g.success
    x,z=g.sol(s.ravel()).reshape((2,)+s.shape)
    E=vec(0.,1.,0.)
    lift=lambda t:t[...,None]
    P=vec(x,Y,z)+lift(Z)*N
    V=lift(dY)*E+lift(dZ)*(N+lift(p)*U)
    M=lift(k)*N
    A=lift(p*dZ)*M
    R=lift(rY)*E+lift(rZ)*(N+lift(p)*U)+lift((p*dZ)**2)*M
    return np.stack([P,U,V,M,A,R]).reshape(6,-1,3)


def basis(n,x,bound,odd=None):
    knots=np.r_[[0.]*5,np.linspace(0.,bound,n+1),[bound]*5]
    p=BSpline(knots,np.eye(n+5),5)
    C=np.eye(n+5)[:,3:-3]
    if odd is not None:
        t=[0,2] if odd else [1]
        z=np.zeros((n+5,3-len(t)))
        z[:3]=null_space(np.stack([p(0.,j)[:3] for j in t]))
        C=np.c_[z,C]
    return [p(x,i)@C for i in range(3)]
def tensor(n,m,x,v):
    B=basis(m,v,D)
    ops=[[] for _ in range(6)]
    for j in range(3):
        A=basis(n,x,L,j==0)
        fn=csr_matrix(np.eye(3)[j][:,None])
        for i,(s,t) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            ops[i].append(kron(kron(csr_matrix(A[s]),csr_matrix(B[t]),format='csr'),fn,format='csr'))
    return [hstack(d,format='csr') for d in ops]
def lift(y,n,m,p,r):
    v=np.linspace(0.,D,78);x=np.linspace(0.,L,73)
    U=basis(m,v,D)[0];V=basis(r,v,D)[0]
    B=np.linalg.lstsq(V,U,rcond=1.e-12)[0]
    start=0;out=[]
    for j in range(3):
        f=basis(n,x,L,j==0)[0]
        g=basis(p,x,L,j==0)[0]
        A=np.linalg.lstsq(g,f,rcond=1.e-12)[0]
        end=start+f.shape[1]*U.shape[1]
        M=y[start:end].reshape(f.shape[1],U.shape[1])
        out.append((A@M@B.T).ravel())
        start=end
    assert start==len(y)
    return np.concatenate(out)
def contraction(v):
    n=len(v)
    return csr_matrix((v.ravel(),np.arange(3*n),np.arange(0,3*n+1,3)),shape=(n,3*n))
def tube(X,N,r):
    d=X.reshape(-1,3);f=N.reshape(-1,3)
    sym=np.array([[-1.,1.,1.],[1.,-1.,1.],[-1.,-1.,1.]])
    V=np.concatenate([d]+[d*t for t in sym])
    W=np.concatenate([f]+[f*t for t in sym])
    tree=cKDTree(V)
    for j in range(0,len(d),96):
        sub=cKDTree(d[j:j+96])
        z=sub.sparse_distance_matrix(tree,2.,output_type="coo_matrix")
        a,b=z.row+j,z.col
        g=z.data>1e-7
        a,b=a[g],b[g]
        s=d[a]-V[b]
        q=dot(s,s)/np.maximum(2*np.maximum(abs(dot(f[a],s)),abs(dot(W[b],s))),1.e-15)
        if len(q):r=min(r,q.min())
    return r
class Side:
    def __init__(self,plate,grid,ops,n,m):
        self.plate=plate;self.x,self.v=grid;self.ops=ops;self.n=n;self.m=m
        self.tags=range(ops[0].shape[1])
        self.base=hard(self.x,self.v,plate)
        self.clear=np.tile(W+.12*np.minimum(1.,np.minimum(self.v,D-self.v)),len(self.x))
        self.wc=[.03,.01,.1,.02,.04,.008,.035,.08][word]
        self.rate=[.003,.0003,.0008,.00004,.0004,.0001,.00004,.00007][word]

    def ev(self,y,jac=False,audit=False):
        X,U,V,S,P,Q=[x+(t@y).reshape(-1,3) for t,x in zip(self.ops,self.base)]
        E,F,H=dot(U,U),dot(U,V),dot(V,V);det=E*H-F*F
        N=np.cross(U,V)/col(np.sqrt(det))
        l,m,n=dot(N,S),dot(N,P),dot(N,Q)
        t=np.sqrt(H/det);r=-F*t/H;s=1/np.sqrt(H)
        A=l*t*t+2*m*t*r+n*r*r;B=s*(m*t+n*r);C=n*s*s
        angle=.5*np.arctan2(2*B,A-C)+np.where(A+C<0,np.pi/2,0)
        R=t*np.cos(angle);T=r*np.cos(angle)+s*np.sin(angle)
        curvature=l*R**2+2*m*R*T+n*T*T
        if audit:
            self.gram=np.stack([E,F,H],axis=-1)
            def thin(d):
                return d.reshape(len(self.x),len(self.v),3)[::2,::2].reshape(-1,3)
            rad=abs(curvature).max()
            return dict(amp=self.plate,C=rad,minY=X[:,1].min(),tube=tube(thin(X),thin(N),1/rad),
                        det=det.min(),distance=abs(X-self.base[0]).max())
        hot=abs(curvature)>.994
        cold=X[:,1]<self.clear
        val=np.r_[E-1,np.sqrt(2.)*F,H-1,self.wc*(abs(curvature[hot])-.994),2*(X[cold,1]-self.clear[cold]),self.rate*y]
        if not jac:return val
        I,dx,dq,dxx,dxq,dqq=self.ops
        rows=[contraction(2*U)@dx,np.sqrt(2.)*(contraction(V)@dx+contraction(U)@dq),contraction(2*V)@dq]
        def count(Z):
            return (H*dot(U,Z)-F*dot(V,Z))/det,(E*dot(V,Z)-F*dot(U,Z))/det
        if hot.any():
            ids=np.flatnonzero(np.repeat(hot,3))
            tt,ss=count(col(R*R)*S+col(2*R*T)*P+col(T*T)*Q)
            Z=col(2*curvature)*(col(R)*U+col(T)*V)
            def sp(v,t):return contraction(v[hot])@t[ids]
            M=sp(col(R**2)*N,dxx)+sp(col(2*R*T)*N,dxq)+sp(col(T*T)*N,dqq)
            M-=sp(col(tt)*N+col(R)*Z,dx)+sp(col(ss)*N+col(T)*Z,dq)
            rows.append(diags(self.wc*np.sign(curvature[hot]))@M)
        if cold.any():rows.append(2*I[3*np.flatnonzero(cold)+1])
        rows.append(self.rate*eye(len(y)))
        return val,vstack(rows,format='csr')
class Joint:
    def __init__(self,n,m,amps,audit=False):
        p=3 if audit else 2
        grid=np.linspace(0.,L,p*n+8),np.linspace(0.,D,p*m+8)
        ops=tensor(n,m,*grid)
        self.fs=[Side(a,grid,ops,n,m) for a in amps]
        self.cut=np.cumsum([len(z.tags) for z in self.fs])[:-1]
        self.ng=3*len(grid[0])*len(grid[1])

    def calc(self,y,jac=False):
        q=[f.ev(t,jac) for f,t in zip(self.fs,np.split(y,self.cut))]
        if jac:w,D=zip(*q)
        else:w=q
        g=self.ng;h=g//3
        E,b,G=np.split(w[-1][:g],3)
        E=E+1;G=G+1;F=b/np.sqrt(2.)
        u=F/E;v=G-u*F
        assert E.min()>0 and v.min()>0
        p=np.sqrt(2./(E*v))
        if jac:
            Z=D[-1]
            def row(r,s):return diags(r)@s
            T=Z[:h];U=Z[h:2*h]/np.sqrt(2.);W=Z[2*h:g]
            du=row(1/E,U-row(u,T))
            dv=W-2*row(u,U)+row(u*u,T)
        main=[];blocks=[];core=[]
        for i,t in enumerate(w[:-1]):
            a,b,c=np.split(t[:g],3)
            a=a+1;b=b/np.sqrt(2.);c=c+1
            S=a/E;M=p*(b-u*a);R=(c-2*u*b+u*u*a)/v
            main.append(np.r_[S-1,M,R-1])
            if jac:
                A=D[i][:h];B=D[i][h:2*h]/np.sqrt(2.);C=D[i][2*h:g]
                blocks.append(vstack([row(1/E,A),row(p,B-row(u,A)),row(1/v,C-row(2*u,B)+row(u*u,A))]))
                core.append(vstack([-row(S/E,T),-row(p*a,du)-row(M/(2*E),T)-row(M/(2*v),dv),
                               row(2*(u*a-b)/v,du)-row(R/v,dv)]))
        alpha=[.01,.002,.006,.001,.008,.003,.001,.003][word]
        beta=.04
        d0=np.log(E);d1=np.log(v)
        extra=[alpha*d0,alpha*d1,alpha*u,beta*np.minimum(d0+.5,0),beta*np.minimum(d1+.5,0)]
        r=np.concatenate(main+[q[g:] for q in w]+extra)
        if not jac:return r
        U0=row(1/E,T);U1=row(1/v,dv)
        P=block_diag(blocks,format='csr')
        Q=vstack(core,format='csr')
        last=vstack([alpha*U0,alpha*U1,alpha*du,row(beta*(d0<-.5),U0),row(beta*(d1<-.5),U1)])
        return r,vstack([hstack([P,Q]),block_diag([u[g:] for u in D]),hstack([csr_matrix((last.shape[0],P.shape[1])),last])],format='csr')
    def audit(self,y):
        out=[f.ev(t,audit=True) for f,t in zip(self.fs,np.split(y,self.cut))]
        ref=self.fs[-1]
        E,F,G=ref.gram.T
        den=E*G-F*F
        for i,f in enumerate(self.fs):
            l,m,n=f.gram.T
            A=l/E-1
            B=(m-l*F/E)/np.sqrt(den)
            C=(n*E-2*m*F+l*F**2/E)/den-1
            z=.5*abs(A+C)+np.hypot(.5*(A-C),B)
            Z=z.reshape(len(f.x),-1)
            out[i].update(gram=z.max(),mean=z.mean(),waist=Z[0].max(),edge=Z[-1].max(),
                    x=f.x[z.argmax()//len(f.v)],q=f.v[z.argmax()%len(f.v)],amp=f.plate,low=den.min())
        return out


states=[[1.,-1.],[1.,-1.],[1.,-1.,0.],[1.,-1.,0.],
        [1.,.5,-.5,-1.,0.],[1.,.5,-.5,-1.,0.],
        [1.,.66,.33,-.33,-.66,-1.,0.],[1.,.66,.33,-.33,-.66,-1.,0.]][word]
orders=[(7,10),(11,15),(15,20)] if len(states)<5 else [(6,7),(8,11),(11,14)]
ramp=[.15,.35,.60,.82,1.] if word in (0,2,5,7) else [1.]
rows=[];store={};old=None
print("DATA",h,D)
for j,(n,m) in enumerate(orders):
    for q,budget in enumerate(ramp if not j else [1.]):
        labels=[a*budget for a in states]
        f=Joint(n,m,labels)
        if old is None:
            y=np.zeros(sum(len(z.tags) for z in f.fs))
            v,J=f.calc(y,True)
            # Curvature and transverse clearance use active sets. Test only the smooth metric block.
            d=np.random.default_rng(1680).normal(size=len(y));d/=np.linalg.norm(d)
            N=f.ng*(len(labels)-1)
            err=abs((f.calc(y+d*1.e-7)[:N]-f.calc(y-d*1.e-7)[:N])/2.e-7-(J@d)[:N]).max()
            print("DIRECTION",err,flush=True);assert err<1.e-5
        elif j:
            y=np.concatenate([lift(z,g.n,g.m,n,m) for g,z in zip(old.fs,np.split(y,old.cut))])
        mu=3.e-5
        for it in range(36 if budget<1. else [60,48,40][j]):
            r,J=f.calc(y,True)
            M=(J.T@J).tocsc();diag=M.diagonal().clip(1.e-7);g=J.T@r
            s=r@r
            for _ in range(13):
                delta=spsolve(M+diags(mu*diag,format="csc"),-g)
                w=f.calc(y+delta)
                if w@w<s:
                    y+=delta;mu=max(1.e-14,mu*.27);break
                mu*=7.
            else:break
            if s-w@w<1.e-10*s:break
        old=f
        if budget==1.:
            score=Joint(n,m,labels,True).audit(y)
            rec=dict(n=n,m=m,it=it+1,score=score)
            rows.append(rec)
            print("SIDE",json.dumps(rec),flush=True)
            store['s%d'%j]=y
            Path("side.json").write_text(json.dumps(rows))
            np.savez_compressed("side.npz",**store)
for name in ["side.json","side.npz"]:
    u=Path(name).read_bytes()
    print("DIGEST",name,len(u),hashlib.sha256(u).hexdigest())
