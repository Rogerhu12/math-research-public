"""Add physical curvature and signed diameter-ball contacts at previously unrepresented material times and raw witness stations."""
from pathlib import Path
import json
import numpy as np
from explicit_forward_torus import ForwardTorus,compose,pull
from missing_held_rows import preclock
from sparse_cartesian_world import SiteRows,invariant_tensor_loads
from canonical_geometry_rays import GeometryConstraints
from canonical_joint_normal import material,B,report
from return_jets import PeriodAreaReturn,invariants


def inverse_two_jet(W,Q):
    # The 2x2 chart derivative is stored as rows of derivatives and columns of outputs.
    K=np.linalg.inv(Q[:,1:3])
    T=K@W[:,1:3]
    X2=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    Q2=Q[:,[3,4,4,5]].reshape(-1,2,2,2)
    rhs=X2-np.einsum('pija,pad->pijd',Q2,T)
    H=np.einsum('pai,pijd,pbj->pabd',K,rhs,K,optimize=True)
    Y=np.stack((W[:,0],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]),axis=1)
    err=float(np.max(abs(compose(Y,Q)-W)/(1+abs(W))))
    if err>8e-9:raise ArithmeticError(('forward composition of all six slots',err))
    return Y,err


def extra_raw(pool,t):
    nearby=sorted(pool,key=lambda v:abs(v['time']-t))[:8]
    corners=[]
    for row in nearby:
        x=np.array(row['focal_station'])
        for s in ([0,0],[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1]):
            corners.append((x+np.array(s)*.00125)%1.)
        corners.extend([row['ball_base'],row['ball_other']])
    return np.unique(np.round(corners,12),axis=0)


def phases_row(F,t,base,extras):
    c=F.coefficients(float(t))
    x,_=pull(c['chart'],base-c['shift'])
    xx=np.row_stack([x,extras])
    W,Q=F.forward(float(t),xx)
    Y,e=inverse_two_jet(W,Q)
    return Q[:,0]%1.,Y,e


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    old=np.load(p/'actual-complete-local-torus-world-step-0.npz')
    measured=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())
    pool=measured['refined']+measured['rows']
    F=ForwardTorus(p,0);ts=old['time'];knots=bank['times'];cap=float(bank['cap']);shape=tuple(bank['shape'])
    if not np.array_equal(F.t,ts):raise ArithmeticError('saved true world/material time gauges differ')
    base=np.vstack([material((75,87),.353),material((31,37),.751)])
    wk=material((67,73),0.);nm=3*np.prod(shape)
    records=[];world_error=0.;jac_error=0.;macro=[]
    for j,t in enumerate(ts):
        known=np.min(abs(knots-t))<1e-12
        ex=extra_raw(pool,t)
        # The 17 original knot banks are retained verbatim. On those times only the new
        # dense witnesses interact with a staggered coarse material mesh.
        site=material((37,41),.627) if known else base
        q,Y,e=phases_row(F,t,site,ex);world_error=max(world_error,e)
        _,_,W=preclock(F,t,wk,False)
        op=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73));_,period=invariants(W,(67,73))
        E=SiteRows(wk,W,shape,op,B,1.).sum_rows(invariant_tensor_loads(period))
        R=np.linalg.inv(E[:,nm:]);D=R@E[:,:nm]
        G=GeometryConstraints(Y,cap/10.,cap if j==0 else None,limit=120)
        S=SiteRows(q,Y,shape,op,B,1.)
        ii=np.r_[G.ix,G.i,G.far[:,0]];kk=np.r_[G.ix,G.j,G.far[:,1]]
        kind=np.repeat([0,1,2],[len(G.ix),len(G.i),len(G.far)])
        take=(ii>=len(site))|(kk>=len(site)) if known else np.ones(len(ii),bool)
        if np.any(take):
            V=S.geometry(G)[take].toarray()
            jac=np.c_[V[:,:nm]-V[:,nm:]@D,V[:,nm:]@R]
            if j%19==0:
                jac_error=max(jac_error,S.check(G))
            records.append((np.full(take.sum(),j),kind[take],G.values[take],q[ii[take]],q[kk[take]],jac))
        macro.append([G.max_curvature,G.full_sampled_chord_upper,len(site),len(ex),int(take.sum())])
        if (j+1)%12==0:print('missing geometry times and physical raw-foot rows',j+1,len(ts),macro[-1],world_error,jac_error,flush=True)
    cols=[np.concatenate(x) for x in zip(*records)]
    names=('time_index','kind','value','first_q','second_q','jacobian')
    np.savez_compressed(out/'missing-true-held-torus-focal-and-oriented-contact-rows.npz',times=ts,knot_time=knots,
        cap=cap,shape=shape,checks=macro,**dict(zip(names,cols)))
    A=np.array(macro)
    result=dict(temporal_world_stations=len(ts),prior_time_nodes=len(knots),additional_site_time_rows=len(cols[0]),
      focal=int(np.sum(cols[1]==0)),ordered_ball=int(np.sum(cols[1]==1)),diameter=int(np.sum(cols[1]==2)),
      largest_sampled_focal=float(A[:,0].max()),largest_sampled_ordered_ball=float(A[:,1].max()),
      all_six_slot_recomposition_relative_error=world_error,analytic_direction_replay_error=jac_error)
    report(out,'full-actual-geometry-response-of-the-missing-held-torus-contact-and-focal-sites.json',result)
    print('additional genuine physical contact bank',result,flush=True)


if __name__=='__main__':main()
