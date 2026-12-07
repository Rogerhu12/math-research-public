"""Register new combined aspect, height and fourth/sixth harmonic cap solutions."""
import importlib.util,json,sys
from pathlib import Path
import numpy as np
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);data=Path(sys.argv[3])
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path);obj=importlib.util.module_from_spec(spec)
    sys.modules[name]=obj;spec.loader.exec_module(obj)
    return obj
base=module("released_spindle_caps",cfg["base_kernel"]);lib=module("released_darboux_caps",cfg["four_parameter_kernel"])
rad=module("hard_locked_radial",cfg["density"])
def geometry(W,N0):
    a,b=W[:,1],W[:,2];nn=np.cross(a,b);nn/=np.linalg.norm(nn,axis=1)[:,None]
    nn*=np.sign(np.einsum("ni,ni->n",nn,N0))[:,None]
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
    B=np.einsum("nki,ni->nk",W[:,3:],nn)[:,[0,1,1,2]].reshape(-1,2,2)
    k=np.linalg.eigvalsh(L@B@L.swapaxes(1,2));x=W[:,0];c=x-.944*nn
    p=np.zeros_like(c);p[:,1]=np.clip(c[:,1],-3.16,3.16)
    return np.array([abs(k).max(),2*np.linalg.norm(x,axis=1).max(),2*np.linalg.norm(c,axis=1).max()+1.888,-np.einsum("ni,ni->n",c-p,nn).min()])


def metric(F,Hinv):
    A=F[:,1:3];G=A@A.swapaxes(1,2)
    lam=np.linalg.eigvalsh(Hinv@G@Hinv.swapaxes(1,2));return np.log(lam)
capfile=next(data.rglob("original-planar-spindle-cap-coordinates-and-true-cutoff-two-jets.npz"))
world=np.load(next(data.rglob("complete-height-matched-closed-racetrack-hard-saddles-and-positive-spindle-caps.npz")))
atlas=np.load(next(data.rglob("smooth-ambient-physical-harmonic-sphere-map-with-hard-two-jets.npz")))
cache=np.load(capfile);obj=lib.ReleasedDarbouxSpindleCaps(cache,order=cfg["order"],ray_nodes=17)
ids=obj.active;rest=np.ones(obj.stations,dtype=bool);rest[ids]=False
whole=np.concatenate([world["world_six_global_rows"].reshape(-1,6,3),world["pole_six"]])
norm=np.vstack([world["world_normal"].reshape(-1,3),[0,-1,0],[0,1,0]])
Q=np.concatenate([atlas["Q_six_global_rows"].reshape(-1,6,3),atlas["Q_pole_six"]])
den=rad.HardLockedRadialDensity(18.881051973846255,atlas)
hz=den.evaluate(Q[:,0,1],np.zeros(den.count))[0]
A=Q[:,1:3];H=np.exp(hz[:,None,None])*(A@A.swapaxes(1,2));Hi=np.linalg.inv(np.linalg.cholesky(H))
fixed_geom=geometry(whole[rest],norm[rest]);cost0=metric(whole,Hi)
costfixed=np.max(abs(cost0[rest]));baseactive=cost0[ids]
hard=cache["true_polar_material_radius"]<=.64+1e-12
weights=np.linspace(0,len(ids)-1,431).astype(int);tests=ids[weights]
direction=np.array([.13,-.033,.00063,-.00024])
names=["aspect","relative_height","fourth_mode_height","sixth_mode_height"]
results=[]
for n,p in enumerate(cfg["parameters"]):
    p=np.asarray(p);vals=obj.evaluate(*p,stations=ids);rep=dict(obj.last_report)
    F=whole[ids]+vals[0];cost=metric(F,Hi[ids]);gg=np.maximum(fixed_geom,geometry(F,norm[ids]))
    jac=sum(a*v[weights] for a,v in zip(direction,vals[1:]))
    row=[]
    for step in cfg["finite_difference_steps"]:
        plus=obj.evaluate(*(p+step*direction),stations=tests)[0]
        minus=obj.evaluate(*(p-step*direction),stations=tests)[0]
        error=np.max(np.linalg.norm((plus-minus)/(2*step)-jac,axis=-1),axis=0)
        row.append(dict(step=step,max_six_difference=error.tolist()))
    mx=float(np.max(abs(cost)));arg=int(ids[np.max(abs(cost),axis=1).argmax()])
    F0=whole[ids];G0=F0[hard,1:3]@F0[hard,1:3].swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G0))
    Gh=F[hard,1:3]@F[hard,1:3].swapaxes(1,2)
    hGram=np.linalg.eigvalsh(L@Gh@L.swapaxes(1,2))
    gain=float(np.linalg.norm(cost[~hard])/np.linalg.norm(baseactive[~hard]))
    full=dict(parameters=p.tolist(),independent_scalar=rep,whole_geometry=gg.tolist(),
        registered_mixed_parameter_FD=row,maximum_hard_relative_metric_error=float(abs(hGram-1).max()),
        global_peak_with_reference_Q=max(costfixed,mx),global_peak_before=float(np.max(abs(cost0))),
        peak_on_unaffected_material=costfixed,joined_cap_and_taper_peak_before=float(abs(baseactive).max()),
        joined_cap_and_taper_peak_after=mx,peak_material_station_within_active_region=arg,
        changed_soft_RMS_ratio_to_reference=gain,actual_world_displacement=float(np.max(np.linalg.norm(vals[0][:,0],axis=1))))
    results.append(full)
    np.savez_compressed(out/f"whole-compound-spindle-Darboux-cap-response-{n}.npz",material_station_ids=ids,
        parameters=p,delta_W=vals[0],dW_daspect=vals[1],dW_dheight=vals[2],dW_dmode4=vals[3],
        dW_dmode6=vals[4],complete_cap_and_taper_log_metric=cost,reference_active_log_metric=baseactive)
    (out/"complete-registered-Darboux-cap-Jacobian-and-global-price.json").write_text(json.dumps(results,indent=2)+"\n")
    print("registered four physical cap parameters",json.dumps(full),flush=True)
    assert full["maximum_hard_relative_metric_error"]<1e-11
    assert max(row[-1]["max_six_difference"])<3e-7
