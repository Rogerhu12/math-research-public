"""One physical area constraint and two positive finite fields on the whole marked R935 annulus."""
import numpy as np
from r885_complete_named_scientific_operands import aid,sha,raw
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import ID as CAP_ID
from r930_registered_cartesian_surface_and_full_orbit import World as Spatial
from r930_two_monotone_maps_and_exact_circle_action import labels as action_labels
from r933_two_positive_area_inverses_and_physical_pullback import Coordinates
from r933_positive_fourier_density_and_both_marginals import (
    fit,Field,reparam,prod,plus,free_density,margin,mass_selector,power_to_bernstein)
from r933_whole_area_world_and_shared_frozen_metric import World as Prior,controls,twist_function,density_grid
from r935_signed_physical_area_and_complete_closed_spatial_six import Area,full_six

ID='R935-physical-area-correction-and-calibrated-positive-mass-v1'


def source_descriptor(labels,q,area,fit_rule):
    return dict(space=ID,shape_space=IDENT,cap=CAP_ID,labels=list(map(list,labels)),
                q=list(map(float,q)),area=list(map(float,area)),fit_rule=fit_rule)


def window(cuts,e):
    co=np.array([0,0,0,10,-15,6],complex)[:,None]
    out=[]
    for a,b in zip(cuts[:-1],cuts[1:],strict=True):
        if b<=e:f=reparam(co,a/e,(b-a)/e)
        elif a>=1-e:f=reparam(co,(1-a)/e,-(b-a)/e)
        else:f=np.ones((1,1),complex)
        out.append(f)
    return out


def calibrate(F,delta,target,e):
    for j in range(24):
        epsilon=e/(2**j)
        cuts=np.unique(np.r_[F.cuts,epsilon,1-epsilon]);u=F.refine(cuts);win=window(cuts,epsilon)
        h2=[a.copy() for a in u.parts]
        for v in h2:v[0,u.m]-=delta
        first=[prod(w,p) for w,p in zip(win,h2,strict=True)]
        second=[prod(w,p) for w,p in zip(win,first,strict=True)]
        A0=u.column[u.m].real;b=Field(cuts,first).column[u.m].real;c=Field(cuts,second).column[u.m].real
        if not np.isfinite([A0,b,c,target]).all() or min(b,c)<=0:raise ArithmeticError('invalid full polynomial moment')
        if A0-2*b+c>=target:continue
        diff=target-A0;disc=b*b+c*diff
        if disc<=0:raise ArithmeticError('indeterminate physical area calibration root')
        s=diff/(b+np.sqrt(disc))
        if not np.isfinite(s) or s<=-1:raise ArithmeticError('positive whole-density calibration unavailable')
        coeff=[plus(plus(v,2*s*b0),s*s*c0) for v,b0,c0 in zip(u.parts,first,second,strict=True)]
        result=Field(cuts,coeff)
        return result,dict(A0=float(A0),b=float(b),c=float(c),target=float(target),
                           lambda_density=float(s),epsilon=float(epsilon),delta=float(delta),
                           integral=float(result.column[result.m].real),quadrature_reference=True,
                           binary_mass_debit=float(result.column[result.m].real-target))
    raise ArithmeticError('all proposed plateau widths failed the true target range')


def redistribute(U,old,family,coeff,twist,delta,e):
    cuts=np.unique(np.r_[U.cuts,old.cuts if old else [],e,1-e])
    U=U.refine(cuts);D=U.m
    m=old.refine(cuts) if old else Field(cuts,[a[:,D:D+1] for a in U.parts])
    w,lost=mass_selector(m,e);column=U.column.copy();dA=column[D].real-m.column[0].real;column[D]=0.
    parts=[];max_free=0.
    for a,b,r,s in zip(cuts[:-1],cuts[1:],m.parts,w.parts,strict=True):
        free=free_density(family,coeff,a,b)
        max_free=max(max_free,float(np.max(np.sum(abs(power_to_bernstein(free)),axis=1))))
        parts.append(plus(plus(r,s*column[None,:]),free))
    N=Field(cuts,parts)
    count=max(128,16*D+16);angles=2*np.pi*np.arange(count)/count
    cmin=max(delta,float(np.min((np.exp(np.outer(1j*angles,U.ks))@U.column).real)
                         -np.pi/count*np.sum(abs(U.column*U.ks))))
    mass=float(m.column[0].real);lo=margin(N)
    if cmin-dA>lost and mass>lost:
        lo=max(lo,delta*min(1.,(cmin-dA-lost)/(mass-lost))-max_free)
    if not np.isfinite(lo) or lo<=0:raise ArithmeticError('free angle density lost its positive bound')
    r=dict(nu_floor=float(delta),positive_n_floor=float(lo),frozen_mass_reused=bool(old),
           surrogate_area_difference=float(dA),marginal_roundoff=float(dA),
           boundary_window=e,column_floor=cmin,lost_mass=lost,free_sup=max_free,
           directed_conversion_certified=False)
    return Coordinates(U,N,twist,r),m,r


class Input:
    def __init__(self,book,labels,q):
        degrees=(9,0,0,1);self.book=book;self.labels=labels;self.q=q
        self.spatial=Spatial(book,labels,q,degrees,np.zeros(len(action_labels(*degrees))))
    def raw(self,x,p):return self.spatial.raw(x,p)


class PhysicalTag:
    def __init__(self,W):self.W=W
    def tag(self):return [ID,self.W.input.spatial.tag()[:3],self.W.shoot_rule]


class World(Prior):
    def __init__(self,book,desc,frozen=None):
        if (desc['space'],desc['shape_space'],desc['cap'])!=(ID,IDENT,CAP_ID):
            raise ValueError('wrong R935 shape or hard geometry')
        self.book,self.desc,self.frozen=book,desc,frozen
        self.rule=desc['fit_rule'];self.shoot_rule=self.rule['physical_area_rule']
        if frozen is not None and (frozen.frozen is not None or frozen.shoot_rule!=self.shoot_rule or
                                  frozen.rule['delta']!=self.rule['delta']):
            raise ValueError('changed physical area identity')
        self.labels=tuple(map(tuple,desc['labels']));self.q=np.asarray(desc['q'],float)
        self.area=np.asarray(desc['area'],float);self.control=controls(self.rule['degrees'])
        if len(self.area)!=len(self.control) or not np.isfinite(self.area).all():raise ValueError('invalid redistribution')
        self.input=Input(book,self.labels,self.q)
        self.zero=Input(book,(),np.zeros(0))
        self.spatial=PhysicalTag(self);self._chart=None;self._mass=None;self._spatial_density=None
        self._driver=None;self._root=None

    def tag(self):return [ID,sha(raw(self.desc)),None if self.frozen is None else sha(raw(self.frozen.desc))]
    def original(self,patch,t,p):return self.input.spatial.original(patch,t,p)
    def shooting(self):
        if self._driver is None:self._driver=Area(self.input,self.zero,*self.shoot_rule)
        return self._driver
    def root(self):
        if self._root is None:self._root=self.shooting().root()
        if not self._root['bracketed']:raise ArithmeticError('actual two-sided area range misses A_star')
        return self._root
    def amplitude(self):return self.root()['amplitude']
    def raw(self,x,p):return full_six(self.input,x,p,self.amplitude())['six']

    def density_data(self):
        if self._spatial_density is not None:return self._spatial_density
        cfg=self.rule;key=[self.spatial.tag(),cfg['radial_order'],cfg['edge_exponents'],cfg['harmonics'],
                           cfg['angle_count'],cfg['delta'],cfg['angle_offset'],cfg['calibration_window']]
        def make():
            f,r=fit(self,density_grid(cfg),cfg['harmonics'],cfg['angle_count'],cfg['delta'],cfg['angle_offset'])
            area=self.root()['quadrature_result']['reference']
            g,cal=calibrate(f,cfg['delta'],area,cfg['calibration_window'])
            return dict(cuts=g.cuts,parts=g.parts,receipt=r,uncalibrated_cuts=f.cuts,calibration=cal,
                        signed_physical_root=self.root(),reference_quadrature_rule=self.shoot_rule)
        self._spatial_density=self.book.unit('R935_true_area_projected_spatial_density_and_normalized_total',key,make)
        return self._spatial_density

    def prepared(self):
        if self._chart is not None:return self._chart
        cfg=self.rule
        fam=[(k,j) for kind,j,k in self.control if kind=='redistribution']
        twist=twist_function(self.area[len(fam):],cfg['winding'])
        def make():
            z=self.density_data();u=Field(z['cuts'],z['parts'])
            old=self.frozen.mass() if self.frozen is not None else None
            coord,m,r=redistribute(u,old,fam,self.area[:len(fam)],twist,cfg['delta'],cfg['edge_window'])
            return dict(cuts=m.cuts,nu=coord.nu.parts,n=coord.n.parts,m=m.parts,
                        report=dict(**r,calibration=z['calibration']))
        z=self.book.unit('R935_both_genuine_signed_marginals_at_single_frozen_radial_mass',self.tag(),make)
        self._mass=Field(z['cuts'],z['m'])
        self._chart=Coordinates(Field(z['cuts'],z['nu']),Field(z['cuts'],z['n']),twist,z['report'])
        return self._chart

    def shifted(self,direction,scale):
        d=np.asarray(direction,float);v=np.r_[self.q,self.area]
        if v.shape!=d.shape or not np.isfinite(d).all():raise ValueError('invalid complete tangent vector')
        v=v+scale*d
        return World(self.book,source_descriptor(self.labels,v[:len(self.q)],v[len(self.q):],self.rule),self.frozen)
