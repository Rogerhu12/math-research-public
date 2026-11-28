"""All three original Gram rows and independent period measurements on one true low-corrected height."""
import numpy as np
from r734_true_dyadic_tail import I
from r748_deep_height_sector import f64
from r773_finite_height_physical_rows import Field,rigid_and_shell,peak
from r773_single_actual_material_surface import MaterialSurface
from r773_whole_native_cap_bounds import one
from r778_complete_three_latitude_periods import measure,lattice
from r778_low_trace_material_surface import add_correction,construct,material_arrays


def deep_comparison(s,field,x,low):
    # This vector only bounds absolute values of the 0/1 Fourier modes in the old
    # cap majorant. The corrected height and its actual marker coefficients are never modified.
    rho=I(15)/44 if s==-1 else I(1)
    width=rho/(512*2**field.depth)+I('1e-16')
    m4=low.deep_fourth(s,width)
    spacings=[f64(float(b))-f64(float(a)) for a,b in zip(field.sp.r,field.sp.r[1:])]
    h=I(max(v.hi for v in spacings));y=x.copy()
    body=y[8:].reshape(len(field.sp.ids),-1)
    for j,bound in enumerate(m4):
        add=float((h**4*bound/1920).hi)
        coeff=float(np.max(abs(body[:,j])))
        body[0,j]=np.nextafter(np.nextafter(coeff,np.inf)+np.nextafter(add,np.inf),np.inf)
    return y


class PeriodField(Field):
    def __init__(self,profiles,space,seed,stage,opt,detail,book,donor):
        super().__init__(profiles,space,seed,stage,opt,detail,book,donor)
        self.weight=stage['period_fraction']
        self.root_angles=stage['latitude_angles'][detail]
    def assemble(self,x,existing=None):
        old=self.p.evaluate(x,self.phi)
        if existing is None:
            low,info=construct(self.p,self.sp,x,self.root_angles,self.opt,self.weight)
        else:low,info,_=existing
        ctx=add_correction(old,low,self.r,self.phi)
        surface=(MaterialSurface(self.r,self.phi,ctx['u'],ctx['E'],ctx['Ep'],x[0],ctx['center'],(.105,.175))
                     if existing is None else existing[2])
        out=surface.read(self.r,ctx['u'],ctx['E'],ctx['Ep'])
        return (ctx,surface,out),(low,info,surface)
    def measured(self,x,low,n):
        w,wp,tau,tr,ar,arp,b,bp,br,bpr,r=material_arrays(self.p,self.sp,x,n)
        phi=np.arange(n)*(2*np.pi/n)
        jets=low.jets(r,phi);m=np.sqrt(1+w*w)
        ar=ar+jets[1,0]/m[:,None]
        b=b+jets[0,1]/r[:,None];bp=bp+jets[0,2]/r[:,None]
        _,L=lattice(n);c=np.sqrt(1-tau*tau)
        bad=np.any((c[:,None]+(w*tau)[:,None]*L[1])/m[:,None]<=0,axis=1)
        if np.any(bad):
            # q,v,v_phi and the continuous periods are unchanged. Finite Fourier aliasing may change.
            ar[bad]+=((w*(c-1))[bad,None]-tau[bad,None]*L[1])/m[bad,None]
            b[bad]+=tau[bad,None]*L[2];bp[bad]+=tau[bad,None]*L[1]
            tau=tau.copy();tau[bad]=0
        return (*measure(w[:,None],tau[:,None],ar,b,bp,np.zeros((len(w),3))),bad)
    def read(self,x,obs=True,existing=None):
        assembled,reuse=self.assemble(x,existing)
        low,info,surface=reuse
        ctx,_,out=assembled
        base=super().read(x,obs,assembled=assembled)
        ps,M,ss,inc,reference_switched=self.measured(x,low,len(self.phi))
        rw=self.w*self.r*np.sqrt(ctx['E']);rw=np.sqrt(rw/rw.sum())
        rr=base['rows'] if obs else base
        vector=np.r_[rr,(self.opt['period_weight']*rw[:,None]*ps).ravel()]
        if not np.isfinite(vector).all():raise FloatingPointError('Nonfinite true period/Gram vector.')
        signature=np.packbits(info['branch_mask']).tobytes().hex()+'_'+np.packbits(reference_switched).tobytes().hex()
        if not obs:return vector,signature
        caps=[]
        for side in (-1,1):
            y=deep_comparison(side,self,x,low)
            caps.append(one(side,self.sp,y,self.p,self.depth,self.bounds[side],ctx['center']))
        # Replace all old deep/whole-shell outputs with the new bound for the actual low-corrected entity.
        # Earlier parent placeholder outputs are never used to admit a trial.
        actual=rigid_and_shell(self.r,self.phi,out['actual_six'],x,ctx,caps)
        record=base['read']
        for key in ('macro_margin','diameter','both_true_outer_cap_support_margin_estimate',
                    'fixed_grip_support_difference_if_dominant','full_material_hold_diameter_lower',
                    'center_xyz','continuous_interior_bound'):
            record.pop(key,None)
        record.update(actual)
        record.update(three_period_peaks=np.max(abs(ps),axis=0).tolist(),minimum_sigma_squared=float(np.min(ss)),
                      minimum_local_period_derivative=float(np.min(inc)),root_selection_id=signature,
                      switched_measured_reference=int(np.count_nonzero(reference_switched)),
                      root_fraction=self.weight,root_inner=info['selected_interior'],interior_latitudes=info['interior'],
                      local_root_outcomes=info['reason_counts'],literal_root_iterations=info['iterations'],
                      root_equation_peak=info['true_root_residual_peak'],local_norm=float(np.linalg.norm(vector)),
                      all_interior_continuous_bounds=False)
        return dict(norm=record['local_norm'],rows=vector,read=record,branch=signature)
