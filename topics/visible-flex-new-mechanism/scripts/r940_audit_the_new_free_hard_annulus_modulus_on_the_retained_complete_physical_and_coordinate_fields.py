"""Audit only the new free conformal modulus on the retained actual whole fields."""
from pathlib import Path
import json,sys,time,gc
import numpy as np
import joint_carrier_solve as S
from reference_build import named
from hard_locked_radial import HardLockedRadialDensity
from joint_log_metric import JointRotationalMetric
from free_hard_modulus import FreeModulusHardLockedRadial,AxialModulusMap,JointFreeModulusMetric
from joint_rotational_metric import sphere_six

def main(cfg,root,out):
    began=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    data=np.load(named(root,cfg["physical_member"]));atlas=np.load(named(root,cfg["atlas_member"]))
    F=np.asarray(data["physical_six_normalized"]);L=np.asarray(data["source_chart_transform"])
    raw=np.r_[np.asarray(atlas["Q_six_global_rows"]).reshape(-1,6,3),np.asarray(atlas["Q_pole_six"])]
    Y=S.transform_six(raw,L);weights=np.asarray(data["full_material_area_weights"])
    radial=FreeModulusHardLockedRadial(float(data["period"]),atlas)
    older=HardLockedRadialDensity(float(data["period"]),atlas)
    sm=np.r_[np.asarray(data["soft_mask_six_global_rows"]).reshape(-1,6,1),np.asarray(data["soft_mask_pole_six"])]
    hard=np.all(sm==0,axis=(1,2));faces=np.asarray(data["F"],int)
    original=JointRotationalMetric(F,Y,older,np.zeros(older.count),weights)
    a=np.zeros(radial.count);fresh=JointFreeModulusMetric(F,Y,radial,a,weights)
    restoration=float(abs(fresh.common.R-original.common.R).max())
    if restoration>2e-10:raise ArithmeticError(("The free modulus did not restore its actual parent",restoration))
    orientation=float(np.sign(np.median(np.einsum("ni,ni->n",fresh.Q[:,0],np.cross(fresh.Q[:,1],fresh.Q[:,2])))))
    del original,fresh;gc.collect()
    full=[]
    for alpha in cfg["actual_modulus_values"]:
        a=np.zeros(radial.count);a[-1]=alpha
        state=JointFreeModulusMetric(F,Y,radial,a,weights)
        area=orientation*np.einsum("ni,ni->n",state.Q[:,0],np.cross(state.Q[:,1],state.Q[:,2]))
        signed=orientation*S.sphere_area(state.Q[:,0],faces)
        hard_error=float(abs(state.common.ce[hard]-1).max())
        rec=dict(alpha=alpha,actual_modulus_c=radial.reference_c*np.exp(alpha),
                 hard_relative_Gram_error=hard_error,
                 minimum_actual_Q_jacobian=float(area.min()),nonpositive_Q_faces=int((signed<=0).sum()),
                 degree=float(signed.sum()/(4*np.pi)),complete_metric=state.common.diagnostics())
        if hard_error>3e-9 or area.min()<=0 or (signed<=0).any() or abs(rec["degree"]-1)>1e-8:
            raise ArithmeticError(("A true hard metric or whole coordinate field failed",rec))
        full.append(rec);S.emit("ACTUAL_FREE_HARD_MODULUS_WHOLE_FIELD",rec)
        del state;gc.collect()
    rng=np.random.default_rng(202612071827)
    ids=np.unique(np.r_[rng.choice(len(F)-2,191,replace=False),len(F)-2,len(F)-1])
    X=F[ids];Z=Y[ids];w=weights[ids]
    a=.02*rng.normal(size=radial.count);a[-1]=.11
    state=JointFreeModulusMetric(X,Z,radial,a,w)
    dF=.003*rng.normal(size=X.shape);dY=.002*rng.normal(size=Z.shape);da=.01*rng.normal(size=a.shape)
    load=rng.normal(size=state.residual().shape)
    j=state.jvp(dF,dY,da);lf,ly,lc=state.vjp(load)
    left=float(np.sum(load*j));right=float(np.sum(lf*dF)+np.sum(ly*dY)+lc@da)
    adj=abs(left-right)/max(1.,abs(left),abs(right));fd=[]
    for h in (2e-5,5e-6,1e-6):
        plus=JointFreeModulusMetric(X+h*dF,Z+h*dY,radial,a+h*da,w).residual()
        minus=JointFreeModulusMetric(X-h*dF,Z-h*dY,radial,a-h*da,w).residual()
        fd.append(dict(step=h,relative_error=float(np.linalg.norm((plus-minus)/(2*h)-j)/max(np.linalg.norm(j),1e-30))))
    if adj>2e-9 or min(q["relative_error"] for q in fd)>2e-5:
        raise ArithmeticError(("The complete new physical/Q/radial/modulus chain failed",adj,fd))
    # Independently evaluate positions on actual local second-order source
    # expansions; their centered spatial differences recover the true map jets.
    def position(u,v):
        W=Z[:,0]+u*Z[:,1]+v*Z[:,2]+.5*u*u*Z[:,3]+u*v*Z[:,4]+.5*v*v*Z[:,5]
        jet=np.zeros_like(Z);jet[:,0]=W
        q=sphere_six(jet)[0]
        return AxialModulusMap(q,a[-1],radial.eta0,radial.reference_eta1).Q[:,0]
    six=[]
    for h in (3e-4,1e-4,3e-5):
        zero=position(0.,0.);px=position(h,0.);mx=position(-h,0.);py=position(0.,h);my=position(0.,-h)
        first=np.stack([(px-mx)/(2*h),(py-my)/(2*h)],axis=1)
        mixed=(position(h,h)-position(h,-h)-position(-h,h)+position(-h,-h))/(4*h*h)
        second=np.stack([(px-2*zero+mx)/(h*h),mixed,(py-2*zero+my)/(h*h)],axis=1)
        six.append(dict(step=h,first_relative_error=float(np.linalg.norm(first-state.Q[:,1:3])/max(np.linalg.norm(state.Q[:,1:3]),1e-30)),
                        second_relative_error=float(np.linalg.norm(second-state.Q[:,3:6])/max(np.linalg.norm(state.Q[:,3:6]),1e-30))))
    if min(v["first_relative_error"] for v in six)>3e-6 or min(v["second_relative_error"] for v in six)>2e-4:
        raise ArithmeticError(("The actual coordinate spatial six-jets failed",six))
    result=dict(seconds=time.perf_counter()-began,vertices=len(F),faces=len(faces),hard_stations=int(hard.sum()),
                exact_parent_restore_log_matrix_error=restoration,whole_fields=full,
                complete_chain_adjoint_error=adj,complete_chain_centered_derivatives=fd,
                independent_spatial_coordinate_derivatives=six,
                all_prior_physical_and_harmonic_steps_repeated=0,completion_claimed=False)
    S.save(out/"summary.json",result);S.emit("ACTUAL_FREE_HARD_MODULUS_AUDIT_RESULT",result)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
