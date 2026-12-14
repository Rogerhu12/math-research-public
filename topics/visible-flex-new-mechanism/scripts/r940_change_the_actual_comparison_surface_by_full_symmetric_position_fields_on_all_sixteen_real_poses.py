"""Vary the induced comparison and the true nearby positions in the same material sphere."""
from pathlib import Path
from types import SimpleNamespace
from scipy.optimize import linprog
from scipy import sparse
import json
import numpy as np
from r940_update_the_real_calibrated_time_slices_with_all_tangent_directions_and_both_signed_curvature_rows import (
    Sphere, curvature_rows, mirror_length_rows, measured, UNIT)


def exchange_fields(s):
    """All three output components share the same underlying scalar coefficient vector."""
    n=len(s.e); reverse=np.arange(n).reshape(s.nr,s.na)[:,::-1].ravel()
    full=[]
    for c,base in enumerate(s.B):
        left=sparse.csr_matrix((n,s.offsets[c]))
        right=sparse.csr_matrix((n,s.offsets[-1]-s.offsets[c+1]))
        full.append([sparse.hstack([left,A,right],format="csr") for A in base])
    result=[]
    for c,paired in enumerate((1,0,2)):
        result.append([(.5*(full[c][d]+sign*full[paired][d][reverse])).tocsr()
                        for d,sign in enumerate((1,1,-1,1,-1,1))])
    return result


def set_reference(s,M):
    u,v=M[1:3]
    s.e=np.linalg.norm(u,axis=0)
    s.b=np.sum(u*v,axis=0)/s.e
    s.d=np.sqrt(np.sum(v*v,axis=0)-s.b**2)


def sum_stripes(A,n):
    return (A[:,:n]+A[:,n:2*n]+A[:,2*n:]).tocsr()


def direction_rows(s,fields,current,weight,mask):
    M=current[-1];ncol=fields[0][0].shape[1];lhs=[];right=[]
    pool=np.flatnonzero(mask)
    for Y,beta in zip(current[:-1],weight[:-1]):
        x,m,z=s.metric(Y);angle=.5*np.arctan2(np.sqrt(2.)*m,x-z)
        for sign,a in ((1,angle),(-1,angle+np.pi/2)):
            co,si=np.cos(a),np.sin(a)
            defect=co**2*x+np.sqrt(2.)*si*co*m+si**2*z
            value=1.e6*sign*defect
            ids=pool[np.argsort(value[pool])[-min(180,len(pool)):]]
            v=si[ids]/s.d[ids];u=(co[ids]-s.b[ids]*v)/s.e[ids]
            # Differentiate G_t(xi,xi)/H(xi,xi). Both terms use this fixed
            # material vector and the denominator is exactly one at the old H.
            lam=1+defect[ids]
            world=2*sign*(beta*(Y[1][:,ids]*u+Y[2][:,ids]*v)-
                          lam*(M[1][:,ids]*u+M[2][:,ids]*v))
            rows=sparse.csr_matrix((len(ids),ncol))
            for c,B in enumerate(fields):
                d=B[1][ids].multiply(u[:,None])+B[2][ids].multiply(v[:,None])
                rows+=d.multiply(world[c,:,None])
            lhs.append(rows);right.append(-value[ids])
    return sparse.vstack(lhs,format="csr"),np.concatenate(right)


def solve_step(s,fields,current,weight,mask,delta):
    n=fields[0][0].shape[1]
    D,v=direction_rows(s,fields,current,weight,mask)
    A=[sparse.hstack((D,-np.ones((D.shape[0],1))),format="csr")];b=[v]
    eq=[fields[0][3][s.left],fields[1][3][s.right]]
    wrapper=SimpleNamespace(B=fields,offsets=[0,3*n],nr=s.nr,na=s.na,r=s.r,phi=s.phi)
    for Y,beta in zip(current,weight):
        if beta<1.e-8:
            continue
        Q,rhs=curvature_rows(wrapper,Y,mask)
        if Q.shape[0]:
            rows=beta*sum_stripes(Q,n)
            A.append(sparse.hstack((rows,sparse.csr_matrix((len(rhs),1))),format="csr"))
            b.append(np.where(rhs<0,.2*rhs,rhs))
        mirrors,_=mirror_length_rows(wrapper,Y)
        eq.append(sum_stripes(mirrors,n))
    E=sparse.vstack(eq,format="csr")
    # Normalize zero/small rows without amplifying float-level dependencies.
    size=np.sqrt(np.asarray(E.multiply(E).sum(axis=1)).ravel())
    E=E[np.where(size>1.e-9)[0]].multiply((1/size[size>1.e-9])[:,None]).tocsr()
    out=linprog(np.r_[np.zeros(n),1.],A_ub=sparse.vstack(A,format="csr"),
              b_ub=np.concatenate(b),A_eq=sparse.hstack([E,sparse.csr_matrix((E.shape[0],1))]),
              b_eq=np.zeros(E.shape[0]),bounds=[(-delta,delta)]*n+[(0.,None)],
              method="highs",options={"time_limit":180.})
    if out.x is None:
        return None
    return UNIT*out.x[:-1]


def inspect(s,ys,mask):
    set_reference(s,ys[-1])
    items=[measured(s,Y,mask) for Y in ys]
    return items,dict(training=max(z["training"] for z in items),
                      new_sites=max(z["validation"] for z in items),
                      focal=max(z["focus"] for z in items),
                      support=min(z["flow_margin"] for z in items),
                      top_radius=items[0]["radius"],
                      middle_axes=items[-1]["axes_K"])


def main():
    raw=np.load("actual-calibrated-time-slices.npz",allow_pickle=False)
    t,r,p=raw["time"],raw["radius"],raw["angle"];tab=raw["registered"]
    opposite=tab[0][:,[1,0,2],:,::-1]*np.array([1,1,-1,1,-1,1])[:,None,None,None]
    s=Sphere(np.stack([tab[0],tab[-1],opposite]),r,p,.16)
    old=np.load("whole-time-surface-controls.npz",allow_pickle=False)
    ti,c=old["time"],old["coefficients"]
    assert ti[-1]==t[-1] and not np.any(c[-1])
    arrays=np.stack([np.interp(t,ti,z) for z in c.T],axis=1)
    ys=[Y.reshape(6,3,-1)+s.apply(d) for Y,d in zip(tab,arrays)]
    fields=exchange_fields(s)
    ia,ib=np.indices((len(r),len(p)));mask=((ia+2*ib)%5!=2).ravel()
    mask[[0,len(p)-1]]=True
    _,st=inspect(s,ys,mask)
    result=[st];print("NEW_INDUCED_SEED",json.dumps(st),flush=True)
    close=np.clip((t-55.)/16.,0.,1.);close=close**3*(10+close*(-15+6*close))
    lift=np.stack((close,(t/71.)**2))
    increments=np.zeros((2,len(c[0])))
    for group,delta in ((0,8.),(1,8.),(0,5.),(1,5.),(0,3.),(1,3.),(0,1.),(1,1.)):
        weights=lift[group]
        set_reference(s,ys[-1])
        d=solve_step(s,fields,ys,weights,mask,delta)
        if d is None:
            continue
        fine=np.array([[fields[c][j]@d for c in range(3)] for j in range(6)])
        for a in (1.,.5,.2,.08,.03,.01):
            test=[Y+a*b*fine for Y,b in zip(ys,weights)]
            _,new=inspect(s,test,mask)
            if (new["training"]<st["training"]-.0001 and
                new["focal"]<=max(1.,st["focal"]+1.e-9) and
                new["support"]>=min(0.,st["support"]-1.e-9)):
                increments[group]+=a*d
                st=new;ys=test
                result.append(dict(group=group,fraction=a,**st))
                print("TRUE_NEW_COMPARISON",json.dumps(result[-1]),flush=True)
                break
    per,final=inspect(s,ys,mask)
    np.savez_compressed("joint-induced-middle.npz",world=increments,old_time=ti,
        old_controls=c,weights=lift,clock=t,world_step=.16)
    Path("joint-induced-middle.json").write_text(json.dumps(dict(steps=result,
        final=final,each_clock=per),indent=2))
    print("ALL_REAL_CLOCKS",json.dumps(final),flush=True)


if __name__=="__main__":
    main()
