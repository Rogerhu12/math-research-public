"""Refine only the unresolved spatial differences from native run 47892026718."""
from pathlib import Path
import json,sys,time
import numpy as np
import joint_carrier_solve as S
from reference_build import named
from joint_rotational_metric import sphere_six
from free_hard_modulus import AxialModulusMap

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["physical_member"]));atlas=np.load(named(root,cfg["atlas_member"]))
    L=np.asarray(data["source_chart_transform"])
    raw=np.r_[np.asarray(atlas["Q_six_global_rows"]).reshape(-1,6,3),np.asarray(atlas["Q_pole_six"])]
    rng=np.random.default_rng(202612071827)
    ids=np.unique(np.r_[rng.choice(len(raw)-2,191,replace=False),len(raw)-2,len(raw)-1])
    Z=S.transform_six(raw[ids],L[ids]);eta0,eta1=np.asarray(atlas["radial_log_density_eta_boundaries"])
    expected=AxialModulusMap(sphere_six(Z)[0],.11,eta0,eta1).Q
    def position(u,v):
        W=Z[:,0]+u*Z[:,1]+v*Z[:,2]+.5*u*u*Z[:,3]+u*v*Z[:,4]+.5*v*v*Z[:,5]
        jet=np.zeros_like(Z);jet[:,0]=W
        return AxialModulusMap(sphere_six(jet)[0],.11,eta0,eta1).Q[:,0]
    checks=[]
    for h in cfg["new_spatial_steps"]:
        zero=position(0.,0.);px=position(h,0.);mx=position(-h,0.);py=position(0.,h);my=position(0.,-h)
        first=np.stack([(px-mx)/(2*h),(py-my)/(2*h)],axis=1)
        mixed=(position(h,h)-position(h,-h)-position(-h,h)+position(-h,-h))/(4*h*h)
        second=np.stack([(px-2*zero+mx)/(h*h),mixed,(py-2*zero+my)/(h*h)],axis=1)
        checks.append(dict(step=h,first_relative_error=float(np.linalg.norm(first-expected[:,1:3])/np.linalg.norm(expected[:,1:3])),
                           second_relative_error=float(np.linalg.norm(second-expected[:,3:6])/np.linalg.norm(expected[:,3:6]))))
    result=dict(seconds=time.perf_counter()-began,actual_same_material_stations=len(ids),
                includes_both_actual_regular_poles=True,modulus_increment=.11,
                new_spatial_difference_steps=checks,original_native_run=47892026718,
                full_fields_repeated=0,parameter_chain_audits_repeated=0,
                source_kernel_changed=False,spatial_gates_changed=False,
                completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_FREE_MODULUS_SPATIAL_REFINEMENT",result)
    if min(x["first_relative_error"] for x in checks)>3e-6 or min(x["second_relative_error"] for x in checks)>2e-4:
        raise ArithmeticError(("The same actual spatial gate is still unresolved",checks))

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
