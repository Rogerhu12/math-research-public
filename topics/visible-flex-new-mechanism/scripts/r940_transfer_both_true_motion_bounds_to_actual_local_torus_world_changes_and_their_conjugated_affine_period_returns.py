"""Transfer the rigorous corrected-torus endpoint diameter and two motion bounds to an actual local Cartesian trial."""
import json
import numpy as np
from forward_bounds import I,Map,radius,matbound,exp_small,isum


def build_checker(previous):
    geometry=json.loads((previous/'entire-corrected-torus-forward-chart-diameter-and-unmarked-image-motion.json').read_text())
    marks=json.loads((previous/'rigorous-full-rigid-group-marked-amplitude-on-the-actual-corrected-torus-endpoints.json').read_text())
    data=[dict(np.load(previous/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{i}.npz')) for i in (0,1)]
    grid=np.stack(np.meshgrid(np.arange(32)/32,np.arange(32)/32,indexing='ij'),axis=-1).reshape(-1,2)
    parent=[]
    for r in data:
        f=Map(r);H=isum(I(a) for a in f.hessian)
        parent.append(float((I(radius(f.at(grid)))+H/(8*32**2)).h))
    def check(h,controls,returns,cap):
        cost=[];bounds=[]
        for i,a in enumerate(returns):
            a=np.asarray(a);r=data[i];b=I(radius(r['ret_b']))
            dx=I(abs(h))*radius(controls[i]);raw=I(parent[i])+dx
            if float((I(1.)-b*raw).l)<=0:
                return dict(verified=False,reason='coarse first physical inverse pole margin')
            inner=raw/(I(1.)-b*raw)
            L=isum(I(a[k])*I(r['ret_basis'][k]) for k in range(5))
            delta=I(matbound(L));clear=I(1.)-b*(I(1.)+delta)*inner
            if float(clear.l)<=0:return dict(verified=False,reason='coarse final physical pole margin')
            scale=exp_small(a[5])
            # The intermediate segment joining Z to (I+L)Z stays in the stated ball.
            # M_b has Euclidean Lipschitz constant at most clear^-2 on that ball.
            shift=dx+I((scale-I(1.)).mag())*raw+scale*delta*inner/clear.sq()
            cost.append(float(shift.h))
        d0=I(geometry['initial_diameter_upper'])+2*I(cost[0])
        de=I(geometry['unmarked_Hausdorff_motion_lower'])-cost[0]-cost[1]
        for row in marks['signs']:
            lo=I(row['weighted_midpoint_rms_lower'])-cost[0]-cost[1]
            bounds.append([row['sign'],float(lo.l),float((lo/d0).l)])
        return dict(verified=True,parent_radius=parent,endpoint_displacement_upper=cost,
                    whole_initial_diameter_upper=float(d0.h),fits_selected_cap=bool(d0.h<=cap),
                    signed_motion_and_ratio=bounds,unmarked_motion_lower=float(de.l),
                    directed_motion_pass=bool(de.l>0 and min(a[2] for a in bounds)>.3))
    return check
