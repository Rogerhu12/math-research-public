"""Fill the actual two-disk normal-center obstacle field and measure the whole finite initial surface."""
import ast
import itertools
import json
from pathlib import Path

import numpy as np
from numba import njit
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull, Delaunay, cKDTree
from scipy.spatial.distance import cdist

import directed

R = 3/8
S = 8_000_000
OUT = Path("out")


def picked_functions(path, names):
    body = [node for node in ast.parse(Path(path).read_text()).body
            if isinstance(node, ast.FunctionDef) and node.name in names]
    if len(body) != len(names):
        raise ValueError((path, names))
    env = globals().copy()
    exec(compile(ast.Module(body=body, type_ignores=[]), path, "exec"), env)
    return [env[name] for name in names]


def physical():
    upper = np.load(next(Path("upper").rglob("actual-positive-side-receiver-disk.npz")))
    lower = np.load(next(Path("lower").rglob("new-positive-receiver-whole-disk.npz")))
    def six(z):
        v = z["six"]
        return np.moveaxis(v, list(v.shape).index(6), 2)
    print("SOURCE_FIELDS",[(key,upper[key].shape) for key in upper.files],[(key,lower[key].shape) for key in lower.files],flush=True)
    nu = next((upper[name] for name in ("normal", "N", "normals") if name in upper), None)
    if nu is None:
        nu = upper["frame"][...,2]
    if np.max(np.abs(np.linalg.norm(nu,axis=-1)-1))>1.e-4:
        raise ArithmeticError("upper native inward normals")
    w, x, y, z = np.array([5363966, -8437649, -113545, -145128], dtype=float)
    scale = w*w+x*x+y*y+z*z
    Q = np.array([[w*w+x*x-y*y-z*z, 2*(x*y-z*w), 2*(x*z+y*w)],
                  [2*(x*y+z*w), w*w-x*x+y*y-z*z, 2*(y*z-x*w)],
                  [2*(x*z-y*w), 2*(y*z+x*w), w*w-x*x-y*y+z*z]])/scale
    tr = np.array([7601, 2170633, -1171403])*1e-6
    return [(six(upper)[:,:,0], -nu), (six(lower)[:,:,0]@Q.T+tr, lower["outward"]@Q.T)]


def regular_samples(disks, rsteps, usteps):
    xx, nn, labels = [], [], []
    for part, ((X,N), rs, us) in enumerate(zip(disks, rsteps, usteps)):
        ir = np.r_[0, np.unique(np.r_[np.arange(rs, len(X), rs), len(X)-1])]
        ia = np.arange(0, X.shape[1], us)
        i,j = np.meshgrid(ir, ia, indexing="ij")
        i,j = np.r_[0,i[1:].ravel()],np.r_[0,j[1:].ravel()]
        xx.append(X[i,j]);nn.append(N[i,j]);labels.append(np.c_[np.full(len(i),part),i,j])
    return np.vstack(xx), np.vstack(nn), np.vstack(labels)


def all_cells():
    a, nr, _ = directed.recover(".", 32800, 25300)
    low = np.load(next(Path("lowerbound").rglob("complete-positive-lower-directed-cell-enclosures.npz")))
    X = np.vstack([a[:,:3], low["X"].reshape(-1,3)])
    N = np.vstack([-a[:,3:6], low["N"].reshape(-1,3)])
    e = np.r_[8*a[:,12]+3*a[:,13], 8*low["position_error"].reshape(-1)+3*low["normal_error"].reshape(-1)]
    err = np.broadcast_to(e, (len(X),)).astype(np.int64)
    return 8*X+3*N, 8*X-3*N, err


@njit
def price(v, C, err, boxes, order, threshold, far):
    accept = np.ones(len(v), np.int8)
    counts = np.zeros(3,np.int64)
    for i in range(len(v)):
        stack = np.empty(128,np.int64); stack[0]=0;head=1
        while head and accept[i]:
            head -= 1; node = boxes[stack[head]]
            d2 = 0
            for k in range(3):
                if far:
                    d = max(abs(v[i,k]-node[k]), abs(v[i,k]-node[k+3]))
                else:
                    d = max(0, node[k]-v[i,k], v[i,k]-node[k+3])
                d2 += d*d
            if (far and d2<=threshold*threshold) or (not far and d2>=threshold*threshold):
                counts[0]+=1; continue
            if node[6]:
                stack[head]=node[7]; stack[head+1]=node[8];head+=2
            else:
                for j in range(node[7],node[8]):
                    p = order[j];d2=0
                    for k in range(3):
                        t=v[i,k]-C[p,k];d2+=t*t
                    lim = threshold-err[p] if far else threshold+err[p]
                    counts[1]+=1
                    if (far and (lim<0 or d2>lim*lim)) or (not far and d2<lim*lim):
                        accept[i]=0;counts[2]+=1;break
    return accept,counts


def diam(points):
    q = points[ConvexHull(points).vertices]
    return max(float(cdist(v,q).max()) for v in np.array_split(q,max(1,len(q)//96)))


def main():
    OUT.mkdir(exist_ok=True)
    global subsimplices, circles
    subsimplices,circles = picked_functions("shared.py", ("subsimplices","circles"))
    dual, = picked_functions("shared.py", ("dual_envelope",))
    spatial, compress = picked_functions("fill.py", ("spatial_candidates","compress"))
    disks = physical()
    print("ACTUAL_TWO_DISK_LAYOUT",[(a.shape,b.shape) for a,b in disks],flush=True)
    B, I, er = all_cells()
    trees = [directed.tree(c,er) for c in (B,I)]
    closed = [cKDTree(c/S) for c in (B,I)]
    threshold = int(2*R*S)
    def safe(candidates):
        vals = np.unique(np.rint(candidates*1e6).astype(np.int64)*8,axis=0)
        vals = vals[closed[0].query(vals/S)[0]>2*R]
        for j, (C, bound, far) in enumerate(((B,threshold+8,False),(I,23600000-8,True))):
            good,stat=price(vals,C,er,*trees[j],bound,far)
            print("INTEGER_ADDED_SITE_ALL_CELLS",j,len(vals),stat.tolist(),flush=True)
            vals=vals[good>0]
        return vals/S
    X,N,labels=regular_samples(disks,(4,3),(4,4)); A=X-R*N
    raw=spatial(A,.075)
    trial=np.vstack(list(raw.values()))
    # Include 3D cross-sections between different real up/down inward centers.
    rng=np.random.default_rng(262402)
    upper=A[labels[:,0]==0];lower=A[labels[:,0]==1]
    v=upper[rng.integers(len(upper),size=65000)]
    w=lower[rng.integers(len(lower),size=65000)]
    t=rng.uniform(.005,.995,(len(v),1))
    trial=np.vstack((trial,(1-t)*v+t*w))
    full=safe(compress(trial,.032))
    np.savez_compressed(OUT/"all-certifiably-admissible-added-sites.npz",fill=full,
                        bare_pair_lower_bound=1.18,required_reach=.370,hard_metrics_are_distinct=True)
    rows=[]
    for index,(rs,us,spacing) in enumerate([((4,3),(4,4),.10),((2,2),(4,4),.075),
                                           ((2,2),(4,4),.045),((2,2),(2,2),.04)]):
        X,N,labels=regular_samples(disks,rs,us)
        A=X-R*N; fill=compress(full,spacing)
        # Whole hard/hard D<3.70 by the prior directed sphere checks.
        # All extra-to-hard D prices above use the complete directed hard centers.
        # Additional centers have dyadic-independent integer-microunit coordinates.
        filldiam=diam(fill) if len(fill)>4 else 0.
        sites=np.vstack((A,fill)); rec,data=dual(sites,R,3817+index,retain=True)
        D=diam(sites)+2*R
        print("WHOLE_REFERENCE",index,len(sites),len(fill),filldiam, D,rec["global_gradient_radius"],
              rec["maximum_active_variance"],rec["finite_topology"],flush=True)
        rec.update(index=index,sites=len(sites),hard=len(A),filled=len(fill),diameter=D,
                   fill_pair_diameter=filldiam,continuous_input_D_upper=max(3.70,filldiam+2*R+2e-10))
        rows.append(rec)
        np.savez_compressed(OUT/f"whole-two-positive-exit-skin-{index}.npz",A=data["A"],unperturbed=sites,
                            R=R,T=data["T"],hardX=X,hardN=N,material_labels=labels,fill=fill,
                            maximum_perturbation=rec["max_input_displacement"])
        (OUT/"all-complete-skins.json").write_text(json.dumps(rows,indent=2))
        worst=rec["top_cells"][0]["ids"];print("WORST_ACTUAL_SITES",index,sites[worst].tolist(),flush=True)

if __name__=="__main__":main()
