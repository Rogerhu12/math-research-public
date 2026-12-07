"""Simultaneous metric and thickness tests on the actual registered P4 material surface."""
import itertools
import json
import math
import time
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q, read, root


def idiv_ceil(a,b):
    return -np.floor_divide(-a,b)


def length_scales(values,up):
    # Avoid multiplying a world length in lattice units by a trillion in int64.
    values=np.asarray(values,dtype=np.int64)
    corr=idiv_ceil(values*1000002,10**12)
    return values+corr if up else np.maximum(0,values-corr)


def chord_table(length,radius,upper):
    # The scalar is monotone in intrinsic length and in the reach lower bound.
    # Price in bins with directed endpoints, and use Arb only once per distinct bin.
    ctx.prec=112
    width=512
    labels=idiv_ceil(length,width) if upper else np.floor_divide(length,width)
    table=np.zeros(int(labels.max())+1,np.int64)
    for label in np.unique(labels):
        a=arb(int(label)*width)/(2*radius)
        if a>=arb.pi()/2:
            c=arb(2*radius)
        elif a<arb.pi()/2:
            c=2*radius*a.sin()
        else:
            raise ArithmeticError("unresolved antipodal threshold")
        if upper:
            v=math.ceil(float(c.upper()))+1
            assert arb(v)>=c
        else:
            v=max(0,math.floor(float(c.lower()))-1)
            assert arb(v)<=c
        table[label]=v
    return table[labels]


def integer_bank(bank,radius):
    stride=np.r_[np.arange(0,256,24),248,253,255]
    X=bank["X"][stride,::8,:].reshape(-1,3).astype(np.int64)
    N=bank["N"][stride,::8,:].reshape(-1,3).astype(np.int64)
    errors=bank["eX_N"][stride,::8,:].reshape(-1,2).astype(np.int64)
    # Nearest-grid rounding of XYZ contributes at most one lattice unit in Euclidean norm.
    errs=idiv_ceil(Q*errors[:,0]+radius*errors[:,1],10**8)+1
    C=np.vstack([(Q*X+sign*radius*N+50000000)//10**8 for sign in (1,-1)])
    return C,np.tile(np.maximum(0,radius-errs),2),np.tile(radius+errs,2)


def geometry_arrays(f,fl,rad_outer,rad_inner):
    i=f["edge_from"];j=f["edge_to"];hard=f["hard_target"]
    n=len(f["material_index"]); aa,bb=np.triu_indices(n,1)
    U=np.r_[f["hard_upper"].ravel(),f["free_upper"][aa,bb]]
    L=np.r_[fl["new_material_rim_lower"].ravel(),fl["new_material_pair_lower"][aa,bb]]
    er=np.r_[np.tile(f["hard_error"][-1],n),np.zeros(len(aa),np.int64)]
    small=chord_table(length_scales(L,False),rad_outer,False)
    large=chord_table(length_scales(U,True),rad_inner,True)
    # Necessary and sufficient shells bracket the one-ppm geometric test; the sufficient upper distance
    # here is the true initial lower distance, so it enforces shortness without a relaxation in that direction.
    return i,j,hard,length_scales(U,True)+er,np.maximum(0,small-er),L-er,large+er


def norm_sq(a):
    return np.einsum("...k,...k->...",a,a)


def diameter_witness(q,e):
    m=0
    winner=None
    for lo in range(0,len(q),64):
        d=root(norm_sq(q[lo:lo+64,None,:]-q[None,:,:]),False)-e[lo:lo+64,None]-e[None,:]
        ind=np.unravel_index(int(d.argmax()),d.shape)
        if int(d[ind])>m:
            m=int(d[ind]);winner=[int(ind[0]+lo),int(ind[1])]
    return m,winner


def signed_prices(Y,i,j,hard,C,upper,lower,normal,nlo):
    d=Y[i].copy();d[hard]-=C[j[hard]];d[~hard]-=Y[j[~hard]]
    sq=norm_sq(d)
    high=root(sq,True)-upper
    low=lower-root(sq,False)
    nv=np.empty(len(Y),np.int64);who=np.empty(len(Y),np.int64)
    for k in range(len(Y)):
        a=nlo-root(norm_sq(Y[k]-normal),False)
        who[k]=int(a.argmax());nv[k]=a[who[k]]
    return np.r_[high,low,nv],who


def adjust(Y,arrays,normal,nlo,budget):
    i,j,hard,C,upper,lower=arrays
    n=len(Y);m=len(i);trust=.14
    signed,nearest=signed_prices(Y,i,j,hard,C,upper,lower,normal,nlo)
    history=[]
    best=Y.copy()
    for step in range(budget):
        worst=int(signed.max())
        if worst<=-2:
            break
        pick=np.argsort(-signed)[:min(2500,len(signed))]
        near=pick//m
        active=pick[pick<2*m]
        ed=active%m
        second=ed[~hard[ed]]
        d=Y[i[ed]].copy();d[hard[ed]]-=C[j[ed][hard[ed]]];d[~hard[ed]]-=Y[j[ed][~hard[ed]]]
        u=d/np.maximum(1,np.sqrt(norm_sq(d)))[:,None]
        u[active>=m]*=-1
        t=pick[pick>=2*m]-2*m
        dr=Y[t]-normal[nearest[t]]
        v=-dr/np.maximum(1,np.sqrt(norm_sq(dr)))[:,None]
        rr=[];cc=[];vv=[]
        for k in range(3):
            rr.extend([np.arange(len(ed)),np.flatnonzero(~hard[ed]),len(ed)+np.arange(len(t))])
            cc.extend([3*i[ed]+k,3*j[second]+k,3*t+k])
            vv.extend([u[:,k],-u[~hard[ed],k],v[:,k]])
        rc=np.r_[active,t+2*m]
        rr.append(np.arange(len(rc)));cc.append(np.full(len(rc),3*n));vv.append(-np.ones(len(rc)))
        A=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(len(rc),3*n+1)).tocsr()
        obj=np.zeros(3*n+1);obj[-1]=1
        sol=linprog(obj,A_ub=A,b_ub=-signed[rc]/Q,bounds=[(-trust,trust)]*(3*n)+[(None,None)],method="highs")
        if not sol.success:
            history.append([step,str(sol.message)]);break
        delta=sol.x[:-1].reshape(n,3)*Q
        # Columns invisible to active rows should not take a random box endpoint from the LP.
        null_axes=np.asarray(abs(A[:,:3*n]).sum(axis=0)).ravel()==0
        delta.ravel()[null_axes]=0.
        accepted=False
        for scale in (1,.5,.25,.125,.0625,.03125):
            cand=Y+np.rint(scale*delta).astype(np.int64)
            new,who=signed_prices(cand,i,j,hard,C,upper,lower,normal,nlo)
            if np.sort(new)[-1]<worst:
                Y=cand;best=cand.copy();signed=new;nearest=who;accepted=True;break
        history.append([step,worst/Q,float(sol.fun),float(scale) if accepted else 0,trust])
        if accepted:
            if scale>=.5:trust=min(.21,1.17*trust)
        else:
            trust*=.34
            if trust<.001:break
    return best,signed,nearest,history


def box_outer(C,upper,lower,normal,normal_lower,depth):
    # One local grid per free label. Parents are retained if the declared work cap is reached.
    shifts=np.array(list(itertools.product((-1,1),repeat=3)),np.int64)
    grids=[];notes=[]
    for U,V in zip(upper,lower):
        low=np.max(C-U[:,None],axis=0);hi=np.min(C+U[:,None],axis=0)
        if np.any(low>hi):
            grids.append((np.zeros((0,3),np.int64),0));notes.append([0,0]);continue
        H=1
        while 2*H<int(np.max(hi-low))+4:H*=2
        center=((low+hi)//2)[None,:]
        co=np.vstack([C,normal])
        limit=np.r_[V,normal_lower]
        count=0
        for level in range(depth):
            if len(center)>2400 or H<2:
                break
            H//=2
            children=(center[:,None,:]+H*shifts[None,:,:]).reshape(-1,3)
            keep=[]
            for k in range(0,len(children),160):
                x=children[k:k+160]
                dist=abs(x[:,None,:]-C[None,:,:])
                ok=np.all(norm_sq(np.maximum(0,dist-H))<=U[None,:]**2,axis=1)
                x=x[ok]
                # The material lower balls and each genuine signed normal ball must all be avoided.
                for p in range(0,len(co),192):
                    if not len(x):break
                    dist=abs(x[:,None,:]-co[None,p:p+192,:])
                    ok=np.all(norm_sq(dist+H)>=limit[None,p:p+192]**2,axis=1)
                    x=x[ok]
                keep.append(x)
            center=np.vstack(keep);count+=len(children)
            if not len(center):break
        grids.append((center,H));notes.append([count,len(center)])
    return grids,notes


def main(cfg,out):
    ti=time.perf_counter()
    fl=read("transfer.zip",cfg["transfer"],"true-first-last-material-distance-transfer-and-coupled-placement.npz")
    f=read("coupled.zip",cfg["coupled"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz")
    patch=read("patch.zip",cfg["patch"],"joint-continuous-translations-of-real-free-material-neighborhoods-with-the-full-moving-hard-disk.npz")
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    q=np.vstack([f["initial_coordinate"],f["hard_center"][0]])
    err=np.r_[f["initial_error"],f["hard_error"][0]]
    dl,wp=diameter_witness(q,err)
    r0=dl//10
    r1=math.ceil(Fraction(812,1000)*Q)
    i,j,hard,U,V,ui,vi=geometry_arrays(f,fl,r0,r1)
    C=f["hard_center"][-1];n=len(f["material_index"]);k=len(C)
    normal,nlo,nhi=integer_bank(bank,r0)
    normali,small,nli=integer_bank(bank,r1)
    seeds=[fl["phase8_positions"],patch["center_positions"][-1],f["phase8_role0_position"],q[:n]]
    ret=[];fields=dict(initial_diameter_pair=wp,diameter_coordinate=q[wp],diameter_error=err[wp],lower_radius=r0,
        upper_radius=r1,necessary_metric_upper=U,necessary_reach_lower=V,sufficient_short_upper=ui,sufficient_reach_lower=vi,
        normal_center_outer=normal,normal_exclusion_radius=nlo,normal_center_inner=normali,normal_required_radius=nli)
    for role,(upper,lower,nn,nr) in enumerate(((U,V,normal,nlo),(ui,vi,normali,nli))):
        best=None;reports=[]
        for j0,s0 in enumerate(seeds):
            scores,who=signed_prices(s0,i,j,hard,C,upper,lower,nn,nr)
            record=[float(scores[:len(i)].max()/Q),float(scores[len(i):2*len(i)].max()/Q),float(scores[2*len(i):].max()/Q)]
            reports.append(record)
            if best is None or int(scores.max())<best[0]:best=(int(scores.max()),s0)
        Y,score,who,history=adjust(best[1],(i,j,hard,C,upper,lower),nn,nr,cfg["steps"])
        fields[f"position_{role}"]=Y;fields[f"signed_violation_{role}"]=score;fields[f"normal_index_{role}"]=who
        ret.append(dict(role=role,initial_check=reports,remaining=[int(score[:len(i)].max())/Q,int(score[len(i):2*len(i)].max())/Q,
            int(score[2*len(i):].max())/Q],history=history))
        if role==0:seeds=seeds+[Y]
        print("ACTUAL_REACH_PLACEMENT",role,ret[-1]["remaining"],len(history),flush=True)
    grids,notes=box_outer(C,U[:n*k].reshape(n,k),V[:n*k].reshape(n,k),normal,nlo,cfg["depth"])
    starts=np.r_[0,np.cumsum([len(x) for x,_ in grids])]
    fields.update(box_start=starts,box_centers=np.vstack([x for x,_ in grids]),box_halfwidth=np.array([v for _,v in grids]))
    np.savez_compressed(out/"actual-metric-and-thickness-spatial-placements-and-certified-outer-boxes.npz",**fields)
    result=dict(free=n,hard=k,edges=len(i),outward_normal_balls=len(normal),initial_diameter_lower=dl/Q,diameter_pair=wp,
        necessary_radius=r0/Q,sufficient_radius=r1/Q,accepted_separate_boxes=int(starts[-1]),empty_labels=np.where(np.diff(starts)==0)[0].tolist(),
        inspected_boxes=sum(x[0] for x in notes),roles=ret,seconds=time.perf_counter()-ti)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("ACTUAL_NONREAL_REACH_SUMMARY",json.dumps({a:b for a,b in result.items() if a!="roles"}),flush=True)


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
