"""A single-valued ambient ray chart of the full convex carrier of the two-arc disk."""
from pathlib import Path
import json
import sys

import numpy as np

from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import primitive,step
from r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side import Boundary

def cp(a,b):
    return a[...,0]*b[...,1]-a[...,1]*b[...,0]

def dot(a,b):
    return np.sum(a*b,axis=-1)

def times(a,x):
    return a[...,None]*x

class ClosedCarrier:
    """Source(phases-independent): ray(v) yields X,N,two principal curvatures of the convex sphere."""
    def __init__(self,waist,pg,phase_fraction=0.):
        self.boundary=Boundary(waist,pg);self.g=self.boundary.curve
        self.r=pg['r'];self.O=np.asarray(pg['core_ball_center_left_frame']);self.S=pg['core_ball_radius']
        self.clip=pg.get('lateral_planes');self.lo=-pg['l']-.81;self.hi=pg['l']+pg['right_extension'];self.L=self.hi-self.lo
        self.dr=.025;self.dl=.08;self.nu=.00006
        if 'rolling_background' in pg:
            spec=pg['rolling_background']
            if not 0<=phase_fraction<=1:raise ValueError('phase fraction must be in [0,1]')
            self.lo=np.interp(phase_fraction,[0.,1.],spec['left'])
            self.hi=np.interp(phase_fraction,[0.,1.],spec['right'])
            self.dr,self.dl=spec['corner'];self.L=self.hi-self.lo
        yp,Tp,_=self.base(np.asarray(self.hi));ym,Tm,_=self.base(np.asarray(self.lo))
        self.ym=ym;self.yp=yp;self.tm=Tm;self.tp=Tp
        self.tc=ym-yp;self.lc=np.linalg.norm(self.tc);self.tc/=self.lc
        self.period=self.L+self.lc
        self.C=self.base(np.array([-pg['l'],0.,1.9]))[0].mean(axis=0)
        self.C3=np.array([self.C[0],0.,self.C[1]])
        angles=np.linspace(0.,self.period,1025)
        points=self.contour(angles)[0]-self.C
        self.phi=np.unwrap(np.arctan2(points[:,1],points[:,0]))
        assert np.all(np.diff(self.phi)>0) and abs(self.phi[-1]-self.phi[0]-2*np.pi)<1e-12
        self.nodes=angles

    def base(self,x):
        c=self.g;j=np.clip(np.searchsorted(c.knots,x,side='right')-1,0,len(c.knots)-1)
        p=c.prefix[j]-c.prefix[0]+c._integrate(c.knots[j],x)
        a=np.cos(c.offset);b=np.sin(c.offset)
        u=c._original(x);T=np.stack([np.cos(u),np.sin(u)],axis=-1)
        k=c.k[0]+step((x[...,None]-c.br+c.e)/(2*c.e))@c.dk
        return np.stack([a*p[...,0]-b*p[...,1]-self.r*T[...,1],
                         b*p[...,0]+a*p[...,1]+self.r*T[...,0]],axis=-1),T,k/(1-self.r*k)

    def contour(self,s):
        s=np.remainder(s,self.period);x=np.minimum(s,self.L)+self.lo
        Y,T,k=self.base(x)
        on=s>self.L
        Y=np.where(on[...,None],self.yp+times(s-self.L,self.tc),Y)
        T=np.where(on[...,None],self.tc,T);k=np.where(on,0.,k)
        for d,mid,A,B,C,t in [(self.dr,self.L,self.tp,self.tc,self.yp,s-self.L),
                                (self.dl,0.,self.tc,self.tm,self.ym,np.where(s>self.L,s-self.period,s))]:
            keep=abs(t)<d;w=(t+d)/(2*d);u=np.clip(w,0.,1.)
            D=B-A;W=A+times(step(w),D);norm=np.linalg.norm(W,axis=-1)
            curve=C+times(t,A)+times(2*d*primitive(w),D)
            bend=30*u*u*(1-u)**2*cp(A,B)/(2*d*norm**3)
            Y=np.where(keep[...,None],curve,Y);T=np.where(keep[...,None],W/norm[...,None],T)
            k=np.where(keep,bend,k)
        return Y,T,k

    def section(self,v,parameter=False):
        a=np.arctan2(v[...,1],v[...,0]);a=self.phi[0]+np.remainder(a-self.phi[0],2*np.pi)
        j=np.clip(np.searchsorted(self.phi,a,side='right')-1,0,len(self.nodes)-2)
        lo=self.nodes[j];hi=self.nodes[j+1]
        E=np.stack([np.cos(a),np.sin(a)],axis=-1)
        for _ in range(41):
            mid=(lo+hi)/2
            f=cp(self.contour(mid)[0]-self.C,E)
            lo=np.where(f>=0,mid,lo);hi=np.where(f>=0,hi,mid)
        if parameter:return (lo+hi)/2
        Y,T,k=self.contour((lo+hi)/2);N=np.stack([T[...,1],-T[...,0]],axis=-1)
        length=dot(Y-self.C,N)
        assert np.all(length>0)
        return Y,k,N/length[...,None],length

    def ray(self,v,differential=False,parallel=None):
        amount=self.r if parallel is None else float(parallel)
        v=np.asarray(v,dtype=float);v=v/np.linalg.norm(v,axis=-1)[...,None]
        vx=v[...,[0,2]]
        Y,k,J,b=self.section(vx)
        rate=dot(J,vx);v3=np.zeros(v.shape);v3[...,[0,2]]=J
        c=self.C3-self.O
        upper=self.S+np.linalg.norm(c)+.001
        lo=np.zeros(v.shape[:-1]);hi=np.full_like(lo,upper)
        def values(t):
            u=4*(rate*t-.25);A=-.625+.25*primitive(u)
            Q=c+times(t,v);B=(dot(Q,Q)-self.S**2)/(2*self.S)
            z=(A-B+self.nu)/(2*self.nu)
            return A,B,z,Q,u
        def clips(Q):
            if self.clip is None:return
            k=self.clip['slope'];gate=self.clip['gate_X'];width=self.clip['width'];fac=np.hypot(1.,k)
            for sign in (-1.,1.):
                n=np.array([-k,sign,0.])/fac
                yield dot(self.O+Q,n)+(k*gate-width)/fac,n
        for _ in range(48):
            t=(lo+hi)/2;A,B,z,Q,u=values(t)
            level=B+2*self.nu*primitive(z)
            for cut,n in clips(Q):level=cut+2*self.nu*primitive((level-cut+self.nu)/(2*self.nu))
            positive=level>0
            hi=np.where(positive,t,hi);lo=np.where(positive,lo,t)
        t=(lo+hi)/2;A,B,z,Q,u=values(t)
        wc=step(z);ws=1-wc;gA=times(step(u),v3);gB=Q/self.S
        grad=times(wc,gA)+times(ws,gB);glen=np.linalg.norm(grad,axis=-1);N=grad/glen[...,None]
        X=self.O+Q+amount*N
        # Plane Hessian of the radial gauge at gamma*(Y-C), lifted to R^3.
        Id=np.eye(2);K=Id-(Y-self.C)[...,None]*J[...,None,:]
        cover=rate*t
        cH=np.where(cover>.25,k/np.maximum(b*cover,1e-30),0.)
        Hplane=cH[...,None,None]*(np.swapaxes(K,-1,-2)@K)
        HA=np.zeros(v.shape[:-1]+(3,3))
        for i,ii in enumerate((0,2)):
            for j,jj in enumerate((0,2)):HA[...,ii,jj]=Hplane[...,i,j]
        smooth=lambda f:30*np.clip(f,0.,1.)**2*(1-np.clip(f,0.,1.))**2
        HA=step(u)[...,None,None]*HA+4*smooth(u)[...,None,None]*(v3[...,None]*v3[...,None,:])
        dif=gA-gB
        H=wc[...,None,None]*HA+ws[...,None,None]*np.eye(3)/self.S+smooth(z)[...,None,None]*(dif[...,None]*dif[...,None,:])/(2*self.nu)
        level=B+2*self.nu*primitive(z)
        for cut,cn in clips(Q):
            zz=(level-cut+self.nu)/(2*self.nu);ww=step(zz);dif=grad-cn
            H=ww[...,None,None]*H+smooth(zz)[...,None,None]*(dif[...,None]*dif[...,None,:])/(2*self.nu)
            grad=times(ww,grad)+times(1-ww,cn);level=cut+2*self.nu*primitive(zz)
        glen=np.linalg.norm(grad,axis=-1);N=grad/glen[...,None];X=self.O+Q+amount*N
        proj=np.eye(3)-N[...,None]*N[...,None,:]
        eig=np.linalg.eigvalsh(proj@H@proj/glen[...,None,None])[...,-2:]
        eig=eig/(1+amount*eig)
        if differential:
            shape=(proj@H@proj)/glen[...,None,None]
            kernel=t[...,None,None]*(np.eye(3)-v[...,None]*N[...,None,:]/dot(v,N)[...,None,None])
            DX=(np.eye(3)+amount*shape)@kernel@(np.eye(3)-v[...,None]*v[...,None,:])
            return X,N,eig,DX
        return X,N,eig

if __name__=='__main__':
    source=json.loads(Path(sys.argv[1]).read_text())['waists']
    pg=json.loads(Path(sys.argv[2]).read_text())['polygons']['two_rigid_arcs']
    H=ClosedCarrier(source[pg['waist']],pg)
    n=4096;j=np.arange(n);z=1-(2*j+1)/n;h=np.sqrt(1-z*z);a=j*np.pi*(3-np.sqrt(5))
    V=np.stack([h*np.cos(a),z,h*np.sin(a)],axis=-1)
    X,N,k=H.ray(V)
    assert np.max(abs(np.linalg.norm(N,axis=-1)-1))<2e-14 and np.min(k)>-1e-9 and np.max(k)<1/H.r
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'explicit-whole-convex-carrier.npz',V=V,X=X,N=N,k=k)
    print(json.dumps(dict(samples=n,center=H.C3.tolist(),max_radius=float(np.linalg.norm(X-H.O,axis=-1).max()),
                          min_curvature=float(k.min()),max_curvature=float(k.max()))),flush=True)
