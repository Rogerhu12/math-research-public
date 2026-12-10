"""One physical polar disk on a free meridian; even Fourier GC with a true
Cartesian pole and a reflected geodesic waist. Diagnostic, not certification."""
import os,json,hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import BarycentricInterpolator
from scipy.linalg import solve
word=int(os.environ['CAP_WORD'])
H,b,d=[(1.15,0.,0.),(1.38,-.8,.22),(1.48,-1.6,.65),(1.54,-2.6,1.3),
       (1.36,-2.,1.25),(1.46,-3.,2.3)][word]
def coeff(x,a):
    v=1-x*x
    U=1+x*x*(a+x*x*(b+d*x*x))
    Up=x*(2*a+x*x*(4*b+6*d*x*x))
    Upp=2*a+x*x*(12*b+30*d*x*x)
    P=v*Up-x*U
    V2=H*H*v+P*P
    B=v*U/np.sqrt(V2)
    c=-P/np.sqrt(V2)
    lam=U*(U+2*x*v*Up-v*v*Upp)/V2
    chi=H/(U*np.sqrt(V2))
    return B,c,lam,chi
def shoot(a):
    def rhs(x,y):
        B,c,l,_=coeff(x,a)
        n,m=y
        return [(2*c*l*n-2*m)/B,(-2*l*n+c*(1+l)*m)/B]
    res=solve_ivp(rhs,(1-1.e-9,0.),[1.,1.],method='DOP853',rtol=1.e-11,atol=1.e-12,dense_output=True)
    assert res.success
    return res
def m0(a):return shoot(a).y[1,-1]
grid=np.linspace(max(.501,-.84-b-d),4.,56)
roots=[]
last=None
for a in grid:
    U=1+np.arange(201)/200*(a+np.arange(201)/200*(b+d*np.arange(201)/200))
    if min(U)<.10:continue
    m=m0(a)
    if last and last[1]*m<0:roots.append(brentq(m0,last[0],a,xtol=3.e-14))
    last=(a,m)
print('MOTHER',word,H,b,d,roots)
class Grid:
    def __init__(self,N,J):
        self.N=N;self.J=J
        t=np.arange(N+1)*np.pi/N
        x=self.x=(1-np.cos(t))*.5
        w=(-1.)**np.arange(N+1);w[[0,-1]]*=.5
        D=w[None,:]/w[:,None]/(x[:,None]-x[None,:]+np.eye(N+1))
        D-=np.diag(D.sum(1))
        self.D=D
        # Independent values: n,m excluding pole, except fixed waist
        # n_2 and all waist m. Pole anisotropy and meridian are free.
        self.free=np.ones((N+1,2*J+1),bool)
        self.free[-1]=False;self.free[0,1]=False;self.free[0,J+1:]=False
        self.rows=self.free.copy();self.rows[0,1]=True
        self.rows[-1,0]=True
        self.k=2*np.arange(J+1)
        self.q=(np.arange(6*J+3)+.5)*np.pi/(6*J+3)
        self.C=np.cos(np.outer(self.k,self.q));self.S=np.sin(np.outer(self.k[1:],self.q))
        self.PC=2*self.C.T/len(self.q);self.PC[:,0]*=.5
    def vec(self,u,a):return np.r_[u[self.free],u[-1,1],a]
    def full(self,v,W):
        u=np.zeros(self.free.shape,dtype=v.dtype)
        u[self.free]=v[:-2]
        u[0,1]=W
        z=v[-2];u[-1,0]=np.sqrt(1+z*z);u[-1,1]=u[-1,self.J+1]=z
        return u
    def field(self,u,lam):
        n=u[:,:self.J+1]@self.C;m=u[:,self.J+1:]@self.S
        ell=(lam[:,None]+m*m)/n
        return n,m,ell
    def fun(self,v,W,jac=False):
        J,N,k=self.J,self.N,self.k
        u=self.full(v,W)
        B,c,lam,chi=coeff(self.x,v[-1])
        n,m,ell=self.field(u,lam)
        E=ell@self.PC
        F=B[:,None]*(self.D@u)
        F[:,:J+1]+=c[:,None]*(E-lam[:,None]*u[:,:J+1])
        F[:,1:J+1]+=k[1:]*u[:,J+1:]
        F[:,J+1:]-=k[1:]*E[:,1:]+(c*(1+lam))[:,None]*u[:,J+1:]
        # last scalar (equator evaluation of m2 derivative) restores
        # the free pole amplitude and meridian parameter count.
        F[-1,0]=F[0,J+1]
        f=F[self.rows]
        if not jac:return f
        # Diagonal angular blocks of the physical Gauss derivative.
        h=2*J+1
        R=np.zeros((N+1,h,h))
        A=np.concatenate(((-ell/n)[:,:,None]*self.C.T[None,:,:],
                          (2*m/n)[:,:,None]*self.S.T[None,:,:]),axis=2)
        U=self.PC.T@A
        R[:,:J+1,:]=c[:,None,None]*U
        R[:,J+1:,:]=-k[None,1:,None]*U[:,1:]
        i=np.arange(J+1)
        R[:,i,i]-=(c*lam)[:,None]
        R[:,i[1:],i[1:]+J]+=k[1:]
        R[:,J+1+i[:-1],J+1+i[:-1]]-=(c*(1+lam))[:,None]
        M=np.kron(B[:,None]*self.D,np.eye(h)).reshape(N+1,h,N+1,h)
        for i in range(N+1):M[i,:,i,:]+=R[i]
        M[-1,0]=M[0,J+1]
        G=M[self.rows]
        pole=G[:,-1,1]+G[:,-1,J+1]+v[-2]/u[-1,0]*G[:,-1,0]
        vv=v.astype(complex);vv[-1]+=1j*1.e-20
        return f,np.c_[G[:,self.free],pole,self.fun(vv,W).imag*1.e20]
    def solve(self,v,W):
        for it in range(22):
            f,M=self.fun(v,W,True);norm=max(abs(f))
            if norm<3.e-11:return v,it,norm,True
            step=solve(M,-f,check_finite=False)
            for p in range(12):
                trial=v+step*2.**-p
                n=self.full(trial,W)[:,:self.J+1]@self.C
                if n.min()<.006 or np.max(np.abs(trial))>12:continue
                loss=max(abs(self.fun(trial,W)))
                if loss<norm:
                    v=trial;break
            else:break
        return v,it,max(abs(self.fun(v,W))),False
    def audit(self,v,W):
        J,N,k=self.J,self.N,self.k
        u=self.full(v,W)
        x=(1-np.cos((np.arange(2*N)+.5)*np.pi/(2*N)))*.5
        ip=BarycentricInterpolator(self.x,u)
        y=ip(x);dy=ip.derivative(x)
        q=(np.arange(12*J+2)+.5)*np.pi/(12*J+2)
        C=np.cos(np.outer(k,q));S=np.sin(np.outer(k[1:],q))
        B,c,L,ch=coeff(x,v[-1])
        n=y[:,:J+1]@C;m=y[:,J+1:]@S
        nq=-(y[:,1:J+1]*k[1:])@S;mq=(y[:,J+1:]*k[1:])@C[1:]
        l=(L[:,None]+m*m)/n
        lq=(2*m*mq-l*nq)/n
        a=B[:,None]*(dy[:,:J+1]@C)+mq+c[:,None]*(l-L[:,None]*n)
        b=B[:,None]*(dy[:,J+1:]@S)+lq-(c*(1+L))[:,None]*m
        cur=ch[:,None]*(abs(n+l)+np.hypot(n-l,2*m))*.5
        t=np.linspace(0,np.pi/2,12001)
        ang=(u[0,0]-1)*t+t+np.sum((u[0,1:J+1]/k[1:])[:,None]*np.sin(np.outer(k[1:],t)),axis=0)
        xw=np.trapezoid(np.cos(ang),t);yw=np.trapezoid(np.sin(ang),t)
        return dict(a=v[-1],sigma=v[-2],pmean=u[0,0]-1,off=max(np.max(abs(a)),np.max(abs(b))),
                    min_n=n.min(),curv=cur.max(),xw=xw,yw=yw,displacement=abs(xw-yw))
allrows=[];states={}
for nr,a0 in enumerate(roots[:2]):
    sh=shoot(a0)
    prev=None
    for N,J in [(22,5),(36,9),(50,14)]:
        g=Grid(N,J)
        X=g.x
        Y=sh.sol(X);Y[:,-1]=1
        Y/=Y[0,0]
        samples=np.array([.001,.005,.015,.035,.06,.10,.15,.20,.26,.32,.38,.44,.50,.56,.62,.68,.74,.80,.86,.92,1.,1.10,1.20,1.30])
        solved=[]
        for i,W in enumerate(samples):
            if not solved:
                u=np.zeros(g.free.shape);u[:,0]=1
                u[:,1]=W*Y[0];u[:,J+1]=W*Y[1]
                seed=g.vec(u,a0)
            elif len(solved)<2:
                seed=solved[-1].copy()
                seed[:-1]*=W/samples[i-1]
                seed[:-2]-=np.broadcast_to(np.eye(1,2*J+1),g.free.shape)[g.free]*(W/samples[i-1]-1.)
            else:
                seed=solved[-1]+(solved[-1]-solved[-2])*((W-samples[i-1])/(samples[i-1]-samples[i-2]))
            if prev is not None and i<len(prev):
                z=prev[i];u=np.zeros(g.free.shape)
                small=BarycentricInterpolator(gp.x,gp.full(z,W))(X)
                u[:,:gp.J+1]=small[:,:gp.J+1]
                u[:,J+1:J+1+gp.J]=small[:,gp.J+1:]
                seed=g.vec(u,z[-1])
            v,it,err,ok=g.solve(seed,W)
            row=dict(mother=nr,N=N,J=J,W=float(W),it=it,err=err,ok=ok,**g.audit(v,W))
            print('RETURN',json.dumps(row))
            states['u%d_%d_%d'%(nr,J,i)]=v
            allrows.append(row)
            if not ok:break
            solved.append(v)
        gp,prev=g,solved
with open('record.json','w') as z:json.dump(dict(H=H,b=b,d=d,roots=roots,rows=allrows),z)
np.savez_compressed('states.npz',**states)
for p in ['record.json','states.npz']:
    data=open(p,'rb').read()
    print('DIGEST',p,len(data),hashlib.sha256(data).hexdigest())
