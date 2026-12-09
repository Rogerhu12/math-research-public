"""Fit actual transversality certificates on the returned reflected lid and its stationary side."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
from r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter import World


def main():
    cp,refp,wp,out=map(Path,sys.argv[1:]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('parent mismatch')
    ref=core.FrozenProfile(refp,cfg['reference_parameters']);raw=np.load(wp);pose=raw['pose']
    r,t=ref.bank(cfg['radial'],cfg['angles'],.47);model=World(ref,r,t,cfg)
    jets=model.evaluate(pose,raw['coefficients']);P=jets[:,0];m=core.evaluate(jets,r,ref.dh(r))
    # Upper outward orientation. Add the actual tilted planar pole explicitly.
    N=-m['N'];u=pose[0]*pose[1]*float(ref.h(.02))
    center=P[np.isclose(r,.02,rtol=1.e-14,atol=0)].mean(axis=0)
    P=np.vstack((P,center));N=np.vstack((N,[np.sin(u),np.cos(u),0.]))
    points=P-np.array([0.,-.405,0.]);ratio=[]
    for rad in [0.,.06,.15,.24,.29]:
        v=np.column_stack((N*(points-rad*N),N[:,0],-np.ones(len(N))))
        bd=np.array([[0,-1,0,0,.05],[-1,0,0,1,.05],[-1,0,0,-1,.05],[0,0,-1,1,.05],[0,0,-1,-1,.05]])
        sol=linprog([0,0,0,0,-1],A_ub=np.vstack((-v,bd)),b_ub=np.zeros(len(v)+len(bd)),
                    A_eq=[[1,1,1,0,0]],b_eq=[3],bounds=[(.005,2.99)]*3+[(-2,2),(-3,3)],method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        ratio.append(sol.x.tolist());i=np.argmin(v[:,:4]@sol.x[:4])
        print('REFLECTED_GLOBAL_FLOW_MARGIN',rad,sol.x.tolist(),int(i),P[i].tolist(),flush=True)
    P=P[:-1];N=N[:-1]
    options=[]
    # Project after unbending about each of several candidate vertical-section axes.
    for cx in [1.25,1.4,1/pose[0],1.65,1.9,2.3,3.]:
        for cy in [0.,-.10,.1,.30,.60]:
            dx=cx-P[:,0];dy=P[:,1]-cy
            norm=np.hypot(dx,dy)
            score=(dx*N[:,1]+dy*N[:,0])/np.maximum(norm,1.e-12)
            options.append((float(score.min()),cx,cy,float(norm.min())))
    print('BEST_DISK_PROJECTION',max(options),flush=True)
    print('NEGATIVE_HEIGHT_FEET',float(P[:,1].min()),float(np.hypot(P[P[:,1]<-1e-8,0],P[P[:,1]<-1e-8,2]).max(initial=0)),flush=True)
    (out/'actual-reflected-projection-controls.json').write_text(json.dumps(dict(flow=ratio,unbend=max(options))))
if __name__=='__main__':
    main()
