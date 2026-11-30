"""Search quarter-turn separation on the actual two-turn finite prefix and bound unobserved polar caps."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from audit import read_field
from solve import write


def main(a):
    meta,obj,flow,sol=read_field(a.source,a.packet)
    out=a.out
    out.mkdir(parents=True,exist_ok=False)
    N=2048
    s=np.unique(np.r_[np.linspace(0,sol.x[-1],1401),sol.x])
    h=flow.height_integral(sol,s,max(384,32*obj.M),6)
    B,_,_=flow.basis(N)
    # At the quarter-turn the two reflected halves have the same rotated set because their
    # relative angles differ by pi and the finite prefix is twofold. Only upper queries are needed.
    upper=np.empty((len(s),N,3))
    for first in range(0,len(s),10):
        sl=slice(first,first+10)
        geo=flow.geo(s[sl],N)
        upper[sl]=geo["pos"]+obj.q*flow.values(sol.sol(s[sl]),B)
        upper[sl,:,2]+=h[sl,None]
    if float(upper[:,:,2].min())< -2e-7:
        raise ValueError("The reflected upper meridian left its half-space")
    rotated=np.stack((-upper[:,:,1],upper[:,:,0],upper[:,:,2]),axis=-1)
    # Reflection in z makes the upper target at least as close to every upper query.
    tree=cKDTree(rotated.reshape(-1,3),compact_nodes=True,balanced_tree=True)
    maxrad=float(np.max(np.linalg.norm(upper,axis=2)))
    rowids=np.arange(0,len(s),4)
    cols=np.arange(0,N//4+1,2)
    queries=upper[np.ix_(rowids,cols)].reshape(-1,3)
    nearest,_=tree.query(queries,workers=2)
    # Every point of a genuine pole-to-rCut disk has horizontal norm at most its meridional budget.
    cap_floor=np.maximum(0,np.linalg.norm(queries[:,:2],axis=1)-.29573)
    # Angular spacings on the exact material circle obey theta_psi<=1+3*warp_q for our constant chart.
    ds=float(np.diff(s).max())
    radius_values=flow.profile(s)[0]
    amax=float(np.max(radius_values)+ds/2+2e-12)
    cover=float(np.sqrt(1+1e-6)*(ds/2+amax*np.pi*(1+3*min(.21,obj.q))/N))
    scored=np.minimum(nearest-cover,cap_floor)
    j=int(np.argmax(scored));i,k=np.unravel_index(j,(len(rowids),len(cols)))
    best=dict(native_s=float(s[rowids[i]]),psi=float(2*np.pi*cols[k]/N),point=queries[j].tolist(),
              sampled_distance_to_rotated_prefix=float(nearest[j]),cap_separation_floor=float(cap_floor[j]),
              conditional_held_floor=float(scored[j]))
    # A complete prefix plus a cap bound is still required before normalizing by the whole diameter.
    result=dict(actual_primary=meta["actual_primary"],turn_caps=meta.get("turn_caps",[1.5,1.9]),source_state_sha256=meta["raw_sha256"],
                quintic_sha256=meta["quintic_sha256"],meridian_samples=len(s),angle_samples=N,
                sampled_twice_ball=2*maxrad,conditional_prefix_twice_ball_upper=2*(maxrad+cover),
                capped_candidate_count=len(queries),estimated_cover_under_full_metric_gate=cover,core_axis_gap=meta["axis_support_gap"],
                grid_witness=best,conditional_prefix_ratio=best["conditional_held_floor"]/(2*(maxrad+cover)),
                scope="Actual quarter-turn point cloud, recalled mean quadrature and conditional covering under the full continuous metric gate. Tail aperture, complete family, metric and reach are separate.")
    write(out/"held.json",result)
    print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,required=True);p.add_argument("--packet",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    main(p.parse_args())
