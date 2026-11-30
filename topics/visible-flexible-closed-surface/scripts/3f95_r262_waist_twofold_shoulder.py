"""Twofold rolled flat cuff and a genuine Fourier-Hermite field on the full R395 shoulder."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad,solve_ivp

HERE=Path(__file__).resolve().parent
AMPLITUDE=1/32
FREQUENCY=2
R0=51/50
END=28/25


def load(name):
    path=HERE/(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    z=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(z)
    return z


prior=load('3f95_r262_waist_rolled_seam_jets')
field=load('3f95_r262_waist_rolled_field')
continuation=load('3f95_r262_waist_rolled_continuation')


def spherical(x):
    m=FREQUENCY
    ell=AMPLITUDE*np.sin(m*x)
    d=m*AMPLITUDE*np.cos(m*x)
    c,h=np.cos(ell),np.sin(ell)
    w=np.hypot(c,d)
    cosine,sine=np.cos(x),np.sin(x)
    return (np.array([-c*sine,c*cosine,h]),
            np.array([-c*cosine+d*h*sine,-c*sine-d*h*cosine,d*c])/w,
            w,(c*c+2*d*d)*h-m*m*c*ell,ell,d,c,h)


class Rolled(prior.Rolled):
    def __init__(self):
        # w has period pi/2. T_xy changes sign at pi, whereas T_z changes
        # sign at pi/2. Hence the arclength integral closes in all directions.
        quarter=np.pi/FREQUENCY
        self.k=quad(lambda x:spherical(x)[2],0,quarter,epsabs=2e-14,epsrel=2e-14)[0]/quarter
        self.lam=np.sqrt((self.k-1)*(self.k+1))
        def ode(x,y):
            T,_,w,*_=spherical(x)
            return (w/self.k)*np.r_[1,R0*T]
        self.ode=solve_ivp(ode,(0,2*np.pi),np.zeros(4),method='DOP853',
                           dense_output=True,rtol=1e-13,atol=2e-14,max_step=.04)
        if not self.ode.success:raise ValueError(self.ode.message)
        self.center=np.r_[self.ode.sol(np.pi)[1:3]/2,self.ode.sol(quarter)[3]/2]

    def frame(self,u):
        x=self.xi(u)
        T,N,w,U,ell,d,c,h=spherical(x)
        B=np.cross(T,N)
        e=(-N+self.lam*B)/self.k
        normal=np.cross(e,T)
        M=FREQUENCY**2
        Up=c*d*(c*c-2*h*h+2*d*d-M)-3*M*h*d*ell
        logw=(-c*h*d-M*d*ell)/w**2
        beta=-self.k*U/(w**3*self.lam)
        bu=-(self.k/w)**2*(Up-3*U*logw)/(w**2*self.lam)
        return self.ode.sol(x)[1:]-self.center,e,T,normal,beta,bu


def seam_tables(roll,angle):
    x=field.Jet(np.array([roll.xi(float(u)) for u in angle]),1.,0.)
    ell=(FREQUENCY*x).sin()*AMPLITUDE
    d=(FREQUENCY*x).cos()*(FREQUENCY*AMPLITUDE)
    h,c=ell.sin(),ell.cos()
    w=(c*c+d*d).sqrt()
    T=[-c*x.sin(),c*x.cos(),h]
    N=[(-c*x.cos()+d*h*x.sin())/w,(-c*x.sin()-d*h*x.cos())/w,d*c/w]
    B=field.cross(T,N)
    e=[(-a+roll.lam*b)/roll.k for a,b in zip(N,B)]
    normal=field.cross(e,T)
    beta=(-roll.k/roll.lam)*((c*c+2*d*d)*h-FREQUENCY**2*c*ell)/(w*w*w)
    A=[roll.lam/R0*beta*beta*p for p in normal]
    rate=roll.k/w.x
    def rows(v,j):
        if j==0:o=[p.x for p in v]
        elif j==1:o=[p.d*rate for p in v]
        else:o=[(p.dd-p.d*w.d/w.x)*rate**2 for p in v]
        return np.stack(o,axis=-1)
    gamma=roll.ode.sol(x.x)[1:].T-roll.center
    return ([gamma,R0*rows(T,0),R0*rows(T,1)],
            [rows(e,j) for j in range(3)],[rows(A,j) for j in range(3)])


class Shoulder(field.Shoulder):
    def __init__(self,path):
        self.roll,self.metric=Rolled(),continuation.WaistMetric()
        with np.load(path,allow_pickle=False) as f:
            self.radii,self.co,self.tag=[f[k] for k in ('radii','coeff','source')]
        if not (self.radii[0]==R0 and self.radii[-1]==END and
                np.all(np.diff(self.radii)>0) and np.all(self.co[0]==0) and
                self.co.shape==(len(self.radii),3,int(self.tag[-1])+1,3) and
                np.max(abs(self.tag[:2]-[self.roll.k,self.roll.lam]))<1e-14):
            raise ValueError('Different physical cuff or incomplete shoulder')

    def angles(self,u):
        u=np.atleast_1d(np.asarray(u,float))
        k=np.arange(self.co.shape[2])
        E=np.exp(1j*u[:,None]*k);E[:,1:]*=2
        return seam_tables(self.roll,u),[E*(1j*k)**j for j in range(3)]


def run(mode,angles,step,cells,out):
    comp=load('3f95_r262_waist_rolled_compensated')
    original=comp.module
    import sys
    from types import SimpleNamespace
    comp.module=lambda name:(SimpleNamespace(Rolled=Rolled) if name=='3f95_r262_waist_rolled_seam_jets' else original(name))
    row=comp.run(mode,angles,step,END,cells,out)
    return row


def observe(path,nr,nu):
    s=Shoulder(path)
    u=(np.arange(nu)+.287)*2*np.pi/nu
    angle=s.angles(u)
    seam=s.jets(R0,angle)
    real=np.moveaxis(np.stack([s.roll.jets(R0,a) for a in u]),0,1)
    seam_error=float(np.max(abs(real-seam)))
    peak=curvature=0.;location=None
    for r in np.linspace(R0,END,nr):
        P,V,U,A,B,C=s.jets(r,angle)
        dot=lambda a,b:np.einsum('ij,ij->i',a,b)
        h,f,_,_=s.metric.parts(r)
        dx,dz=dot(V,V)/h**2-1,dot(U,U)/f**2-1
        off=dot(V,U)/(h*f)
        op=(abs(dx+dz)+np.hypot(dx-dz,2*off))/2
        j=np.argmax(op)
        if op[j]>peak:peak=float(op[j]);location=[float(r),float(u[j])]
        cr=np.cross(V,U);n=cr/np.linalg.norm(cr,axis=1)[:,None]
        g,ff,G=dot(V,V),dot(V,U),dot(U,U)
        a,b,c=dot(A,n),dot(B,n),dot(C,n)
        den=g*G-ff*ff
        H=(a*G+c*g-2*b*ff)/(2*den)
        curvature=max(curvature,float(np.max(abs(H)+np.sqrt(np.maximum(0,H*H-(a*c-b*b)/den)))))
    if seam_error>1e-12:raise ValueError('Lost true flat cuff')
    return dict(field=hashlib.sha256(path.read_bytes()).hexdigest(),operator_peak=peak,
                principal_peak=curvature,site=location,grid=[nr,nu],seam_error=seam_error)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--modes',type=int,nargs='+',required=True)
    parser.add_argument('--angles',type=int,default=624)
    parser.add_argument('--step',type=float,default=.00032)
    parser.add_argument('--cells',type=int,default=144)
    parser.add_argument('--observation',type=int,nargs=2,default=(193,383))
    a=parser.parse_args()
    for m in a.modes:
        print(json.dumps(run(m,a.angles,a.step,a.cells,a.out)),flush=True)
        print(json.dumps(observe(a.out/f'compensated-m{m}.npz',*a.observation)),flush=True)
