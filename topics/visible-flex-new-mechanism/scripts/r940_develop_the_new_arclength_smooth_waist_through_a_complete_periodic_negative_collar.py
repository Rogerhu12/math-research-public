"""Develop the new arclength-smooth exact waist through its new full-circle negative collar.

This is a new fixed Cauchy problem. All angular resolutions are recorded
with their physical position jets and compatibility residuals. Finite
spectral results are not a continuous isometry or reach certificate.
"""
import json,math,sys,time,hashlib
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import betainc
from new_circular_seat_waist import NewCircularSeatWaist,beta_moment,ar,bounds
from flint import arb,ctx
from fractions import Fraction as F
ctx.prec=224

class NegativeProfile:
    def __init__(self,curve,cfg):
        self.curve=curve;self.R=curve.R;self.rw=curve.rw
        self.rate=float(F(cfg["maximum_weak_meridian_curvature"]))
        self.ramp=float(F(cfg["curvature_ramp_length"]))
        self.end=float(F(cfg["negative_collar_length"]))
        sol=solve_ivp(lambda x,y:[self.R/self.rw*np.sin(self.beta(x))],
            (0,self.end),[self.R],rtol=2e-13,atol=1e-14,
            max_step=self.ramp/40,dense_output=True,method="DOP853")
        if not sol.success:raise ArithmeticError(sol.message)
        self.primitive=sol.sol
    def beta(self,x):
        if x>=self.ramp:return self.rate*(x-self.ramp/2)
        u=max(0.,x/self.ramp)
        return self.rate*(x-self.ramp*float(self.curve.moment(0,np.array([u]))[0]))
    def beta_prime(self,x):
        return self.rate*float(betainc(9,9,np.clip(x/self.ramp,0,1)))
    def __call__(self,x):
        beta=self.beta(x);bp=self.beta_prime(x);C=float(self.primitive(x)[0])
        V=self.R/self.rw*np.sin(beta);H=self.R/self.rw*np.cos(beta)*bp
        return C,V,-H/C

def analytic_weak_domain_report(curve,cfg):
    rw=ar(F(curve.p["weak_circle_radius"]));rate=ar(F(cfg["maximum_weak_meridian_curvature"]))
    ramp=ar(F(cfg["curvature_ramp_length"]));end=ar(F(cfg["negative_collar_length"]))
    r=ar(F(curve.p["requested_normal_radius"]));half=rw*ar(F(curve.p["weak_half_normal_angle"]))
    beta=rate*(end-ramp/2)
    # In the as-yet untouched weak domain a=rw+integral sin(beta), so
    # a<=rw+ell and cos(beta)<=1. Ignore the nonnegative ramp contribution.
    travel=2*rw*rate.sqrt()*((rw+end).sqrt()-(rw+ramp).sqrt())
    if not(beta.upper()<arb.pi().lower()/2 and travel.lower()>half.upper() and (r*rate).upper()<1):
        raise ArithmeticError("The new weak characteristic and local focal design failed")
    return dict(weak_local_rotation_at_end=bounds(beta),
        weak_local_meridian_focal_ratio_upper=bounds(r*rate)[1],
        weak_local_parallel_focal_ratio_upper=bounds(r/rw)[1],
        hypothetical_untouched_weak_domain_characteristic_travel_lower=bounds(travel)[0],
        weak_half_seat_length_upper=bounds(half)[1],
        incoming_characteristics_can_cover_the_entire_weak_initial_arc=True,
        this_is_not_a_full_circle_Gauss_Codazzi_solution_certificate=True)

def continuation(curve,cfg,n,out):
    start=time.perf_counter();profile=NegativeProfile(curve,cfg)
    th=2*np.pi*np.arange(n)/n;G,T,TT=curve(curve.R*th)
    V=np.broadcast_to((0.,1.,0.),T.shape).copy();N=np.cross(T,V)
    k=(N*TT).sum(axis=1);m=np.zeros(n)
    X=G.copy();X[:,1]+=float(F(curve.p["central_half_height"]))
    y=np.c_[k,m,T,V,N,X].ravel()
    freq=np.arange(n//2+1);wave=1j*freq;truncated=wave.copy();truncated[freq>n//3]=0
    def derivative(a,order=1,full=False):
        factor=wave**order
        if order==2 and full:factor=-(freq*freq)
        return np.fft.irfft(np.fft.rfft(a,axis=0)*factor[:,None],n=n,axis=0)
    r=float(F(curve.p["requested_normal_radius"]));D=float(F(curve.p["future_complete_diameter_budget"]))
    def at(x,y):
        a=y.reshape(n,14);k=a[:,0];m=a[:,1];C,V,K=profile(x)
        nn=(K+m*m)/np.maximum(k,2e-5)
        return a,k,m,nn,C,V/C,K
    def rhs(x,y):
        a,k,m,nn,C,h,K=at(x,y)
        der=derivative(np.c_[m,nn])/C
        T,V,N=a[:,2:5],a[:,5:8],a[:,8:11]
        return np.c_[der[:,0]+h*(nn-k),der[:,1]-2*h*m,
            m[:,None]*N,nn[:,None]*N,-m[:,None]*T-nn[:,None]*V,V].ravel()
    def nominal_curvature(x,y):
        a,k,m,nn,C,h,K=at(x,y);trace=k+nn;disc=np.hypot(k-nn,2*m)
        return np.maximum(abs((trace+disc)/2),abs((trace-disc)/2))
    def excess(x,y):return cfg["maximum_numerical_focal_before_stop"]-r*float(np.max(nominal_curvature(x,y)))
    def nonchar(x,y):return float(np.min(y.reshape(n,14)[:,0]))-1e-4
    def point_limit(x,y):return 1.01*D-2*float(np.max(np.linalg.norm(y.reshape(n,14)[:,11:14],axis=1)))
    excess.terminal=True;nonchar.terminal=True;point_limit.terminal=True
    def physical_price(x,y):
        a,k,m,nn,C,h,K=at(x,y);F0=a[:,11:14];Fl=a[:,5:8]
        Fth=derivative(F0,full=True);Ftt=derivative(F0,2,True)
        Ftl=derivative(Fl,full=True);Fll=nn[:,None]*a[:,8:11]
        tangent=np.stack((Fth/C,Fl),axis=1);Gram=tangent@tangent.swapaxes(1,2)
        ev,U=np.linalg.eigh(Gram)
        if np.min(ev)<=0:raise ArithmeticError("The actual saved position lost a full-rank first jet")
        white=np.einsum("nik,nk,njk->nij",U,1/np.sqrt(ev),U)
        inward=np.cross(Fth,Fl);inward/=np.linalg.norm(inward,axis=1)[:,None]
        II=np.empty_like(Gram)
        II[:,0,0]=np.sum(inward*Ftt,axis=1)/(C*C)
        II[:,0,1]=II[:,1,0]=np.sum(inward*Ftl,axis=1)/C
        II[:,1,1]=np.sum(inward*Fll,axis=1)
        principal=np.linalg.eigvalsh(white@II@white)
        E=np.stack((a[:,2:5],a[:,5:8],a[:,8:11]),axis=1)
        geometry=dict(ell=float(x),C=C,K=K,minimum_k=float(k.min()),maximum_k=float(k.max()),
            nominal_focal_ratio=r*float(np.max(nominal_curvature(x,y))),
            actual_position_jet_focal_ratio=r*float(np.max(abs(principal))),
            actual_position_jet_relative_Gram_error=float(np.max(abs(ev-1))),
            centered_position_diameter=2*float(np.max(np.linalg.norm(F0,axis=1))),
            actual_isotropic_inward_support=float(np.min(np.sum(-inward*F0,axis=1)-r)),
            full_angular_position_compatibility_error=float(np.max(abs(Fth-C*a[:,2:5]))),
            frame_orthogonality_error=float(np.max(abs(E@E.swapaxes(1,2)-np.eye(3)))),
            angular_normal_compatibility_error=float(np.max(abs(derivative(a[:,8:11],full=True)+C*(k[:,None]*a[:,2:5]+m[:,None]*a[:,5:8])))))
        W=np.stack((F0,Fth,Fl,Ftt,Ftl,Fll),axis=1)
        return geometry,W
    initial,_=physical_price(0.,y)
    if initial['full_angular_position_compatibility_error']>2e-6 or initial['angular_normal_compatibility_error']>2e-5:
        result=dict(angular_resolution=n,status='initial_full_jet_resolution_not_sufficient',initial=initial,no_continuation_started=True)
        print('ACTUAL_NEW_ARCLENGTH_SMOOTH_NEGATIVE_COLLAR_RESULT',json.dumps(result,allow_nan=False),flush=True)
        return result
    history=[initial];snapshots=[y.reshape(n,14).copy()];ells=[0.]
    x=0.;reason="complete_prescribed_negative_collar"
    for stop in np.linspace(0,profile.end,cfg["saved_meridian_intervals"]+1)[1:]:
        sol=solve_ivp(rhs,(x,float(stop)),y,method="DOP853",rtol=cfg["relative_tolerance"],
            atol=cfg["absolute_tolerance"],max_step=cfg["maximum_meridian_step"],
            events=(excess,nonchar,point_limit),dense_output=True)
        if not sol.success:reason="numerical_integrator_failure: "+sol.message
        x=float(sol.t[-1]);y=sol.y[:,-1]
        record,W=physical_price(x,y);history.append(record);ells.append(x);snapshots.append(y.reshape(n,14).copy())
        path=out/("actual-new-arclength-smooth-negative-collar-%s.npz"%n)
        np.savez_compressed(path,meridian_arclength=np.asarray(ells),material_angle=th,
            complete_periodic_frame_states=np.asarray(snapshots),actual_last_position_six=W,
            exact_curve_definition_json=np.asarray(json.dumps(curve.p,sort_keys=True)),
            exact_negative_metric_definition_json=np.asarray(json.dumps(cfg,sort_keys=True)),
            initial_exact_curve_first_two_jets=np.stack((G,T,TT),axis=1))
        if sol.status==1:
            reason="finite_focal_event" if len(sol.t_events[0]) else "noncharacteristic_failure" if len(sol.t_events[1]) else "finite_position_budget_event"
            break
        if not sol.success:break
        if time.perf_counter()-start>cfg["seconds_per_new_resolution"]:
            reason="retained_real_frontier_before_new_resolution_budget";break
    result=dict(angular_resolution=n,status=reason,initial=initial,final=history[-1],
        full_target_negative_length=profile.end,reached_length=x,
        PDE_angular_derivative_uses_two_thirds_modes=False,
        PDE_and_physical_jets_use_the_same_full_angular_differentiation_operator=True,
        physical_position_jets_repriced_with_all_saved_Fourier_modes=True,
        curve_is_the_new_arclength_smooth_input_not_the_prior_normal_angle_curve=True,
        saved_complete_angular_circles=len(ells),actual_frontier_member=path.name,
        actual_frontier_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        no_continuous_Gauss_Codazzi_isometry_or_closed_reach_claimed=True,
        fixed_new_curve_and_metric_definition_used_at_all_resolutions=True,
        wall_seconds=time.perf_counter()-start)
    (out/("actual-new-arclength-smooth-negative-collar-%s-history.json"%n)).write_text(json.dumps(history,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_NEW_ARCLENGTH_SMOOTH_NEGATIVE_COLLAR_RESULT",json.dumps(result,allow_nan=False),flush=True)
    return result

def main():
    curve_path,config_path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    p=json.loads(curve_path.read_text());cfg=json.loads(config_path.read_text());curve=NewCircularSeatWaist(p)
    analytic=analytic_weak_domain_report(curve,cfg)
    print("ACTUAL_NEW_ARCLENGTH_SMOOTH_WEAK_CHARACTERISTIC_DESIGN",json.dumps(analytic,allow_nan=False),flush=True)
    results=[]
    for n in cfg["new_angular_resolutions"]:
        results.append(continuation(curve,cfg,n,out))
        (out/"actual-new-controlled-negative-collar-summary.json").write_text(json.dumps(
            dict(weak_local_analytic_design=analytic,resolutions=results),indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()
