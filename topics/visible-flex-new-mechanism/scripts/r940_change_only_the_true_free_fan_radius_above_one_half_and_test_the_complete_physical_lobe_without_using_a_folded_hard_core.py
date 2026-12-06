"""Only new physical fan radii; the original hard disk and static lid stay fixed.

For R > 1/2 the hard disk's full inward R-parallel is not a graph.
No old solid-core theorem is used here. This driver evaluates the actual five
surface pieces and all six signed finite ball orders on each new input.
"""
from pathlib import Path
import argparse,json,time,hashlib
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from sewn_native import Lobe
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base

def field(w,nr,nu,shift):
    parts=[];labels=[]
    for i in range(1,6):
        W=w.W[i];s=W*(1-np.cos(np.pi*np.linspace(0,1,nr)))/2
        extra=[0.,W]
        if i==4:
            for p in [w.ps+.002,w.ps+.003,w.c["core_neck"]+w.c["planar_ramp"]]:
                if w.ps<p<w.c["rho"]:extra.append(W*(w.c["rho"]-p)/(w.c["rho"]-w.ps))
        if i==5:
            extra.extend([w.end-w.cut,w.W[i]-w.c["ramp"],w.W[i]-w.c["ramp"]/2])
        s=np.unique(np.r_[s,extra])
        u=2*np.pi*(np.arange(nu)+shift)/nu
        x,a=np.meshgrid(s,u,indexing="ij");x=x.ravel();a=a.ravel()
        parts.append(w.raw(i,x,a).transpose(1,0,2))
        labels.append(np.column_stack((np.full(len(x),i),x,a)))
    return np.concatenate(parts,axis=1),np.concatenate(labels)
def evaluate(c,j,nr_h,nu_h,nmer):
    N,G,k,ar=base.geometry(j)
    if not all(np.all(np.isfinite(a)) for a in [j,N,G,k,ar]):raise ArithmeticError("nonfinite new physical surface")
    r=c["target_reach"];X=j[0];S={s:X+s*r*N for s in (-1,0,1)}
    trees={s:cKDTree(P) for s,P in S.items()}
    HX,HN=base.hard(c,nr_h,nu_h)
    hard={s:cKDTree(HX+s*r*HN) for s in(-1,0,1)}
    tab=base.meridians(c,nmer)
    orders=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2))
    rows=[]
    for a,b,f in orders:
        ds,ix=trees[b].query(S[a]);dh,jh=hard[b].query(S[a])
        dl=base.near_static(S[a],tab[b])
        i=int((ds-f*r).argmin());ii=int((dh-f*r).argmin())
        rows.append(dict(order=[a,b,f],self=float(ds[i]-f*r),self_pair=[i,int(ix[i])],
            upper=float(dh[ii]-f*r),upper_pair=[ii,int(jh[ii])],lower=float((dl-f*r).min())))
    joined=np.r_[S[-1],HX-r*HN]
    hull=joined[ConvexHull(joined).vertices]
    maxd=0.;pair=None
    for lo in range(0,len(joined),128):
        d=joined[lo:lo+128,None]-hull[None]
        dd=np.einsum("nma,nma->nm",d,d);ij=np.unravel_index(dd.argmax(),dd.shape)
        val=float(dd[ij])
        if val>maxd:maxd=val;pair=[lo+int(ij[0]),int(ij[1])]
    diameter=max(float(base.far_static(S[-1],c).max()),np.sqrt(maxd)+2*r)
    return dict(points=len(X),curvature=float(abs(k).max()),curvature_range=[float(k[:,0].min()),float(k[:,1].max())],
        minimum_area=float(ar.min()),orders=rows,diameter_upper_finite=float(diameter),
        compulsory_upper_free_ball_diameter_lower=float(np.sqrt(maxd)+2*r),pair=pair),N,k
def save(out,tag,c,j,labels,stat,N,k):
    np.savez_compressed(out/(tag+".npz"),actual=j,labels=labels,normal=N,curvature=k)
    (out/(tag+".json")).write_text(json.dumps(dict(parameters=c,result=stat),allow_nan=False,indent=2)+"\n")
def main(cfgfile,out):
    started=time.perf_counter();out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(cfgfile.read_text());parent=json.loads(Path("core.json").read_text());allrows=[]
    good=[]
    for R in cfg["new_fan_radii"]:
        c=dict(parent);c["offset_radius"]=R
        w=Lobe(c);c=w.c
        j,labels=field(w,cfg["first_radial"],cfg["first_angles"],.347)
        stat,N,k=evaluate(c,j,32,149,384)
        tag="new-R-"+str(R).replace(".","p")
        save(out,tag,c,j,labels,stat,N,k)
        vals=[z[t] for z in stat["orders"] for t in ("self","upper","lower")]
        passed=min(vals)>=-1e-8 and stat["curvature"]<1/c["target_reach"] and stat["diameter_upper_finite"]<c["diameter_limit"]
        row=dict(R=R,layout="first",passed_finite=passed,**stat);allrows.append(row)
        print("NEW_RADIUS",json.dumps(row,allow_nan=False),flush=True)
        if passed:good.append(R)
        (out/"new-radius-history.json").write_text(json.dumps(allrows,allow_nan=False,indent=2)+"\n")
    if good:
        R=max(good);c=dict(parent);c["offset_radius"]=R;w=Lobe(c);c=w.c
        j,labels=field(w,cfg["held_radial"],cfg["held_angles"],.711)
        stat,N,k=evaluate(c,j,64,307,768)
        save(out,"largest-new-positive-held",c,j,labels,stat,N,k)
        row=dict(R=R,layout="held",**stat);allrows.append(row)
        print("NEW_RADIUS_HELD",json.dumps(row,allow_nan=False),flush=True)
    summary=dict(scope="actual new piecewise C1 images; no continuous tube or common metric is inferred",
        new_inputs=cfg["new_fan_radii"],first_positive=good,seconds=time.perf_counter()-started,results=allrows,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/"summary.json").write_text(json.dumps(summary,allow_nan=False,indent=2)+"\n")
    print("NEW_RADIUS_RESULT",json.dumps(summary,allow_nan=False),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(a.config,a.out)
