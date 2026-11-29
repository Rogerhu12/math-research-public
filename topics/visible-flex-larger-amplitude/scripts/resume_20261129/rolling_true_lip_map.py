"""Genuine two-rim clamped material map fitted to both complete rolling positions and their true first derivatives."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import make_interp_spline
from harmonic_lip_periodic_map import Map,rational_control_bound
from rolling_true_lip_sweep import Sweep

class FrozenMap(Map):
    def __init__(self,w,side,t):
        self.band=w.sp["registration_open_collar"];level=w.material_level;sp=w.sp;piece=1+2*side
        nr=max(10,round(sp["material_map_radial_nodes"]*level))
        nq=max(16,round(sp["material_map_angular_nodes"]*level))
        self.knots=np.linspace(self.band,1-self.band,nr)
        self.q=2*np.pi*np.arange(nq)/nq
        x=np.r_[0.,self.knots,1.];global_x=piece+x
        read=lambda phase,a,q:w.base.read_pairs(a,q,phase)
        step=sp["rolling_map_radial_step"]/level
        L=Sweep(read,t,piece,self.q).integrate(global_x,step)
        R=Sweep(read,t,piece+1,self.q).integrate(global_x[::-1],step)
        R={k:v[::-1] for k,v in R.items()}
        r=np.clip((x-.33)/.34,0.,1.);weight=1-r**3*(10-15*r+6*r*r)
        derivative=-30*r*r*(1-r)**2/.34
        orig=np.stack(np.meshgrid(global_x,self.q,indexing="ij"),axis=-1)
        delta=L["y"]-R["y"]
        combined=R["y"]+weight[:,None,None]*delta
        first=R["first_map_jacobian"]+weight[:,None,None,None]*(L["first_map_jacobian"]-R["first_map_jacobian"])
        first[:,:,:,0]+=derivative[:,None,None]*delta
        values=(combined-orig)[1:-1].copy()
        # The chosen physical rims, and the two full open collars, remain marked.
        values[0]=0.;values[-1]=0.
        coef=np.fft.rfft(values,axis=1)/nq
        self.k=np.arange(coef.shape[1]);self.weights=np.full(len(self.k),2.);self.weights[0]=1.
        if nq%2==0:self.weights[-1]=1.
        z=np.zeros_like(coef[0]);end=[(1,z),(2,z)]
        raw=make_interp_spline(self.knots,coef,k=5,axis=0,bc_type=(end,end))
        raw.c[:3]=0.;raw.c[-3:]=0.
        if not np.all(np.isfinite(raw.c)):raise ArithmeticError("nonfinite genuine rolling-lift coefficients")
        B=rational_control_bound(raw,self.weights)
        scale=min(Fraction(1),Fraction(49,50)/B) if B else Fraction(1)
        self.scale=float(scale)
        if Fraction.from_float(self.scale)>scale:self.scale=float(np.nextafter(self.scale,0.))
        bound=B*Fraction.from_float(self.scale)
        if bound>Fraction(49,50):raise ArithmeticError("real rolling map violated its marked derivative margin")
        self.rad=[raw,raw.derivative(),raw.derivative(2)]
        xx,qq=np.meshgrid(x,self.q,indexing="ij")
        st=self.jet(xx.ravel(),qq.ravel())
        pos=st[0].reshape(orig.shape).copy();pos[:,:,0]+=piece
        J=st[1].reshape(first.shape)
        overlap=(x>=.33)&(x<=.67)
        eigen=lambda key:float(max(np.max(abs(L[key])),np.max(abs(R[key]))))
        self.facts=dict(phase=t,radial_centers=nr,angular_centers=nq,actual_complete_radial_step=step,
             maximum_target_position_disagreement_in_overlap=float(np.max(np.linalg.norm(delta[overlap],axis=-1))),
             maximum_target_position_disagreement_at_both_rims=float(np.max(np.linalg.norm(delta[[0,-1]],axis=-1))),
             maximum_target_jacobian_disagreement_in_overlap=float(np.max(abs(L["first_map_jacobian"][overlap]-R["first_map_jacobian"][overlap]))),
             maximum_fitted_position_error_from_blended_original=float(np.max(np.linalg.norm(pos-combined,axis=-1))),
             maximum_fitted_derivative_error_from_blended_original=float(np.max(abs(J-first))),
             maximum_raw_curvature_measure=eigen("curvature_measure"),maximum_raw_double_primitive=eigen("double_curvature_primitive"),
             maximum_raw_rolling_Gram=eigen("exact_Gram_operator"),minimum_raw_signed_area=float(min(np.min(L["signed_area_ratio"]),np.min(R["signed_area_ratio"]))),
             exact_scaled_lift_derivative_bound=[str(bound.numerator),str(bound.denominator)],actual_binary_scale=self.scale.hex(),
             whole_domain_marked_diffeomorphism=True,source_shape_embedding_or_reach_verified=False,
             minimum_sampled_final_map_determinant=float(np.min(np.linalg.det(J))),
             continuum_error_between_final_map_and_raw_rolling=None)
