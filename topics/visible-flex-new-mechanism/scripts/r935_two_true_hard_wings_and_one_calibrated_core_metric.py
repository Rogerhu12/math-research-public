"""A positive core measure, shared open-wing geometry and a single fixed annular material."""
import numpy as np
from r885_complete_named_scientific_operands import aid,sha,raw
from r933_positive_fourier_density_and_both_marginals import frequencies,h_basis,prod,Field
from r935_compact_angular_material_displacements_on_the_r937_core import controls,settings,free_piece
from r933_positive_fourier_density_and_both_marginals import mass_selector,power_to_bernstein,margin,plus
from r933_two_positive_area_inverses_and_physical_pullback import Coordinates
from r933_whole_area_world_and_shared_frozen_metric import twist_function
from r935_area_projected_world_and_calibrated_material import (
    World as ProjectedWorld,calibrate,PhysicalTag)
from r935_area_on_the_shared_r937_open_wings import (
    ID,SHAPE,LEFT,RIGHT,LENGTH,Input,Area,bump,core_nodes,projected,hard_jets,PORT_PARAMETERS)
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import ID as CAP_ID

def fit(world,cuts,modes,count,delta,offset=0.):
    if count<=2*modes or delta<=0:raise ValueError('incomplete positive density fit')
    p=2*np.pi*(np.arange(count)+offset)/count
    Y=world.raw(cuts[:,None],p[None,:])
    a,b,c,d=Y[...,1,:],Y[...,2,:],Y[...,3,:],Y[...,4,:]
    n=np.cross(a,b);nu=np.linalg.norm(n,axis=-1)
    dm=np.sum(n*(np.cross(c,b)+np.cross(a,d)),axis=-1)/nu
    if not np.isfinite(nu).all() or np.min(nu)<=delta:raise ArithmeticError('true nodes below the proposed floor')
    h=np.sqrt(nu-delta);hx=dm/(2*h)
    shifts=np.exp(-1j*np.arange(-modes,modes+1)*2*np.pi*offset/count)
    h=frequencies(h,modes)*shifts;hx=frequencies(hx,modes)*shifts
    bounds=hard_jets(delta)
    for i,(e,d,dd) in zip((0,-1),bounds,strict=True):
        h[i]=0.;hx[i]=0.;h[i,modes]=e;hx[i,modes]=d
    hxx=np.gradient(hx,cuts,axis=0,edge_order=2)
    for i,(e,d,dd) in zip((0,-1),bounds,strict=True):
        hxx[i]=0.;hxx[i,modes]=dd
    jets=np.stack((h,hx,hxx),axis=1)
    jets[:,:,modes]=jets[:,:,modes].real
    for j in range(1,modes+1):
        v=.5*(jets[:,:,modes+j]+np.conj(jets[:,:,modes-j]))
        jets[:,:,modes+j]=v;jets[:,:,modes-j]=np.conj(v)
    parts=[]
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        c=h_basis(a,b,jets[i],jets[i+1]);v=prod(c,c);v[0,2*modes]+=delta;parts.append(v)
    N=Field(cuts,parts)
    return N,dict(knots=cuts,common_square_root_jets=jets,delta=delta,raw_node_area=nu,raw_node_area_x=dm,
                  fit_at_shared_nodes=N.value(cuts[:,None],p[None,:]),exact_boundary_formula='R937 core true radius and true cylinder through density second order',ideal_common_fourier_data='stored conjugate pairs; prescribed two real endpoint constants evaluated algebraically')



def redistribute(U,old,family,coeff,twist,delta,e):
    window_endpoints=np.asarray([p for k,j in family if not isinstance(j,int) for p in j[:2]],float)
    cuts=np.unique(np.r_[U.cuts,old.cuts if old else [],e,1-e,window_endpoints])
    U=U.refine(cuts);D=U.m
    m=old.refine(cuts) if old else Field(cuts,[a[:,D:D+1] for a in U.parts])
    w,lost=mass_selector(m,e);column=U.column.copy();dA=column[D].real-m.column[0].real;column[D]=0.
    parts=[];max_free=0.
    for a,b,r,s in zip(cuts[:-1],cuts[1:],m.parts,w.parts,strict=True):
        free=free_piece(family,coeff,a,b)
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


def source_descriptor(labels,q,area,fit_rule):
    return dict(space=ID,shape_space=SHAPE,cap=CAP_ID,ports=list(PORT_PARAMETERS),labels=list(map(list,labels)),
                q=list(map(float,q)),area=list(map(float,area)),fit_rule=fit_rule)


class World(ProjectedWorld):
    def __init__(self,book,desc,frozen=None):
        if (desc['space'],desc['shape_space'],desc['cap'],tuple(desc['ports']))!=(ID,SHAPE,CAP_ID,PORT_PARAMETERS):
            raise ValueError('wrong R937 physical input')
        self.book,self.desc,self.frozen=book,desc,frozen
        self.rule=desc['fit_rule'];self.shoot_rule=self.rule['physical_area_rule']
        if frozen is not None and (frozen.frozen is not None or frozen.shoot_rule!=self.shoot_rule or
                                  frozen.rule['delta']!=self.rule['delta']):
            raise ValueError('changed fixed core area identity')
        self.labels=tuple(map(tuple,desc['labels']));self.q=np.asarray(desc['q'],float)
        self.area=np.asarray(desc['area'],float);self.control=controls(self.rule)
        if len(self.area)!=len(self.control) or not np.isfinite(self.area).all():raise ValueError('core controls')
        self.input=Input(book,self.labels,self.q);self.zero=Input(book,(),[])
        self.spatial=PhysicalTag(self);self._chart=None;self._mass=None;self._spatial_density=None
        self._driver=None;self._root=None
    def tag(self):return [ID,sha(raw(self.desc)),None if self.frozen is None else sha(raw(self.frozen.desc))]
    def shooting(self):
        if self._driver is None:self._driver=Area(self.input,self.zero,*self.shoot_rule)
        return self._driver
    def independent_area(self,order,angles,offset):return Area(self.input,self.zero,order,angles,offset)
    def raw(self,u,p):return projected(self.input,u,p,self.amplitude())
    def area_direction(self,u,p):return bump(self.book,u,p)
    def shape_direction(self,d,u,p):return self.input.mode(d,u,p)
    def imposed_density_jet_orders(self):return 3
    def density_family(self):return settings(self.control,self.rule)
    def local_density(self,labels,q,lo,hi):return free_piece(labels,q,lo,hi)
    def density_data(self):
        if self._spatial_density is not None:return self._spatial_density
        cfg=self.rule
        extra=np.ldexp(np.ones(len(cfg['edge_exponents'])),-np.asarray(cfg['edge_exponents'],int))
        grid=np.unique(np.r_[core_nodes(cfg['radial_order']),extra,1-extra])
        key=[self.spatial.tag(),cfg['harmonics'],cfg['angle_count'],cfg['delta'],
             cfg['angle_offset'],cfg['calibration_window'],aid(grid)]
        def make():
            f,r=fit(self,grid,cfg['harmonics'],cfg['angle_count'],cfg['delta'],cfg['angle_offset'])
            g,cal=calibrate(f,cfg['delta'],self.root()['quadrature_result']['reference'],cfg['calibration_window'])
            return dict(cuts=g.cuts,parts=g.parts,receipt=r,uncalibrated_cuts=f.cuts,calibration=cal,
                        signed_physical_root=self.root(),core_labels=[LEFT,RIGHT],known_wings_exact=True)
        self._spatial_density=self.book.unit('R937_core_with_true_density_two_edge_jets_and_physical_mass',key,make)
        return self._spatial_density
    def prepared(self):
        if self._chart is not None:return self._chart
        cfg=self.rule
        fam=self.density_family()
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
        if v.shape!=d.shape or not np.isfinite(d).all():raise ValueError('invalid entire core direction')
        v=v+scale*d
        return World(self.book,source_descriptor(self.labels,v[:len(self.q)],v[len(self.q):],self.rule),self.frozen)
