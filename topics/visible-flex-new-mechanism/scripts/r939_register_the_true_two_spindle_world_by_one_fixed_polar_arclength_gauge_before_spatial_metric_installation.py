"""One radial phase primitive shared by every evaluation layout on the actual moving two-cap sphere."""
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline

import r939_optimize_the_complete_two_spindle_cap_sphere_with_a_single_metric_and_two_fully_registered_angular_coordinates as fit

world=fit.new
b=fit.b
TAU=2*np.pi


class NativeMovie:
    def __init__(self, directory, cfg):
        data=np.load(Path(directory)/'recover.npz')
        fit.f.wide.setup(cfg['front'])
        fit.f.pr=fit.c.velocity
        self.z,self.h,self.gamma=fit.parameters(data['shape'],data['reference'])
        self.phase=b.Phase(4.72,np.pi)
        self.S=b.A/b.el.CAP_RAD
        self.na=cfg['arclength_angular_nodes']
        self.angles=TAU*np.arange(self.na)/self.na
        self.dh=cfg['pose_step']
        core=fit.c.edges(self.phase)
        a=b.POLE-.69*self.S
        cap=np.r_[b.POLE-self.S*np.array([.69,.70,.71,.76,1.56]),.85*b.CUT]
        ordinary=np.linspace(-a,a,cfg['phase_stations'])
        self.knots=np.unique(np.r_[-cap,cap,ordinary,core])
        self.knots=self.knots[(self.knots>=-a)&(self.knots<=a)]
        self.gauges={}

    def gauge(self,t,s):
        if t not in self.gauges:
            _,_,bar,bar_s,_=world.change(self.z,t,self.knots,self.angles,self.phase,self.h)
            # Clamp inside the full common spherical metric patches. This makes the selected phase
            # an exactly specified single primitive independent of all measurement meshes.
            bar[[0,-1]]=0.
            bar_s[[0,-1]]=0.
            self.gauges[t]=CubicHermiteSpline(self.knots,-self.gamma*bar,-self.gamma*bar_s).antiderivative()
        f=self.gauges[t];x=np.clip(s,self.knots[0],self.knots[-1])
        active=(s>self.knots[0])&(s<self.knots[-1])
        return f(x)-f(self.knots[0]),active*f(x,1),active*f(x,2)

    def jets(self,t,s,u):
        s=np.asarray(s);u=np.asarray(u)
        if u.ndim==1:u=np.broadcast_to(u,(len(s),len(u)))
        raw,ph,_,_,_=world.change(self.z,t,s,self.angles,self.phase,self.h)
        gauge,gs,gss=self.gauge(t,s)
        target=u+gauge[:,None];alpha=target.copy()
        for _ in range(7):
            W=world.interpolation_weights(alpha,self.na)
            residual=alpha+world.apply_weights(W,ph[0])-target
            alpha-=residual/world.apply_weights(W,ph[3])
        W=world.interpolation_weights(alpha,self.na)
        err=np.max(abs(alpha+world.apply_weights(W,ph[0])-target))
        rr,rs,ru=[world.apply_weights(W,q) for q in ph[3:]]
        if not np.isfinite(err) or err>1e-7 or rr.min()<=0:
            raise ValueError(('Native material angular inverse',t,err,rr.min()))
        ps,pss=[world.apply_weights(W,q) for q in ph[1:3]]
        a=(gs[:,None]-ps)/rr
        c=1/rr
        ass=(gss[:,None]-pss-2*rs*a-ru*a*a)/rr
        asu=-(rs+ru*a)*c/rr
        auu=-ru*c*c/rr
        a,c,ass,asu,auu=[v[...,None] for v in (a,c,ass,asu,auu)]
        Q,V,U,A,B,D=[world.apply_weights(W,v) for v in raw]
        J=np.stack([Q,V+a*U,c*U,A+2*a*B+a*a*D+ass*U,c*B+a*c*D+asu*U,c*c*D+auu*U])
        poses,_=fit.f.poses(self.z,t,s,self.phase,self.dh)
        J=np.einsum('sij,gsuj->gsui',poses[:,:3,:3],J,optimize=True)
        J[0]+=poses[:,None,:3,3]
        return J

    def poles(self,t):
        poses,_=fit.f.poses(self.z,t,np.array([-b.POLE,b.POLE]),self.phase,self.dh)
        return poses[:,:3,3],poses[:,:3,2]*np.array([[-1.],[1.]])

    def grid(self,cfg):
        nr,nu,frac=cfg
        d=self.S*.045
        base=np.linspace(-b.POLE+d,b.POLE-d,int(nr))
        seams=np.unique(np.r_[fit.c.edges(self.phase),[-b.POLE+.7*self.S,b.POLE-.7*self.S],
                              [-.85*b.CUT,.85*b.CUT]])
        # Include each true seam and two distinct one-sided layers; the phase layout can detect narrow bends.
        fine=np.r_[seams,seams+.006*(.5+frac),seams-.004*(1+frac)]
        radial=np.unique(np.r_[base[0],base[-1],base[1:-1]+(frac-.4)*.013,fine])
        radial=radial[(radial>=base[0])&(radial<=base[-1])]
        return radial,TAU*(np.arange(int(nu))+frac)/nu
