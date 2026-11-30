"""Test true metric-transport angular velocities on each ring of a saved nonlinear shoulder."""
import argparse
import json
from pathlib import Path

import numpy as np
import broad_protected as broad
from broad_transport import read
from frozen_physical_gap import more_modes
from metric_ring_projection import RingProjection
from plateau_profile import PlateauTurns
from solve import model,setup,write
import turn_profile


def geometry(source,seed):
    r,x,y,p,sc,knots,poly=read(seed);m=r["modes"]
    broad.GROWTH=r["support_gap_lambda_derivative"];broad.TRANSITION=r.get("broad_outer_transition",.65)
    broad.HALFWIDTH=r["material_halfwidth"];broad.K=r["target_curvature"]
    if "complement_core_anchor" in r:
        from broad_complement_basis import install
        install(r["complement_core_anchor"])
    class Act(PlateauTurns):intermediate_angle=r["intermediate_cone_angle"]
    turn_profile.Turns=Act;_,cls=setup(source);port,_=more_modes(m)
    obj=model(cls,port,r["requested_q"],m,r["fixed"],r["reference_peak"],r["turn_caps"])
    obj.pscale=sc.copy();obj._core_key=None
    broad.install(r["protection_homotopy"],r["true_inlet_lift"],r["turn_caps"],fixed_gap=r.get("frozen_core_gap"))(obj)
    obj.initial(p);return r,obj,obj.flow(p[0]),knots,poly


def test(a):
    a.out.mkdir(parents=True,exist_ok=True);r,obj,flow,knots,poly=geometry(a.source,a.seed)
    m=obj.M;N=384;P=RingProjection(flow,m,N);B,B1,B2=flow.basis(N)
    ss=np.unique(np.r_[np.linspace(0,flow.end,201),flow.actual_turns.breaks,knots,(knots[:-1]+knots[1:])/2])
    records=[];allco=[];physical=[]
    modes=np.arange(N//2+1)
    def errors(e):
        h=abs(np.fft.rfft(np.asarray(e,float),axis=0))/N;h[1:-1]*=2
        return np.r_[h.sum(axis=0),h[modes<=2*m].sum(axis=0),h[modes>2*m].sum(axis=0)]
    for k in range(0,len(ss),8):
        s=ss[k:k+8];Y=poly(s);f=flow.frame(s,obj.q*Y,B1,B2);geo=f["geo"];a0,ap,_=flow.profile(s)
        old=flow.project(f["V"]-geo["s1"],B).T
        for i,ss0 in enumerate(s):
            def real(z):
                z=np.asarray(z)
                if z.dtype.kind=="c" and np.max(abs(z.imag))>1e-12:raise ValueError("Nonreal physical ring")
                return np.asarray(z.real,float)
            g0={key:real(geo[key][i]) for key in ("v","rho","vp","rhop","s1","sp","theta")}
            f0={key:real(f[key][i]) for key in ("d","dd","Vnormal")}
            initial=np.r_[real(old[i]),float(np.mean(f["V"][i,:,2]))]
            sol,out=P.solve(g0,f0,float(a0[i]),float(ap[i]),initial)
            physical.append(np.r_[out["original_material_low_l1"],out["new_material_low_l1"],
                                  out["material_weak_derivative_difference"],
                                  abs(out["original"]).max(axis=0),abs(out["new"]).max(axis=0)])
            records.append(np.r_[out["condition"],out["projected"],out["raw_projected"],out["iterations"],
                                 out["correction"],errors(out["original"]),errors(out["new"])])
            allco.append(sol)
    v=np.array(records);ph=np.array(physical)
    if ph[:,6].max()>3e-8:raise ValueError("Independent derivative of the real material Fourier integral failed: "+str(ph[:,6].max()))
    def peaks(first):
        result={}
        for j,key in enumerate(("E","F","Gdot")):
            i=int(v[:,first+j].argmax());result[key]=dict(total=float(v[i,first+j]),s=float(ss[i]),
                represented=float(v[:,first+j+3].max()),unrepresented=float(v[:,first+j+6].max()))
        return result
    row=dict(seed=r["raw_sha256"],M=m,lambda_core=r["protection_homotopy"],N=N,radial_sites=len(ss),
        maximal_condition=float(v[:,0].max()),maximum_closed_projected=float(v[:,1].max()),
        maximum_original_projected=float(v[:,2].max()),newton_steps=int(v[:,3].max()),maximum_velocity_change=float(v[:,4].max()),
        old_computational_fft=peaks(5),new_computational_fft=peaks(14),
        physical_low_l1_before=ph[:,:3].max(axis=0).tolist(),physical_low_l1_after=ph[:,3:6].max(axis=0).tolist(),
        independent_material_derivative_max=float(ph[:,6].max()),physical_all_sup_before=ph[:,7:10].max(axis=0).tolist(),
        physical_all_sup_after=ph[:,10:13].max(axis=0).tolist(),scope="Local implicit velocity equations on the exact stored states; the global BVP has not been solved by this readback.")
    write(a.out/"metric-ring-velocity.json",row)
    np.savez_compressed(a.out/"metric-ring-fields.npz",s=ss,values=v,physical=ph,velocity=np.asarray(allco))
    print(json.dumps({"true_ring_metric":row}),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,required=True,type=Path)
    test(p.parse_args())
