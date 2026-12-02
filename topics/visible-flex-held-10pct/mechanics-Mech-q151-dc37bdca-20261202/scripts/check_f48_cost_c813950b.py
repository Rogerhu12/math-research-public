import argparse,gc,hashlib,json,os,resource,time
from types import SimpleNamespace
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from amplitude_free_spline import FreeShell,_meridians,_basis,E,NU
from amplitude_native_quadrature import NativeQuadrature
from amplitude_native_tangent import block_hessians
from q151_geometry import Q151Geometry

parser=argparse.ArgumentParser(description="Count storage and time small material blocks; no equilibrium solve")
parser.add_argument("--cache",required=True,type=Path)
parser.add_argument("--out",required=True,type=Path)
args=parser.parse_args()
cache=args.cache
geo=Q151Geometry.from_cache(cache)
cfg=dict(angular_rule="cell_gauss",angular_cells=64,angular_order=4,radial_common_n=48,peak_n_angle=512)
rule=NativeQuadrature(geo,4,256,cfg)
hs=.1;out=[]
for n,m,stride in [(12,16,8),(24,32,4),(48,64,2),(48,64,4),(48,64,8),(48,64,16)]:
    rows=_meridians(n,4,geo,False,1,stride)
    nr=sum(len(r[2]) for r in rows)
    nq=nr*4*m
    cell_count=(n-1)*m+6
    rec=dict(n=n,m=m,source_stride=stride,n_points=nq,n_unknowns=cell_count*3+28,
             dense_natural_and_enrich_GiB=nq*6*3*26*8/2**30,
             initial_concat_existing_and_new_GiB=2*nq*6*3*26*8/2**30)
    if stride not in (8,4,2) or n==48 and stride!=2:
        out.append(rec);continue
    model=SimpleNamespace(geometry=geo,length=150/geo.height,n_meridian=n,n_angular=m,
            family_order=24,n=cell_count*3+28,h_mm=hs,cm=E*hs/(2*(1-NU**2)),cb=E*hs**3/(24*(1-NU**2)))
    times=[]
    for chart in ("shoulder","cap"):
        q,w,u,wu=rule.integration(chart,1)
        for at in (.2,.55,.8):
            start=int(len(q)*at)
            qr=q[start:start+4];wr=w[start:start+4]
            begin=time.perf_counter()
            natural,mats=FreeShell.evaluation_design(model,chart,1,qr,u)
            t1=time.perf_counter()
            H=next(block_hessians(model,[np.zeros(model.n)],natural,mats,np.outer(wr,wu).ravel()))
            t2=time.perf_counter()
            count=len(qr)*len(u)
            sparse_bpp=sum(mat.data.nbytes+mat.indices.nbytes+mat.indptr.nbytes for mat in mats[1:])/count
            times.append(dict(chart=chart,design_s=t1-begin,hkernel_s=t2-t1,nodes=count,
                          design_bytes_per_positive_node=sparse_bpp,partial_H_nnz=H.nnz))
            del H,mats,natural
    rec["native_sample_blocks"]=times
    out.append(rec)
    gc.collect()
n,m=48,64
t=-1+2*(np.arange(n)+.5)/n
u=2*np.pi*(np.arange(m)+.5)/m
S=_basis(t,np.ones(n),np.zeros(n),u,n,m,True)[0][::3,::3]
S.data.fill(1.)
A=(S.T@S).tocsc()
A.data.fill(1.)
nlocal=3*A.shape[0]
nnz=9*A.nnz+2*28*nlocal+28**2
K=sparse.diags(np.ravel(A.sum(1))+1)-A
f=splu(K.tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
LU=f.L.nnz+f.U.nnz
root=Path(__file__).resolve().parent
import amplitude_free_spline,amplitude_native_quadrature,amplitude_native_tangent
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
sources={Path(x.__file__).name:digest(Path(x.__file__)) for x in
         (amplitude_free_spline,amplitude_native_quadrature,amplitude_native_tangent)}
sources[Path(__file__).name]=digest(Path(__file__))
outdata=dict(scope="local wall-clock samples only; no full L48 solve or full L48 assembly",
             openblas_threads=os.getenv("OPENBLAS_NUM_THREADS"),script_sha256=sources,
             inputs={name:digest(cache/name) for name in
                 ("15391484434/tensor.npz","15391678210/cap-field.npz","joined/cartesian-cap-basis.npz")},
             rules=rule.metadata(),peak_RSS_MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,
             structural=dict(n=48,m=64,scalar_local_adjacency_nnz=A.nnz,
                 vector_H_upper_nnz=nnz,CSC_MiB=(12*nnz+4*(nlocal+29))/2**20,
                 scalar_surrogate_LU_nnz=LU,block_vector_factor_estimate_MiB=9*12*LU/2**20),
             configs=out)
args.out.parent.mkdir(parents=True,exist_ok=True)
args.out.write_text(json.dumps(outdata,indent=2)+"\n")
