"""A single Cartesian moving wing with the exact R449 rim and two-jet.

Coordinates (v,theta) use the same ruling foot on every radial row.  The
output material angle is determined at a bounded virtual ruling radius.  The
finite coefficients displace the true moving Frenet frame of that foot.  Gram
and both principal curvatures can be tested without integrating the world
frame or its origin when evaluating the stored position.
"""
import argparse
import importlib.util
import json
import tempfile
from pathlib import Path
from math import pi
import numpy as np
from scipy.fft import dct
from scipy.interpolate import BPoly


def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);return mod


W=load('3f95_strong_waist_finite_inner_wing')
A,D,R=W.A,W.D,W.R
R0=1.02


def const(t):
    return (t,0.,0.,0.,0.,0.)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def times(x,s):
    return tuple(a*s for a in x)


def product(x,y):
    a,b,c,d,e,f=x;g,h,i,j,k,l=y
    return (a*g,b*g+a*h,c*g+a*i,d*g+2*b*h+a*j,e*g+b*i+c*h+a*k,f*g+2*c*i+a*l)


def compose(x,val,one,two):
    a,b,c,d,e,f=x
    return (val,one*b,one*c,one*d+two*b*b,one*e+two*b*c,one*f+two*c*c)


def reciprocal(x):
    y=1/x[0]
    return compose(x,y,-y*y,2*y**3)


def square_root(x):
    y=np.sqrt(x[0])
    return compose(x,y,.5/y,-.25/y**3)


def shape(v):
    v=np.asarray(v)
    w=np.sqrt(2-v*v);y=-v*w;yp=-2*(1-v*v)/w;ypp=4*v/w-2*v*(1-v*v)/w**3
    rv=(.75+1.2*y**5)*yp
    r=1+.75*y+.2*y**6
    rpp=(.75+1.2*y**5)*ypp+6*y**4*yp**2
    t=np.minimum(v/.045,1.)
    z=np.where(v<.045,2*.045**2*(.5*t**5-.5*t**6+t**7/7),v*v-.045*v+2*.045**2/7)
    zp=np.where(v<.045,2*.045*(2.5*t**4-3*t**5+t**6),2*v-.045)
    zpp=np.where(v<.045,2*t**3*(10-15*t+6*t*t),2.)
    # This is the bare, pre-reflection body frame.  The measured upper side
    # of the raw source had already reflected z and added collar.height.
    return ((r[:,None],rv[:,None],0.,rpp[:,None],0.,0.),
            (1.25*z[:,None],1.25*zp[:,None],0.,1.25*zpp[:,None],0.,0.))


class Foot:
    def __init__(self,state,theta):
        self.theta=np.asarray(theta)
        p,T,_,e,n,b,lam,*_=state.all_data(self.theta)
        self.p=p
        self.frame=np.stack((e,T,n),axis=-1)
        self.beta=(b.x[None,:],0.,b.d[None,:],0.,0.,b.dd[None,:])
        self.lam=lam.x
        self.curved=lam.x*b.x
        self.lam_u=lam.d
        self.curved_u=lam.d*b.x+lam.x*b.d

    def omega(self,v,derivative=False):
        a,b,c=(v[...,j] for j in range(3))
        if derivative:
            return np.stack((-self.curved_u*c,-self.lam_u*c,self.curved_u*a+self.lam_u*b),axis=-1)
        return np.stack((-b-self.curved*c,a-self.lam*c,self.curved*a+self.lam*b),axis=-1)

    def chart(self,v):
        r,z=shape(v)
        step=.012
        t=np.tanh((r[0]-1)/step)
        rho=compose(r,1+step*t,1-t*t,-2*t*(1-t*t)/step)
        gap=add(product(rho,rho),const(-R0**2))
        den=add(const(1.),product(self.beta,self.beta))
        root=square_root(add(const(R0**2),product(den,gap)))
        s=product(gap,reciprocal(add(const(R0),root)))
        xx=add(const(R0),s)
        yy=times(product(s,self.beta),-1)
        c=product(xx,reciprocal(rho))
        sn=product(yy,reciprocal(rho))
        # Derivatives of arg(xx+i*yy) are the imaginary parts of log derivatives.
        zz=add(xx,times(yy,1j))
        zv,zt=zz[1]/zz[0],zz[2]/zz[0]
        phi=(self.theta[None,:]+np.angle(zz[0]),zv.imag,1+zt.imag,
             (zz[3]/zz[0]-zv*zv).imag,(zz[4]/zz[0]-zv*zt).imag,(zz[5]/zz[0]-zt*zt).imag)
        if np.min(phi[2])<=0:raise ArithmeticError('ruling chart derivative')
        ae=add(product(r,c),const(-R0))
        at=product(r,sn)
        native=np.stack([np.stack(np.broadcast_arrays(a,b,k),axis=-1)
                         for a,b,k in zip(ae,at,z)])
        return native,phi

    def native_six(self,coeff):
        a,av,au,avv,avu,auu=coeff
        B=self.omega(a)
        U=au+B
        U[...,1]+=R0
        UU=auu+2*self.omega(au)+self.omega(B)+self.omega(a,True)
        UU+=self.omega(np.broadcast_to(np.array([0.,R0,0.]),a.shape))
        return a,av,U,avv,avu+self.omega(av),UU

    def material(self,positions,phi):
        a,V,U,AA,BB,CC=self.native_six(positions)
        _,pv,pt,pvv,pvt,ptt=phi
        tu=1/pt;tv=-pv*tu
        tvv=-(pvv+2*pvt*tv+ptt*tv*tv)*tu
        tvu=-(pvt+ptt*tv)*tu*tu
        tuu=-ptt*tu**3
        scale=lambda a,b:a*b[...,None]
        return np.stack((a,V+scale(U,tv),scale(U,tu),
                         AA+scale(BB,2*tv)+scale(CC,tv*tv)+scale(U,tvv),
                         scale(BB,tu)+scale(CC,tv*tu)+scale(U,tvu),
                         scale(CC,tu*tu)+scale(U,tuu)))

    def world(self,jets):
        z=np.einsum('uij,rvuj->rvui',self.frame,jets)
        z[0]+=self.p
        return z


def interpolate_rows(data,phi):
    # An eleven-degree interpolant is used only to choose coefficients.  The
    # resulting position and its reported derivatives use the stored numbers.
    n=data.shape[2];x=phi*n/(2*pi);idx=np.floor(x).astype(int);f=x-idx
    out=np.zeros((data.shape[0],)+phi.shape+(3,))
    nodes=np.arange(-5,7)
    for k in nodes:
        wt=np.ones(f.shape)
        for j in nodes:
            if k!=j:wt*=((f-j)/(k-j))
        sample=data[:,np.arange(len(f))[:,None],(idx+k)%n,:]
        out+=sample*wt[None,:,:,None]
    return out


class FramedWing(W.Wing):
    def __init__(self,path):
        super().__init__(path)
        with np.load(path,allow_pickle=False) as a:
            if str(a['kind'])!='ruling-foot-rho-0.012' or np.max(abs(self.c[:,0]))!=0:
                raise ValueError('incoming two-jet or field type')
            self.world_parent=str(a['world_parent'])

    def local_six(self,poly,foot,v,na):
        res=self.derivatives(poly,v,na)
        base,phi=foot.chart(v)
        return foot.material(base+res,phi),phi


def build(parent,out,modes,angular,time_degree):
    wing=W.Wing(parent)
    if angular<3*max(wing.modes,modes) or time_degree<1:
        raise ValueError('inadequate Fourier or time grid')
    n=angular
    theta=2*pi*np.arange(n)/n
    scratch=tempfile.TemporaryDirectory(dir=out.parent)
    size=(time_degree+1,len(wing.v),3,modes+1,3)
    rows=np.lib.format.open_memmap(Path(scratch.name)/'raw.npy',mode='w+',dtype=complex,shape=size)
    for j in range(time_degree+1):
        h=pi/6*(1-np.cos(pi*j/time_degree))
        poly=wing.radial(h)
        state=A.D.R.B.state(h)
        foot=Foot(state,theta)
        gap=0.
        for lo in range(0,len(wing.v),6):
            hi=min(len(wing.v),lo+6);v=wing.v[lo:hi]
            base,phi=foot.chart(v)
            raw=np.stack(wing.derivatives(poly,v,n))
            # Undo the rigid physical upper-shape placement of the incoming data.
            raw[...,2]*=-1;raw[0,...,2]+=state.height
            z=interpolate_rows(raw,phi[0])
            p=z[0]-foot.p;V=z[1]+z[2]*phi[1][...,None]
            AA=z[3]+2*z[4]*phi[1][...,None]+z[5]*phi[1][...,None]**2+z[2]*phi[3][...,None]
            local=np.einsum('uij,rvui->rvuj',foot.frame,np.stack((p,V,AA)))
            delta=np.moveaxis(local-base[[0,1,3]],1,0)
            if lo==0:
                gap=float(np.max(abs(delta[0])));delta[0]=0.
            rows[j,lo:hi]=np.fft.rfft(delta,axis=2)[:,:,:modes+1]/n
        print(json.dumps(dict(stage='foot-rim-projection',h=float(h),input_projected_boundary_gap=gap)),flush=True)
    co=np.lib.format.open_memmap(Path(scratch.name)/'time.npy',mode='w+',dtype=complex,shape=size)
    for lo in range(0,len(wing.v),5):
        hi=min(lo+5,len(wing.v));x=dct(rows[:,lo:hi],type=1,axis=0)/time_degree
        x[[0,-1]]*=.5;co[:,lo:hi]=x
    np.savez_compressed(out,c=co,radial_divisor=wing.divisor,last=wing.last,modes=modes,time_degree=time_degree,
                        kind='ruling-foot-rho-0.012',source=A.C.sha(__file__),world_parent=wing.sha,g=wing.g)
    del rows,co;scratch.cleanup()
    print(json.dumps(dict(stage='exact-foot-rim-field',physical=A.C.sha(out),world_parent=wing.sha,
                          g=wing.g,space=list(size))),flush=True)


def observe(f,nt,na,stride):
    if na<=2*f.modes:raise ValueError('observation angle grid')
    theta=2*pi*np.arange(na)/na;peak=0.;K=0.;ming=1e10;site=None;seam=0.
    v=np.unique(np.r_[f.v[::stride],f.v[-1],(np.arange(0,f.last,stride)+.411)/f.divisor])
    for h in np.linspace(0,pi/3,nt):
        poly=f.radial(h);state=A.D.R.B.state(h);foot=Foot(state,theta)
        for lo in range(0,len(v),8):
            q=v[lo:lo+8];z,phi=f.local_six(poly,foot,q,na)
            _,V,U,AA,BB,CC=z
            r,s=np.array([D.metric(t)[:2] for t in q]).T
            X=V/s[:,None,None];Y=U/r[:,None,None]
            e=np.sum(X*X,axis=-1)-1;g=np.sum(Y*Y,axis=-1)-1;ff=np.sum(X*Y,axis=-1)
            spec=.5*(abs(e+g)+np.hypot(e-g,2*ff));i,j=np.unravel_index(np.argmax(spec),spec.shape)
            if spec[i,j]>peak:peak=float(spec[i,j]);site=[float(q[i]),float(theta[j]),float(phi[0][i,j]),float(h)]
            N=np.cross(V,U);N/=np.linalg.norm(N,axis=-1)[...,None]
            a,b,c=[np.sum(x*N,axis=-1) for x in (AA,BB,CC)]
            E,F,G=[np.sum(x*y,axis=-1) for x,y in ((V,V),(V,U),(U,U))]
            det=E*G-F*F;tr=(G*a+E*c-2*F*b)/det
            K=max(K,float(np.max((abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*(a*c-b*b)/det)))*.5)))
            ming=min(ming,float(np.min(phi[2])))
            if lo==0:
                world=foot.world(z[:,0:1])
                ref=np.stack(state.bare(np.array([1.]),phi[0][0])[0])
                rv=-.75*np.sqrt(2.)
                ref[[1,4]]*=rv;ref[3]*=rv**2
                seam=max(seam,float(np.max(abs(world-ref))))
    print(json.dumps(dict(stage='physical-exact-seam-evaluation',archive=f.sha,g=f.g,points=[len(v),na,nt],
        maximum=peak,where=site,K=K,minimum_material_angular_derivative=ming,rim_six_difference=seam)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--build-from',type=Path)
    p.add_argument('--modes',type=int,default=256);p.add_argument('--angular',type=int,default=1024)
    p.add_argument('--time-degree',type=int,default=12);p.add_argument('--observe',type=int,nargs=3,default=(13,1024,3))
    op=p.parse_args()
    if op.build_from:build(op.build_from,op.field,op.modes,op.angular,op.time_degree)
    observe(FramedWing(op.field),*op.observe)
