"""Resolve the active center gaps of a changed physical cap before certifying its complete zero level."""
import io
import json
import math
import subprocess
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r940_install_the_entire_continuous_nonreal_hard_disk_in_the_lengthened_initial_cap_and_quantify_its_smooth_collar import Q,R,U,read,source
def rows(x):
    return np.einsum("ni,ni->n",x,x)
def oracle(grid,aa,ae,av,an,queries):
    with open("sites.bin","wb") as f:
        np.array([len(grid),len(aa),Q,ae,av,an,int(R*Q)],np.int64).tofile(f)
        grid.tofile(f)
    xx=np.rint(queries*Q).astype(np.int64)
    packet=np.array([len(xx)],np.int64).tobytes()+xx.tobytes()+np.zeros(1,np.int64).tobytes()
    ret=subprocess.run(["./continuous-oracle","sites.bin","stdin","stdout"],input=packet,stdout=subprocess.PIPE,check=True)
    v=np.frombuffer(ret.stdout,dtype=np.float64).reshape(-1,23)
    if len(v)!=len(queries) or not np.isfinite(v).all():raise ArithmeticError("inconsistent diagnostic oracle")
    return xx/Q,v
def centers_from(x,v,grid):
    ids=v[:,8:16:2].astype(int)
    ws=v[:,9:16:2]
    if not np.all(ws.sum(axis=1)==1) or np.any(ws<0):raise ArithmeticError("probabilities")
    sites=grid[np.maximum(ids,0)]/Q;means=np.einsum("ij,ijk->ik",ws,sites)
    candidates=[means]
    for j in range(4):
        present=ws[:,j]>0
        for t in (.12,.27,.45,.65,.80):
            candidates.append((1-t)*means[present]+t*sites[present,j])
    return np.vstack(candidates),means
def unique_spacing(x,spacing):
    # Selection only: the physical sites frozen below are the original selected coordinates.
    return np.unique(np.floor(x/spacing).astype(np.int64),axis=0,return_index=True)[1]
def main(c,out):
    start=time.perf_counter()
    bank=read("bank.zip",c["bank"],"directed-native-entire-disk-and-both-normal-centers.npz",["X","N","eX_N","cell_derivative_upper"])
    A,ae,av,an=source(bank,R,-1);B,be,bv,bn=source(bank,U,1)
    prior=read("changed.zip",c["changed"],"new-exact-free-sites-and-directed-cuts-of-the-modified-initial-cap.npz",["exact_free","new_directed_centers","sign","old_bad_world","old_bad_error"])
    assert int(prior["sign"])==1
    with zipfile.ZipFile("changed.zip") as archive:
        path=next(n for n in archive.namelist() if n.endswith("new-continuous-site-unresolved-boxes.txt"))
        pending=np.loadtxt(io.BytesIO(archive.read(path)),dtype=np.int64,ndmin=2)
    old=prior["exact_free"];free=old.copy();b_tree=cKDTree(B/Q)
    critical0=pending[:,2:5]/Q
    critical=critical0[unique_spacing(critical0,.033)]
    x=critical.copy();log=[]
    for j in range(5):
        grid=np.vstack([A,np.rint(free*Q).astype(np.int64)])
        z,v=oracle(grid,A,ae,av,an,x)
        if abs(v[:,0]).max()>2:raise ArithmeticError("bad seed bounds")
        for it in range(2):
            z,v=oracle(grid,A,ae,av,an,z-v[:,0,None]*v[:,1:4]/np.maximum(.1,rows(v[:,1:4]))[:,None])
        grad=np.sqrt(rows(v[:,1:4]))*float(R)
        selected=(abs(v[:,0])<.003)&(grad<.837)
        rec=dict(pass_index=j,probed=len(z),eligible=int(selected.sum()),minimum=float(grad.min()),maximum_zero_residual=float(abs(v[:,0]).max()))
        if not np.any(selected):
            log.append(rec);break
        proposals,means=centers_from(z[selected],v[selected],grid)
        # When the face center lies in a hard exterior exclusion, its segment to a DIFFERENT
        # nearby retained free center can cross back into the admissible set.
        _,ind=cKDTree(free).query(means,k=18)
        extra=[(1-f)*means+f*free[ind[:,i]] for f in (.18,.36,.6) for i in (1,5,10,17)]
        proposals=np.vstack([proposals,*extra])
        cand=np.rint(proposals*Q).astype(np.int64)
        cand=np.unique(cand,axis=0)
        safe=math.sqrt((1.9*Q+be+6)**2+bv)/Q
        harddist=b_tree.query(cand/Q)[0]
        olddist=cKDTree(grid/Q).query(cand/Q)[0]
        new=cand[(harddist>safe)&(olddist>.030)]
        if len(new):new=new[unique_spacing(new/Q,.043)]
        rec.update(proposed=int(len(cand)),added=int(len(new)))
        log.append(rec);print("ACTUAL_ACTIVE_CENTER_PASS",json.dumps(rec),flush=True)
        if not len(new):break
        free=np.vstack([free,new/Q]);x=critical
    f=np.rint(free*Q).astype(np.int64)
    for a,z in zip(free.ravel(),f.ravel()):
        n,d=float(a).as_integer_ratio()
        assert 2*abs(Q*n-int(z)*d)<=d
    pts=np.vstack([A,f]);np.savetxt("directed-exterior.txt",B,fmt="%d",header=str(len(B)),comments="")
    np.savetxt("directed-sites.txt",pts,fmt="%d",header=f"{len(pts)} {Q} {int(R*Q)} {len(A)} {ae} {av} {an} {be} {bv}",comments="")
    sf=out/"all-modified-center-cube-classifications.txt";pf=out/"all-modified-center-unresolved-world-boxes.txt"
    subprocess.run(["./wells-directed","directed-sites.txt",str(sf),str(pf)],check=True)
    ka=np.loadtxt("actual-admissible-free-sites.txt",dtype=np.int64,ndmin=2)
    keep=ka[:,0];assert np.array_equal(keep[:len(old)],np.arange(len(old)))
    final=free[keep]
    cert=sf.read_text().splitlines();hdr=list(map(int,cert[0].split()[1:]));bud=[list(map(int,y.split()[1:])) for y in cert if y.startswith("budget")]
    remain=[0,0]
    for l in pf.read_text().splitlines():
        if l:
            mask=int(l.split()[-1]);remain=[n+int(bool(mask&(1<<i))) for i,n in enumerate(remain)]
    np.savez_compressed(out/"whole-analytic-native-donor-with-the-new-variance-corrected-cap-sites.npz",nominal_native=A,exact_free=final,source_free_index=keep,
        preserved_inside_centers=prior["new_directed_centers"],old_bad_world=prior["old_bad_world"],old_bad_error=prior["old_bad_error"],Q=Q)
    result=dict(previous_source_count=len(old),new_retained_count=len(final)-len(old),old_bad_world_unchanged=False,passes=log,
        minimum_actual_hard_clearance=float(ka[:,1].min()/Q),diameter_upper=hdr[-1]/Q,targets=[x[-1]/Q for x in bud],unresolved=remain,seconds=time.perf_counter()-start)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("ACTUAL_MODIFIED_WELLS_CAP",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
