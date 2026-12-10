"""Frozen fourfold metric, Codazzi correction in the base meridian frame.
Scalar unknown per cap: trace with respect to I_0, not I_e. No moving waist
or pole datum is supplied except a scalar phase and symmetries."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['CODAZZI_CELL'])
B,L,e=.5704,.2415,.332
K=np.array([1.4375,.546,.502,.565,1.])
def pot(x):
    t=np.tanh(x);w=t*t
    def b(c):
        n=len(c)-1
        return sum(math.comb(n,j)*a*w**j*(1-w)**(n-j) for j,a in enumerate(c))
    P=B*t*w*b(K)
    Q=B*(1-w)*(1.5*w*b(K)+w*w*b(4*np.diff(K)))-P*P
    return P,Q
def rhs(x,y):
    P,Q=pot(x)
    return (y[1],-Q*y[0],-2*P)
ode=solve_ivp(rhs,[0,55],[1.,0.,0.],method='DOP853',rtol=5.e-14,atol=5.e-15,dense_output=True)
assert ode.success

def geom(v,t):
    x=2*np.arctanh(v[:,None])/B
    g,gp,u=ode.sol(x[:,0])[:, :,None];h=np.exp(u)
    P,Q=pot(x);r=1/g;V=np.hypot(1,gp/L);w=1/V;p=-gp*w/L
    z=L*r*r;A=z*V;b=h*(gp/g+P/2)/L;eta=-h*(gp+2*g*P)/L
    T=3*h*V**2;W=r*w;S=-np.cos(2*t);C=np.sin(2*t)
    D=1+e**2*(eta**2*C**2+((1.5*h)**2+4*(b/r)**2)*S**2)
    H=1+e**2*(eta*w*S/2)**2
    lam=r/A*B*.5*(1-v[:,None]**2)
    zero=0*D
    def vec(*xs):return np.stack(np.broadcast_arrays(*xs),axis=-1)
    U=vec(eta*w*C,-.5*eta*w*S,-eta*p*C)
    Y=vec(-1.5*h*S,zero,-2*b*S/r)
    def dot(u,v):return np.sum(u*v,axis=-1)
    N=vec(w,0*p,-p)
    y1=dot(N,U);y2=dot(N,Y)
    R=vec(-y1*p,-y2,-y1*w)
    g0=1+e**2*dot(U,U);g1=e**2*dot(U,Y);g2=1+e**2*dot(Y,Y)
    det=g0*g2-g1*g1
    assert np.max(abs(det-D*H))<5.e-11
    I0=vec(W*Q/A**2,zero,-W/r**2)
    J=vec(-W*T*Q*C/A**2,W*T*P*S/(A*r),-W*T*C/r**2)
    U1=r[...,None]*e**2*(dot(U,R)[...,None]*I0+y1[...,None]*J)
    Y1=r[...,None]*e**2*(dot(Y,R)[...,None]*I0+y2[...,None]*J)
    t0=(g2[...,None]*U1-g1[...,None]*Y1)/det[...,None]
    t1=(g0[...,None]*Y1-g1[...,None]*U1)/det[...,None]
    # Lower-order source for a=(l-n)/2+i*m, in the l,m,n slots.
    d=vec(t0[...,2],t1[...,2]-t0[...,1],-t1[...,1])+1j*vec(
        -t0[...,1],t0[...,0]-t1[...,1],t1[...,0])
    base=np.sqrt(D/H)[...,None]*I0
    diff=(e*np.sqrt(H/D))[...,None]*J
    return lam.ravel(),p.ravel(),d,base,diff,vec(g0,g1,g2)
def det(F):return F[...,0]*F[...,2]-F[...,1]**2
def gram(F,A):
    x,y,z=np.moveaxis(F,-1,0)
    a,b,c=np.moveaxis(A,-1,0)
    return x*c+z*a-2*y*b
def cmat(v,N,deriv=False):
    R=chebvander(2*v-1,N)
    if not deriv:return R
    return R,2*R[:,:-1]@chebder(np.eye(N+1))
def csp(v,n,k):
    A,D=cmat(v,n,True);P,Q=cmat(np.array([0.,1.]),n,True)
    Z=null_space(np.vstack([Q,P[1:]]) if k else Q)
    return A@Z,D@Z

class Sector:
    # Cosine sector has real coefficients of a. Sine sector has i times real.
    def __init__(self,n,J,odd):
        self.n,self.J,self.odd=n,J,odd
        V=n+1;K=2*J+1;T=4*J+11
        self.idx=np.arange(-J,J+1)
        self.ks=np.arange(int(odd),J+1)
        self.v=v=(1-np.cos(np.pi*np.arange(V)/V))*.5
        t=np.arange(T)*np.pi/T
        lam,p,d,base,diff,metric=geom(v,t)
        self.ic=ic=(1j if odd else 1.)
        E=ic*np.exp(2j*np.outer(t,self.idx))
        h=(np.sin if odd else np.cos)(2*np.outer(t,self.ks))
        P=E.conj().T/T
        # Project the two zeroth-order couplings in each radial row.
        f=(d[:,:,0]-d[:,:,2])[:,:,None]*E.real+d[:,:,1,None]*E.imag
        C=(P@f).real
        U=(P@((d[:,:,0]+d[:,:,2])[:,:,None]*h)).real
        F=(P@h).real
        Z,W=cmat(v,n,True)
        R=np.zeros((V,K,K,V))
        for i,k in enumerate(self.idx):
            R[:,i,i]=lam[:,None]*W+2*(p+k)[:,None]*Z
        R-=C[:,:,:,None]*Z[:,None,None,:]
        G=[];self.slots=[]
        for j,k in enumerate(self.ks):
            A,Bd=csp(v,n,k)
            g=F[None,:,j,None]*(lam[:,None,None]*Bd[:,None,:]-2*self.idx[None,:,None]*A[:,None,:])
            g+=U[:,:,j,None]*A[:,None,:]
            G.append(g);self.slots.extend([(k,z) for z in range(A.shape[1])])
        G=np.concatenate(G,axis=-1)
        # For k>=1 replace the waist equation by m=0; boundedness fixes
        # nonpositive harmonics. m0 at the rim is an extra sine-sector test.
        for k in range(1,J+1):
            R[0,J+k]=0;G[0,J+k]=0
            R[0,J+k,J+k]=Z[0];R[0,J+k,J-k]=(1 if odd else -1)*Z[0]
        self.M=solve(R.reshape(V*K,-1),G.reshape(V*K,-1)).reshape(K,V,-1)
        self.extra=Z[0]@self.M[J] if odd else np.zeros(len(self.slots))
    def fields(self,v,t,deriv=False):
        E=self.ic*np.exp(2j*np.outer(t,self.idx))
        Z,W=cmat(v,self.n,True)
        M=self.M;A=E@np.einsum('vi,kij->vkj',Z,M)
        h=(np.sin if self.odd else np.cos)(2*np.outer(t,self.ks))
        m=len(self.slots)
        H=np.zeros(A.shape,dtype=float)
        if deriv:
            Au=E@np.einsum('vi,kij->vkj',W,M)
            Aq=(E*(2j*self.idx))@np.einsum('vi,kij->vkj',Z,M)
            Hu=H.copy();Hq=H.copy()
            hp=(np.cos if self.odd else np.sin)(2*np.outer(t,self.ks))*(2*self.ks)*(1 if self.odd else -1)
        a=0
        for j,k in enumerate(self.ks):
            U,V=csp(v,self.n,k)
            z=a+U.shape[1]
            H[:,:,a:z]=h[:,j,None]*U[:,None,:]
            if deriv:
                Hu[:,:,a:z]=h[:,j,None]*V[:,None,:]
                Hq[:,:,a:z]=hp[:,j,None]*U[:,None,:]
            a=z
        S=np.stack((H+A.real,A.imag,H-A.real),axis=2)
        if deriv:return S,H,A,Au,Aq,Hu,Hq
        return S
    def starter(self):
        t=np.arange(8*self.J+16)*np.pi/(8*self.J+16);v=self.v
        D=geom(v,t+np.pi/4)[4];H=.5*(D[...,0]+D[...,2])
        out=[]
        for k in self.ks:
            target=H@np.cos(2*k*t)*(1 if k==0 else 2)/len(t)
            out.append(np.linalg.lstsq(csp(v,self.n,k)[0],target,rcond=1.e-13)[0])
        return np.concatenate(out)
def independent(secs,x,J,n,phase):
    # Held off-grid check, in small blocks. Exact seed and its linear
    # combination satisfy both Codazzi equations before the correction.
    t=np.pi*(np.arange(J*7+14)+.374)/(J*7+14)
    v=.5-.5*np.cos(np.pi*(np.arange(2*n+3)+.219)/(2*n+3))
    v=np.r_[0.,v]
    errs=[]
    for j in range(0,len(v),4):
        y=v[j:j+4];lam,p,d,S,D,g=geom(y,t)
        W=[];r=0
        for sec in secs:
            u=x[r:r+len(sec.slots)];r+=len(u)
            out=[z@u for z in sec.fields(y,t,True)]
            W=out if not W else [a+b for a,b in zip(W,out)]
        B0,H,A,Av,Aq,Hv,Hq=W
        codef=lam[:,None]*(Av-Hv)-1j*(Aq+Hq)+2*p[:,None]*A-(d*B0).sum(-1)
        F=S+np.cos(phase)*D+B0;gd=det(g)
        G=(det(F)-det(S+D))/gd
        Hm=.5*gram(g,F)/gd
        C=abs(Hm)+np.sqrt(np.maximum(0,Hm**2-det(F)/gd))
        errs.append([np.max(abs(G)),np.max(abs(codef)),np.max(C),
            np.max(abs(F[0,:,1])) if j==0 else 0.,np.mean(G**2)])
    return np.max(errs,axis=0)[:4].tolist()
def eliminate(Z):
    # Eliminate the two scalar conditions without a dense null matrix.
    from scipy.linalg import qr
    _,_,perm=qr(Z,mode='economic',pivoting=True)
    P=perm[:2];Q=perm[2:]
    M=np.zeros((Z.shape[1],len(Q)))
    M[Q]=np.eye(len(Q));M[P]=-solve(Z[:,P],Z[:,Q])
    return M
class Cell:
    def __init__(self,n,J,mid,active):
        self.active=active
        self.J=J;self.n=n
        self.secs=[Sector(n,J,False)]
        se=self.secs[0];self.m=len(se.slots)
        t=np.arange(4*J+5)*np.pi/(4*J+5);v=se.v
        self.t,self.v=t,v
        _,_,_,S,D,g=geom(v,t)
        self.S,self.D,self.g=S,D,g
        self.G=det(g);self.tgt=det(S+D)
        self.weight=1/(self.G+abs(self.tgt)*.22)
        R=se.fields(v,t)
        if not mid:
            so=Sector(n,J,True);self.secs.append(so)
            U=so.fields(v,t)
            A=(U[0,:,0]+U[0,:,2]).T@np.sin(2*t)/len(t)
            self.red=eliminate(np.array([so.extra,A]))
            R=np.concatenate((R,U@self.red),axis=-1)
        self.R=np.ascontiguousarray(R)
    def restore(self,x):
        if len(self.secs)==1:return x
        return np.r_[x[:self.m],self.red@x[self.m:]]
    def init(self,prev,phase):
        if prev is None:
            h0=self.secs[0].starter()*np.sin(phase)
            return np.r_[h0,np.zeros(self.R.shape[-1]-len(h0))]
        old,x,p0=prev
        t=self.t;v=self.v
        a=old.restore(x);vals=[]
        i=0
        for j,sec in enumerate(self.secs):
            if j>=len(old.secs):
                vals.append(np.zeros(self.red.shape[1]));continue
            os=old.secs[j]
            f=os.fields(v,t)@a[i:i+len(os.slots)];i+=len(os.slots)
            H=.5*(f[...,0]+f[...,2])
            if j==0:H*=np.sin(phase)/np.sin(p0)
            F=[]
            for k in sec.ks:
                y=H@(np.sin if j else np.cos)(2*k*t)*(2 if k else 1)/len(t)
                F.append(np.linalg.lstsq(csp(v,self.n,k)[0],y,rcond=1.e-13)[0])
            u=np.concatenate(F)
            if j:u=np.linalg.lstsq(self.red,u,rcond=1.e-13)[0]
            vals.append(u)
        return np.concatenate(vals)
    def ev(self,x,p,jac=False):
        F=self.S+np.cos(p)*self.D+self.R@x
        d=det(F)
        b=(d-self.tgt)*self.weight
        if jac:
            t=F[...,[2,1,0]]*[1.,-2.,1.]
            J=np.einsum('abc,abcm->abm',t,self.R)*self.weight[...,None]
        if not self.active:
            return (b.ravel(),J.reshape(-1,len(x))) if jac else b.ravel()
        H=gram(F,self.g)*.5/self.G
        A=np.sqrt(np.maximum(1.e-16,H**2-d/self.G))
        r=abs(H)+A-3.040
        s=r>0
        out=np.r_[b.ravel(),.45*r[s]]
        if not jac:return out
        if not np.any(s):return out,J.reshape(-1,len(x))
        h=(self.g[s][:,[2,1,0]]*[1.,-2.,1.])*.5/self.G[s,None]
        h+=(H[s,None]*h-.5*t[s]/self.G[s,None])/A[s,None]*np.sign(H[s,None])
        Q=np.einsum('ab,abm->am',h,self.R[s])*(.45*np.sign(H[s,None]))
        return out,np.vstack((J.reshape(-1,len(x)),Q))
    def fit(self,x,p,budget):
        mu=2.e-5
        for it in range(budget):
            b,A=self.ev(x,p,True)
            score=b@b
            if score<1.e-23:break
            G=A.T@A;h=A.T@b
            step=np.diag(G).clip(1.e-4)
            for l in range(11):
                dx=solve(G+np.diag(mu*step),-h,assume_a='pos')
                q=self.ev(x+dx,p)
                gain=score-q@q
                if gain>0:
                    rel=gain/(-h@dx+mu*step@(dx*dx))
                    mu=max(1.e-13,mu*(.32 if rel>.7 else 1.8 if rel<.18 else .83))
                    x=x+dx;break
                mu*=5.
            else:break
            if gain<1.e-11*score:break
        y=self.restore(x)
        err=independent(self.secs,y,self.J,self.n,p)
        b=self.ev(x,p)
        row=dict(n=self.n,J=self.J,phase=p,steps=it+1,mu=mu,weight=float(np.max(abs(b))),
            rms=float(np.mean(b*b)**.5),G=err[0],Cod=err[1],C=err[2],m=err[3])
        print('CELL',json.dumps(row),flush=True)
        rows.append(row);states['x%d'%len(rows)]=y
        Path('cells.json').write_text(json.dumps(rows))
        np.savez_compressed('trace.npz',**states)
        return self,x,p

rows=[];states={}
sets=[[(16,4),(25,6),(36,8)],[(18,4),(28,7),(40,9)],[(20,5),(32,8),(42,10)]][word]
phases=[[4,3,2,1],[4,3,2,1],[1,2,3,4]][word]
prev={}
for n,J in sets:
    cur={};even=None;full=None
    for k in phases:
        if k==4:
            even=Cell(n,J,True,word!=0)
            a=even
        else:
            if full is None:full=Cell(n,J,False,word!=0)
            a=full
        p=np.pi*k/8
        old=prev.get(k,cur.get(k+(1 if word!=2 else -1)))
        x=a.init(old,p)
        if not rows:
            d=np.random.default_rng(6502).standard_normal(len(x));d/=np.linalg.norm(d)
            b,R=a.ev(x,p,True)
            c=(a.ev(x+1.e-6*d,p)-a.ev(x-1.e-6*d,p))/(2.e-6)
            assert np.max(abs(c-R@d))<2.e-6
        cur[k]=a.fit(x,p,36 if J<8 else 24)
    prev=cur
for name in ('cells.json','trace.npz'):
    data=Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
