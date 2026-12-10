"""Frozen fourfold metric, Codazzi correction in the base meridian frame.
Entire temporal interval, regular tensor polynomials. No moving waist
or pole datum is supplied except a scalar phase and symmetries."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['JOINT_FILM'])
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

from scipy.linalg import eigh
# Corrections use the three orthonormal base components l,m,n.
# Mode k>=1 is cos in l,n and sin in m in the mirror-even sector.
def local(n,k,odd):
    Z,D=cmat(np.array([0.,1.]),n,True)
    D2=4*Z[:,:-2]@chebder(np.eye(n+1),2)
    def at(A,i,x,y,z):return np.kron([x,y,z],A[i])
    rows=[at(Z,0,1,0,0),at(Z,0,0,1,0),at(D,0,1,0,0),at(D,0,0,0,1),at(D2,0,0,1,0)]
    for axis in np.eye(3):
        rows.append(at(D,1,*axis))
    if k==0:
        rows.append(at(Z,1,1,0,-1))
        for axis in ([(1,0,0),(0,0,1)] if odd else [(0,1,0)]):
            rows.extend(np.kron(axis,np.eye(n+1)))
        if odd:rows.append(at(Z,1,0,1,0))
    else:
        sign=-1 if odd else 1
        rows.extend([at(Z,1,1,0,1),at(Z,1,1,-2*sign,-1)])
        if k>1:rows.append(at(Z,1,0,1,0))
        if k>1:rows.append(at(D2,1,1,0,1))
        rows.append(at(D2,1,1,-2*sign,-1))
        if k>2:rows.append(at(D2,1,0,1,0))
    C=np.array(rows);C=C/np.linalg.norm(C,axis=1)[:,None]
    Q=null_space(C,rcond=1.e-12)
    return Q.reshape(3,n+1,-1)

def material(v,t):
    lam,p,d,S,E,g=geom(v,t)
    r=1/ode.sol(2*np.arctanh(v)/B)[0]
    return lam,p,d,S,E,g,r
def block(V,t,a,odd,k,mat):
    Z,D=V
    lam,p,d,S,E,g,r=mat
    f=np.sin(2*k*t);h=np.cos(2*k*t)
    u,w,up,wp=(f,h,2*k*h,-2*k*f) if odd else (h,f,-2*k*f,2*k*h)
    R=Z@a;Rd=(lam[:,None]*D)@a
    T=np.stack((u,w,u)).T
    Tq=np.stack((up,wp,up)).T
    # v,t,component,column
    B=R.transpose(1,0,2)[:,None,:,:]*T[None,:,:,None]
    Bu=Rd.transpose(1,0,2)[:,None,:,:]*T[None,:,:,None]
    Bq=R.transpose(1,0,2)[:,None,:,:]*Tq[None,:,:,None]
    H=Bu[:,:,1]-Bq[:,:,0]+2*p[:,None,None]*B[:,:,1]
    N=Bu[:,:,2]-Bq[:,:,1]-p[:,None,None]*(B[:,:,0]-B[:,:,2])
    q=np.einsum('ijk,ijkm->ijm',d,B)
    H-=q.imag;N+=q.real
    g0,g1,g2=np.moveaxis(g,-1,0)
    rt=np.sqrt(g0);area=np.sqrt(det(g))
    f0=H/(r[:,None]*area*rt)[...,None]
    f1=(N*rt[...,None]-H*(g1/rt)[...,None])/(r[:,None]*det(g))[...,None]
    return B,np.stack((f0,f1),axis=2)

class Regular:
    def __init__(self,n,J,odd,take,v,t,mat):
        self.n,self.J,self.odd=n,J,odd
        self.pol=[local(n,k,odd) for k in range(J+1)]
        self.dims=[z.shape[-1] for z in self.pol]
        Q=np.eye(sum(self.dims))
        B,C=self.apply(v,t,mat,None)
        Y=B.reshape(-1,Q.shape[0]);Z=C.reshape(-1,Q.shape[0])
        G=Y.T@Y;H=Z.T@Z
        w,a=eigh(H,G,subset_by_index=[0,take-1],driver='gvx')
        self.V=a*np.sqrt(len(t)*len(v))
        print('SUBSPACE',n,J,odd,take,float(w[0]),float(w[-1]),flush=True)
        self.T=B@self.V;self.U=C@self.V
    def apply(self,v,t,mat,a):
        A=cmat(v,self.n,True)
        frames=[];errors=[];s=0
        for k,b in enumerate(self.pol):
            U=s+self.dims[k]
            B,C=block(A,t,b,self.odd,k,mat)
            frames.append(B if a is None else B@a[s:U]);errors.append(C if a is None else C@a[s:U])
            s=U
        if a is None:return np.concatenate(frames,axis=-1),np.concatenate(errors,axis=-1)
        return sum(frames),sum(errors)

def net(n,J,audit=False):
    nr=(2*n+7 if audit else n+6)
    na= (6*J+9 if audit else 3*J+7)
    v=.5-.5*np.cos(np.pi*np.arange(nr)/nr)
    if audit:v[1:]=.5-.5*np.cos(np.pi*(np.arange(1,nr)+.342)/nr)
    t=np.pi*(np.arange(na)+(.249 if audit else 0.))/na
    return v,t,material(v,t)
def tx(c,k):
    return np.cos(np.arange(k)*np.arccos(c))
def score(F,target,g):
    gauss=(det(F)-target)/det(g)
    mean=.5*gram(F,g)/det(g)
    C=abs(mean)+np.sqrt(np.maximum(0,mean*mean-det(F)/det(g)))
    return gauss,C
class Film:
    def __init__(self,n,J,k,take,weight):
        v,t,mat=net(n,J)
        self.v,self.t,self.mat=v,t,mat
        self.n,self.J,self.k,self.take,self.weight=n,J,k,take,weight
        self.spec=[Regular(n,J,j,take,v,t,mat) for j in (0,1)]
        self.S,self.E,self.g=mat[3:6]
        self.det=det(self.g);self.target=det(self.S+self.E)
        self.G=self.S.copy()
        self.G[...]=self.g[...,[2,1,0]]*[1.,-2.,1.]
        self.nodes=np.cos(np.pi*(np.arange(k+2)+.5)/(2*(k+2)))
        self.M=[A.T.reshape(-1,take) for A in self.spec]
        self.C=[A.U.reshape(-1,take) for A in self.spec]
    def init(self,prev):
        a=np.zeros((self.k,self.take))
        if prev is None:
            R=geom(self.v,self.t+np.pi/4)[4]
            a[0]=np.linalg.lstsq(self.M[0],R.ravel(),rcond=1.e-11)[0]
        else:
            old,y=prev
            for j in (0,1):
                A=old.spec[j]
                B,C=A.apply(self.v,self.t,self.mat,A.V@y[j::2].T)
                a[j:old.k:2]=np.linalg.lstsq(self.M[j],B.reshape(len(self.M[j]),-1),rcond=1.e-11)[0].T
        return a
    def ev(self,x,jac=False):
        v=0.;b=np.zeros(x.shape);A=np.zeros((x.size,x.size))
        Q=det(self.E)
        for c in self.nodes:
            m=tx(c,self.k)
            R=[m[j::2]@x[j::2] for j in (0,1)]
            T=sum(self.spec[j].T@R[j] for j in (0,1))
            U=sum(self.spec[j].U@R[j] for j in (0,1))
            X=self.S+c*self.E
            W=X+(1-c*c)*T
            r=(-Q+gram(X,T)+(1-c*c)*det(T))/self.det
            G=det(W)/self.det;H=.5*gram(W,self.g)/self.det
            rad=np.sqrt(np.maximum(1.e-16,H*H-G))
            z=abs(H)+rad-3.036
            zt=z>0
            zz=.6*z[zt]
            v+=np.sum(r*r)+self.weight**2*np.sum(U*U)+zz@zz
            if not jac:continue
            K=W[...,[2,1,0]]*[1.,-2.,1.]/self.det[...,None]
            ga=[]
            for j in (0,1):
                Y=self.spec[j].T
                Ja=np.einsum('abi,abik->abk',K,Y)
                ga.append(Ja.reshape(-1,self.take))
            Z=np.concatenate(ga,axis=-1);V=np.concatenate(self.C,axis=1)
            D=Z.T@Z+self.weight**2*(V.T@V)
            h=Z.T@r.ravel()+self.weight**2*V.T@U.ravel()
            if zt.any():
                Ha=.5*self.G[zt]/self.det[zt,None]
                Da=.6*(1-c*c)*(np.sign(H[zt,None])*Ha+(H[zt,None]*Ha-.5*K[zt])/rad[zt,None])
                F=np.concatenate([np.einsum('ai,aik->ak',Da,S.T[zt]) for S in self.spec],axis=-1)
                D+=F.T@F;h+=F.T@zz
            for i in range(self.k):
                s=slice(i*self.take,(i+1)*self.take);o=slice(i%2*self.take,(i%2+1)*self.take)
                b[i]+=m[i]*h[o]
                for j in range(self.k):
                    t=slice(j*self.take,(j+1)*self.take);p=slice(j%2*self.take,(j%2+1)*self.take)
                    A[s,t]+=m[i]*m[j]*D[o,p]
        return (v,b.ravel(),A) if jac else v
    def hold(self,x):
        v,t,mat=net(self.n,self.J,True)
        S,E,g=mat[3:6];Q=det(S+E)
        B=[];D=[]
        for i in (0,1):
            a=self.spec[i]
            X,Y=a.apply(v,t,mat,a.V@x[i::2].T)
            B.append(X);D.append(Y)
        res=[]
        for c in np.linspace(0,1,33):
            h=tx(c,self.k)
            T=sum(B[j]@h[j::2] for j in (0,1))
            R=sum(D[j]@h[j::2] for j in (0,1))
            W=S+c*E+(1-c*c)*T
            U=(1-c*c)*np.linalg.norm(R,axis=-1)
            G,C=score(W,Q,g)
            tot=np.hypot(G,U)
            w,q=np.unravel_index(tot.argmax(),tot.shape)
            res.append([c,abs(G).max(),U.max(),C.max(),tot.max(),np.mean(tot**2)**.5,2*np.arctanh(v[w])/Bscale,t[q]-np.pi/4])
        return np.array(res)
Bscale=B
def opt(a,x,nit):
    mu=1.e-4
    for i in range(nit):
        val,h,M=a.ev(x,True)
        d=np.diag(M).clip(1.e-6)
        if not i:
            q=np.random.default_rng(91234).standard_normal(x.shape);q/=np.linalg.norm(q)
            vp,vm=[a.ev(x+t*1.e-6*q) for t in (1,-1)]
            err=abs((vp-vm)/4.e-6-h@q.ravel())/max(1.,val)
            print("GRADIENT",err,flush=True)
            assert err<1.e-5
        for k in range(10):
            dx=solve(M+np.diag(mu*d),-h,assume_a='pos')
            y=x+dx.reshape(x.shape)
            gain=val-a.ev(y)
            if gain>0:
                x=y
                rel=gain/(dx@(mu*d*dx-h))
                mu=max(1.e-12,mu*(.34 if rel>.65 else 1.8 if rel<.15 else .90))
                break
            mu*=7
        else:break
        if gain<val*1.e-10:break
    return x,i+1
prev=None
rows=[];states={}
sets=[
 [(17,4,3,31,1.),(26,6,5,72,1.),(37,8,7,143,1.)],
 [(19,5,3,41,.21),(27,7,5,103,.40),(38,9,7,171,.57)],
 [(18,4,4,50,2.8),(25,6,6,120,2.15),(34,8,8,190,1.50)]
][word]
for order,par in enumerate(sets):
    film=Film(*par)
    x=film.init(prev)
    x,nit=opt(film,x,[40,30,24][order])
    a=film.hold(x);ic=int(a[:,4].argmax())
    info=dict(par=par,it=nit,endpoint=a[0].tolist(),worst=a[ic].tolist(),peak=a.max(axis=0).tolist())
    print("FILM",json.dumps(info),flush=True)
    rows.append(info)
    states['a%d'%order]=a;states['x%d'%order]=x
    for j,sec in enumerate(film.spec):states['branch%d_%d'%(order,j)]=sec.V@x[j::2].T
    Path("films.json").write_text(json.dumps(rows,allow_nan=False))
    np.savez_compressed("films.npz",**states)
    prev=film,x
for name in ('films.json','films.npz'):
    data=Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
