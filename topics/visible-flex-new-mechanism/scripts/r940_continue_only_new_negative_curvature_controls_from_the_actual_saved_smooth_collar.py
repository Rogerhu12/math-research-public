"""Continue only new negative-curvature controls from a saved actual smooth collar.

Restore the already computed 4096-angle prefix, retain all old physical state
components exactly, and integrate only the new tail. Full position jets are
priced independently of the nominal frame. A finite tail is not a full cap.
"""
import hashlib,json,math,os,sys,time,urllib.request,zipfile
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import betainc
from new_circular_seat_waist import NewCircularSeatWaist
from previous_smooth_collar import NegativeProfile

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def restore(cfg,out):
    root=Path("retained-new-smooth-collar");root.mkdir(exist_ok=True)
    archive=root/"source.zip";a=cfg["actual_source_artifact"]
    if not archive.exists():
        req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(a["id"])+"/zip",
            headers={"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
        # The artifact redirects to its signed blob URL; API authentication
        # belongs only to the original GitHub request, never to that redirect.
        req.add_unredirected_header("Authorization","Bearer "+os.environ["GH_TOKEN"])
        for attempt in range(6):
            try:
                with urllib.request.urlopen(req,timeout=180) as r,archive.open("wb") as f:
                    while True:
                        block=r.read(1024*1024)
                        if not block:break
                        f.write(block)
                break
            except Exception:
                archive.unlink(missing_ok=True)
                if attempt==5:raise
                time.sleep(min(60,3*(2**attempt)))
    if sha(archive)!=a["archive_sha256"]:raise ArithmeticError("The actual upstream artifact hash changed")
    paths={}
    with zipfile.ZipFile(archive) as z:
        for key,member in a["members"].items():
            names=[n for n in z.namelist() if Path(n).name==member["name"]]
            if len(names)!=1:raise ArithmeticError(("Actual retained member is ambiguous",key,names))
            path=root/member["name"];path.write_bytes(z.read(names[0]))
            if "sha256" in member and sha(path)!=member["sha256"]:raise ArithmeticError(("Actual retained member hash changed",key))
            paths[key]=path
    history=json.loads(paths["history"].read_text());bank=np.load(paths["world"],allow_pickle=False)
    ells=bank["meridian_arclength"];states=bank["complete_periodic_frame_states"]
    if len(history)!=len(ells) or len(states)!=len(ells):raise ArithmeticError("Actual state and history lengths disagree")
    safe=[]
    for i,h in enumerate(history):
        if abs(float(ells[i])-h["ell"])>1e-13:raise ArithmeticError("Actual state and history positions disagree")
        if any(not np.isfinite(v) for v in h.values() if isinstance(v,(float,int))):raise ArithmeticError("Nonfinite history is invalid")
        if h["ell"]>cfg["maximum_retained_start"]:continue
        if h["actual_position_jet_focal_ratio"]>cfg["maximum_seed_focal"]:continue
        if h["actual_position_jet_relative_Gram_error"]>cfg["maximum_seed_Gram"]:continue
        if h["angular_normal_compatibility_error"]>cfg["maximum_seed_normal_compatibility"]:continue
        if h["full_angular_position_compatibility_error"]>2e-6:continue
        safe.append(i)
    if not safe:raise ArithmeticError("No saved full angular circle passed the stated seed gates")
    i=safe[-1]
    seed=dict(ell=float(ells[i]),state=states[i].copy(),theta=bank["material_angle"].copy(),index=i,
        source_state_sha256=a["members"]["world"]["sha256"],actual_price=history[i])
    receipt={k:v for k,v in seed.items() if k not in ("state","theta")}
    (out/"actual-retained-prefix-selection.json").write_text(json.dumps(receipt,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_NEW_NEGATIVE_TAIL_RETAINED_PREFIX",json.dumps(receipt,allow_nan=False),flush=True)
    return seed

class TailProfile:
    def __init__(self,curve,oldcfg,cfg,seed,spec):
        self.start=seed["ell"];self.end=cfg["new_tail_end"];self.spec=spec;self.tag=spec["tag"]
        self.R=curve.R;self.rw=curve.rw
        self.base=NegativeProfile(curve,{**oldcfg,"negative_collar_length":str(F(str(self.end)))})
        self.ramp=float(F(spec["ramp_length"]));self.target=float(F(spec["target_negative_K"]))
        C,V,_=self.base(self.start)
        sol=solve_ivp(lambda x,y:[y[1],-self.K(x)*y[0]],(self.start,self.end),[C,V],
            rtol=2e-13,atol=1e-14,max_step=self.ramp/24,method="DOP853",dense_output=True)
        if not sol.success:raise ArithmeticError(sol.message)
        self.primitive=sol.sol
    def K(self,x):
        u=np.clip((x-self.start)/self.ramp,0,1);S=float(betainc(5,5,u))
        return (1-S)*self.base(x)[2]+S*self.target
    def __call__(self,x):
        C,V=self.primitive(x)
        return float(C),float(V),self.K(x)

def continue_tail(curve,cfg,n,out,seed,profile):
    start=time.perf_counter()
    th=np.asarray(seed["theta"]);G,T,TT=curve(curve.R*th)
    y=np.asarray(seed["state"]).copy().ravel()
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
    initial,_=physical_price(profile.start,y)
    if initial['full_angular_position_compatibility_error']>2e-6 or initial['angular_normal_compatibility_error']>2e-5:
        result=dict(angular_resolution=n,status='initial_full_jet_resolution_not_sufficient',initial=initial,no_continuation_started=True)
        print('ACTUAL_NEW_NEGATIVE_TAIL_CONTROL_RESULT',json.dumps(result,allow_nan=False),flush=True)
        return result
    history=[initial];snapshots=[y.reshape(n,14).copy()];ells=[profile.start]
    x=profile.start;reason="complete_new_negative_control_tail"
    for stop in np.linspace(profile.start,profile.end,cfg["saved_meridian_intervals"]+1)[1:]:
        sol=solve_ivp(rhs,(x,float(stop)),y,method="DOP853",rtol=cfg["relative_tolerance"],
            atol=cfg["absolute_tolerance"],max_step=cfg["maximum_meridian_step"],
            events=(excess,nonchar,point_limit),dense_output=True)
        if not sol.success:reason="numerical_integrator_failure: "+sol.message
        x=float(sol.t[-1]);y=sol.y[:,-1]
        record,W=physical_price(x,y);history.append(record);ells.append(x);snapshots.append(y.reshape(n,14).copy())
        path=out/("actual-new-controlled-tail-"+profile.tag+".npz")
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
    result=dict(control=profile.spec,tag=profile.tag,angular_resolution=n,status=reason,initial=initial,final=history[-1],
        retained_actual_prefix_ends_at=profile.start,old_PDE_prefix_was_not_replayed=True,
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
    (out/("actual-new-controlled-tail-"+profile.tag+"-history.json")).write_text(json.dumps(history,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_NEW_NEGATIVE_TAIL_CONTROL_RESULT",json.dumps(result,allow_nan=False),flush=True)
    return result

def main():
    parameter,oldconfig,config,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    p=json.loads(parameter.read_text());oldcfg=json.loads(oldconfig.read_text());cfg=json.loads(config.read_text())
    curve=NewCircularSeatWaist(p);seed=restore(cfg,out);n=len(seed["theta"]);results=[]
    if n!=4096:raise ArithmeticError("This continuation must retain the actual 4096-angle state")
    for spec in cfg["new_negative_controls"]:
        profile=TailProfile(curve,oldcfg,cfg,seed,spec)
        results.append(continue_tail(curve,cfg,n,out,seed,profile))
        (out/"actual-new-negative-tail-controls-summary.json").write_text(json.dumps(
            dict(actual_upstream_state=seed["source_state_sha256"],retained_prefix_ell=seed["ell"],new_controls=results),
            indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()
