"""Attach the exact angular primitive to its original fixed material and both other physical shoulders."""
from functools import cached_property,lru_cache
import numpy as np
from r851_native_paid_book import aid
from r938_registered_darboux_shooting_and_true_enneper_frames import gram_radius
from r938_balanced_three_moment_clock_and_cartesian_angular_primitive import (
   field,VERSION,LABELS,L,EPS,PHI)
from r938_all_original_cut_generators_and_the_exact_terminal_material_circle import registered_cuts
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single


class Atlas:
    def __init__(self,q):
        self.q=np.asarray(q,float).copy()
        self.info=dict(family=VERSION,source_positive_ray='83b0e5561e372db8fccd579255cf70b3b9b4ecfdf464b4442b2c420a01dce699',
          finite_axis_right_registered=True,angular_periodic_identity=True,analytic_angular_gram=True,
          measured_radial_and_mixed_gram_required=True,three_global_moments=True,strictly_positive_angular_density=True)
    def six(self,s,p):return field(s,p,self.q)
    def derivative(self,d):
        class Change:
            def six(_,s,p):return field(s,p,self.q,d)
        return Change()

    @cached_property
    def raw(self):
        s=np.unique(np.r_[0.,EPS,2*EPS,np.linspace(.01,L-.01,13),L-2*EPS,L-EPS,L])
        p=np.arange(24)*2*np.pi/24;Y=self.six(s,p);D,U,A,K=gram_radius(s);D=D[:,None,None]
        u,v=Y[1],Y[2]/D;n=np.cross(u,v);area=np.linalg.norm(n,axis=-1)
        normal=n/np.maximum(area[:,:,None],1.e-250)
        ss=(Y[3]*normal).sum(axis=-1);sp=(Y[4]*normal).sum(axis=-1)/D[:,:,0]
        pp=(Y[5]*normal).sum(axis=-1)/(D[:,:,0]**2)
        actual_K=np.divide(ss*pp-sp*sp,area*area,out=np.full_like(area,np.nan),where=area>1e-10)
        return dict(q=self.q,radial=s,phi=p,actual_sampled_six=Y,relative_area=area,
                    curvature_equations=actual_K-K[:,None],constraint_name='physical Gauss curvature minus fixed material Gauss curvature')


class World(single.World):
    def cached(self,q):
        key=np.asarray(q,dtype='<f8').tobytes()
        if key not in self.cache:self.cache[key]=Atlas(q)
        if len(self.cache)>30:self.cache.popitem(last=False)
        return self.cache[key]
    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:36])!=LABELS:raise ValueError('different periodic angular tangent coordinates')
        return super().material(t,p,a,single.LABELS+list(shape[36:]),values,direction,da,certification)


class Candidate(single.Candidate):
    def __init__(self,*args):
        super().__init__(*args);old=self.world;self.world=World.__new__(World)
        self.world.__dict__.update(vars(old));self.names=LABELS+self.names[36:]
        self.port_id=[VERSION,self.port_id,self.names]
    def pack(self,*args):
        q=super().pack(*args);q[338:374]=0.;return q
    def cuts(self):return registered_cuts(self)
    def exact_known_pairs(self,q,insertion):
        x=self.split(q)[-1][:36]
        return dict(family=VERSION,insertion=float(insertion),angular_coefficients=aid(x),
                    finite_world=self.world.cached(x).info,complete_continuous_shell=False)
