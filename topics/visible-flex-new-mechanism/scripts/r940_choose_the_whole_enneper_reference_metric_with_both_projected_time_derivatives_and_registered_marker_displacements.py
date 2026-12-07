"""Variable initial shape on the broadened Enneper entropy reference at epsilon=1/10000."""
import json
import sys
from pathlib import Path
import numpy as np
from r940_design_a_complete_closed_reference_by_projecting_its_marker_velocity_before_moving_the_initial_shape import (
    ProjectedShape, physical_geometry, certify_trial_samples)
from r940_fit_the_reduced_first_and_second_isometry_equations_inside_the_actual_whole_reference_curvature_and_diameter_cone import (
    reduced,Geometry,Riesz)

RHO=.433
KMAX=1/RHO-.018
DMAX=4.326

def motion(data,times):
    q=float(data["enneper_q"])
    u=data["material_marker_angles"]
    def position(v):
        return np.stack((q*np.cos(v)-q**3*np.cos(3*v)/3,
            q*np.sin(v)+q**3*np.sin(3*v)/3,q*q*np.cos(2*v)),axis=-1)
    x0=position(u)
    result=[]
    for t in times:
        v=u+t
        p=data["marker_reference"][:,0]+(position(v)-x0)
        d=np.stack((-q*np.sin(v)+q**3*np.sin(3*v),q*np.cos(v)+q**3*np.cos(3*v),
            -2*q*q*np.sin(2*v)),axis=-1)
        a=np.stack((-q*np.cos(v)+3*q**3*np.cos(3*v),-q*np.sin(v)-3*q**3*np.sin(3*v),
            -4*q*q*np.cos(2*v)),axis=-1)
        result.append(np.stack((p,d,a)))
    return np.stack(result)


def main(src,dst):
    dst=Path(dst);dst.mkdir(parents=True,exist_ok=True)
    data=np.load(next(Path(src).rglob("actual-analytic-broadened-Enneper-whole-reference.npz")))
    model=ProjectedShape(data,RHO,marker_motion=motion)
    C=model.initial.copy()
    assert np.max(abs(C))==0, "the entire proven analytic initial level is preserved exactly"
    pre=Riesz(model)
    info,gradient,Vc,Ac=reduced(model,C)
    first=certify_trial_samples(model,C,Vc,Ac,data,dst,"wide-Enneper-original")
    print("WIDER_COMPLETE_STATE",json.dumps(first),flush=True)
    history=[];states=[first]
    rng=np.random.default_rng(9072132)
    for it in range(24):
        Y=model.W+model.all.eval(C)
        geo=Geometry(model,Y)
        J,slack=geo.make(k_limit=KMAX,d_limit=DMAX)
        if it in (0,5):
            z=model.space.variation(rng.normal(size=C.shape))
            z/=np.linalg.norm(z)
            hh=.00012
            slope=(reduced(model,C+hh*z)[0]["objective"]-reduced(model,C-hh*z)[0]["objective"])/(2*hh)
            exact=float(np.sum(gradient*z))
            if abs(slope-exact)>2.e-5:raise ArithmeticError(("physical reduced slope",it,exact,slope))
            print("WIDER_SLOPE",json.dumps(dict(iteration=it,exact=exact,measured=slope)),flush=True)
        feasible=[]
        for rad in (.035,.09):
            dc,dual=pre.direction(model,gradient,J,slack,rad)
            if np.sum(gradient*dc)>=0:continue
            dY=model.all.eval(dc)
            for a in (1.,.60,.30,.12,.04,.012,.004):
                g=physical_geometry(Y+a*dY,RHO)
                if (g["curvature"]>KMAX or g["inward_ball_diameter"]>DMAX
                        or g["opposite_margin"]< -2.e-9 or g["minimum_area"]<.77):continue
                values=reduced(model,C+a*dc)
                if values[0]["objective"]>=info["objective"]:continue
                feasible.append((values[0]["objective"],C+a*dc,values,dict(it=it,scale=a,
                         max_move=float(a*np.linalg.norm(dY[:,0],axis=1).max()),dual=dual,
                         rows=len(J),geometry=g,fit=values[0])))
                break
        if not feasible:
            history.append(dict(it=it,no_feasible_descent=True))
            break
        _,C,values,item=min(feasible,key=lambda v:v[0]);info,gradient,Vc,Ac=values
        history.append(item)
        print("WIDER_SHAPE_STEP",json.dumps(item),flush=True)
        if it in (4,11):
            got=certify_trial_samples(model,C,Vc,Ac,data,dst,"wide-Enneper-step-"+str(it+1))
            states.append(got)
    last=certify_trial_samples(model,C,Vc,Ac,data,dst,"wide-Enneper-selected")
    print("WIDER_COMPLETE_STATE",json.dumps(last),flush=True)
    states.append(last)
    (dst/"whole-wide-Enneper-shape-and-both-projections.json").write_text(json.dumps(dict(
        original_reference_preserved=(float(abs(model.initial).max())==0),shaped_initial_geometry_certified=False,
        rho=RHO,Kmax=KMAX,Dmax=DMAX,history=history,states=states),indent=2)+"\n")

if __name__=="__main__":main(*sys.argv[1:])
