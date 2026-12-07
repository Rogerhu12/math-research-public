"""Construct unit-speed nonplanar upper receivers and compare all genuine Fermi feet."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize,least_squares
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss
import cap

L=cap.PERIOD
EY=np.array([0.,1.,0.])
R=.946345
XI=np.sqrt((1-1e-6)/(1+1e-6))
def length(x):return np.linalg.norm(x,axis=-1)
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def angle(a,b):return np.arctan2(length(np.cross(a,b)),dot(a,b))
def rho(theta,phase):return 1+22*((1-phase)*np.cos(theta)**64+phase*np.sin(theta)**64)

def director(theta,a,phi):
    co=np.cos(theta);si=np.sin(theta);z=a*np.sin(3*theta+phi)
    A=np.sqrt(1-z*z)
    return np.stack((A*co,z,A*si),axis=-1)

class Ring:
    def __init__(self,phase,a,phi,shift,ng=16):
        self.phase,self.a,self.phi,self.shift=phase,a,phi,shift
        # Integrate in theta. The reference rho is a finite Fourier polynomial.
        self.cuts=np.linspace(0,2*np.pi,129)
        self.g,self.w=leggauss(ng)
        full=self.integral(self.cuts[:-1],self.cuts[1:])
        self.cum=np.vstack((np.zeros(3),np.cumsum(full,axis=0)))
        self.center=1.34*EY-.5*self.cum[64]
    def integral(self,lo,hi):
        h=(hi-lo)/2;t=lo[:,None]+h[:,None]*(1+self.g)
        v=director(t,self.a,self.phi)*rho(t,self.phase)[...,None]
        return np.einsum('bij,i,b->bj',v,self.w,h,optimize=True)
    def theta(self,s):
        _,_,co,si,_,_=cap.circle(s+self.shift,self.phase)
        return np.mod(np.arctan2(si,co),2*np.pi)
    def field(self,t):
        j=np.clip(np.searchsorted(self.cuts,t,side='right')-1,0,127)
        x=self.center+self.cum[j]+self.integral(self.cuts[j],t)
        e=np.stack((np.cos(t),np.zeros_like(t),np.sin(t)),axis=1)
        v=np.stack((-np.sin(t),np.zeros_like(t),np.cos(t)),axis=1)
        z=self.a*np.sin(3*t+self.phi);p=3*self.a*np.cos(3*t+self.phi)
        m=1-z*z;A=np.sqrt(m);speed2=m+p*p/m;speed=np.sqrt(speed2)
        T=A[:,None]*e+z[:,None]*EY
        N=(-z*p/A)[:,None]*e+A[:,None]*v+p[:,None]*EY
        N/=speed[:,None];V=np.cross(N,T)
        det=-8*z-z**3+3*z*p*p/m
        slope=-8*p-3*z*z*p+3*(p**3-18*z*z*p)/m+6*z*z*p**3/m**2
        s2p=-2*z*p-18*z*p/m+2*z*p**3/m**2
        q=det/speed**3;qt=slope/speed**3-1.5*det*s2p/speed**5
        density=rho(t,self.phase)
        return dict(X=x,T=T,N=-N,V=V,q=q,qs=qt/density,k=speed/density,
                    closure=length(self.cum[-1]),theta=t)
    def material(self,s):return self.field(self.theta(s))
    def depth(self,regular_s,d):
        a=regular_s.copy()
        for _ in range(6):
            z=self.material(a);inc=(a+d*z['q']-regular_s)/(1+d*z['qs']);a-=inc
            if max(abs(inc))<2.e-13:break
        z=self.material(a);q=z['q'];jac=1+d*z['qs'];H=-z['N']*(z['k']/jac)[:,None]
        x=z['X']+d*(z['V']+q[:,None]*z['T'])
        return np.stack((x,z['V'],z['T'],q[:,None]**2*H,-q[:,None]*H,H),axis=1),z['N'],a,jac

def best_rigid(x,z):
    u,sv,vt=np.linalg.svd((x-x.mean(0)).T@(z-z.mean(0)))
    A=vt.T@np.diag([1,1,np.linalg.det(vt.T@u.T)])@u.T
    return np.r_[Rotation.from_matrix(A).as_rotvec(),z.mean(0)-x.mean(0)@A.T]

def price(field,F,pose):
    A=Rotation.from_rotvec(pose[:3]).as_matrix();x=field['X']@A.T+pose[3:]
    e=field['V']@A.T;n=field['N']@A.T;H,T,N,U,ah,ap=F
    v=x-H;b=U/XI
    rows=[length(v)-b,R*angle(n,N)-b,R*(angle(e,T)-ah-ap)-b]
    for tangent,al in ((T,ah),(e,ap)):
        along=dot(v,tangent);trans=length(v-along[:,None]*tangent)
        low=R*(np.sin(al+XI*U/R)-np.sin(al))
        side=R*(np.cos(al)-np.cos(al+b/R))
        rad=4*R*(1-np.cos(b/(2*R)))+2*b*np.sin(al/2)+b-U
        rows.extend((low-along,trans-side,length(v-U[:,None]*tangent)-rad))
    return np.array(rows)

def optimize(z,F,start):
    reduced=[f[::6] for f in F]
    zr={k:v[::6] for k,v in z.items() if isinstance(v,np.ndarray)}
    f=lambda p:price(zr,reduced,p)
    p=least_squares(lambda v:np.maximum(f(v),0).ravel(),start,max_nfev=45).x
    active=set();best=p.copy();gap=price(z,F,p).max()
    for i in range(7):
        f0=price(z,F,p).ravel();active.update(np.argsort(f0)[-24:].tolist());a=np.array(sorted(active))
        fun=lambda w:w[-1]-price(z,F,w[:-1]).ravel()[a]
        s=minimize(lambda v:v[-1],np.r_[p,max(f0)],method='SLSQP',constraints=[dict(type='ineq',fun=fun)],
                   options=dict(maxiter=85,ftol=1.e-11))
        if not np.all(np.isfinite(s.x)):break
        p=s.x[:-1];v=price(z,F,p).max()
        if v<gap:best=p.copy();gap=v
        if v<s.x[-1]+2e-6:break
    return best,price(z,F,best)

def main():
    dst=Path('out');dst.mkdir(exist_ok=True);f=np.load('feet.npz')
    s=f['upper_s'];F=[f[k] for k in ('terminal_hard_position','terminal_hard_forward','terminal_hard_normal','U','hard_hinge_angle','cap_hinge_angle')]
    for i in (1,2):F[i]=F[i]/length(F[i])[:,None]
    goal=F[0]+F[3][:,None]*F[1];allrows=[];specs={}
    zero=Ring(0,0,0,0);zz=zero.material(s);x,z,_,_,_,_=cap.circle(s,0.)
    err=length(zz['X']-np.c_[x,np.full(len(s),1.34),z]).max()
    print('ZERO_REAL_CYLINDER',err,zz['closure'],flush=True)
    if err>1e-10:raise ValueError('zero ring origin error')
    for phase in (.72,.82,.90,.95):
        for shift in (0.,.16,.32,.48):
            th=Ring(phase,0,0,shift).theta(s)
            for a in (0.,.006,.013,.025,.045):
                for phi in ((0.,) if a==0 else (0.,np.pi/2,np.pi,3*np.pi/2)):
                    ring=Ring(phase,a,phi,shift);z=ring.field(th);p=best_rigid(z['X'],goal)
                    pos=price(z,F,p);ca=ring.field(np.arange(2048)*np.pi/1024)
                    par=(phase,a,phi,shift)
                    jac=1+.1*ca['qs'];kap=ca['k']*(1+ca['q']**2)
                    row=dict(param=par,initial_max=float(pos.max()),min_jac=float(jac.min()),
                        peak_k=float(np.maximum(kap,kap/jac).max()),dz=float(abs(z['X'][len(s)//2,2]-z['X'][0,2])),
                        dx=float(abs(z['X'][3*len(s)//4,0]-z['X'][len(s)//4,0])))
                    allrows.append(row);specs[par]=p
    (dst/'screen.json').write_text(json.dumps(allrows))
    selected=[]
    for amp in (0.,.006,.013,.025,.045):
        ok=[row for row in allrows if row['param'][1]==amp and row['min_jac']>.05 and row['peak_k']<1/R]
        selected.extend(sorted(ok,key=lambda v:v['initial_max'])[:3])
    report=[]
    for idx,row in enumerate(selected):
        par=tuple(row['param']);ring=Ring(*par);z=ring.material(s);pose,arr=optimize(z,F,specs[par])
        sref=np.arange(2048)*L/2048;data={}
        for d in (0.,.025,.05,.10):
            six,n,a,j=ring.depth(sref,d);data['six_'+str(d)]=six;data['N_'+str(d)]=n
            data['arc_'+str(d)]=a;data['J_'+str(d)]=j
        literal=Ring(*par,ng=24).material(s)
        row.update(optimized_max=float(arr.max()),each_gate=arr.max(1).tolist(),pose=pose.tolist(),closure=float(z['closure']),
             quadrature_diff=float(length(z['X']-literal['X']).max()),worst=np.unravel_index(arr.argmax(),arr.shape)[1].item())
        report.append(row)
        np.savez_compressed(dst/f'full-true-receiver-{idx:02}.npz',material_s=sref,foot_s=s,hard_position=F[0],hard_forward=F[1],hard_normal=F[2],
            U=F[3],rays_angle=F[4],cap_angle=F[5],pose=pose,all_gate=arr,params=par,**data)
        (dst/'price.json').write_text(json.dumps(report,indent=2))
        print('FULL_PERIODIC_UPPER_RECEIVER',idx,json.dumps(row),flush=True)
if __name__=='__main__':main()
