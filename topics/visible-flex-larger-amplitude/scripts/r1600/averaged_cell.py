"""A finite dihedral metric and one half-cell of a closed material motion.
The two endpoint material reflections are realized exactly in space. Reflect
and repeat the half-cell to recover a quarter material turn. Every Gram
comparison uses one metric defined by an exact finite group average.
"""
import json,os
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebvander,chebval,chebder
from scipy.integrate import cumulative_trapezoid,trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares


def angle(q):
    cap,b,M=7/3,.01,64
    duty=(1-b)/(cap-b);j=np.arange(1,M+1)
    c=(cap-b)*(1-j/(M+1))*np.sin(np.pi*j*duty)/(np.pi*j*j)
    return q+np.sin(q[...,None]*2*j)@c


class Waist:
    def __init__(self):
        n=8192;q=2*np.pi*np.arange(n)/n
        tangent=1j*np.exp(1j*angle(q))
        mode=np.fft.fftfreq(n)*n
        inv=np.zeros(n,dtype=complex);inv[1:]=1/(1j*mode[1:])
        pos=np.fft.ifft(np.fft.fft(tangent)*inv)
        self.position=CubicSpline(np.r_[q,2*np.pi],np.r_[pos,pos[0]],bc_type="periodic")
    def at(self,q):
        return self.position(q%(2*np.pi)),1j*np.exp(1j*angle(q))


def meridian(th):
    t=np.sin(th);y=t*t
    e,f=1.17,.45
    d=y/2+(e*y*y+f*y**3)*(1-y)**2
    p=-t**3+4*e*t**3*(1-y)**2*(1-2*y)+2*f*t**5*(1-y)**2*(3-5*y)
    ds=np.exp(d);r=ds*np.cos(th)
    return r,ds,ds*p,ds*np.sqrt(np.maximum(0,1-p*p))


class Surface:
    def __init__(self,th,q,waist,n,h):
        self.th,self.q,self.n,self.h=th,q,n,h
        r,ds,rt,zt=meridian(th)
        c,s=np.cos(th),np.sin(th)
        chi=(1-s**4)**3;chip=-12*(1-s**4)**2*s**3*c
        g,gq=waist.at(q)
        ei=np.exp(1j*q)
        hard=g/ei-1
        hardq=gq/ei-1j
        h0=rt[:,None]+chip[:,None]*hard[None,:]
        h1=1j*r[:,None]+chi[:,None]*hardq[None,:]
        self.base_theta=np.stack((h0.real,h0.imag,np.repeat(zt[:,None],len(q),axis=1)),axis=2)
        self.base_q=np.stack((h1.real,h1.imag,np.zeros_like(h1.real)),axis=2)
        self.base_xy=r[:,None]*ei+chi[:,None]*(g-ei)
        self.base_z=cumulative_trapezoid(zt,th,initial=0)
        self.ds,self.r=ds,r
        var=2*s*s-1
        pol=chebvander(var,n-1)
        dp=np.column_stack([chebval(var,chebder(v)) for v in np.eye(n)])*(4*s*c)[:,None]
        self.labels=[]
        Ts=[];Qs=[];Xs=[]
        for parity in (0,1):
            for m in range(0,2*h+1,2):
                specs=[("h",1+m)]+([("h",1-m)] if m else [])+([("z",m)] if (m or parity==0) else [])
                for kind,j in specs:
                    power=abs(j);order=4 if kind=="h" else 3
                    weight=s**order*c**power
                    dw=order*s**(order-1)*c**(power+1)
                    if power:dw-=power*s**(order+1)*c**(power-1)
                    W=weight[:,None]*pol;Wt=dw[:,None]*pol+weight[:,None]*dp
                    if kind=="h":
                        ang=np.exp(1j*(j-1)*q)*(1j if parity else 1)
                        pos=np.stack((ang.real,ang.imag,np.zeros(len(q))),axis=1)
                        der=np.stack((-j*ang.imag,j*ang.real,np.zeros(len(q))),axis=1)
                    else:
                        ang=np.sin(j*q) if parity else np.cos(j*q)
                        der=j*np.cos(j*q) if parity else -j*np.sin(j*q)
                        pos=np.stack((np.zeros(len(q)),np.zeros(len(q)),ang),axis=1)
                        der=np.stack((np.zeros(len(q)),np.zeros(len(q)),der),axis=1)
                    for i in range(n):
                        self.labels.append((parity,kind,j,i))
                        Ts.append(Wt[:,i,None,None]*pos[None,:,:]/ds[:,None,None])
                        Qs.append(W[:,i,None,None]*der[None,:,:]/r[:,None,None])
                        Xs.append(W[:,i,None,None]*pos[None,:,:])
        self.T=np.moveaxis(np.array(Ts),0,-1);self.Q=np.moveaxis(np.array(Qs),0,-1)
        self.X=np.moveaxis(np.array(Xs),0,-1);self.K=len(self.labels)
        self.ev=np.array([i for i,l in enumerate(self.labels) if l[0]==0])
        self.od=np.array([i for i,l in enumerate(self.labels) if l[0]==1])
    def raw(self,b,jac=False):
        S=self.base_theta/self.ds[:,None,None]+self.T@b
        T=self.base_q/self.r[:,None,None]+self.Q@b
        G=np.stack((np.sum(S*S,axis=2),np.sum(S*T,axis=2),np.sum(T*T,axis=2)))
        if not jac:return G
        apply=lambda w,M:np.einsum("tqi,tqik->tqk",w,M,optimize=True)
        return G,np.stack((2*apply(S,self.T),apply(S,self.Q)+apply(T,self.T),
                           2*apply(T,self.Q)))
    def positions(self,b):
        v=self.X@b
        return self.base_xy+(v[:,:,0]+1j*v[:,:,1])*np.exp(1j*self.q),self.base_z[:,None]+v[:,:,2]


def avg(a,N):
    shape=a.shape
    return np.tile(a.reshape(shape[:2]+(N,shape[2]//N)+shape[3:]).mean(axis=2),
                   (1,1,N)+(1,)*(a.ndim-3))


class Film:
    def __init__(self,N,waist,n,h,nt,nq,times,hold=False,frozen=None):
        self.N,self.times=N,times
        self.th=np.r_[0,(np.arange(nt)+(.321 if hold else .5))/nt*np.pi/2]
        self.q=(np.arange(nq)+(.217 if hold else .0))*2*np.pi/nq
        self.main=Surface(self.th,self.q,waist,n,h)
        self.phase=np.pi/N*np.array(times)
        self.free=frozen is None
        self.target_at=lambda j:Surface(self.th,self.q-self.phase[j],waist,*(frozen[:2] if frozen else (n,h)))
        self.targets=([self.target_at(j) for j in range(len(times))] if self.free and not hold else None)
        self.saved=([avg(self.target_at(j).raw(frozen[2]),N) for j in range(len(times))] if frozen else None)
        M=self.main;e=len(M.ev);o=len(M.od)
        self.expand=[]
        self.proj=np.zeros((M.K,2*e+o))
        self.proj[M.ev,np.arange(e)]=1
        for t in times:
            P=self.proj.copy()
            P[M.ev,e+np.arange(e)]=t
            P[M.od,2*e+np.arange(o)]=4*t*(1-t)
            self.expand.append(P)
        self.labels=[("base",*M.labels[i]) for i in M.ev]+[("mirror",*M.labels[i]) for i in M.ev]+[("odd",*M.labels[i]) for i in M.od]
    def eval(self,v,jac=False):
        M=self.main;ret=[]
        for j,P in enumerate(self.expand):
            if self.free:
                if jac:
                    tar,J0=self.targets[j].raw(self.proj@v,True)
                    core=avg(J0[:,:,:,M.ev],self.N)
                    J0=np.concatenate((core,np.zeros_like(core),np.zeros((*core.shape[:3],len(M.od)))),axis=3)
                else:tar=self.targets[j].raw(self.proj@v)
                tar=avg(tar,self.N)
            else:
                tar=self.saved[j]
                if jac:J0=0
            if jac:
                A,A0=M.raw(P@v,True)
                raw=np.concatenate((A0[:,:,:,M.ev],self.times[j]*A0[:,:,:,M.ev],4*self.times[j]*(1-self.times[j])*A0[:,:,:,M.od]),axis=3)
                J=raw-J0
                ret.append(J.reshape(-1,len(v)))
            else:
                A=M.raw(P@v)
                ret.append((A-tar).ravel())
            if j==0:
                # Keep the axial scale/positive parametric area of the actual
                # common target; these rows define no changes of physical g.
                det=A[0]*A[2]-A[1]**2
                if jac:
                    ddet=A[0,:,:,None]*raw[2]+A[2,:,:,None]*raw[0]-2*A[1,:,:,None]*raw[1]
                    ret.append((.25*(A[0]>1.08)[:,:,None]*raw[0]).reshape(-1,len(v)))
                    ret.append((-.25*(det<.62)[:,:,None]*ddet).reshape(-1,len(v)))
                else:
                    ret.append((.25*np.maximum(A[0]-1.08,0)).ravel())
                    ret.append((.25*np.maximum(.62-det,0)).ravel())
        return np.vstack(ret) if jac else np.concatenate(ret)
    def audit(self,v):
        res=[]
        for j,P in enumerate(self.expand):
            raw=self.main.raw(P@v)
            tar=avg(self.target_at(j).raw(self.proj@v),self.N) if self.free else self.saved[j]
            det=tar[0]*tar[2]-tar[1]**2
            if np.min(det)<=0:raise ValueError("frozen metric signature")
            # Triangular inverse square root via the actual Cholesky frame.
            a,b,c=tar
            U,V,W=raw-tar
            P1=U/a
            P2=(V-b*P1)/np.sqrt(det)
            P3=(a*W-2*b*V+b*b*P1)/det
            xy,z=self.main.positions(P@v)
            diameter=2*np.max(np.hypot(abs(xy),z))
            speed=np.sqrt(tar[0])*self.main.ds[:,None]
            length=np.max(trapezoid(speed,self.th,axis=0))
            res.append(dict(t=float(self.times[j]),gram=[float(np.max(abs(d))) for d in [P1,P2,P3]],
                  Dsample=float(diameter),Lsample=float(length),detmin=float(np.min(det)),
                  nonradial=float(max(np.ptp(a,axis=1).max(),np.ptp(b,axis=1).max(),np.ptp(c,axis=1).max()))))
        return res


def main():
    N=int(os.environ["SCIENCE_INPUT"]);waist=Waist()
    result=dict(N=N,hard=[7/3,.01,64],stages=[])
    old=None;frozen=None
    for n,h,nt,nq,ns,lock in ((3,3,15,4*N,4,False),(4,4,21,6*N,5,False),
                              (5,5,25,8*N,5,True)):
        f=Film(N,waist,n,h,nt,nq,np.linspace(0,1,ns),frozen=frozen if lock else None)
        if old:v0=np.array([old.get(l,0) for l in f.labels])
        else:v0=np.zeros(len(f.labels))
        if not old:
            direction=np.random.default_rng(6831).normal(size=len(v0));direction/=np.linalg.norm(direction)
            e=1e-6
            D=f.eval(v0,True)@direction
            ref=(f.eval(v0+e*direction)-f.eval(v0-e*direction))/(2*e)
            error=np.max(abs(D-ref))/(1+np.max(abs(D)))
            if error>3e-6:raise RuntimeError(("analytic cell derivative",error))
        sol=least_squares(f.eval,v0,jac=lambda v:f.eval(v,True),max_nfev=55 if not lock else 40,
                          bounds=(-2.,2.),x_scale="jac",ftol=2e-10,xtol=2e-10,gtol=1e-11)
        inspect=Film(N,waist,n,h,2*nt+1,2*nq,np.linspace(0,1,13),True,frozen if lock else None)
        old=dict(zip(f.labels,sol.x));rows=inspect.audit(sol.x)
        del inspect
        result["stages"].append(dict(n=n,h=h,frozen=lock,labels=f.labels,coeff=sol.x.tolist(),rows=rows,nfev=sol.nfev))
        if not lock:frozen=(n,h,f.proj@sol.x)
        print("EXACT_DIHEDRAL_CELL",N,n,h,lock,sol.nfev,
              np.max([x["gram"] for x in rows],axis=0).tolist(),
              rows[0]["Dsample"],max(r["Lsample"] for r in rows),rows[0]["nonradial"],flush=True)
        Path("cell.json").write_text(json.dumps(result,allow_nan=False)+"\n")

if __name__=="__main__":main()
