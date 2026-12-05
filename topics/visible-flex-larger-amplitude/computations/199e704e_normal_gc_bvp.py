"""Two-ended Fourier-Galerkin Gauss-Codazzi BVP in a fixed material clock."""
import argparse,importlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp,solve_ivp
from scipy.interpolate import BPoly
from scipy.spatial.transform import Rotation
base=importlib.import_module('199e704e_normal_cauchy')
gram=importlib.import_module('199e704e_normal_cauchy_gram')
from c9e73f4a_first_gram import cut

def arrange(data,k):
    c=data[:,:,:k+1].copy()
    c[:,:,1::2,0]=0.;c[:,:,::2,1:]=0.
    c[...,0]=c[...,0].real;c[...,1]=1j*c[...,1].imag;c[...,2]=c[...,2].real
    return c

def setup_world(path,k):
    d=np.load(path,allow_pickle=False);g=arrange(d['jet_coefficients'],k);v=d['knots']
    return v,BPoly.from_derivatives(v,[[*row] for row in g]),gram.clock(d['initial_fourier'],40),d['initial_fourier']

class GC:
    def __init__(self,model,j,n,clock):
        self.model=model;self.j=j;self.n=n;self.clock=clock
        self.k=2*np.arange(1,j+1);self.freq=np.arange(n//2+1);self.p=2*np.pi*np.arange(n)/n
        self.Z=np.c_[np.ones(n),np.cos(self.p[:,None]*self.k)];self.S=np.sin(self.p[:,None]*self.k)
        self.Pz=self.Z.T*2/n;self.Pz[0]*=.5;self.Pm=self.S.T*2/n
        self.w=self.weight(self.p);self.bounds=None
    def weight(self,p):
        return 1+2*np.cos(np.asarray(p)[...,None]*np.arange(1,len(self.clock)))@self.clock[1:]
    def profile(self,v):
        v=np.atleast_1d(v);m=self.model;ch=m.ch;A,r,Av,rv=m.newprofiles(v)
        if v.min()<ch.transition or v.max()>.91:raise ValueError('profile gate')
        w,wp,wpp=cut(v,ch.flat,.91)
        rvv=wpp*(ch.fixed_radius-ch.rho-ch.L*(1-v))+2*ch.L*wp+m.f.ref(v,2)[:,0]
        return A,r,Av,-rv/A,-(rvv/A**2-rv*Av/A**3)/r
    def coeff(self,n,m):
        if np.max(n)>=-.04:raise ArithmeticError('warm branch')
        return np.vstack((self.Pz@np.log(-n),self.Pm@m))
    def values(self,y):
        n=-np.exp(self.Z@y[:self.j+1]);m=self.S@y[self.j+1:]
        return n,m
    def rhs(self,v,y):
        A,r,_,rp,K=self.profile(v);n,m=self.values(y);l=(K+m*m)/n
        def dq(f):return np.fft.irfft((1j*self.freq[:,None])*np.fft.rfft(f,axis=0),n=self.n,axis=0)/self.w[:,None]
        return np.vstack((self.Pz@((-A/r)*(dq(m)+rp*(l-n))/n),self.Pm@((-A/r)*(dq(l)-2*rp*m))))
    def boundary(self,ya,yb):
        left,right=self.bounds
        return np.r_[ya[:self.j+1]-left,yb[1:self.j+1]-right[1:]]
    def extract(self,v,c,k):
        A,r,_,_,_=self.profile(v);f=np.arange(k+1)
        T=np.exp(1j*self.p[:,None]*f);T[:,1:]*=2
        def angle(z,j):return np.einsum('pf,vfx,f->pvx',T,z,(1j*f)**j,optimize=True).real
        U=angle(c(v),1);V=angle(c(v,1),0);normal=np.cross(-V,U);normal/=np.linalg.norm(normal,axis=-1)[...,None]
        n=(angle(c(v),2)*normal).sum(-1)/(self.w[:,None]*r)**2
        m=-(angle(c(v,1),1)*normal).sum(-1)/(A*r*self.w[:,None])
        return self.coeff(n,m)
    def holonomy(self,v,y,quarter=False):
        A,r,_,rp,K=[a[0] for a in self.profile([v])];j=self.j
        def rhs(p,x):
            n=-np.exp(y[0]+np.cos(p*self.k)@y[1:j+1]);m=np.sin(p*self.k)@y[j+1:];w=self.weight(p)
            H=x[3:].reshape(3,3);Omega=np.array([[0,-rp,-r*m],[rp,0,-r*n],[r*m,r*n,0.]])
            return np.r_[r*H[:,1],(H@Omega).ravel()]*w
        rr=solve_ivp(rhs,(0.,np.pi/2 if quarter else 2*np.pi),np.r_[np.zeros(3),np.eye(3).ravel()],rtol=5e-12,atol=8e-14,method='DOP853')
        ec=rr.y[:,-1];F=ec[3:].reshape(3,3);rot=Rotation.from_matrix(F).as_rotvec()
        if quarter:return float(F[1,1])
        return np.r_[ec[:3],rot]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('inputs',type=Path);ap.add_argument('state',type=Path);ap.add_argument('out',type=Path);ap.add_argument('--modes',type=int,default=18)
    ap.add_argument('--left',type=float);ap.add_argument('--right',type=float);ap.add_argument('--world-modes',type=int,default=32);ap.add_argument('--spectral',type=int,default=160)
    ap.add_argument('--radial',type=int,default=35);ap.add_argument('--tol',type=float,default=1e-6);ap.add_argument('--axis-start',action='store_true')
    ap.add_argument('--period',action='store_true');ap.add_argument('--clock-modes',type=int,default=24)
    ap.add_argument('--angle',type=float,default=1.);ap.add_argument('--shift-mean',type=float,default=0.);ap.add_argument('--max-knots',type=int,default=380)
    a=ap.parse_args();a.out.mkdir(exist_ok=True,parents=True);knots,c,w,H=setup_world(a.state,a.world_modes);w=gram.clock(H,a.clock_modes)
    m=base.Collar(a.inputs);g=GC(m,a.modes,a.spectral,w)
    x=np.linspace(knots[0] if a.left is None else a.left,knots[-1] if a.right is None else a.right,a.radial)
    breaks=np.unique(np.r_[m.ch.R.t,m.ch.flat,m.ch.hard,m.ch.transition]);x=np.unique(np.r_[x,breaks[(breaks>x[0])&(breaks<x[-1])]])
    A,r,_,rp,K=g.profile(x)
    if a.axis_start:
        if np.max(abs(rp))>=1:raise ArithmeticError('revolution comparison lost regularity')
        n=-np.sqrt(1-rp*rp)/r
        y=g.coeff(np.tile(n,(g.n,1)),np.zeros((g.n,len(n))))
        if a.angle:
            e=g.extract(knots[[0,-1]],c,a.world_modes);left=e[:g.j+1,0];right=e[:g.j+1,-1]
            # Continue the opening Fourier shape without transferring a radial mean between different latitudes.
            y[1:g.j+1]=a.angle*((1-np.linspace(0,1,len(n)))*left[1:,None]+np.linspace(0,1,len(n))*right[1:,None])
    else:
        if x[0]<knots[0] or x[-1]>knots[-1]:raise ValueError('warm data outside the ring')
        y=g.extract(x,c,a.world_modes)
    g.bounds=y[:g.j+1,[0,-1]].T.copy();g.bounds[0,0]+=a.shift_mean
    base_mean=g.bounds[0,0];calls=[]
    def solve(mean,initial):
        g.bounds[0,0]=mean
        state=solve_bvp(g.rhs,g.boundary,x,initial,tol=a.tol,max_nodes=a.max_knots,verbose=0)
        q=g.holonomy(x[0],state.sol(x[0]),quarter=True)
        calls.append([float(mean),q,int(state.status),len(state.x)])
        return state,q
    sol,err=solve(base_mean,y)
    if a.period and sol.status==0 and abs(err)>3e-13:
        u=base_mean;v=u+.0003
        prev=err
        for it in range(7):
            sol,err=solve(v,sol.sol(x))
            if sol.status or abs(err)<3e-13:break
            if abs(err-prev)<1e-14:raise ArithmeticError('period derivative vanished')
            v,u=v-(v-u)*err/(err-prev),v
            prev=err
    coord=np.linspace(x[0],x[-1],151);ys=sol.sol(coord);n,mv=g.values(ys);A,r,_,rp,K=g.profile(coord)
    ell=(K+mv*mv)/n;maxk=np.max(np.abs((ell+n)/2)+np.hypot((ell-n)/2,mv))
    ys_s=sol.sol(coord,1);defect=g.rhs(coord,ys)-ys_s
    h=[]
    for i in (0,75,150):h.append(g.holonomy(coord[i],ys[:,i]).tolist())
    info=dict(status=int(sol.status),message=sol.message,iterations=int(sol.niter),knots=len(sol.x),minK=float(K.min()),maxK=float(K.max()),
              n=[float(n.min()),float(n.max())],curvature=float(maxk),colloc=float(max(sol.rms_residuals)),ode_peak=float(abs(defect).max()),holonomy=h,bounds=[float(x[0]),float(x[-1])],
              jac_dofs=len(y),modes=g.j,period_steps=calls)
    print(json.dumps(info),flush=True)
    np.savez_compressed(a.out/'fields.npz',knots=sol.x,coeff=sol.sol.c,clock=w,j=g.j,spectral=g.n,left=g.bounds[0],right=g.bounds[1])
if __name__=='__main__':main()
