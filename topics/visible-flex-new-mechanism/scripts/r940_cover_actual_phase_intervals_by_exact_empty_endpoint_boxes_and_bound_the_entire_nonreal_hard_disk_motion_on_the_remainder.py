"""Full time slabs with a native phase-varying hard rim and a fixed unlabelled disk image."""
import hashlib
import json
import math
import sys
import time
import zipfile
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize_scalar
from flint import ctx
from r940_verify_a_single_free_point_obstruction_on_the_fixed_nonreal_sphere_by_exact_three_dimensional_box_certificates import (
    Q, ceil, load_checked, factored_rim, spheres, tree, replay
)
def radius_sources(cfg):
    nat=load_checked("bank",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    bank={k:nat[k] for k in ("X","N","eX_N","scale","cell_derivative_upper","radial_n","nu")}
    c=load_checked("prior",cfg["prior"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz")
    f=load_checked("transfer",cfg["transfer"],"true-first-last-material-distance-transfer-and-coupled-placement.npz")
    d=load_checked("distance",cfg["distance"],"whole-fixed-metric-boundary-distance-brackets.npz")
    idx=c["material_index"];a=c["source_angles"];pos=d["endpoint"][idx];er=d["query_error"][idx]
    v=[int(x)-int(y) for x,y in zip(pos[111],pos[143])]
    diam=math.isqrt(sum(x*x for x in v))-int(er[111])-int(er[143])
    assert diam==52958542 and np.array_equal(d["upper"][idx],c["hard_upper"])
    return bank,a,d["upper"][idx],f["new_material_rim_lower"],idx,diam
def cut_rows(base,center,E,A,gap):
    result=[]
    for row in base:
        sign,_,_,_,r,kind,j=row
        if kind>=2:result.append(tuple(row));continue
        k=int(A[j])
        radius=r+gap if kind==0 else max(0,r-gap)
        result.append((sign,*center[k],radius,kind,j))
    return result
def enough(base,center,E,A,gap,fast):
    """Preselect a smaller set of necessary rows. The arb upper search never replaces the integer leaf replay."""
    tab=np.asarray(base,np.int64)
    moving=tab[:,5]<2
    at=tab[moving,6].astype(int);columns=np.asarray(A)[at]
    tab[moving,1:4]=np.asarray(center,np.int64)[columns]
    # The incoming radii are built with the maximum native-coordinate error over all phase stations.
    # They can simply be widened for this time half-width.
    tab[moving,4]=np.maximum(0,tab[moving,4]+gap*tab[moving,0])
    upper=tab[:,0]==1
    ref=tab[upper][np.argmin(tab[upper,4])]
    delta=tab[:,1:4]-ref[1:4]
    dis=np.einsum("ij,ij->i",delta,delta)
    subset=upper|(dis<=(ref[4]+tab[:,4]+1)**2)
    rows=[tuple(map(int,r)) for r in tab[subset]]
    cert=tree(rows,26 if fast else 32,2500 if fast else 16000)
    if cert is None:return None
    leaves,sg,ids=replay(rows,cert)
    keep=sorted(set(ids)|{rows.index(tuple(cert[2]))})
    reindex={j:k for k,j in enumerate(keep)}
    rows2=[rows[j] for j in keep]
    seq=[[a,reindex[b] if a==-1 else b] for a,b in cert[3]]
    cert2=(*cert[:3],seq);leaves,sg,_=replay(rows2,cert2)
    return dict(lo=cert2[0],hi=cert2[1],root=cert2[2],tree=cert2[3],spheres=rows2,leaves=leaves,minimum_slack=sg)
def yaw_for(X,lo,hi):
    A=X[::4,::8].astype(float)*1.e-8
    ends=[np.roll(X,-i,axis=1)[::4,::8].astype(float)*1.e-8 for i in (lo,hi)]
    def fun(a):
        c=math.cos(a);s=math.sin(a)
        T=A.copy()
        T[:,:,0]=c*A[:,:,0]-s*A[:,:,1];T[:,:,1]=s*A[:,:,0]+c*A[:,:,1]
        return max(float(np.max(np.sum((T-b)**2,axis=2))) for b in ends)
    angles=np.linspace(-1.6,1.6,29);pick=int(np.argmin([fun(a) for a in angles]))
    z=minimize_scalar(fun,bounds=(angles[max(0,pick-1)],angles[min(len(angles)-1,pick+1)]),method="bounded").x
    return int(round(4096*math.tan(float(z)/2)))
def support_cap(bank,lo,hi):
    X=bank["X"];er=bank["eX_N"][:,:,0]
    m=4096;n=yaw_for(X,lo,hi);den=m*m+n*n;c=m*m-n*n;s=2*m*n
    R=X.copy()
    R[:,:,0]=(c*X[:,:,0]-s*X[:,:,1]+den//2)//den
    R[:,:,1]=(s*X[:,:,0]+c*X[:,:,1]+den//2)//den
    # This single actual spatial rotation is enough for an upper bound for every hard-only set of marks.
    max_upper=0
    for j in (lo,hi):
        D=np.roll(X,-j,axis=1)-R;ds=np.einsum("ijk,ijk->ij",D,D)
        val=np.floor(np.sqrt(ds)).astype(np.int64)
        val+=np.where(val*val<ds,1,0)
        assert np.all(val*val>=ds)
        max_upper=max(max_upper,int(np.max(val+er+np.roll(er,-j,axis=1)))+1)
    b=bank["cell_derivative_upper"]
    hp=F(1,64);hu=F(2*355,113*1024)
    space=max((hp*hp*int(row[2])+hu*hu*int(row[3]))/4 for row in b)
    time_reserve=F(24*10**8,8)*(hu*(hi-lo))**2
    ub=max_upper+math.ceil(space+time_reserve)
    return dict(start=lo,end=hi,rotation_tangent=[n,m],discrete_upper_1e8=max_upper,
        material_and_phase_allowance_1e8=math.ceil(space+time_reserve),entire_hard_displacement_upper_1e8=ub)
def main(cfg,out):
    tic=time.perf_counter();ctx.prec=144;bank,A,U,L,indices,diam=radius_sources(cfg)
    cert_name="directed-closed-cube-tree-impossible-p4-material-point-80.json"
    raw=Path("certificate.zip").read_bytes();ds=cfg["certificate"]
    assert [len(raw),hashlib.sha256(raw).hexdigest()]==ds
    with zipfile.ZipFile(Path("certificate.zip")) as f:
        nm=next(p for p in f.namelist() if p.split("/")[-1]==cert_name);data=f.read(nm)
    assert hashlib.sha256(data).hexdigest()=="6e072f5700923e5be055d3cafecde5483645212d7cdadbf054f912ed0095e8cd"
    (out/cert_name).write_bytes(data)
    print("PRIOR_FIVE_BALLS",data.decode(),flush=True)
    t0=json.loads(data)
    pts,e=factored_rim(bank,0);em=max(e)
    radius=diam//10
    originals={label:spheres(bank,pts,[em]*1024,A,U[label],L[label],radius,3) for label in cfg["labels"]}
    spec={(x[5],x[6]) for x in t0["spheres"]}
    reduced={k:[r for r in originals[k] if (r[5],r[6]) in spec] for k in cfg["labels"]}
    proofs=[];hard=[];unresolved=[]
    for lo in range(0,128,8):
        stack=[(lo,lo+8)]
        while stack:
            left,right=stack.pop()
            # Price the whole hard motion first. A sufficiently small upper can remove the need for a high-cost geometric test.
            bound=support_cap(bank,left,right)
            if bound["entire_hard_displacement_upper_1e8"]*10*Q<3*diam*10**8:
                hard.append(bound);continue
            mid=(left+right)//2
            C=pts[mid:]+pts[:mid]
            g=ceil(Q*4*2*355*max(mid-left,right-mid),113*1024)
            found=None
            for small in (True,False):
                for k in cfg["labels"]:
                    if small and k!=80:continue
                    proof=enough((reduced if small else originals)[k],C,[em]*1024,A,g,small)
                    if proof is not None:
                        found=(k,proof);break
                if found:break
            if found:
                k,proof=found;proof.update(start=left,end=right,reference=mid,allowance=g,label=k,material_index=int(indices[k]),work_radius=radius)
                proofs.append(proof);continue
            if right-left>1:
                cut=(left+right)//2;stack.extend([(cut,right),(left,cut)])
            else:
                unresolved.append(bound)
    coverage=sorted([(b["start"],b["end"],"covered by upper hard displacement") for b in hard]+
        [(b["start"],b["end"],"impossible endpoint") for b in proofs]+[(b["start"],b["end"],"unresolved") for b in unresolved])
    assert coverage[0][0]==0 and coverage[-1][1]==128
    assert all(a[1]==b[0] for a,b in zip(coverage,coverage[1:]))
    out.joinpath("complete-continuous-phase-reach-exclusions.json").write_text(json.dumps(proofs,separators=(",",":")))
    out.joinpath("single-rigid-motion-upper-bounds-for-all-hard-points-at-all-other-phases.json").write_text(json.dumps(hard+unresolved,separators=(",",":")))
    audit=dict(coverage=coverage,hard_only_count=len(hard),impossible_count=len(proofs),unresolved=unresolved,
        hard_sup= max([b["entire_hard_displacement_upper_1e8"]/1.e8 for b in hard],default=0),
        exactly_replayed_leaves=sum(b["leaves"] for b in proofs),diameter_lower=diam/Q,seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(audit,indent=2));print("CLOSED_PHASE_RIM_AND_MACRO",json.dumps(audit),flush=True)

if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
