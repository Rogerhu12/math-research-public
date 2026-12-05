"""Evaluate the two physical center donors over the full splice and invert a spindle normal without a local angular root."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.special import comb
import r939_measure_the_actual_outer_parallel_of_five_wide_center_bridges_on_their_two_true_hard_material_registrations as baseline
net=baseline.net
ports=net.ports
world=ports.world

class ExtendedWide(world.Wide):
    def __init__(self,archive,ring):
        self.t=archive['t'];u=archive['u'];self.du=2*np.pi/len(u)
        self.count=len(u);self.ta=self.t[ring]
        last=np.searchsorted(self.t,.295,side='right')+1
        self.grid=self.t[:last]
        X,T,U,A,M,C=archive['jets'][:last].transpose(1,0,2,3)
        def du(v):return (np.roll(v,-1,axis=1)-np.roll(v,1,axis=1))/(2*self.du)
        Auu=(np.roll(A,-1,axis=1)-2*A+np.roll(A,1,axis=1))/self.du**2
        self.table=np.stack([np.stack(v,axis=2) for v in ((X,U,C),(T,M,du(M)),(A,du(A),Auu))],axis=2)
        self.pilot=np.linspace(0.,2*np.pi,4097)
        _,arg,_=world.horizontal(self.raw(np.full_like(self.pilot,.120),self.pilot))
        self.pilot_phi=np.unwrap(arg)
        if np.min(np.diff(self.pilot_phi))<=0:raise ValueError('Wide Gauss angles lose strict order')

class SpindleCenter:
    def __init__(self,spindle,r):self.sp=spindle;self.r=r
    def section(self,Z,phi):
        Z,phi=np.broadcast_arrays(Z,phi);S,h,H=self.sp.S,self.sp.h,self.sp.H;r=self.r
        ca=np.cos(phi);sa=np.sin(phi);base=H-S*h
        # m is the true vertical component of the outward unit normal.
        low=np.sqrt(np.maximum(0.,1-h*h/np.maximum(ca*ca,1.e-30)));high=np.ones_like(low)
        if min((Z-base).min(),(H-r-Z).min())<=0:raise ValueError(f'Center cut beyond the northern donor {Z.min()} {Z.max()}')
        for i in range(53):
            m=(low+high)*.5;nh=np.sqrt((1-m)*(1+m));d=np.sqrt(np.maximum(1.e-30,1-(nh*ca)**2))
            cv=np.sqrt(np.maximum(0.,1-(nh*ca/h)**2))
            z=base+m*(S*h*cv/d-r)
            sel=z<Z;low=np.where(sel,m,low);high=np.where(sel,high,m)
        m=(low+high)*.5;nh=np.sqrt((1-m)*(1+m));sv=nh*ca/h
        cv=np.sqrt(np.maximum(0.,1-sv**2));d=np.sqrt(1-(nh*ca)**2)
        u=np.arctan2(cv*nh*sa/d,sv)
        A,J,arg=ports.from_jet(self.sp.raw(Z+r*m,u),r)
        if max(abs(J[0]-Z).max(),abs(np.angle(np.exp(1j*(arg-phi)))).max())>5e-9:
            raise ArithmeticError('Explicit center-normal inverse fails its two original coordinates')
        return A

class Basis(net.Basis):
    def __init__(self,z0,z1,spans,n):
        super().__init__(z0,z1,spans,n)
        self.single=BSpline.basis_element(np.arange(7,dtype=float),extrapolate=False)
    def angle(self,u,k):
        u=np.asarray(u);y=(u%(2*np.pi))/self.du;j=np.floor(y).astype(int);f=y-j
        ids=j[:,None]+np.arange(-2,4);K=self.single(f[:,None]-np.arange(-2,4)+3,nu=k)/self.du**k
        K=np.nan_to_num(K);rid=np.arange(len(j))[:,None]
        A=np.zeros((len(j),self.na));np.add.at(A,(rid,self.mirror(ids)),K);return A
    def radius_controls(self):
        v=np.linspace(0.,1.,6);p=np.arange(6)
        M=comb(5,p)[None,:]*v[:,None]**p*(1-v[:,None])**(5-p)
        u=(np.arange(self.n//4)[:,None]+v[None,:])*self.du
        D=self.angle(u.ravel(),0)+self.angle(u.ravel(),2)
        return np.linalg.solve(M,D.reshape(-1,6,self.na)).reshape(-1,self.na)

def graft(physical_z,z0,z1,widths):
    z=np.asarray(physical_z);f=np.ones_like(z);d=np.zeros_like(z);dd=d.copy()
    for s,sg,width in ((z0,1.,widths[0]),(z1,-1.,widths[1])):
        x=sg*(z-s)/width;inside=x<1.
        t=np.clip((x[inside]-.10)/.90,0.,1.);a=sg/(.90*width)
        f[inside]=t**3*(10+t*(-15+6*t));d[inside]=30*t*t*(1-t)**2*a
        dd[inside]=60*t*(1-t)*(1-2*t)*a*a
    return f,d,dd
