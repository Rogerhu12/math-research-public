"""New short connector controls for the actual compact central mode lines.

These are genuine meridian profiles with w>0 and actual mode ODEs. Matching
pure powers is only an intermediate interface, not a flat physical tail.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from numpy.polynomial.legendre import legval

def profile_flow(c,row,side,L,n=65):
    sigma=-1. if side=="left" else 1.
    X=row["T"]*sigma
    r0=row["left_radius"] if side=="left" else row["right_radius"]
    q0=row["left_q"] if side=="left" else row["right_q"]
    k0=(X*X-1.4)/(q0*q0)
    physical=row["reference_geometry"]
    requested=row["selected_left_slope"]
    geo=min(physical,key=lambda z:abs(z["left_reference_slope"]-requested))
    lam=geo["lambda_scale"];a=math.sqrt(18/5)
    w0=lam*math.exp(-2*a*X)*q0*r0
    k2=row["mode_log_radial_slopes"]["two"][0 if side=="left" else 1]
    k3=row["mode_log_radial_slopes"]["three"][0 if side=="left" else 1]
    def kap(v):
        t=v/L
        taper=1-3*t*t+2*t*t*t
        return 1+(k0-1)*taper+16*t*t*(1-t)*(1-t)*legval(2*t-1,c)
    def ode(v,y):
        k=kap(v);r=r0*math.exp(sigma*v);w=math.exp(y[4])
        return [sigma*y[1],sigma*(4*k*y[0]-(k-1)*y[1]),
            sigma*y[3],sigma*(9*k*y[2]-(k-1)*y[3]),
            sigma*k,sigma*r*w]
    grid=np.linspace(0,L,n)
    z=solve_ivp(ode,(0,L),[1.,k2,1.,k3,math.log(w0),0.],method="DOP853",
        rtol=2e-9,atol=1e-11,t_eval=grid,max_step=L/12)
    if not z.success or not np.all(np.isfinite(z.y)):raise ArithmeticError("Actual connector ODE failed")
    f2,p2,f3,p3,lw,height=z.y;r=r0*np.exp(sigma*grid);w=np.exp(lw)
    k=np.array([kap(t) for t in grid])
    mer=k*w/(r*(1+w*w)**1.5);circ=w/(r*np.sqrt(1+w*w))
    target=1. if side=="left" else -1.
    end=np.array([(p2[-1]-target*2*f2[-1])/math.hypot(p2[-1],2*f2[-1]),
                  (p3[-1]-target*3*f3[-1])/math.hypot(p3[-1],3*f3[-1])])
    # The prescribed outer-radius allowance already enlarges the reference gauge.
    required=.2*math.exp(row["outer_log_radius_allowance"])
    focal=required*np.maximum(np.abs(mer),np.abs(circ))
    return dict(end=end,grid=grid,r=r,w=w,height=height,kappa=k,focal=focal,
        modes=np.array([f2,p2,f3,p3]),required_radius=required,
        initial_kappa=k0,initial_slope=w0,reference_core_height=geo["reference_height"])

def objective(c,row,side,L,penalty):
    p=profile_flow(c,row,side,L)
    floor=0.98
    geom=np.maximum(p["focal"]-floor,0)
    hlim=1.20 if side=="left" else .20
    # Every penalty uses the actual profile, not an independent frame field.
    h=max(abs(p["height"][-1])-hlim,0.)
    return np.r_[100*p["end"],penalty*geom,penalty*h,.00005*np.asarray(c)]

def serial(p,c,row,side,L,seed,nfev):
    k=0 if side=="left" else 1
    target=(2.,3.) if side=="left" else (-2.,-3.)
    modes=p["modes"]
    slopes=[float(modes[1,-1]/modes[0,-1]) if abs(modes[0,-1])>1e-250 else None,
            float(modes[3,-1]/modes[2,-1]) if abs(modes[2,-1])>1e-250 else None]
    return dict(T=row["T"],fraction=row["right_q_fraction"],left_slope=row["selected_left_slope"],
        side=side,log_radius_length=L,seed=seed,evaluations=nfev,coefficients=np.asarray(c).tolist(),
        normalized_mode_line_errors=p["end"].tolist(),target_slopes=target,actual_end_slopes=slopes,
        true_radius_ends=[float(p["r"][0]),float(p["r"][-1])],
        true_slope_ends=[float(p["w"][0]),float(p["w"][-1])],
        actual_height_change=float(p["height"][-1]),max_actual_slope=float(max(p["w"])),
        sampled_focal_product=float(max(p["focal"])),required_radius=p["required_radius"],
        initial_kappa=float(p["initial_kappa"]),end_kappa=float(p["kappa"][-1]),
        mode_values_at_power_interface=[float(modes[0,-1]),float(modes[2,-1])],
        endpoint_line_tolerance_passed=bool(max(abs(p["end"]))<2e-6),
        finite_sampled_focal_tolerance_passed=bool(max(p["focal"])<1),
        initial_position_is_C2_but_higher_jet_matching_is_not_claimed=True,
        no_actual_flat_tail_or_closed_body_geometry_claimed=True)

def main():
    config,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);cfg=json.loads(config.read_text())
    start=time.perf_counter();results=[];saved={}
    for index,row in enumerate(cfg["actual_new_core_inputs"]):
        for side in ["left","right"]:
            lengths=cfg["left_log_lengths"] if side=="left" else cfg["right_log_lengths"]
            for L in lengths:
                best=None
                for seed,c0 in enumerate(cfg["control_seeds"]):
                    fit=least_squares(objective,np.array(c0,dtype=float),args=(row,side,L,8.),
                        bounds=(-120.,120.),max_nfev=cfg["max_evaluations"],diff_step=2e-5,
                        ftol=2e-8,xtol=2e-8,gtol=2e-8)
                    p=profile_flow(fit.x,row,side,L,257)
                    rec=serial(p,fit.x,row,side,L,seed,fit.nfev)
                    score=100*max(abs(p["end"]))+max(max(p["focal"])-.98,0)*8+max(abs(p["height"][-1])-(1.2 if side=="left" else .2),0)*8
                    if best is None or score<best[0]:
                        best=(score,rec,p)
                    if rec["endpoint_line_tolerance_passed"] and max(p["focal"])<.98:break
                score,rec,p=best;results.append(rec)
                key=f"input{index}-{side}-{str(L).replace('.','p')}"
                saved[key+"-parameter"]=p["grid"];saved[key+"-r"]=p["r"];saved[key+"-w"]=p["w"]
                saved[key+"-height"]=p["height"];saved[key+"-kappa"]=p["kappa"];saved[key+"-modes"]=p["modes"]
                print("ACTUAL_NEW_COMPACT_CONNECTOR",json.dumps(rec,allow_nan=False),flush=True)
    np.savez_compressed(out/"actual-new-compact-connector-fields.npz",**saved)
    report=dict(status="actual_new_short_connector_profiles_evaluated",results=results,
        power_interfaces_do_not_complete_the_actual_flat_tails=True,
        no_common_nonlinear_closed_family_macro_or_full_reach_claimed=True,
        config_sha256=hashlib.sha256(config.read_bytes()).hexdigest(),wall_seconds=time.perf_counter()-start)
    path=out/"actual-new-compact-connectors.json";path.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_NEW_COMPACT_CONNECTOR_SUMMARY",json.dumps(dict(
        count=len(results),output_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        fields_sha256=hashlib.sha256((out/"actual-new-compact-connector-fields.npz").read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"],
        matched=sum(r["endpoint_line_tolerance_passed"] for r in results),
        matched_and_sampled_focal=sum(r["endpoint_line_tolerance_passed"] and r["finite_sampled_focal_tolerance_passed"] for r in results)),allow_nan=False),flush=True)
if __name__=="__main__":main()
