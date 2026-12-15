"""Use small smooth real displacements at fixed comparison size on the whole recorded grid."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.optimize import minimize
from r940_update_the_real_calibrated_time_slices_with_all_tangent_directions_and_both_signed_curvature_rows import (
    Sphere, measured, curvature_rows, mirror_length_rows, direction_rows, UNIT)
from r940_continue_a_whole_material_sphere_from_its_physical_middle_and_its_exchanged_ends_in_world_cardinal_fields import rows


def regularizer(s,step):
    n=int(np.ceil(abs(s.M[0]).max()/step))+4
    lap=[]
    for k in range(3):
        active=np.unique(rows(s.M,k,step,n)[0].indices)
        index={int(q):i for i,q in enumerate(active)}
        irow=[];icol=[]
        for i,z in enumerate(active):
            ijk=np.array(np.unravel_index(z,(n,n,n)))
            for axis in range(3):
                if ijk[axis]+1>=n:
                    continue
                q=int(z)+n**(2-axis)
                if q in index:
                    j=index[q];irow.extend([i,j]);icol.extend([j,i])
        A=sparse.csr_matrix((np.ones(len(irow)),(irow,icol)),shape=(len(index),len(index)))
        L=sparse.diags(np.asarray(A.sum(axis=1)).ravel())-A
        lap.append(sparse.eye(len(index))+2*L+8*(L.T@L))
    return splu(sparse.block_diag(lap,format="csc"))


def least_energy(fac,A,b,C,n):
    # Project inverse-Hessian solutions onto the fixed first-order mechanical rows.
    raw=C.toarray();norm=np.linalg.norm(raw,axis=1)
    raw=raw[norm>1.e-10]/norm[norm>1.e-10,None]
    HC=fac.solve(raw.T)
    inv=np.linalg.pinv(raw@HC,rcond=1.e-11)
    direction=np.zeros(n);active=[];worst=1.e99
    for _ in range(12):
        violation=A@direction-b
        worst=float(violation.max())
        if worst<.005:
            break
        add=np.argsort(violation)[-12:]
        active=sorted(set(active)|set(int(k) for k in add if violation[k]>.002))
        H=fac.solve(A[active].T.toarray())
        H-=HC@(inv@(raw@H));schur=np.asarray(A[active]@H)
        schur=.5*(schur+schur.T)
        diag=np.sqrt(np.maximum(schur.diagonal(),1.e-20))
        G=schur/diag[:,None]/diag[None,:];B=b[active]/diag
        def fun(x):
            d=G@x;return .5*x@d+B@x,d+B
        lam=minimize(fun,np.zeros(len(active)),jac=True,method="L-BFGS-B",
                 bounds=[(0.,1.e6)]*len(active),options={"ftol":1.e-14,"gtol":1.e-9,"maxiter":500})
        direction=-H@(lam.x/diag)
        if abs(direction).max()>150:
            break
    return direction,len(active),worst


def refine(s,fac,Y,base,mask):
    n=s.offsets[-1];delta=np.zeros(n)
    _,start_lengths=mirror_length_rows(s,Y)
    hist=[];st=measured(s,Y,mask)
    for fraction in (.02,.02,.015,.015,.01,.01,.006,.006):
        peak=st["maxppm"];goal=peak*(1-fraction)
        D,v=direction_rows(s,Y,np.ones_like(mask),np.array([],dtype=int))
        Q,b=curvature_rows(s,Y,np.ones_like(mask))
        A=sparse.vstack((D,Q),format="csr");rhs=np.r_[v+goal,b]
        arcs,_=mirror_length_rows(s,Y)
        C=sparse.vstack([s.C,arcs],format="csr")
        x,m,cost=least_energy(fac,A,rhs,C,n)
        # Coefficients are measured in millionths in the linear problem.
        cap=min(1.,15./max(abs(x).max(),1.e-30));x*=cap
        shift=s.apply(x*UNIT)
        for a in (1.,.6,.25,.1,.04):
            Z=Y+a*shift;q=measured(s,Z,mask)
            if (q["maxppm"]<peak-.00015 and q["focus"]<=max(1.,st["focus"]+1.e-9) and
                q["flow_margin"]>=min(0.,st["flow_margin"]-1.e-9) and
                (not base or q["radius"]<=max(1.49324,st["radius"]+1.e-9))):
                delta+=a*x*UNIT;Y=Z;st=q
                hist.append([peak,q["maxppm"],m,cost,a*cap]);break
    _,lengths=mirror_length_rows(s,Y)
    st["sample_arc_difference"]=(lengths-start_lengths).tolist()
    return delta,st,hist


def main():
    raw=np.load("actual-calibrated-time-slices.npz",allow_pickle=False)
    t,r,p=raw["time"],raw["radius"],raw["angle"];tab=raw["registered"]
    ex=tab[0][:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]
    h=.16;s=Sphere(np.stack([tab[0],tab[-1],ex]),r,p,h)
    seed=np.load("physical-common-amplitudes.npz",allow_pickle=False)
    prior=np.stack([np.interp(t,seed["knots"],c) for c in seed["world"].T],axis=1)
    fac=regularizer(s,h)
    ia,ib=np.indices((len(r),len(p)));mask=((ia+2*ib)%5!=2).ravel()
    mask[[0,len(p)-1]]=True
    results=[];coeff=[]
    for i,Y0 in enumerate(tab):
        Y=Y0.reshape(6,3,-1)+s.apply(prior[i]);st=measured(s,Y,mask)
        out,hist=st,[]
        dx=np.zeros(s.offsets[-1])
        if st["maxppm"]>80 and t[i]!=71:
            dx,out,hist=refine(s,fac,Y,t[i]==0,mask)
        results.append(dict(time=float(t[i]),start=st,end=out,steps=hist))
        print("MINIMUM_BENDING_UPDATE",json.dumps(results[-1]),flush=True)
        coeff.append(prior[i]+dx)
    total=max(z["end"]["maxppm"] for z in results)
    print("SAME_METRIC_FULL_TABLE",total,flush=True)
    Path("smooth-common-controls.json").write_text(json.dumps(results,indent=2))
    np.savez_compressed("smooth-common-controls.npz",knots=t,world=np.stack(coeff),step=h)

if __name__=="__main__":
    main()
