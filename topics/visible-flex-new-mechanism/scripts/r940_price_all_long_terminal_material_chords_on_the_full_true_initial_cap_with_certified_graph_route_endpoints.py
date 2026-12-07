"""Price every incident long-chord source on the full mesh of this initial metric."""
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,R,cdiv,read,root,prices,graph,routes
import numpy as np
import json,math,sys,time
from pathlib import Path
def main(cfg,out):
    tick=time.perf_counter();b=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    mesh=read("mesh.zip",cfg["mesh"],cfg["mesh_member"])
    # The public hard cap is P<=3.999. For the terminal station use the certified P=4 bank
    # with radial length allowance .001 on every phase. All lower stations are unchanged.
    mat=np.array([(i,u) for i in range(16,257,16) for u in range(0,1024,8)],dtype=np.int64)
    i,u=mat.T
    def phase(j):
        k=(u+j*16)%1024
        x=(b["X"][i,k]*Q+50000000)//10**8
        e=cdiv(b["eX_N"][i,k,0]*Q,10**8)+1+np.where(i==256,cdiv(Q,1000),0)
        return x,e
    hx,he=phase(0);many=[phase(j) for j in range(1,9)];far=[f[0] for f in many];en=[f[1] for f in many]
    x=np.rint(mesh["V"]*Q).astype(np.int64)
    if not np.all(mesh["V"]==x/Q):raise AssertionError("the new full mesh must use the proved world lattice")
    e=np.ceil(mesh["continuous_zero_distance_upper"]*Q).astype(np.int64)+2  # includes 4e-23 fixed relative smoothing
    selected_ids=[]
    for start in range(0,len(mat),48):
        sub=np.arange(start,min(start+48,len(mat)))
        mask=np.zeros(len(sub),bool)
        for points,errors in zip(far,en):
            diff=points[sub,None,:]-points[None,:,:]
            lower=root(np.einsum("ijk,ijk->ij",diff,diff),False)-errors[sub,None]-errors[None,:]
            mask|=(lower>=5*Q).any(axis=1)
        selected_ids.extend(sub[mask].tolist())
    if not selected_ids:raise ArithmeticError("no terminal long material chord")
    X=np.vstack([hx,x]);err=np.r_[he,e]
    g=graph(X,err,prices())
    rows,_=routes(g,X,mat,far,en,np.asarray(selected_ids))
    chosen=[r for r in rows if r["threshold"]==5*Q]
    for r in chosen:
        print("LONG_PAIR_PHASE",r["phase"],r["from_material"],r["to_material"],r["lower_world"]/Q,r["upper_initial"]/Q,r["gap"]/Q,flush=True)
    (out/"all-long-chord-full-mesh-best-routes-and-certified-prices.json").write_text(json.dumps(rows))
    np.savez_compressed(out/"full-fine-graph-long-chord-sources.npz",material_indices=selected_ids,source_labels=mat[selected_ids])
    res=dict(Q=Q,radius_lattice=R,sources=len(selected_ids),reference_materials=len(mat),points=len(X),edges=g.nnz//2,
             maximal_gap=max(r["gap"] for r in chosen)/Q,seconds=time.perf_counter()-tick,
             meaning="Includes every screened pair whose directed terminal world chord lower bound is at least five. Certified upper costs are for actual paths on the fixed C4 initial cap. Negative differences do not lower bound the true intrinsic distance.")
    (out/"summary.json").write_text(json.dumps(res,indent=2));print("ALL_LONG_SOURCES_RESULT",json.dumps(res),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
