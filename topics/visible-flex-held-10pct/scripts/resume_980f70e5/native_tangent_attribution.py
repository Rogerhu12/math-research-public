"""Telescope all original finite tangent equations, including defects of the archived tangents."""
import argparse
import json
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from native_grassmann import digest, original_system


def matrix_peak(a):
    at=np.unravel_index(np.argmax(abs(a)),a.shape)
    return dict(index=list(map(int,at)),signed=float(a[at]),maximum=float(abs(a[at])))


def read_level(portable, reference):
    root=portable/"root"
    receipt=json.loads((root/"return.json").read_text())
    candidate=[p for p in (portable/"final-wire").glob("*.output")
               if digest(p)==receipt["final_output"]]
    if len(candidate)!=1:
        raise ValueError("Expected one authentic original final F/J output")
    records,rho,_,_,_,g,_,identity=original_system(
        portable/"portable-native",root,candidate[0],reference)
    nodefile=root/"node-tangents.npz"
    assert digest(nodefile)==receipt["all_node_tangents"]
    with np.load(nodefile) as data:
        tangents=data["state_tangent"]
        assert data["input_fingerprint"].item()==identity["original_fingerprint"]
    return records,rho,tangents,g,identity


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("coarse","fine","reference-native","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    old,new=[read_level(p,args.reference_native) for p in (args.coarse,args.fine)]
    assert np.array_equal(old[1],new[1]) and np.array_equal(old[3],new[3])
    a,b=old[2],new[2]
    n,k,m=a.shape[0]-1,a.shape[1],a.shape[2]
    assert a.shape==b.shape and k==2*m
    def stage(level,i):
        j=level[0]["jac"][i,:k].copy()
        j[m:]/=level[1][i]
        return j

    normal=np.empty((n+1,k,m))
    q=np.linalg.qr(np.vstack((np.eye(m),np.diag(old[3]))),mode="complete")[0]
    frame,normal[-1]=q[:,:m],q[:,m:]
    quotients=np.empty((n,m,m))
    for i in reversed(range(n)):
        j=stage(new,i)
        q=np.linalg.qr(j@frame,mode="complete")[0]
        frame,normal[i]=q[:,:m],q[:,m:]
        quotients[i]=normal[i].T@j@normal[i+1]

    c=np.linalg.inv(normal[0,m:].T)
    ld=np.longdouble
    first=(c@normal[0].T).astype(ld)
    delta0=a[0].astype(ld)-b[0].astype(ld)
    height_boundary=first[:,:m]@delta0[:m]
    slope_boundary=first[:,m:]@delta0[m:]
    row_terms={key:np.zeros((n,m,m),dtype=ld) for key in ("original_local_J","original_full_row_residual","complement_projection")}
    for i in range(n):
        oldj, newj=stage(old,i).astype(ld),stage(new,i).astype(ld)
        co,fi=a[i+1].astype(ld),b[i+1].astype(ld)
        now=c.astype(ld)@normal[i].astype(ld).T
        c=c@quotients[i]
        later=c.astype(ld)@normal[i+1].astype(ld).T
        row_terms["original_local_J"][i]=now@((oldj-newj)@co)
        residual=(a[i].astype(ld)-oldj@co)-(b[i].astype(ld)-newj@fi)
        row_terms["original_full_row_residual"][i]=now@residual
        row_terms["complement_projection"][i]=(now@newj-later)@(co-fi)
    far=later@(a[-1].astype(ld)-b[-1].astype(ld))
    accumulated={key:np.sum(v,axis=0) for key,v in row_terms.items()}
    error=slope_boundary+height_boundary-far-sum(accumulated.values())
    ij=tuple(matrix_peak(delta0[m:])["index"])
    result=dict(
        original_inputs=[old[-1],new[-1]],original_graph_difference=matrix_peak(delta0[m:]),
        left_slope_component=float(slope_boundary[ij]),height_boundary_component=float(height_boundary[ij]),
        far_component=float(far[ij]),height_boundary_max=matrix_peak(height_boundary),
        far_boundary_max=matrix_peak(far),difference_from_raw_graph_left=matrix_peak(slope_boundary-delta0[m:]),
        components={key:dict(at_largest_archived_difference=float(v[ij]),full_matrix=matrix_peak(v),
            most_influential_original_stages=[
                [int(i),float(row_terms[key][i][ij])] for i in
                np.argsort(abs(row_terms[key][:,ij[0],ij[1]]))[::-1][:5]])
                    for key,v in accumulated.items()},
        additive_all_matrix_replay_error=matrix_peak(error),
        arithmetic="binary64 chart selection and complement propagation; extended precision for all source contractions",
    )
    args.out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
