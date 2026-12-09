"""Find and independently price a globally curvature-limited radial target on the actual re-clocked cap."""
from pathlib import Path
import json,time
import numpy as np
from scipy.interpolate import BPoly
import r940_apply_the_two_positive_material_clocks_to_the_actual_combined_cap_and_price_its_full_radial_metric_and_world_two_jets as registered
import r940_bound_the_entire_gaussian_curvature_of_a_free_radial_cap_metric_in_true_meridian_length_and_price_its_physical_schur_windows as metric

OUT="whole-curvature-limited-free-radial-target-on-the-positive-material-clock-cap"


def sample(p,points,clock,rad,nu):
    u=np.tile(2*np.pi*np.arange(nu)/nu,len(rad));w=np.repeat(rad,nu)
    values=[];error=0.
    for j in range(0,len(w),80):
        si=slice(j,j+80);s=clock.inverse_r(w[si],u[si])
        jets=registered.field(points,p.x,s,u[si])
        out,ss,_,_=clock.transformed_six(jets,s,u[si])
        error=max(error,float(abs(ss-w[si]).max()))
        D=out[:,1:3].copy();D[:,1]/=(p.total-w[si])[:,None]
        values.append(D@np.swapaxes(D,-1,-2))
    if error>5e-12:raise ArithmeticError(("material inverse",error))
    return w,np.concatenate(values),error


def price(rad,g,radius,coef):
    a=radius.speed.speed(rad);c=radius.evaluate(rad,coef)/(radius.total-rad)
    v=1/np.stack((a,c),axis=1)
    eig=np.log(np.linalg.eigvalsh(v[:,:,None]*g*v[:,None,:]))
    j,k=np.unravel_index(np.argmax(abs(eig)),eig.shape)
    return dict(peak=float(abs(eig[j,k])),rms=float(np.sqrt(np.mean(eig**2))),sigma=float(rad[j]),side=int(k))


def previous_tensor(s,BP,S):
    H=BP(s);sc=np.exp(-H)
    h1=BP(s,nu=1);h2=BP(s,nu=2);t=S-s
    K=-sc[:,0]**2*(h2[:,1]+h1[:,1]**2-2*h1[:,1]/t-h1[:,0]*(h1[:,1]-1/t))
    return K


def main():
    started=time.perf_counter()
    p,par=registered.restore()
    points=registered.shapes.between.Points(p.d)
    [f]=list(Path("material-clock").rglob(registered.OUT+".npz"))
    with np.load(f) as q:
        base=registered.clocks.Basis(*q["radial_range"],*q["basis_shape"].astype(int))
        clock=registered.clocks.PositiveClocks(base,q["radial_speed_coefficients"],q["angular_speed_coefficients"])
        original=BPoly(q["target_bernstein"],q["target_knots"])
    test_s=np.linspace(0.,p.D,4113)
    kv=previous_tensor(test_s,original,p.total)
    front=[3.563707776334819,3.502386102505648/20*np.sin(.6*1.1),3.502386102505648/20*np.cos(.6*1.1)*.6]
    roots=np.unique(np.r_[np.linspace(0.,p.D,113),np.linspace(1.55,1.81,12),p.total-p.ri*.57])
    rad,g,err=sample(p,points,clock,roots,64)
    report=dict(complete=False,old_target_sample_K=[float(kv.min()),float(kv.max())],working_sites=len(rad),
                actual_material_inverse_error=err,curvature_guard=.95,accepted_metrics=[])
    keep=[]
    for n,factor in ((12,1.),(18,1.),(25,1.),(18,.96),(18,1.045),(25,1.075)):
        sp=metric.make_speed(original,p.D,p.flat,n,factor)
        cl=metric.CircleRadius(sp,p.total,front,27)
        lower=float(np.max(abs(np.log(g[:,0,0]/sp.speed(rad)**2))))
        sol=None;upper=max(1.,lower+.13)
        while upper<=5.5:
            sol=cl.solve(rad,g,upper)
            if sol is not None:break
            upper+=.25
        if sol is None:continue
        for _ in range(17):
            mid=(lower+upper)/2
            trial=cl.solve(rad,g,mid)
            if trial is None:lower=mid
            else:upper=mid;sol=trial
        proof=cl.interval_proof(sol);replay=price(rad,g,cl,sol)
        if replay["peak"]>upper+8e-6:raise ArithmeticError(("Schur replay",upper,replay))
        r=dict(speed_cells=n,speed_factor=factor,feasible_log_upper=upper,working_measured=replay,exact_curvature=proof)
        report["accepted_metrics"].append(r);keep.append((cl,sol,r))
    if not keep:
        report.update(complete=True,conclusion="no feasible clamped radius under the tested speeds and finite log limit")
        Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")));print("COMPLETE RADIUS TARGET RESULT",report,flush=True);return
    fine=np.unique(np.r_[np.linspace(0.,p.D,202),(np.linspace(0.,p.D,113)[:-1]+np.linspace(0.,p.D,113)[1:])/2,
                         p.total-p.ri*.37])
    rr,gg,ee=sample(p,points,clock,fine,128);best=None
    for cl,co,row in keep:
        held=price(rr,gg,cl,co);row["independent"]=held
        sc=held["peak"]+.1*held["rms"]
        if best is None or sc<best[0]:best=(sc,cl,co,row)
    _,cl,co,row=best
    report.update(complete=True,selected=row,independent_sites=len(rr),independent_material_inverse_error=ee,
        exact_target_definition="dyadic speed and interior radius ordinates; six endpoint ordinates recomputed by the rational clamped formulas",
        wall_seconds=time.perf_counter()-started)
    np.savez_compressed(OUT+".npz",speed_coefficients=cl.speed.coeff,radius_coefficients=co,radius_cells=cl.cells,
              hard_boundary=np.asarray(front),material_pole=p.total,flat_speed=p.flat,material_flat_start=p.D)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False))
    print("NEW INTRINSIC TARGETS ON THE ACTUAL RECLOCKED CAP",json.dumps(report,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
