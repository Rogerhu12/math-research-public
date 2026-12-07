"""Recover directed positions and normals on the complete cap and sharpen actual oblique distance potentials."""
from pathlib import Path
import ast,itertools,json,math,subprocess
from fractions import Fraction
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import splu
from prepare_fine import Q,makefine
from prepare_oblique import grid_endpoint
PERMS=list(itertools.permutations(range(3)))

def main():
    cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True)
    f=Path("certified_tangents.py").read_text();tree=ast.parse(f)
    funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("make_shell","solve_one","isup","tangent_certificate","ball_project")]
    if len(funcs)!=5:raise ValueError("unexpected tangent calibration API")
    exec(compile(ast.Module(funcs,[]),"existing-tangent-model.py","exec"),globals())
    src=np.load(next(Path("physical").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    world=np.load(next(Path("world").rglob("whole-physical-world-and-short-route-refinements.npz")))
    cap=np.load(next(Path("world").rglob("whole-free-material-disk-small1075.npz")))
    A,H=src["A"],src["hx"]
    if int(src["Q"])!=Q or len(H)!=22529:raise ValueError("wrong continuous source")
    with open("input-sites.txt","w") as f:
        f.write(f"{len(A)} {len(H)} {Q} {Q//2} {int(src['e'])} {int(src['v'])} {int(src['eta'])} {int(src['threshold'])}\n")
        np.savetxt(f,A,fmt="%d");np.savetxt(f,H,fmt="%d")
    makefine(Fraction(43,40),int(src["eta"]),352,1024)
    xyz=np.concatenate([world["Y"],cap["mesh_xyz"]])
    normal=np.concatenate([world["oracle"][:,1:4],cap["mesh_normal"]])
    normal/=np.linalg.norm(normal,axis=1)[:,None]
    value=np.rint(xyz*Q).astype(np.int64);dirs=np.rint(normal*Q).astype(np.int64)
    for a,b in zip(xyz.ravel(),value.ravel()):
        nn,dd=a.as_integer_ratio()
        if 2*abs(nn*Q-int(b)*dd)>dd:raise ArithmeticError("physical mesh center rounding")
    _,ix,inv=np.unique(value,axis=0,return_index=True,return_inverse=True)
    with open("world-directions.txt","w") as f:
        f.write(str(len(ix))+"\n");np.savetxt(f,np.c_[value[ix],dirs[ix]],fmt="%d")
    orig=Path("calibration")
    cubes=np.load(next(orig.rglob("entire-free-cap-cube-domain-7.npz")))["cubes"]
    dep=8;nodes,tet,codes=make_shell(cubes,dep);box=set(map(tuple,cubes))
    with open("old-cubes.txt","w") as f:
        f.write(f"{len(cubes)} {dep}\n");np.savetxt(f,cubes,fmt="%d")
    subprocess.run(["./actual-fields","input-sites.txt","fine-reflected-hard.txt",str(int(src["exact_barrier_stop"])),
        "world-directions.txt","world-brackets.txt","old-cubes.txt","true-cones.bin"],check=True)
    br=np.loadtxt("world-brackets.txt",dtype=np.int64,ndmin=2)
    if len(br)!=len(ix) or (br[:,8]<=0).any():raise ArithmeticError("an actual vertex is missing")
    nworld=len(world["Y"])
    rs=np.maximum(br[:,6],br[:,7]);nn=np.linalg.norm(br[:,3:6],axis=1)
    summary=dict(count=len(br),closed_world_vertices=nworld,free_chart_vertices=len(cap["mesh_xyz"]),
        actual_coordinate_error_quantiles=(np.quantile(rs,[.5,.9,.99,1])/Q).tolist(),
        original_to_continuous_zero_error_quantiles=(np.quantile(br[:,9],[.5,.9,.99,1])/Q).tolist(),
        normal_direction_chord_error_quantiles=np.quantile(np.minimum(2.,2*br[:,8]/nn),[.5,.9,.99,1]).tolist())
    print("ENTIRE_ACTUAL_ENNEPER_CAP_POINT_AND_NORMAL_ACCOUNT",json.dumps(summary),flush=True)
    np.savez_compressed(out/"whole-continuous-cap-directed-world-points-and-normals.npz",Q=Q,position_base=br[:,:3],integer_direction=dirs[ix],
          negative_t=br[:,6],positive_t=br[:,7],gradient_axis=br[:,3:6],gradient_ball_radius=br[:,8],original_to_true_distance_upper=br[:,9],
          whole_world_vertex_index=inv[:nworld],complete_free_chart_vertex_index=inv[nworld:],original_dyadic_sites=value[ix],hard_labels=world["tags"])
    cone=np.fromfile("true-cones.bin",dtype=np.int64).reshape(len(tet),5)
    np.savez_compressed(out/"entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz",cube_indices=cubes,cone=cone,depth=dep)
    checks=[]
    for i,j in ([52,204],[56,200]):
        prior=np.load(next(orig.rglob(f"verified-potential-{dep}-88-{i}.npz")))
        if not np.array_equal(nodes,prior["nodes"]):raise ArithmeticError("the warm potential belongs to a different volume")
        checks.append(solve_one(out,dep,tet,nodes,codes,box,None,[88,i],[88,j],cfg["iterations"],cone,prior,"Enneper-free"))
        (out/"analytic-world-geometry-and-oblique-lower-bounds.json").write_text(json.dumps(dict(world=summary,distances=checks),indent=2))
if __name__=="__main__":main()
