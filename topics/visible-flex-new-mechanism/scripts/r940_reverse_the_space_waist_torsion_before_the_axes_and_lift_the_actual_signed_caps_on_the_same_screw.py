"""Reverse m before the mirrors, preserving an open helical seat. Rebuild and solve the sphere."""
from pathlib import Path
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
import json,sys,hashlib
import r940_build_the_exactly_closed_smooth_alternating_space_helix_and_sample_the_actual_two_sided_flat_strip as frame
import r940_join_the_alternating_flat_screw_strip_to_two_true_poles_and_solve_the_signed_closed_metric_in_physical_positions as cap
from r940_build_the_exactly_closed_smooth_alternating_space_helix_and_sample_the_actual_two_sided_flat_strip import U,Y,Z,norm,proj,exposure

def smooth(t):
    z=np.clip(t,0.,1.)
    r=z*(1.-z);d=1.-2.*z
    return np.array([frame.step(z)[0],630*r**4,2520*r**3*d,2520*(3*r*r*d*d-2*r**3)])

class Switch(frame.Arc):
    def __init__(self,w,params):
        self.w=w
        self.b,self.width,self.c1,self.m1,self.end=params
        self.eps=1-self.b+self.width/2
        assert self.b+self.width*.5<1-self.end
        def err(x):
            self.lam,self.beta=x
            self.c=w/np.hypot(1.,self.lam)
            beta=self.beta
            f=np.concatenate([np.zeros(3),np.cos(beta)*Y-np.sin(beta)*Z,U,np.sin(beta)*Y+np.cos(beta)*Z])
            def rhs(t,u):
                X,T,N,V=u.reshape(4,3)
                v=frame.step(.5+(t-self.b)/self.width)[0]
                c=self.c+(self.c1-self.c)*v
                m=-self.lam*self.c*(1-v)+self.m1*v*frame.step((1-t)/self.end)[0]
                return np.array([-T,c*N,-c*T-m*V,m*N]).ravel()
            sol=solve_ivp(rhs,(0.,1.),f,method="DOP853",rtol=9.e-14,atol=3.e-15,
                       dense_output=True,max_step=min(self.width,self.end)*.38)
            q,t,_,_=sol.y[:,-1].reshape(4,3)
            self.base=-q[1]*np.sqrt(2.)*U
            self.sol=sol.sol
            return t[[0,2]]
        ret=root(err,[1.9,.7],tol=1.e-11)
        self.defect=float(np.linalg.norm(err(ret.x)))
        assert self.defect<1.e-10
    def data(self,x):
        s=(x+1)%2-1
        k=np.rint((x-s)*.5).astype(int)%4
        r=np.sign(s)
        v=smooth(.5+(abs(s)-self.b)/self.width)*(r[None,:]/self.width)**np.arange(4)[:,None]
        u=smooth((1-abs(s))/self.end)*(-r[None,:]/self.end)**np.arange(4)[:,None]
        d=np.zeros_like(v);d[0]=1.
        C=self.c*(d-v)+self.c1*v
        # Supports of v' and u' are disjoint, vu=v+u-1.
        M=((-self.lam*self.c)*(d-v)+self.m1*(v+u-d))*(1.-2.*(k%2))[None,:]
        c,c1,c2,c3=C
        p=M[0]/c
        dp=(M[1]-p*c1)/c
        dd=(M[2]-p*c2-2*dp*c1)/c
        ddd=(M[3]-p*c3-3*dp*c2-3*dd*c1)/c
        return c,c1,c2,p,dp,dd,ddd
    def whole(self,x):
        X,T,N,V,_,_=super().whole(x)
        p,dp=self.data(x)[3:5]
        return X,T,N,V,p,dp
    def strip(self,x,b):
        b=np.broadcast_to(b,x.shape)
        s=x.copy()
        for _ in range(9):
            p,dp=self.data(s)[3:5]
            s-=(s-b*p-x)/(1-b*dp)
        X,T,N,V,p,dp=self.whole(s)
        assert np.max(abs(s-b*p-x))<3.e-13
        return X+b[:,None]*(V-p[:,None]*T),T,N,V,self.data(s)[0]/(1-b*dp),p

def test(a,cfg):
    x=np.arange(8192)/1024.
    X,T,N,V,p,dp=a.whole(x)
    c=a.data(x)[0]
    A=a.whole(np.array([-cfg["turn"]*.5,0.,-1.]))[0]
    h=A[0,2];rho=norm(A[0,:2])
    assert rho**2>=2*h*h
    r=cfg["R"]
    i=np.argmax(abs(dp))
    j=np.argmax(c*(1+p*p)/(1-cfg["edge"]*abs(dp)))
    v=a.whole(np.array([-1.]))[3][0]
    phi=np.arcsin(v[2])
    H0=h*np.sqrt(1+2*(h/rho)**2)
    mx=np.max(norm(X-r*N))+r
    return dict(w=a.w,params=[a.b,a.width,a.c1,a.m1,a.end],c=a.c,lam=a.lam,beta=a.beta,defect=a.defect,
       pole_req=float(H0),low_cost=float(A[2,0]+r*(np.pi-phi-np.sin(phi))),
       rate=float(dp[i]),peak=float(r*c[j]*(1+p[j]*p[j])/(1-cfg["edge"]*abs(dp[j]))),
       peak_at=float(x[j]),mark=float(2*h),diameter=float(2*h/.3),axis=A[2].tolist(),vz=float(v[2]),
       radius=float(norm(X).max()),center=float(mx),dot=float(proj(X,N).min()),
       gap=float(1-a.eps-cfg["turn"]*.5-cfg["edge"]*a.lam))

class Rim(cap.Rim):
    def __init__(self,cfg,w,eps):
        self.a=arc=Switch(w,eps);self.cfg=cfg
        n=cfg['nodes'];self.n=n;self.w=w;self.eps=eps
        x=np.arange(n)*8./n-1.
        X,T,N,V,c,p=arc.strip(x,cfg["edge"])
        self.k=(np.fft.rfftfreq(n)*n*np.pi/4)[:,None]
        self.f=f=np.fft.rfft(np.stack([X,V,(-c*p*p)[:,None]*N]),axis=1)
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]
        self.count=test(arc,cfg)
        exact=np.stack([T,(-c)[:,None]*N,(-p*c)[:,None]*N])
        fft=np.fft.irfft(np.stack([1j*self.k*f[0],-self.k**2*f[0],1j*self.k*f[1]]),n,axis=1)
        off=np.unique(np.r_[0:n//4:4,0:n//48,n//4-np.arange(n//48)])
        tail=np.max(abs(self.tail(off)),axis=(2,3))
        cap.log("WAIST_SEAM",**self.count,physical_tail=tail.tolist(),spectral=np.max(abs(fft-exact),axis=(1,2)).tolist())
    def physical(self,ix):
        # Exact x-derivatives of strip data of orders 0,1,2. No differentiated
        # interpolation here, even in the tiny transition through a mirror.
        b=self.cfg['edge'];x=ix*8./self.n-1.
        s=x.copy()
        for step in range(9):
            p,dp=self.a.whole(s)[-2:]
            s-=(s-b*p-x)/(1-b*dp)
        G,T,N,V,p,dp=self.a.whole(s)
        X=G+b*(V-p[:,None]*T)
        c,c1,c2,p,dp,dd,ddd=self.a.data(s)
        J=1.-b*dp
        l=c/J
        lx=c1/J**2+c*b*dd/J**3
        lxx=c2/J**3+3*b*c1*dd/J**4+c*b*(ddd/J**4+3*b*dd**2/J**5)
        px=dp/J;pxx=dd/J**3
        def mul(q,V):return q[:,None]*V
        Nx=mul(l,T+mul(p,V))
        Nxx=mul(lx,T+mul(p,V))+mul(l,-mul(l*(1+p*p),N)+mul(px,V))
        u=l*p;ux=lx*p+l*px
        v=l*p*p;vx=lx*p*p+2*l*p*px
        vxx=lxx*p*p+4*lx*p*px+2*l*(px*px+p*pxx)
        A=-mul(v,N)
        Ax=-mul(vx,N)-mul(v,Nx)
        Axx=-mul(vxx,N)-2*mul(vx,Nx)-mul(v,Nxx)
        return np.stack([[X,V,A],[T,-mul(u,N),Ax],[-mul(l,N),-mul(ux,N)-mul(u,Nx),Axx]])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    for w,params in cfg["variants"]:
        a=Switch(w,params)
        row=test(a,cfg)
        cap.log("REDIRECT",**row)
    arc=Switch(cfg["w"],cfg["eps"])
    t=test(arc,cfg)
    x=np.arange(2048)/256.
    X=[];N=[]
    for b in (-cfg["edge"],0.,cfg["edge"]):
        u,_,n,_,_,_=arc.strip(x,b);X.append(u);N.append(n)
    cap.log("REAL_SWITCH_BALLS",**t,contacts=exposure(np.vstack(X),np.vstack(N),cfg['R']))
    if t["gap"]<=0.:raise ValueError("screw clearance")
    cap.Rim=Rim
    cap.main()
if __name__=='__main__':main()
