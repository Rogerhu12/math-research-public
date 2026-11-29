"""One complete R925 spatial shell, one two-marginal registration and one reproducible frozen metric."""
import numpy as np
from numpy.polynomial import Chebyshev,Polynomial
from r885_complete_named_scientific_operands import aid,sha,raw
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import ID as CAP_ID
from r930_registered_cartesian_surface_and_full_orbit import World as Spatial,grids,metric
from r930_two_monotone_maps_and_exact_circle_action import labels as action_labels
from r933_two_positive_area_inverses_and_physical_pullback import fixed_tensor
from r933_positive_fourier_density_and_both_marginals import fit,Field,construct

ID='R933-two-marginals-actual-R925-physical-shell-v1'


def controls(degrees):
    nr,na,nt=degrees
    return ([('redistribution',j,k) for j in range(nr) for k in range(-na,na+1) if k]
            +[('anchor',j,0) for j in range(nt)])


def twist_function(amplitudes,winding):
    x=Polynomial([0.,1.]);z=(x*(1.-x))**3
    p=(2*np.pi*winding)*(10*x**3-15*x**4+6*x**5)
    for j,a in enumerate(amplitudes):
        u=Chebyshev.basis(j).convert(kind=Polynomial)(2*x-1.)
        p+=a*64*z*u
    derivatives=[p,p.deriv(),p.deriv(2)]
    return lambda t,d:derivatives[d](t)


def source_descriptor(labels,q,area,fit_rule):
    return dict(space=ID,shape_space=IDENT,cap=CAP_ID,labels=list(map(list,labels)),
                q=list(map(float,q)),area=list(map(float,area)),fit_rule=fit_rule)


def density_grid(rule):
    x,_,_,_=grids(rule['radial_order'],5,False)
    graded=np.ldexp(np.ones(len(rule['edge_exponents'])),-np.asarray(rule['edge_exponents'],int))
    return np.unique(np.r_[x,graded,1-graded])


class World:
    def __init__(self,book,desc,frozen=None):
        if (desc['space'],desc['shape_space'],desc['cap'])!=(ID,IDENT,CAP_ID):
            raise ValueError('changed complete shape or hard cap')
        self.book=book;self.desc=desc;self.frozen=frozen;self.rule=desc['fit_rule']
        self.labels=tuple(map(tuple,desc['labels']));self.q=np.asarray(desc['q'],float)
        self.area=np.asarray(desc['area'],float);self.control=controls(self.rule['degrees'])
        if self.area.shape!=(len(self.control),) or not np.isfinite(self.area).all():
            raise ValueError('invalid area registration vector')
        if frozen is not None and frozen.frozen is not None:raise ValueError('frozen metric is not a base field')
        if frozen is not None and self.rule['delta']!=frozen.rule['delta']:
            raise ValueError('frozen radial lower bound has a different density floor')
        degrees=(9,0,0,1)
        self.spatial=Spatial(book,self.labels,self.q,degrees,np.zeros(len(action_labels(*degrees))))
        self._chart=None;self._mass=None;self._spatial_density=None

    def tag(self):
        return [ID,sha(raw(self.desc)),None if self.frozen is None else sha(raw(self.frozen.desc))]

    def original(self,patch,t,p):return self.spatial.original(patch,t,p)
    def raw(self,x,p):return self.spatial.raw(x,p)

    def density_data(self):
        if self._spatial_density is not None:return self._spatial_density
        cfg=self.rule
        dk=[self.spatial.tag()[:3],cfg['radial_order'],cfg['edge_exponents'],
            cfg['harmonics'],cfg['angle_count'],cfg['delta'],cfg['angle_offset']]
        def make():
            F,receipt=fit(self,density_grid(cfg),cfg['harmonics'],cfg['angle_count'],cfg['delta'],cfg['angle_offset'])
            return dict(cuts=F.cuts,parts=F.parts,receipt=receipt)
        data=self.book.unit('R933_same_positive_density_and_actual_shared_square_root_jets',dk,make)
        self._spatial_density=data
        return data

    def prepared(self):
        if self._chart is not None:return self._chart
        cfg=self.rule;data=self.density_data()
        family=[(k,j) for kind,j,k in self.control if kind=='redistribution']
        count=len(family);twist=twist_function(self.area[count:],cfg['winding'])
        def assemble():
            nu=Field(data['cuts'],data['parts'])
            old=None if self.frozen is None else self.frozen.mass()
            coord,m,r=construct(nu,old,family,self.area[:count],twist,cfg['delta'],cfg['edge_window'])
            return dict(cuts=m.cuts,nu=coord.nu.parts,n=coord.n.parts,m=m.parts,report=r)
        stored=self.book.unit('R933_complete_spatial_and_material_marginals',self.tag(),assemble)
        from r933_two_positive_area_inverses_and_physical_pullback import Coordinates
        self._mass=Field(stored['cuts'],stored['m'])
        self._chart=Coordinates(Field(stored['cuts'],stored['nu']),Field(stored['cuts'],stored['n']),twist,stored['report'])
        return self._chart

    def mass(self):
        self.prepared();return self._mass

    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        key=[self.tag(),aid(y),aid(p),float(beta)]
        def read():
            d=self.prepared().orbit(self,y,p,beta)
            return dict(**d,jacobian=np.linalg.det(d['J']),raw_x=d['x'],raw_phi=d['theta'])
        return self.book.unit('R933_physical_inverse_two_jet_and_all_three_actual_metric_rows',key,read)

    def reference(self,y):
        if self.frozen is not None:return self.frozen.reference(y)
        y=np.asarray(y,float)
        n=self.rule['target_angles']
        def read():
            p=2*np.pi*np.arange(n)/n
            base=self.orbit(y[:,None],p[None,:],0.)
            h=metric(base['six']);gg=np.mean(h[...,1,1],axis=1);ff=np.mean(h[...,0,1],axis=1)
            mf=self.mass().row(y)
            if not np.isfinite(np.r_[gg,ff,mf]).all() or np.min(np.r_[gg,mf])<=0:
                raise ArithmeticError('degenerate frozen target')
            return dict(G=gg,F=ff,m=mf,M=fixed_tensor(gg,ff,mf),angles=p,
                        weights=np.full(n,1./n),source_tag=self.tag())
        return self.book.unit('R933_same_fixed_real_positive_metric_at_named_radial_labels',[self.tag(),aid(y),n],read)

    def shifted(self,direction,scale):
        d=np.asarray(direction,float);q=np.r_[self.q,self.area]
        if d.shape!=q.shape or not np.isfinite(d).all():raise ValueError('invalid whole-space direction')
        q=q+scale*d
        return World(self.book,source_descriptor(self.labels,q[:len(self.q)],q[len(self.q):],self.rule),self.frozen)
