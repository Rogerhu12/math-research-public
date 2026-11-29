"""One globally C2 numerical shoulder registered on the complete R924 material, with eight R938 spatial columns."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import make_interp_spline
from scipy.optimize import brentq

from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION
from r931_registered_alternating_bridge_and_two_remaining_shoulders import Candidate as Earlier,World as EarlierWorld
from r936_geometric_turn_and_registered_Enneper_shoulder import L,EPS
from r938_registered_whole_meridian_from_three_tangent_moments import WholeTurn,certificate_window
from r938_two_active_fields_and_the_exact_meridian_moment_jacobian import Immersion,BOUND

LABELS=[('R938',name,j) for name in ('density','transverse') for j in range(4)]
S=np.unique(np.r_[EPS/2,np.linspace(.018,L-.018,35),L-EPS/2])
P=np.unique(np.r_[np.linspace(-.135,.135,31),-.055,.055,-np.arcsin(.06),np.arcsin(.06),-np.arcsin(.12),np.arcsin(.12)])
VERSION='R938-registered-spline-35x31-tangent-moment-fields-v1'


def basis(nodes):
    eye=np.eye(len(nodes));zero=np.zeros(len(nodes))
    return make_interp_spline(nodes,eye,k=5,bc_type=([(1,zero),(2,zero)],[(1,zero),(2,zero)]))


SRAD=basis(S)
SANG=basis(P)


@lru_cache(maxsize=64)
def actual(angle,window):
    return WholeTurn(angle,1.,window,32)


def reference(base,s):
    # Exact primitive for the original signed parabola on the whole saturated interval.
    lo=base.m-base.k;hi=base.m+base.k
    def J(u):return (u*np.hypot(1.,u)+np.arcsinh(u))/2
    u=brentq(lambda x:J(x)-J(lo)-2*base.k*(s-base.s0)/base.H,lo,hi,xtol=3.e-14)
    return base.p0+base.H*np.r_[(u-lo)*base.horizontal/(2*base.k),(u*u-lo*lo)/(4*base.k)]


def angle_row(angle,window,q):
    base=actual(angle,window)
    out=np.zeros((len(S),3,9))
    if base.blend==0.:return out
    has_fields=abs(base.angle-np.pi/2)<.055
    data=Immersion(base,q) if has_fields else None
    if has_fields and base.blend!=1.:raise ArithmeticError('physical support left the saturated core')
    for i in np.flatnonzero((S>base.s0)&(S<base.s1)):
        s=S[i];old=reference(base,s)
        if has_fields:
            pos,_,dpos,_,_=data.sample(s);out[i,:,1:]=dpos
        else:pos,_=base.material(s)
        out[i,:,0]=pos-old
    if np.any(~np.isfinite(out)):raise ArithmeticError('nonfinite registered Cartesian correction')
    return out


class World(EarlierWorld):
    def atlas(self,q):
        identity=aid(q)
        if self.last is None or self.last[0]!=identity:
            # Outside the two-field angular support these are identical for every nonlinear trial.
            # Inside it each slice is solved at its actual q and supplies all eight implicit columns.
            slices=[]
            for p in P:
                angle=float(p+np.pi/2);active=abs(angle-np.pi/2)<.055
                key=[VERSION,self.cover_identity,angle,aid(S),identity if active else 'fixed-transition']
                slices.append(self.book.unit('R938_registered_true_samples_and_eight_implicit_columns_at_one_angle',key,
                      lambda angle=angle:angle_row(angle,self.window,q)))
            self.last=(identity,np.stack(slices,axis=1))
        return self.last[1]

    def material(self,t,phi,amplitude,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[-8:])!=LABELS:raise ValueError('different R938 material directions')
        q=np.asarray(values[-8:],float);d=np.asarray(direction[-8:],float)
        if q.shape!=(8,) or d.shape!=(8,) or np.any(~np.isfinite(np.r_[q,d])) or np.any(abs(q)>BOUND+1.e-14):
            raise ValueError('invalid joint moment coefficients')
        result=super().material(t,phi,amplitude,shape[:-8],values[:-8],direction[:-8],da,certification)
        theta=(np.asarray(phi,float)-np.pi/2+np.pi)%(2*np.pi)-np.pi
        ss=self.clock.at(variable(np.asarray(t,float)[:,None],(1,0,0)))
        s=np.asarray(ss.value).reshape(-1)-float(EXTENSION)
        i=np.flatnonzero((s>S[0])&(s<S[-1]));j=np.flatnonzero((theta>P[0])&(theta<P[-1]))
        if not len(i) or not len(j):return result
        curve=self.atlas(q)
        sr=[SRAD(s[i],nu=k) for k in range(3)];pa=[SANG(theta[j],nu=k) for k in range(3)]
        st=np.broadcast_to(ss.at(1,0),np.shape(ss.value)).reshape(-1)[i,None]
        stt=np.broadcast_to(ss.at(2,0),np.shape(ss.value)).reshape(-1)[i,None]
        for name,coeff in [('six',curve[...,0]),('column',curve[...,1:]@d)]:
            if name=='column' and not np.any(d):continue
            spans=[np.einsum('ij,jkc->ikc',u,coeff,optimize=True) for u in sr]
            def part(radial,angular):
                return np.einsum('ikc,jk->ijc',spans[radial],pa[angular],optimize=True)
            Ys=part(1,0)
            jets=[part(0,0),Ys*st[:,:,None],part(0,1),
                  part(2,0)*st[:,:,None]**2+Ys*stt[:,:,None],part(1,1)*st[:,:,None],part(0,2)]
            block=np.asarray(result[name]).copy()
            for k,jet in enumerate(jets):block[k][np.ix_(i,j)]+=jet
            result[name]=block
        result['R938_registered_spatial_warp']=dict(version=VERSION,control_id=aid(q),cover=self.cover_identity,
             analytic_E_requires_the_continuous_chart=True,fixed_C2_spline_measured_on_all_material_grids=True)
        return result


class Candidate(Earlier):
    def __init__(self,host,data,method,sign,nr,nphi,length_nodes,widths,tau,offsets,cover):
        super().__init__(host,data,method,sign,nr,nphi,length_nodes,widths,tau,offsets)
        construction='outgoing' if method=='independent_outgoing' else method
        world=World(host,data,nr,nphi,construction,sign,length_nodes)
        if tuple(widths)!=(.1,.1):raise ValueError('different zero-control matched R931 reference')
        world.widths=tuple(widths);world.window=certificate_window(cover)
        world.cover_identity=cover['complete_cover_sha256'];world.last=None
        self.world=world;self.names=self.names+LABELS;self.endpoint_column=338+len(self.names)
        self.port_id=[VERSION,self.port_id,world.cover_identity,aid(S),aid(P),LABELS]

    def limits(self):
        low,high=super().limits()
        i=self.endpoint_column-8
        low[i:i+8]=-BOUND;high[i:i+8]=BOUND
        return low,high

    def exact_known_pairs(self,q,insertion):
        return dict(full_insertion=bool(insertion==1),fixed_material='R924',labels=LABELS,
                    cover=self.world.cover_identity,coefficient_id=aid(np.asarray(q[self.endpoint_column-8:self.endpoint_column])),
                    continuous_reference_regular_on_the_proved_central_meridians=True,
                    whole_finite_surface_is_the_clamped_tensor_spline_plus_the_original_R931_world=True,
                    smooth_isometry=False,complete_continuous_shell=False)
