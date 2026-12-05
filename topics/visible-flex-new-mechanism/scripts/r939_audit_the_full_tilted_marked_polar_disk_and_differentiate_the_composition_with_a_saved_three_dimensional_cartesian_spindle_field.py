"""Independent tilted disk in its original material coordinates; first shape derivative of a saved ambient two-jet."""
import numpy as np
import r939_tilt_the_true_spherical_material_pole_across_the_latitudes_of_a_nonround_spindle_cap_by_a_globally_supported_three_step_map as tilt

original=tilt.original


def hard_disk(model,h,theta,s,u):
    # Actual intrinsic unit vector on the marked geodesic disk, in the material yaw frame.
    rad=original.Jet(s,-1/model.S);az=original.Jet(u,0.,1.)
    a=rad.sin()*az.cos();b=rad.sin()*az.sin();c=rad.cos()
    co,si=np.cos(theta),np.sin(theta)
    x=co*a+si*c;z=-si*a+co*c
    v=x.asin();w=(b/z).atan()
    xx=model.S*original.elliptical(v,h)
    yy=model.S*h*v.cos()*(w/h).sin()
    zz=model.H-model.S*h+model.S*h*v.cos()*(w/h).cos()
    cz=model.H-model.S
    X=co*xx-si*(zz-cz);Z=cz+si*xx+co*(zz-cz)
    ca,sa=np.cos(model.yaw),np.sin(model.yaw)
    F=original.unpack((ca*X-sa*yy,sa*X+ca*yy,Z))
    n=np.cross(F['T'][:,0],F['T'][:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    return original.form(F,dict(T=F['T'],N=n))


def hard_audit(model,theta,h):
    s,u=np.meshgrid(np.linspace(.002,model.alpha+.008,12),2*np.pi*(np.arange(113)+.17)/113,indexing='ij')
    s,u=s.ravel(),u.ravel()
    src=hard_disk(model,1.,0.,s,u)
    true=hard_disk(model,h,theta,s,u)
    got=model.bind(src,theta).read(h)
    compare={k:float(abs(got[k]-true[k]).max()) for k in ('X','T','acc','N','K')}
    compare['metric']=float(abs(got['I']-src['I']).max())
    if max(compare.values())>6e-8:raise ArithmeticError(f'Independent tilted full disk failed: {compare}')
    return compare


class WithCartesian:
    def __init__(self,model,angle,space,coeff):
        self.tilt=model;self.angle=angle;self.space=space;self.c=coeff
        # Every tested field composes a new tilt or a new cutoff with the post-cap Cartesian map.
        # No nonzero-time finite-element system in the old archive belongs to this callable world.
        self.h0=None
        self.low,self.high=model.model.low,model.model.high

    def bind(self,F):
        return Bound(self,self.tilt.bind(F,self.angle))


class Bound:
    def __init__(self,m,ch):
        self.model,self.chart=m,ch

    def read(self,h,parameters=False):
        m=self.model
        if not parameters:
            return m.space.make(self.chart.read(h)).read(m.c)
        F,dF=self.chart.read(h,True)
        Y=m.space.make(F).read(m.c)
        # The two columns of each auxiliary chart are an ordinary material direction and the
        # true h variation. Only its mixed acceleration enters d/dh of the output tangent.
        dT=np.zeros_like(F['T']);dX=None
        for k in range(2):
            T=np.stack((F['T'][:,k],dF['X']),axis=1)
            A=np.zeros_like(F['acc']);A[:,0,1]=dF['T'][:,k];A[:,1,0]=dF['T'][:,k]
            B=m.space.matrices(F['X'],T,A,True)
            if k==0:dX=dF['X']+B[2]@m.c
            dT[:,k]=dF['T'][:,k]+B[4]@m.c
        return Y,dict(X=dX,T=dT)
