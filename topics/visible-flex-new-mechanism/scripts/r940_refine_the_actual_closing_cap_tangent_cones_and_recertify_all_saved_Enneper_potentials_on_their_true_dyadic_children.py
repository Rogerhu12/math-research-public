"""Test the original certified P1 functions on the eight real dyadic children of each free-cap cube."""
from pathlib import Path
from fractions import Fraction
import math,json,itertools,ast,subprocess
import numpy as np
from prepare_fine import makefine,Q
from prepare_oblique import grid_endpoint
from flint import arb
PERMS=list(itertools.permutations(range(3)))
def load_tools():
    tree=ast.parse(Path("tangent.certificate.py").read_text())
    fs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ("make_shell","tangent_certificate","isup")]
    exec(compile(ast.Module(fs,[]),"verified-tangent-verifier.py","exec"),globals())
def run_oracle(cubes,dep,out):
    raw=np.load(next(Path("physical").rglob("rigorous-physical-site-integers-and-upper-surface-samples.npz")))
    A,H=raw["A"],raw["hx"]
    with open("input-sites.txt","w") as f:
        f.write(f"{len(A)} {len(H)} {Q} {Q//2} {int(raw['e'])} {int(raw['v'])} {int(raw['eta'])} {int(raw['threshold'])}\n")
        np.savetxt(f,A,fmt="%d");np.savetxt(f,H,fmt="%d")
    makefine(Fraction(43,40),int(raw["eta"]),352,1024)
    with open("fine-cubes.txt","w") as f:
        f.write(f"{len(cubes)} {dep}\n");np.savetxt(f,cubes,fmt="%d")
    subprocess.run(["./cones","input-sites.txt","fine-reflected-hard.txt",str(int(raw["exact_barrier_stop"])),"fine-cubes.txt","cone.bin"],check=True)
    cone=np.fromfile("cone.bin",np.int64).reshape(len(cubes),6,5)
    np.savez_compressed(out/"full-physical-depth-nine-cap-cones.npz",depth=dep,cube_indices=cubes,cone=cone.reshape(-1,5))
    return cone
def main():
    load_tools();out=Path("out");out.mkdir(exist_ok=True)
    shell=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))
    coarse=shell["cube_indices"];dep=int(shell["depth"]);nang=512
    xyz,tet,codes=make_shell(coarse,dep);box=set(map(tuple,coarse))
    children=np.array(list(itertools.product(range(2),repeat=3)),dtype=np.int64)
    fine=(2*coarse[:,None,:]+children).reshape(-1,3)
    conef=run_oracle(fine,dep+1,out).reshape(len(coarse),8,6,5)
    # In normalized cube coordinates the order of the three components is fixed
    # on a Freudenthal simplex. The child digit precedes the fine simplex order.
    coarse_id=[];fine_idx=[];axis_index=[]
    for kid,bits in enumerate(children):
        for pi,sequence in enumerate(PERMS):
            cp=tuple(sorted(sequence,key=lambda d:-int(bits[d])))
            par=PERMS.index(cp);active=np.where(conef[:,kid,pi,0]!=0)[0]
            coarse_id.extend((6*active+par).tolist())
            fine_idx.extend(((8*active+kid)*6+pi).tolist())
            axis_index.extend([tuple(cp.index(d) for d in sequence)]*len(active))
    parent=np.array(coarse_id);select=np.array(fine_idx);axis=np.array(axis_index)
    norms=conef.reshape(-1,5)[select]
    # Ignore parent tetrahedra that the width-eight certificate already excludes.
    valid=shell["cone"][parent,0]!=0;parent=parent[valid];axis=axis[valid];norms=norms[valid]
    rim=[];wt=[];E=[]
    for i in range(nang):
        v,w,e,_=grid_endpoint(None,88,arb(128)*(2*i+1)/nang,0,box,dep,codes,xyz);rim.append(v);wt.append(w);E.append(e)
    rim=np.array(rim);wt=np.array(wt);E=np.array(E)
    ledger=np.load(next(Path("stage").rglob("updated-complete-rim-pair-ledger.npz")))
    low=ledger["free_distance_lower_lattice"].copy()
    hp={};rhs={};non={}
    for name in ["3-5","31-50"]:
        d=np.load(next(Path("ledger").rglob("all-ordered-rim-rectangles-"+name+".npz")))
        sc=int(d["scale"]);err=int(d["one_pair_extension"])
        rhs[name]=(d["chord_upper_integer"]*Q+sc-1)//sc+(err*Q+sc-1)//sc
        half_file=next(Path("half").rglob("half-plane-and-axial-"+name+".npz"),None)
        hp[name]=np.load(half_file)["proof_type"] if half_file is not None else d["proof_type"]
        non[name]=hp[name]==0
    files=sorted(Path("stage").rglob("calibration-*.npz"))+sorted(Path("world").rglob("verified-Enneper-free-tangent-potential-*.npz"))
    bounds=[]
    for f in files:
        p=np.load(f);pot=p["integer_potential"]
        if not np.array_equal(p["nodes"],xyz):raise ArithmeticError("wrong original volumetric material chart")
        df=np.diff(pot[tet],axis=1)
        g=np.take_along_axis(df[parent],axis,axis=1)
        new=tangent_certificate(g,norms);old=int(p["edge_norm_ceil"]);mm=min(new,old)
        sp=int(p["global_spatial_norm_ceil"]);pay=np.sum(pot[rim]*wt,axis=1)
        est=(np.abs(pay[:,None]-pay[None,:])-sp*(E[:,None]+E[None,:]))//mm
        low=np.maximum(low,est)
        bounds.append([f.name,old,new,mm])
    # For the .62-only unresolved cells the earlier .60 price may include its
    # analytic result rather than a cap bound. Recompute for those cells directly
    # from the same certified center potentials, beginning with its own baseline.
    for name in ["3-5","31-50"]:
        d=np.load(next(Path("ledger").rglob("all-ordered-rim-rectangles-"+name+".npz")))
        sc=int(d["scale"]);err=int(d["one_pair_extension"]);lp=(d["cap_distance_lower_integer"]+err)*Q//sc
        if name=="3-5": lp=np.maximum(lp,low)
        else:
            for f,entry in zip(files,bounds):
                p=np.load(f);po=p["integer_potential"];mm=entry[-1];sp=int(p["global_spatial_norm_ceil"]);pay=np.sum(po[rim]*wt,axis=1)
                lp=np.maximum(lp,(np.abs(pay[:,None]-pay[None,:])-sp*(E[:,None]+E[None,:]))//mm)
        live=np.triu(non[name]&(lp<rhs[name]));ii,jj=np.where(live)
        gaps=(rhs[name][live]-lp[live])/Q
        rec=dict(interval=name,complete=len(hp[name])*(len(hp[name])+1)//2,remaining=len(gaps),
                 max_gap=float(gaps.max()) if len(gaps) else 0.,median_gap=float(np.median(gaps)) if len(gaps) else 0.,
                 largest=[] if not len(gaps) else [int(ii[np.argmax(gaps)]),int(jj[np.argmax(gaps)])])
        print("ENNEPER_REFINED_TRUE_TANGENT_NORMS_AND_BOTH_BOUNDARY_HALF_PLANES",json.dumps(rec),flush=True)
        np.savez_compressed(out/f"all-verified-rim-margins-{name}.npz",free_distance_lower_lattice=lp,rhs=rhs[name],
          proof_type=hp[name],pending=live,Q=Q,source_node_ids=rim,source_weights=wt,source_errors=E)
    (out/"38-repriced-certified-potential-norms.json").write_text(json.dumps(bounds,indent=2))
if __name__=="__main__":main()
