"""Six true-coordinate jets of a concrete nonaxisymmetric R395 outer shoulder.

The analytic seam PVA is retained pointwise, and the saved clamped radial
quintic Fourier correction is evaluated at independently selectable coordinates.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


class Jet:
    """Value and first two angular derivatives, componentwise."""
    def __init__(self,x,d=0.,dd=0.):self.x,self.d,self.dd=x,d,dd
    @staticmethod
    def of(v):return v if isinstance(v,Jet) else Jet(v)
    def __add__(self,v):
        v=self.of(v);return Jet(self.x+v.x,self.d+v.d,self.dd+v.dd)
    __radd__=__add__
    def __neg__(self):return Jet(-self.x,-self.d,-self.dd)
    def __sub__(self,v):return self+-self.of(v)
    def __rsub__(self,v):return self.of(v)+-self
    def __mul__(self,v):
        v=self.of(v)
        return Jet(self.x*v.x,self.d*v.x+self.x*v.d,
                   self.dd*v.x+2*self.d*v.d+self.x*v.dd)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=self.of(v);return self*v.compose(1/v.x,-1/v.x**2,2/v.x**3)
    def compose(self,f,df,ddf):
        return Jet(f,df*self.d,ddf*self.d**2+df*self.dd)
    def sqrt(self):
        y=np.sqrt(self.x);return self.compose(y,.5/y,-.25/y**3)
    def sin(self):return self.compose(np.sin(self.x),np.cos(self.x),-np.sin(self.x))
    def cos(self):return self.compose(np.cos(self.x),-np.sin(self.x),-np.cos(self.x))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def seam_tables(roll,u):
    source=load('3f95_r262_waist_rolled_seam_jets')
    xi=np.array([roll.xi(float(t)) for t in u]);x=Jet(xi,1.,0.)
    v=(3*x).sin()*source.A0
    d=(3*x).cos()*(3*source.A0)
    h,c=v.sin(),v.cos()
    w=(c*c+d*d).sqrt()
    T=[-c*x.sin(),c*x.cos(),h]
    N=[(-c*x.cos()+d*h*x.sin())/w,(-c*x.sin()-d*h*x.cos())/w,d*c/w]
    B=cross(T,N)
    e=[(-a+roll.lam*b)/roll.k for a,b in zip(N,B)]
    normal=cross(e,T)
    U=(c*c+2*d*d)*h-9*c*v
    beta=(-roll.k/roll.lam)*U/(w*w*w)
    A=[roll.lam/source.R0*beta*beta*n for n in normal]
    rate=roll.k/w.x
    def components(z,order):
        if order==0: out=[v.x for v in z]
        elif order==1:out=[v.d*rate for v in z]
        else:out=[(v.dd-v.d*w.d/w.x)*rate**2 for v in z]
        return np.stack(out,axis=-1)
    gamma=roll.ode.sol(xi)[1:].T-roll.center
    return ([gamma,source.R0*components(T,0),source.R0*components(T,1)],
            [components(e,j) for j in range(3)],[components(A,j) for j in range(3)])


HERMITE=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
                  [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])


class Shoulder:
    def __init__(self,path):
        base=load('3f95_r262_waist_rolled_seam_jets')
        ode=load('3f95_r262_waist_rolled_continuation')
        self.roll,self.metric=base.Rolled(),ode.WaistMetric()
        with np.load(path,allow_pickle=False) as f:
            self.radii,self.co,self.tag=(f[k] for k in ('radii','coeff','source'))
        if not np.all(np.diff(self.radii)>0) or self.radii[0]!=self.metric.r0 or np.max(abs(self.co[0]))!=0:
            raise ValueError('Invalid clamped physical correction')
        if np.max(abs(self.tag[:2]-[self.roll.k,self.roll.lam]))>1e-14:
            raise ValueError('Incompatible rolled cuff')
    def angles(self,u):
        u=np.atleast_1d(np.asarray(u,float))
        k=np.arange(self.co.shape[2])
        E=np.exp(1j*u[:,None]*k);E[:,1:]*=2
        return seam_tables(self.roll,u),[E*(1j*k)**j for j in range(3)]
    def jets(self,r,angular):
        if not self.radii[0]<=r<=self.radii[-1]:raise ValueError('Outside numerical extension')
        i=min(np.searchsorted(self.radii,r,side='right')-1,len(self.radii)-2)
        step=self.radii[i+1]-self.radii[i];t=(r-self.radii[i])/step
        scales=np.tile([1.,step,step*step],2)
        control=self.co[i:i+2].reshape(6,*self.co.shape[2:])
        (g,e,a),basis=angular;l=r-self.radii[0]
        co=[]
        for j in range(3):
            w=np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(HERMITE.T,m=j,axis=0))
            co.append(np.tensordot(w*scales/step**j,control,axes=1))
        def value(i,j):
            base=([g[j]+l*e[j]+.5*l*l*a[j],e[j]+l*a[j],a[j]])[i]
            return base+(basis[j]@co[i]).real
        return np.array([value(0,0),value(1,0),value(0,1),value(2,0),value(1,1),value(0,2)])


def verify(field,nang):
    u=2*np.pi*(np.arange(nang)+.347)/nang;angles=field.angles(u)
    maximum=dict(gram=(0.,None),curvature=(0.,None))
    seam=field.jets(field.radii[0],angles)
    direct=np.stack([field.roll.jets(field.radii[0],v) for v in u],axis=1)
    cuff=float(abs(seam-direct).max())
    if cuff>2e-12:raise ValueError('Actual PVA cuff mismatch')
    knots=field.radii;delta=np.diff(knots);radii=np.sort(np.r_[knots,knots[:-1]+delta*.2113248654,knots[:-1]+delta*.7886751346])
    for r in radii:
        _,p,v,pp,pv,vv=field.jets(r,angles)
        E,G,_,_=field.metric.parts(r);E,G=E**2,G**2
        dot=lambda x,y:np.einsum('ij,ij->i',x,y)
        e,f,g=dot(p,p),dot(p,v),dot(v,v)
        A=e/E-1;B=f/np.sqrt(E*G);C=g/G-1
        gram=.5*(abs(A+C)+np.hypot(A-C,2*B))
        n=np.cross(p,v);det=dot(n,n);n/=np.sqrt(det)[:,None]
        l,m,k=dot(pp,n),dot(pv,n),dot(vv,n)
        tr=(g*l-2*f*m+e*k)/det
        cur=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr**2-4*(l*k-m*m)/det)))
        for key,values in [('gram',gram),('curvature',cur)]:
            j=int(np.argmax(values))
            if values[j]>maximum[key][0]:maximum[key]=(float(values[j]),[float(r),float(u[j])])
    return dict(physical_samples=[len(radii),nang],six_jet_seam=cuff,maximum=maximum)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('fields',nargs='+',type=Path);a.add_argument('--angles',type=int,default=527)
    args=a.parse_args()
    for p in args.fields:print(json.dumps(dict(field=p.name,**verify(Shoulder(p),args.angles))),flush=True)
