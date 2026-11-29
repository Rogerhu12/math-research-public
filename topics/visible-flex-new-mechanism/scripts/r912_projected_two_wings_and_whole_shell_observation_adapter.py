"""Use one real length-corrected field on both grids, original raw cuts, all seven paths and the complete physical shell."""
import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha
from r912_displaced_circular_meridian_and_folded_sheet import END
from r912_actual_meridian_length_and_symmetric_spatial_corrections import Corrected,paid
from r912_shared_positive_meridional_inverse_and_full_physical_two_jet import Radial,build
from r912_original_three_component_material_on_the_whole_connector import material_box,all_gram


class Material:
    def __init__(self,rad):
        self.rad=rad;self.curve=rad.curve;self.base=self.curve.W.field(self.curve.par)
        self.b=self.base.b
        self.floor=tuple(self.base.floor)+(rad.rep['finite_derivative_floor'],)

    def physical_marks(self,raw_t,raw_theta):
        # rows.read pays this entire three-map inverse under the full world tag.
        # The original two inverses retain their common physical target.
        v,p=self.base.physical_marks(raw_t,raw_theta)
        lo=np.zeros_like(v);hi=np.full_like(v,END)
        for _ in range(53):
            mid=(lo+hi)/2;left=self.rad.table(mid,p)[0]<v
            lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
        return np.where(v==0.,0.,np.where(v==END,END,(lo+hi)/2)),p

    def read(self,t,p):
        # The seam consumer asks for the literal numerical endpoint evaluation
        # inside its own single charged unit. All three spatial correction
        # traces and their angular derivatives vanish at both endpoints.
        t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        if np.any((t!=0)&(t!=END)):raise ValueError('direct read is a hard-seam operand only')
        v,a,b,c,d,e=self.rad.table(t,p)
        if np.max(abs(v-t))>2e-14:raise ValueError('represented clock misses a hard seam')
        z=self.base.read(t,p)['six'];U,V,UU,UV,VV=(z[...,i,:] for i in range(1,6))
        a,b,c,d,e=(k[...,None] for k in (a,b,c,d,e))
        out=np.stack((z[...,0,:],a*U,b*U+V,c*U+a*a*UU,d*U+a*b*UU+a*UV,
                      e*U+b*b*UU+2*b*UV+VV),axis=-2)
        return dict(six=out)


class Projected:
    def __init__(self,base,settings):
        self.base=base;self.book=base.book;self.identity=base.identity;self.b=base.b
        self.settings=list(settings);self.cache={}
        left,right,max_shift,order,n,nphi,mode=settings
        if not(0<left<END-right<END and max_shift>0 and order>=3 and n>=3 and
               nphi>=3 and nphi%2==1 and mode in ('bracketed','best_attainable')):
            raise ValueError('invalid full meridian registration rule')
    def tag(self,par):
        return ['R912-real-meridional-projection-v2',self.settings,self.base.tag(par)]
    def field(self,par):
        key=sha(raw(self.tag(par)))
        if key not in self.cache:
            left,right,extent,order,n,nphi,mode=self.settings
            p=np.arange(nphi)*(2*np.pi/nphi)
            rec=paid(self.base,par,p,left,right,extent,order)
            curve=Corrected(self.base,par,left,right,rec,mode)
            rad=Radial(curve,build(curve,n,nphi,order))
            # Only live immutable representations are cached. Their complete
            # original data, branches, scale and shared coefficients were paid above.
            if len(self.cache)>=4:self.cache.pop(next(iter(self.cache)))
            self.cache[key]=Material(rad)
        return self.cache[key]
    def operands(self,par,t,p):
        tt,pp=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float));f=self.field(par)
        rad=f.rad;new,metric=rad.read(tt,pp)
        key=[rad.key,aid(tt),aid(pp)]
        v=self.book.unit('R912_actual_analytic_inverse_hard_clock_six',key,lambda:rad.table(tt,pp))[0]
        orig=self.base.read(par,np.clip(v,0,END),pp)
        def assemble():
            area=np.linalg.norm(np.cross(new[...,2,:],new[...,1,:]),axis=-1)
            if np.any(area<=0) or not np.all(np.isfinite(new)):raise ArithmeticError('corrected connector immersion failed')
            return dict(six=new,area=area,raw_t=orig['raw_t'],theta=orig['theta'],chart_lower=f.floor)
        return self.book.unit('R912_actual_projected_connector_at_fixed_material_and_original_cuts',key,assemble),metric
    def read(self,par,t,p):return self.operands(par,t,p)[0]
    def scored(self,par,t,p):return self.operands(par,t,p)
    def audit(self,par):
        f=self.field(par);r=f.curve.record;a=f.rad.rep
        return dict(settings=self.settings,complete_finite_branch=r['whole_sampled_branch'],
                 feasible_angles=int(np.count_nonzero(r['bracket_pass'])),angles=len(r['angles']),
                 failed_angles=np.asarray(r['angles'])[~r['bracket_pass']].tolist(),
                 original_target_length=r['target'],min_slope=float(np.min(r['slope'])),
                 maximum_missing_lower=float(np.max(r['missing_lower'])),
                 maximum_missing_upper=float(np.max(r['missing_upper'])),
                 corrected_minus_target=list(map(float,a['actual_lengths']-a['target_length'])),
                 finite_radial_floor=a['finite_derivative_floor'],positive_blend=a['blend'],
                 continuous_certificate=False)
