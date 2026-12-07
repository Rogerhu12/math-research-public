"""Register translations of actual free patches against the full native disk for continuous phase."""
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q, read, root
from r940_place_many_actual_free_nonreal_cap_points_together_with_every_fixed_hard_rim_station_by_a_single_spatial_cone_problem import cone, ratios


def full_slack(y, centers, errors, pf, ff, first, last, angle_price, time_price):
    diff = y[:, None] - centers[None]
    hard_gaps = pf - root(np.einsum("ijk,ijk->ij", diff, diff), True)
    hard_gaps -= errors[None] + angle_price + time_price
    diff = y[first] - y[last]
    free_gaps = ff[first, last] - root(np.einsum("ij,ij->i", diff, diff), True)
    return int(hard_gaps.min()), int(free_gaps.min())


def solve_node(index, initial, prior, rim, rim_error, pf, ff, first, last, edges, angle, price):
    n, k = pf.shape
    a, b, hard = edges
    centers = np.roll(rim, -index, axis=0)
    errors = np.roll(rim_error, -index)
    allowance = np.r_[(pf-errors[None]-angle-price).ravel(), ff[first,last]]
    factors = np.where(hard, 2*Q, 4*Q)
    mask = np.zeros(len(a), bool)
    mask[np.arange(n)[:, None]*k + np.argsort(pf, axis=1)[:, :5]] = True
    mask[n*k+np.argsort(ff[first,last])[:3*n]] = True
    starts = [initial, prior]
    candidates = []
    for Y in starts:
        gap = full_slack(Y,centers,errors,pf,ff,first,last,angle,price)
        candidates.append((min(gap[0]//2,gap[1]//4),Y.copy(),gap))
        r = ratios(Y/Q,a,b,hard,factors,allowance,centers)
        by = np.argsort(-r[:n*k].reshape(n,k),axis=1)
        mask[(np.arange(n)[:,None]*k+by[:,:6]).ravel()] = True
        mask[np.argsort(-r)[0:700]] = True
    history=[]
    for step in range(10):
        sol, used = cone(a,b,hard,factors,allowance,mask,centers,n)
        v = np.asarray(sol.x)
        if not np.isfinite(v).all():
            break
        y=np.rint(v[:-1].reshape(n,3)*Q).astype(np.int64)
        gap=full_slack(y,centers,errors,pf,ff,first,last,angle,price)
        radius=min(gap[0]//2,gap[1]//4)
        candidates.append((radius,y,gap))
        history.append([step,len(used),str(sol.status),float(v[-1]),radius/Q])
        r=ratios(y/Q,a,b,hard,factors,allowance,centers)
        bad=np.flatnonzero((r>v[-1]+2.e-6)&~mask)
        if not len(bad) or (step>=2 and radius>Q//500):
            break
        chosen=bad[np.argsort(-r[bad])[:1250]]
        mask[chosen]=True
    best=max(candidates,key=lambda z:z[0])
    return best,history


def main(cfg,out):
    tic=time.perf_counter()
    q=read("coupled.zip",cfg["coupled"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz")
    f=read("transfer.zip",cfg["transfer"],"true-first-last-material-distance-transfer-and-coupled-placement.npz")
    native=read("rim.zip",cfg["rim"],"independently-replayed-all-phase-free-cap-prices.npz")
    pf=f["free_cap_to_rim_lower"].copy()
    ff=f["free_cap_pair_lower"].copy()
    n,k=pf.shape
    X=native["X"].astype(np.int64)
    E=native["E"].astype(np.int64)
    assert k==1024 and n==176 and f["valid_free_point"].all()
    aa,bb=np.triu_indices(n,1)
    edges=(np.r_[np.repeat(np.arange(n),k),aa],np.r_[np.tile(np.arange(k),n),bb],
           np.r_[np.ones(n*k,bool),np.zeros(len(aa),bool)])
    du=Fraction(2*355,113*k)
    M=24
    # Tangential arclength shift in the source and linear interpolation error of the hard XYZ target.
    angle=math.ceil(Q*(Fraction(3999,1000)*du/2+M*du**2/8))
    nodes=cfg["phase_steps"]
    assert nodes[0]==0 and nodes[-1]==128 and all(s<t for s,t in zip(nodes,nodes[1:]))
    base=q["initial_coordinate"]
    last=base
    Ys=[base.copy()]
    records=[]
    for j,idx in enumerate(nodes[1:],1):
        before=nodes[j]-nodes[j-1]
        after=nodes[j+1]-idx if j+1<len(nodes) else 0
        # The exact initial map has no paid surplus. A one-sided endpoint reserve covers the whole first interval.
        tauprice=math.ceil(Q*M*du**2*max(Fraction(before*before,2 if j==1 else 8),Fraction(after*after,8)))
        start=last
        if idx in (64,96,128):
            start=f[f"phase{idx//16}_positions"]
        best,history=solve_node(idx,start,last,X,E,pf,ff,aa,bb,edges,angle,tauprice)
        rad,last,gap=best
        Ys.append(last.copy())
        records.append(dict(index=idx,absolute_patch_radius=rad/Q,hard_remainder=gap[0]/Q,
                            mutual_remainder=gap[1]/Q,angle_price=angle/Q,time_price=tauprice/Q,stages=history))
        print("REGISTERED_CONTINUOUS_PATCH_NODE",idx,rad/Q,gap,flush=True)
    # Initial cap neighborhoods must lie in the genuine complementary open set and remain pairwise disjoint.
    # The distance to the full material rim is the distance to its first hit; interpolation of a distance pays one arc.
    arc=math.ceil(Q*Fraction(3999,1000)*du/2)
    hard_sep=int(pf.min())-arc
    init_sep=int(np.min(f["new_material_pair_lower"][aa,bb]))
    radius=min(hard_sep-2,(init_sep-2)//2,min(round(z["absolute_patch_radius"]*Q) for z in records))
    np.savez_compressed(out/"joint-continuous-translations-of-real-free-material-neighborhoods-with-the-full-moving-hard-disk.npz",
       time_index=nodes,center_positions=Ys,initial_coordinate=base,initial_error=q["initial_error"],
       material_index=q["material_index"],radius_lattice=radius,hard_separation=hard_sep,initial_pair_separation=init_sep)
    result=dict(material_points=n,hard_stations=k,hard_or_mutual_edges_per_node=n*k+len(aa),Q=int(Q),
       minimum_full_time_radius=radius/Q,initial_hard_separation=hard_sep/Q,initial_pair_separation=init_sep/Q,
       angle_price=angle/Q,curvature_bound_for_UU=24,records=records,seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("NONREAL_OPEN_PATCH_MOTION",json.dumps({z:v for z,v in result.items() if z!="records"}),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
