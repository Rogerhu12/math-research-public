"""Solve the full nonlinear positive-disk Hardy boundary problem and develop its actual curvature-changing continuation."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import newton_krylov,NoConvergence
from scipy.integrate import solve_ivp
P=2*np.pi
def lam(r):return 2/(1+r*r)
def A(r):return lam(r)**2/2
def Ap(r):return -8*r/(1+r*r)**3
class Disk:
    def __init__(self,n,k):
        self.r=(1-np.cos(np.pi*np.arange(n)/(n-1)))/2;self.r[0]=0;self.r[-1]=1;self.k=np.arange(-k,k+1)
        self.na=4*k+16;rr=self.r
        g,w=np.polynomial.legendre.leggauss(12);dx=np.diff(rr)
        x=(rr[:-1,None]+rr[1:,None]+dx[:,None]*g)/2;W=dx[:,None]*w/2
        basis=CubicSpline(rr,np.eye(n),axis=0)(x);Id=np.eye(n);Ts=[]
        for j in self.k:
            t=np.zeros((n,n))
            fun=(2*j+2)*A(x)/x-Ap(x)
            if j>=0:
                kern=(rr[:-1,None]/x)**j;run=(rr[:-1]/rr[1:])**j
                b=np.einsum('ij,ijz->iz',W*kern*fun,basis);t[-1,-1]=-A(1.)
                for i in range(n-2,-1,-1):t[i]=run[i]*t[i+1]-b[i]
            else:
                kern=(x/rr[1:,None])**(-j);run=(rr[:-1]/rr[1:])**(-j)
                b=np.einsum('ij,ijz->iz',W*kern*fun,basis)
                for i in range(1,n):t[i]=run[i-1]*t[i-1]+b[i-1]
            t+=A(rr)[:,None]*Id;Ts.append(t)
        self.T=np.array(Ts)
    def physical(self,Q,theta):
        return Q@np.exp(1j*self.k[:,None]*theta[None,:])
    def rhs(self,Q,amp):
        r=self.r;theta=P*np.arange(self.na)/self.na;q=self.physical(Q,theta)
        H=np.sqrt(1+4*abs(q)**2/lam(r[:,None])**4);H-=H[0,0]
        modes=np.fft.fft(H,axis=1)/self.na
        U=np.einsum('krs,sk->rk',self.T,modes[:,(self.k+2)%self.na]);U[0,self.k!=0]=0.
        for k,val in [(0,1.),(1,.38+.16j),(2,-.23j),(4,.12)]:
            U[:,self.k==k]+=amp*val*r[:,None]**k
        return U
    def solve(self,amp,Q):
        hist=[];Q=Q.copy();best=Q.copy();errbest=1e4
        for _ in range(150):
            R=self.rhs(Q,amp)-Q;err=float(abs(R).max());hist.append(err)
            if err<errbest:best=Q.copy();errbest=err
            if not np.isfinite(err) or err>3.:break
            if err<1e-12:return Q,hist
            Q+=.65*R
        Q=best;n=len(self.r);k=len(self.k)
        def vec(q):return np.stack([q.real,q.imag],-1).ravel()
        def un(q):return (q.reshape(n,k,2)@np.array([1,1j]))
        def fun(q):
            q=un(q);return vec(q-self.rhs(q,amp))
        try:tmp=newton_krylov(fun,vec(Q),f_tol=2e-11,maxiter=16,method='lgmres')
        except NoConvergence as ex:tmp=ex.args[0]
        Q=un(tmp);hist.append(float(abs(Q-self.rhs(Q,amp)).max()))
        return Q,hist
def reconstruct(d,Q,angles):
    theta=P*(np.arange(angles)+.237)/angles;rr=d.r;qfun=CubicSpline(rr,Q,axis=0);ex=np.exp(1j*d.k[:,None]*theta)
    co=np.cos(theta);si=np.sin(theta);zz=np.zeros_like(co);one=zz+1
    T=np.stack([co,si,zz],-1);V=np.stack([-si,co,zz],-1);N=np.stack([zz,zz,one],-1)
    state=np.stack([N.copy(),T,V,N],1);samples=[state.copy()]
    def shape(r):
        q=qfun(r)@ex;h=np.sqrt(1+4*abs(q)**2/lam(r)**4);z=2*q*np.exp(2j*theta)/lam(r)**2
        return h+z.real,-z.imag,h-z.real
    def rhs(r,z):
        X,t,v,n=np.moveaxis(z,1,0);a,b,c=shape(r);l=lam(r)
        return l*np.stack([t,-a[:,None]*n,-b[:,None]*n,a[:,None]*t+b[:,None]*v],1)
    for i in range(1,len(rr)):
        x=rr[i-1];h=rr[i]-x;aa=rhs(x,state);bb=rhs(x+h/2,state+h*aa/2);cc=rhs(x+h/2,state+h*bb/2);dd=rhs(x+h,state+h*cc)
        state+=h*(aa+2*bb+2*cc+dd)/6;samples.append(state.copy())
    stack=np.array(samples);n=len(theta);freq=np.fft.fftfreq(n)*n
    def diff(x,axis):return np.fft.ifft((1j*freq[:,None])*np.fft.fft(x,axis=axis),axis=axis).real
    xu=diff(stack[:,:,0],1);expected=(rr*lam(rr))[:,None,None]*stack[:,:,2]
    frame_def=float(np.max(np.linalg.norm(xu-expected,axis=2)))
    rmid=.5*(rr[1:]+rr[:-1]);ix=rmid>.006;rmid=rmid[ix];q=qfun(rmid)@ex;qr=qfun(rmid,1)@ex;qu=qfun(rmid)@(1j*d.k[:,None]*ex)
    L=lam(rmid[:,None]);H=np.sqrt(1+4*abs(q)**2/L**4)
    hr=(4*np.real(np.conj(q)*qr)/L**4+8*rmid[:,None]*L*abs(q)**2/L**4)/H
    hu=4*np.real(np.conj(q)*qu)/(L**4*H)
    cdef=.5*np.exp(1j*theta)*(qr+1j*qu/rmid[:,None])-A(rmid[:,None])*.5*np.exp(-1j*theta)*(hr-1j*hu/rmid[:,None])
    return theta,qfun,stack,state,shape(1.),float(np.max(abs(cdef))),frame_def
def extend(th,state,sk,L,steps):
    X,V,T,N=np.moveaxis(state,1,0);nr,m,k=sk
    Z=np.column_stack([k,m,X,T,V,N]);n=len(k);freq=np.fft.fftfreq(n)*n
    J=solve_ivp(lambda s,v:[v[1],-(1-2*s/L)*v[0]],[0,L],[1.,0.],dense_output=True,rtol=5e-13,atol=2e-15).sol
    records=[]
    def rhs(s,row):
        C,Cp=J(s);K=1-2*s/L;k,m=row[:,0:2].T;b=Cp/C;n0=(K+m*m)/k
        cols=np.stack([m,n0],1);der=np.fft.ifft(1j*freq[:,None]*np.fft.fft(cols,axis=0),axis=0).real
        T,V,N=row[:,5:8],row[:,8:11],row[:,11:14]
        return np.column_stack([der[:,0]/C+b*(n0-k),der[:,1]/C-2*b*m,V,-m[:,None]*N,-n0[:,None]*N,m[:,None]*T+n0[:,None]*V])
    h=L/steps
    for i in range(steps):
        s=i*h;aa=rhs(s,Z);bb=rhs(s+h/2,Z+h*aa/2);cc=rhs(s+h/2,Z+h*bb/2);dd=rhs(s+h,Z+h*cc);Z+=h*(aa+2*bb+2*cc+dd)/6
        if not np.all(np.isfinite(Z)) or abs(Z).max()>100:return None,[]
    C,Cp=J(L);x=Z[:,2:5];T=Z[:,5:8];U=np.fft.ifft(1j*freq[:,None]*np.fft.fft(x,axis=0),axis=0).real
    rows=dict(end_K=-1.,end_c=float(C),end_cp=float(Cp),min_end_k=float(Z[:,0].min()),max_end_m=float(abs(Z[:,1]).max()),
       end_position_first_defect=float(np.max(np.linalg.norm(U-C*T,axis=1))),length=L)
    return Z,rows
def macro(S):
    X=S[::4,:,0].reshape(-1,3);Y=np.roll(S[::4,:,0],-S.shape[1]//4,axis=1).reshape(-1,3)
    X-=X.mean(0);Y-=Y.mean(0);c=X.T@Y/len(X);ss=np.linalg.svd(c,compute_uv=False)
    sgn=1 if np.linalg.det(c)>=0 else -1;m=(np.sum(X*X)+np.sum(Y*Y))/len(X)
    return [float(np.sqrt(max(0,m-2*(ss[0]+ss[1]+q*sgn*ss[2])))) for q in [1,-1]]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);recs=[];best=0;state=None
    for ri,K in cfg['resolutions']:
        disk=Disk(ri,K);Q=np.zeros((ri,2*K+1),complex)
        for amp in cfg['amplitudes']:
            trial,hist=disk.solve(amp,Q)
            if hist[-1]>2e-8 or not np.isfinite(hist[-1]):recs.append(dict(n=ri,k=K,amp=amp,residual=hist[-1],accepted=False));continue
            Q=trial;th,fun,S,end,sk,cr,fd=reconstruct(disk,Q,cfg['angles'])
            C,cstats=extend(th,end,sk,cfg['transition_length'],cfg['steps'])
            price=macro(S.copy());nr=np.array([np.linalg.norm(x,axis=1).max() for x in S[:,:,0]])
            rec=dict(n=ri,k=K,amp=amp,accepted=True,residual=hist[-1],independent_codazzi=cr,actual_frame_defect=fd,pair_rms=price,
                principal_minimum=float(np.min(np.sqrt(1+4*abs(disk.physical(Q,th))**2/lam(disk.r[:,None])**4)-2*abs(disk.physical(Q,th))/lam(disk.r[:,None])**2)),belt=cstats)
            recs.append(rec)
            if C is not None and (ri==cfg['resolutions'][-1][0] or state is None) and price[0]>=best and fd<.006:
                best=price[0];state=dict(r=disk.r,theta=th,modes=disk.k,Q=Q.copy(),cap_world=S,terminal=C,amplitude=amp)
    if state is None:raise RuntimeError(str(recs))
    f=out/'nonlinear-hardy-registered-spherical-cap-and-true-three-gram-curvature-transition.npz';np.savez_compressed(f,**state)
    ans=dict(rows=recs,member=hashlib.sha256(f.read_bytes()).hexdigest());(out/'all-hardy-positive-disks-and-curvature-changing-physical-mouths.json').write_text(json.dumps(ans));print(json.dumps(ans),flush=True)
if __name__=='__main__':main()
