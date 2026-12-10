"""Closed dihedral frames with fixed angular metric and ring energy."""
from pathlib import Path
import os, json, hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space,solve
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebvander, chebder
import math

word=int(os.environ['FREE_RING'])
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


def shape(x):
    x=np.asarray(x);g,gp,lh=ode.sol(x.ravel()).reshape((3,)+x.shape)
    P,Q=pot(x);r=1/g;u=gp/g;h=np.exp(lh)
    l=L*r*r;rp=-r*u;ap=-r*h*(u+2*P);eta=ap/l
    b=h*(u+P/2)/L;bp=-eta*rp
    return r,rp,l,h,r*h,ap,b,bp


def d(a,b):return np.sum(a*b,axis=-1)
def tr(a,b):return np.sum(a*b[...,None],axis=-2)
def ave(a,w):return np.mean(a*w,axis=1,keepdims=True)
def primitive(q):
    m=len(q);v=q[:,None]-q
    freq=np.arange(1,m,2)
    def I(f):return (2/m)*np.sum(np.sin(v[...,None]*f)/f,axis=-1)
    return I(freq),I(freq+1)
class Ring:
    def __init__(self,amp,n,J,mode,audit=False):
        self.amp,self.n,self.mode=amp,n,mode
        nx,nq=(2*n+6,4*J+14) if not audit else (4*n+16,8*J+26)
        # Cluster x at the waist and change of sign. Include the far cap.
        j=2*np.arange(1,J+1)
        if amp==0:j=j[j%4==0]
        self.j=j;self.h=len(j)
        eta=[.51,.39,.46][mode]
        if audit:
            x=np.linspace(0.,7.45,nx)
        else:
            v=np.cos(np.arange(nx)*np.pi/nx);x=np.arctanh(np.sqrt(.5*(1-v)))/eta
            x=np.minimum(x,8.)
        q=(np.arange(nq)+(.373 if audit else 0))*np.pi/nq
        self.x,self.q=x,q
        self.I,self.Iz=primitive(q)
        x=x[:,None]
        r,rp,zp,h,a,ap,b,bp=shape(x)
        P,Q=pot(x)
        self.r=r;self.rho=rho=rp/r;self.z0=zp/r
        S=np.sin(2*q);C=np.cos(2*q)
        T=np.stack(np.broadcast_arrays(-1.5*e*h*S,np.ones_like(r),-2*e*b*S/r),-1)
        X=np.stack(np.broadcast_arrays((rp+e*ap*C)/r,-.5*e*ap*S/r,(zp+e*bp*C)/r),-1)
        K=np.stack(np.broadcast_arrays(-1.5*e*ap*S/r,rho,-2*e*bp*S/r),-1)
        self.A=A=np.sqrt(d(T,T))
        self.Ax=d(K,T)/A
        self.H=H=d(X,T)/A
        self.D2=d(X,X)-H*H
        self.D=np.sqrt(self.D2)
        self.T=np.arctan(1.5*amp*h*S)
        self.Tx=-3*amp*h*P*S/(1+(1.5*amp*h*S)**2)
        self.v=-2*amp*b/r*S;self.vx=-2*amp*bp/r*S
        self.S=np.sin(q[:,None]*j)
        t=np.tanh(eta*x);b0=chebvander((2*t*t-1).ravel(),n-1)
        b1=(b0[:,:-1]@chebder(np.eye(n)))*(4*eta*t*(1-t*t))
        w=np.tanh(.83*x)
        l=np.where(j==2,1,2)
        H=r**l*w**3
        K=r**l*(rho*l*w**3+2.49*w*w*(1-w*w))
        G=np.broadcast_to(r**2,H.shape);G1=2*rho*G
        F=np.concatenate((G,H),axis=1)[...,None];K=np.concatenate((G1,K),axis=1)[...,None]
        self.B=b0[:,None,:]*F
        self.Bx=b1[:,None,:]*F+b0[:,None,:]*K
        self.Bx[:,len(j):]+=rho[...,None]*self.B[:,len(j):]
        self.weight=np.ones_like(self.A)
        if mode==1:self.weight*=np.sqrt(.16+np.minimum(.84,x/1.1))
        if mode==2:self.weight/=np.maximum(.28,r**.75)
    def prim(self,a,b):
        def I(t,P):
            s=t.shape
            return (t.reshape(s[0],s[1],-1).transpose(0,2,1)@P.T).transpose(0,2,1).reshape(s)
        v=I(a,self.I)
        return np.stack((v.real,v.imag,I(b,self.Iz)),axis=2)
    def ev(self,y,jac=False,audit=False):
        q=self.q;S=self.S
        def seq(M):return np.split(np.einsum('ijk,jk->ij',M,y.reshape(-1,self.n)),2,axis=1)
        t,v=seq(self.B);tx,vx=seq(self.Bx)
        T=self.T+t@S.T;tx=self.Tx+tx@S.T
        v=self.v+v@S.T;vx=self.vx+vx@S.T
        A,H,D=self.A,self.H,self.D
        C2=A*A-v*v
        if C2.min()<.04:return None
        C=np.sqrt(C2);cx=(A*self.Ax-v*vx)/C
        U=np.exp(1j*(q+T))
        K=1j*U*C;F=U*(-tx*C+1j*cx)
        T=np.stack((K.real,K.imag,v),-1)/A[...,None]
        W=self.prim(F,vx)
        z=T[...,2];f=d(W,T);a=ave(1-z*z,A);b=ave(W[...,2]-f*z,A)
        c=ave(d(W,W)-f*f-self.D2,A)
        dl=b*b-a*c
        if dl.min()<=0:return None
        Z=(np.sqrt(dl)-b)/a
        W[...,2]+=Z
        h=d(W,T);m=(h-H)/D;k=(d(W,W)-h*h-self.D2)/self.D2
        res=np.stack((m,.5*k),axis=2)*self.weight[...,None]
        out=res.ravel()
        if audit:
            g=.5*abs(k+m*m)+np.hypot(.5*(k+m*m),m)
            i,l=np.unravel_index(g.argmax(),g.shape)
            P=self.prim(K,v)*self.r[...,None]
            Y=W*self.r[...,None];Q=T*(A*self.r)[...,None]
            normal=np.cross(Q,Y);normal/=np.linalg.norm(normal,axis=2,keepdims=True)
            from scipy.integrate import cumulative_simpson
            P[...,2]+=cumulative_simpson(Z*self.r,x=self.x,axis=0,initial=0)
            A0=np.gradient(Y,self.x,axis=0,edge_order=2)
            B0=np.stack((F.real,F.imag,vx),axis=2)*self.r[...,None]
            def dq(V):
                w=np.concatenate((V,V*[-1,-1,1]),axis=1)
                return np.fft.ifft(np.fft.fft(w,axis=1)*(1j*np.fft.fftfreq(w.shape[1],1/w.shape[1]))[None,:,None],axis=1).real[:,:len(q)]
            C0=dq(Q)
            l0=d(A0,normal);m0=d(B0,normal);n0=d(C0,normal)
            E=d(Y,Y);H=d(Y,Q);G=d(Q,Q);det=E*G-H**2
            hm=(E*n0+G*l0-2*H*m0)/(2*det)
            kc=abs(hm)+np.sqrt(np.maximum(0.,hm**2-(l0*n0-m0**2)/det))
            beta=np.array([1.,1.,.12])
            sup=d(P*beta,normal)/d(normal*beta,normal)
            return dict(gram=g.max(),shear=abs(m).max(),transverse=abs(k).max(),x=self.x[i],q=q[l],
                support=sup.min(),curv=kc[self.x<5.5].max(),v=(Z/self.z0).min(),
                angular=abs(d(T,T)-1).max(),mean=abs(ave(k*self.D2,A)).max())
        if not jac:return out
        # Local derivative with respect to angular coefficients and x velocities
        zero=np.zeros_like(F);c0=-v/C
        def packed(*a):return (np.stack(a,axis=-1)[...,None]*S[None,:,None,:]).reshape(A.shape+(-1,))
        dk=packed(1j*K,1j*U*c0,zero,zero)
        z0=np.zeros_like(v);j1=np.ones_like(v)
        dv=packed(z0,j1,z0,z0)
        dT=np.stack((dk.real,dk.imag,dv),axis=2)/A[...,None,None]
        dF=packed(1j*F,U*(-tx*c0-1j*(vx+cx*c0)/C),-U*C,1j*U*c0)
        dW=self.prim(dF,packed(z0,z0,z0,j1))
        dh=tr(dW,T)+tr(dT,W)
        de=tr(dW,W)-h[...,None]*dh
        dz=-ave(de,A[...,None])/np.sqrt(dl)[...,None]
        df=(dh+z[...,None]*dz)/D[...,None]
        dk=(de+(W[...,2]-h*z)[...,None]*dz)/self.D2[...,None]
        local=np.stack((df,dk),2)*self.weight[...,None,None]
        J,Q=np.split(local,2,axis=-1)
        M=J[...,None]*self.B[:,None,None,:,:]+Q[...,None]*self.Bx[:,None,None,:,:]
        return out,M.reshape(len(out),-1)

rows=[];states={}
orders=[[(8,4),(13,7),(19,10)],[(9,5),(15,8),(21,11)],[(10,6),(16,9),(22,12)]][word]
amps=[[.332,.331,.32,.28,.24,.16,.08,0],[0,.08,.16,.24,.28,.32,.331],[.28,.16,0]][word]
olds={}
def dump():
    Path('ringfit.json').write_text(json.dumps(rows));np.savez_compressed('ringfit.npz',**states)
for ia,amp in enumerate(amps):
    cur={}
    for i,(n,J) in enumerate(orders):
        f=Ring(amp,n,J,word)
        labels=[(l,h,k) for l in range(2) for h in f.j for k in range(n)]
        old=cur.get(i-1,olds.get(0,{}) if word!=2 else {})
        y=np.array([old.get(k,0.) for k in labels])
        if f.ev(y) is None:y*=0.
        if f.ev(y) is None:
            print("NO_ROOT",amp,n,J,flush=True);continue
        if not rows:
            u,G=f.ev(y,True)
            dr=np.random.default_rng(609).normal(size=len(y));dr/=np.linalg.norm(dr)
            err=max(abs((f.ev(y+dr*1.e-6)-f.ev(y-dr*1.e-6))/(2.e-6)-G@dr))
            print("VALIDATE",amp,np.max(abs(u)),err,flush=True)
            if amp==e:assert max(abs(u))<1.e-8
            assert err<1.e-6
        if amp!=e:
            mu=1.e-5
            for it in range([20,16,12][i]):
                u,A=f.ev(y,True);s=u@u;g=A.T@u;M=A.T@A
                diag=M.diagonal().clip(1.e-8)
                for k in range(15):
                    step=solve(M+np.diag(diag*mu),-g,assume_a='pos')
                    v=f.ev(y+step);gain=-1 if v is None else s-v@v
                    if gain>0:
                        y+=step
                        rate=gain/(step@(mu*diag*step-g))
                        mu=max(1.e-12,mu*(.23 if rate>.7 else .87 if rate>.18 else 1.7))
                        break
                    mu*=6.
                else:break
                if gain<1.e-10*s:break
        cur[i]=dict(zip(labels,y))
        check=Ring(amp,n,J,word,True)
        score=check.ev(y,audit=True)
        if score is None:score=dict(failed='root')
        res=dict(amp=amp,n=n,J=J,**score)
        print("MOTION",json.dumps(res),flush=True)
        rows.append(res);states['r%d_%d'%(ia,i)]=y;dump()
    olds=cur
dump()
for name in ('ringfit.json','ringfit.npz'):
    data=Path(name).read_bytes();print('DIGEST',name,len(data),hashlib.sha256(data).hexdigest())
