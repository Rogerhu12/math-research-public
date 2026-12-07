"""Construct a new initial cap by changing its actual inner-site set at registered bad world neighborhoods."""
import hashlib
import io
import itertools
import json
import math
import os
import subprocess
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.spatial import cKDTree
from r940_install_the_entire_continuous_nonreal_hard_disk_in_the_lengthened_initial_cap_and_quantify_its_smooth_collar import (
    Q,R,U,source,read,isup
)

def sq(a):
    return np.einsum("...k,...k->...",a,a)
def far(x,sites):
    return isup(int(sq(sites-x).max()))
def near(x,sites):
    return int(sq(sites-x).min())
def candidate_points(q,sign):
    n=800
    az=np.arange(n)*np.pi*(3-math.sqrt(5));v=(np.arange(n)+.5)*2/n-1
    directions=np.column_stack([np.cos(az)*np.sqrt(1-v*v),np.sin(az)*np.sqrt(1-v*v),v])
    dirs=np.vstack([directions,np.eye(3),-np.eye(3)])
    # All floating vectors only select trial lattice centers. Every certificate uses their actual integer values.
    reach=float(R if sign==1 else U)
    centers=[np.rint(q[:,None,:]+Q*x*dirs[None,:,:]).astype(np.int64).reshape(-1,3)
             for x in np.arange(.06,reach-.025+.001,.055)]
    return np.unique(np.vstack(centers+[q]),axis=0)
def select(sign,q,e,hard,herr,hvar,allA,free):
    candidates=candidate_points(q,sign);tree=cKDTree(hard/Q)
    query=tree.query(candidates/Q,k=1)[0]*Q
    # KD nearest is a prescreen only; the accepted shortlist is independently checked against every nominal site.
    safe=math.sqrt((19*Q/10+herr+4)**2+hvar)
    candidates=candidates[query>safe]
    rad=int((R if sign==1 else U)*Q)
    if not len(candidates):
        return [],dict(considered=0,covered=0)
    ex=(np.linalg.norm((candidates[:,None,:]-q[None,:,:])/Q,axis=2)*Q)
    margin=rad-ex-e[None,:]-2
    protected=margin>=Q*.075
    remaining=np.ones(len(q),bool);chosen=[];counts=[]
    ftree=cKDTree(free/Q);verified=set()
    for j in range(len(q)):
        score=(protected&remaining).sum(axis=1)*10+np.max(np.where(remaining,margin/Q,-100),axis=1)
        score[score<10]=-1000
        order=np.argsort(-score)
        picked=False
        for ix in order[:800]:
            if score[ix]<10 or ix in verified:continue
            verified.add(int(ix));x=candidates[ix]
            actual=math.isqrt(max(0,near(x,hard)-hvar))-herr-1-19*Q//10
            if actual<2:continue
            if sign==1:
                # Any new site's distance to every old inside center is enclosed, including the continuous native class.
                # A separate exact diameter calculation follows after the sets have changed.
                if far(x,allA)+herr+4>6.335*Q:continue
            cover=np.array([rad-isup(int(sq(x-y)))-int(ey)-2 for y,ey in zip(q,e)])
            hits=(cover>=math.ceil(.075*Q))&remaining
            if not hits.any():continue
            cnt=len(ftree.query_ball_point(x/Q,1.90001))
            chosen.append(x.copy());counts.append(dict(cover=cover.tolist(),true_hard_center_clearance=actual,
                free_centers_in_cut=cnt));remaining[hits]=False;picked=True;break
        if not picked or not remaining.any():break
    return chosen,dict(considered=int(len(candidates)),covered=int(len(q)-remaining.sum()),records=counts)
def build(cfg,out):
    ti=time.perf_counter()
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz",["X","N","eX_N","cell_derivative_upper"])
    orig=read("body.zip",cfg["body"],"genuine-native-analytic-center-family-and-retained-free-sites.npz",["nominal_native","exact_free"])
    data=read("coupled.zip",cfg["prior"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz",["initial_coordinate","initial_error","material_index"])
    rows=cfg["selected"];q=data["initial_coordinate"][rows];er=data["initial_error"][rows]
    A,ae,av,an=source(bank,R,-1);B,be,bv,bn=source(bank,U,+1)
    assert np.array_equal(orig["nominal_native"],A)
    free0=orig["exact_free"];free=np.rint(free0*Q).astype(np.int64);combo=np.vstack([A,free])
    proposals=[]
    for side,hard,eh,ev in ((-1,A,ae,av),(1,B,be,bv)):
        centers,proof=select(side,q,er,hard,eh,ev,combo,free)
        selected=np.asarray(centers,dtype=np.int64).reshape(-1,3)
        keep=np.ones(len(free),bool)
        if side==-1:
            for v in selected:keep&=sq(free-v)>=(int((R+U)*Q)+2)**2
            actual=free0[keep]
        else:
            actual=np.vstack([free0,selected/Q])
        changed=len(free0)-len(actual) if side==-1 else len(actual)-len(free0)
        record=dict(sign=side,selected_centers=selected.tolist(),kept=int(len(actual)),changed=int(changed),**proof)
        print("NEW_PHYSICAL_CAP_OPTION",side,record["covered"],len(selected),changed,flush=True)
        proposals.append((record,actual,selected,keep))
    # Prefer protecting all diagnosed old neighborhoods, then choose the outer notch when both cover equally.
    # A new unsampled location may still obstruct the new metric.
    choices=[x for x in proposals if x[0]["changed"]>0 and x[0]["covered"]>0]
    ret=dict(old_bad_material_indices=data["material_index"][rows].tolist(),initial_world=q.tolist(),initial_error=er.tolist(),
        inputs=[x[0] for x in proposals],winner=None)
    if choices:
        best=max(choices,key=lambda t:(t[0]["covered"],t[0]["sign"]==-1))
        rec,actual,extra,keep=best
        assert np.all(np.isfinite(actual)) and len(actual)>1
        f=np.rint(actual*Q).astype(np.int64)
        for val,m in zip(actual.ravel(),f.ravel()):
            a,b=float(val).as_integer_ratio()
            assert 2*abs(Q*a-int(m)*b)<=b
        np.savez_compressed(out/"new-exact-free-sites-and-directed-cuts-of-the-modified-initial-cap.npz",exact_free=actual,nominal_free=f,
            old_kept_indices=np.where(keep)[0],new_directed_centers=extra,sign=rec["sign"],old_bad_world=q,old_bad_error=er)
        pts=np.vstack([A,f]);np.savetxt("directed-exterior.txt",B,fmt="%d",header=str(len(B)),comments="")
        np.savetxt("directed-sites.txt",pts,fmt="%d",header=f"{len(pts)} {Q} {int(R*Q)} {len(A)} {ae} {av} {an} {be} {bv}",comments="")
        sf=out/"new-continuous-site-cube-classifications.txt";pf=out/"new-continuous-site-unresolved-boxes.txt"
        subprocess.run(["./wells-directed","directed-sites.txt",str(sf),str(pf)],check=True)
        order=np.loadtxt("actual-admissible-free-sites.txt",dtype=np.int64,ndmin=2)
        if len(order)!=len(actual) or not np.array_equal(order[:,0],np.arange(len(actual))):
            raise ArithmeticError("new exact free class differs after independent directed hard separation")
        am=sf.read_text().splitlines();hdr=list(map(int,am[0].split()[1:]));bud=[list(map(int,y.split()[1:])) for y in am if y.startswith("budget")]
        remain=[0,0]
        for l in pf.read_text().splitlines():
            if l:
                mask=int(l.split()[-1]);remain=[n+int(bool(mask&(1<<j))) for j,n in enumerate(remain)]
        ret.update(winner=rec["sign"],new_diameter_upper=hdr[-1]/Q,exact_keep_clearance=int(order[:,1].min())/Q,
            new_budget_radii=[b[-1]/Q for b in bud],unresolved_boxes=remain)
    ret["seconds"]=time.perf_counter()-ti;(out/"summary.json").write_text(json.dumps(ret,indent=2))
    print("NEW_NONREAL_INITIAL_CAP",json.dumps({**ret,"inputs":[{k:v for k,v in o.items() if k!="records"} for o in ret["inputs"]]}),flush=True)

if __name__=="__main__":build(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
