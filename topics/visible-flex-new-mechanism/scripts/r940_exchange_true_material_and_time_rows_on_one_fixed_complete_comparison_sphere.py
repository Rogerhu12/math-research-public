"""Exchange physical direction, geometry, and time rows on complete registered spheres."""
from r940_update_the_real_calibrated_time_slices_with_all_tangent_directions_and_both_signed_curvature_rows import (
    Sphere, curvature_rows, direction_rows, measured, mirror_length_rows, UNIT)
from scipy import sparse
from scipy.optimize import linprog
from pathlib import Path
import json
import numpy as np


def time_weights(t, knots):
    result = np.zeros((len(t),len(knots)))
    for i,x in enumerate(t):
        right=np.searchsorted(knots,x,side="right")
        if right==len(knots):
            result[i,-1]=1.
        else:
            left=right-1
            weight=(x-knots[left])/(knots[right]-knots[left])
            result[i,left]=1-weight
            result[i,right]=weight
    return result


def state(s, poses, weight, c, mask):
    y=[a+s.apply(z) for a,z in zip(poses,weight@c)]
    return y,[measured(s,q,mask) for q in y]


def real_cost(records):
    return max(x['training'] for x in records)


def block(s, poses, slopes, delta, mask, objectives, fixed_radius):
    # Keep the change at the symmetric middle exactly zero. One block can
    # affect real poses at several clocks including unsampled coefficient times.
    unit=np.ones(s.offsets[-1])
    changed=np.flatnonzero(slopes>0)
    old=real_cost([objectives[i] for i in changed])
    mat=[];rhs=[];focal=[];caps=[];eq=[];er=[]
    for i in changed:
        q=poses[i]
        active=np.flatnonzero(mask)[::37]
        D,v=direction_rows(s,q,mask,active)
        mat.append(slopes[i]*D);rhs.append(v)
        K,b=curvature_rows(s,q,mask)
        if len(b):
            focal.append(slopes[i]*K);caps.append(np.where(b>=0,b,.15*b))
        mirrors,lengths=mirror_length_rows(s,q)
        eq.append(slopes[i]*mirrors)
        er.extend(np.zeros(len(lengths)))
    D=sparse.vstack(mat,format="csr")
    inequality=[sparse.hstack((D,-np.ones((D.shape[0],1))),format="csr")]
    right=[np.concatenate(rhs)]
    if focal:
        K=sparse.vstack(focal,format="csr")
        inequality.append(sparse.hstack((K,sparse.csr_matrix((K.shape[0],1))),format="csr"))
        right.append(np.concatenate(caps))
    C=sparse.vstack([s.C]+eq,format="csr")
    right_eq=np.r_[np.zeros(s.C.shape[0]),er]
    answer=linprog(np.r_[np.zeros_like(unit),1.],
        A_ub=sparse.vstack(inequality,format="csr"),b_ub=np.concatenate(right),
        A_eq=sparse.hstack((C,sparse.csr_matrix((C.shape[0],1))),format="csr"),
        b_eq=right_eq,bounds=[(-delta,delta)]*len(unit)+[(0.,None)],method="highs",
        options={"time_limit":115.})
    if answer.x is None:
        return None,[]
    d=UNIT*answer.x[:-1]
    field=s.apply(d)
    for a in (1.,.6,.3,.12,.045,.015):
        test=[measured(s,poses[i]+a*slopes[i]*field,mask) for i in changed]
        if real_cost(test)>=old-.00015:
            continue
        if any(x['focus']>max(1.,objectives[i]['focus']+1.e-9) or
               x['flow_margin']<min(0.,objectives[i]['flow_margin']-1.e-9)
               for x,i in zip(test,changed)):
            continue
        if changed[0]==0 and fixed_radius and test[0]['radius']>max(1.49324,objectives[0]['radius']+1.e-9):
            continue
        return a*d,[old,real_cost(test),max(x['validation'] for x in test),float(a)]
    return None,[]


def main():
    data=np.load("actual-calibrated-time-slices.npz",allow_pickle=False)
    t,r,p=data["time"],data["radius"],data["angle"]
    raw=data["registered"]
    exch=raw[0][:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]
    s=Sphere(np.stack([raw[0],raw[-1],exch]),r,p,.16)
    original=[y.reshape(6,3,-1) for y in raw]
    ia,ib=np.indices((len(r),len(p)))
    validate=((ia+2*ib)%5==2).ravel()
    validate[[0,len(p)-1]]=False
    train=~validate
    knot_indices=np.array([0,2,4,6,8,10,12,14,15])
    weights=time_weights(t,t[knot_indices])
    prior=np.load("whole-time-surface-controls.npz",allow_pickle=False)
    assert np.array_equal(prior["time"],t[knot_indices])
    c=prior["coefficients"].copy()
    assert np.max(abs(c[-1]))==0.
    poses,values=state(s,original,weights,c,train)
    print("COMMON_TIME_INITIAL",json.dumps(values),flush=True)
    # Each half controls the same registered material of its own hemisphere.
    # The opposite half of the full motion follows by the prescribed exchange.
    summary=[]
    for sweep,delta in enumerate((5.,3.,2.)):
        score=sorted(range(len(c)-1),key=lambda j:-real_cost([values[i] for i in np.flatnonzero(weights[:,j])]))
        for j in score:
            d,report=block(s,poses,weights[:,j],delta,train,values,True)
            if d is None:
                continue
            c[j]+=d
            field=s.apply(d)
            for i in np.flatnonzero(weights[:,j]):
                poses[i]=poses[i]+weights[i,j]*field
                values[i]=measured(s,poses[i],train)
            summary.append([sweep,int(j),report])
            print("TRUE_BLOCK",json.dumps(summary[-1]),flush=True)
    print("COMMON_TIME_FINAL",json.dumps(values),flush=True)
    _,replay=state(s,original,weights,c,train)
    assert max(abs(x["training"]-y["training"]) for x,y in zip(replay,values))<1.e-6
    Path("common-time-caps.json").write_text(json.dumps({"initial_source":"whole-time-surface-controls.npz",
        "increments":summary,"global_training":real_cost(values),
        "global_held_space":max(v["validation"] for v in values),"actual_poses":values},indent=2))
    np.savez_compressed("common-time-caps.npz",knots=t[knot_indices],world=c,world_step=.16,
                        radius=r,angle=p)

if __name__=="__main__":
    main()
