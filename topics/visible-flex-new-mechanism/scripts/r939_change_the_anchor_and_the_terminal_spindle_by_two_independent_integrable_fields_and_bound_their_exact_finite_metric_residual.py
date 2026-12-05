"""Move two independent material vector fields with different time clocks on the accepted five-layout sphere."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r939_move_the_registered_spindle_with_a_time_varying_amplitude_that_fixes_the_entire_initial_surface_and_separate_both_complete_metric_bands as previous

d = previous.d
cap = previous.cap
prev = previous.prev
five = previous.five
tr = cap.transpose


def frame(t):
    # The first block determines the true anchor. The final frame has only the second block.
    a=4*t*(1-t)*d.rigid(t,np.array([.68,-.34,.27]))
    b=t*(2*t-1)*d.rigid(t,np.array([-.23,.91,.48]))
    return np.column_stack((a,b))


def field(basis,x):
    controls=x.reshape(6,basis.n).T
    return np.stack([b@controls for b in basis.fields])


def summary_metric(z,B,x):
    i=np.flatnonzero(z['times']==.5)[0]
    f=field(B,x);g=cap.metric(z['world'][i]+f@frame(.5).T)
    return max(float(previous.fast_metric(j+f@frame(t).T,g).max()) for j,t in zip(z['world'],z['times']))


def real_geometry(z,B,x,r):
    f=field(B,x);k=0.;gap=-np.inf
    for j,t,p,n in zip(z['world'],z['times'],z['poles'],z['pole_normals']):
        w=j+f@frame(t).T
        k=max(k,float(np.abs(prev.shape.principal(w)[0]).max()))
        gap=max(gap,float(prev.prev.pair_gap(w,p,n,r)))
    return k,gap


def positive_part(K):
    value,v=np.linalg.eigh(K)
    return (v*np.maximum(0.,value))@v.T


def metric_rows(B,D,P,P0,C,t,x,eps,nkeep):
    M,M0=frame(t),frame(.5)
    E=tr(P)@P-tr(P0)@P0
    G0=tr(P0)@P0
    rows=[];rhs=[];worst=-np.inf
    for sign in (-1,1):
        A=sign*(M.T@P)-(sign+eps)*(M0.T@P0)
        K=positive_part(sign*M.T@M-(sign+eps)*M0.T@M0)
        V=sign*E-eps*G0+tr(A)@D+tr(D)@A+tr(D)@K@D
        ev,vec=np.linalg.eigh(V)
        ids=np.argsort(ev[:,1])[-nkeep:]
        v=vec[ids,:,1];ray=(C[ids]@v[:,:,None])[:,:,0]
        g=2*((A[ids]+K@D[ids])@v[:,:,None])[:,:,0]
        b=previous.bm.mul(B.fields[1][ids],ray[:,0])+previous.bm.mul(B.fields[2][ids],ray[:,1])
        row=sparse.hstack([previous.bm.mul(b,g[:,i]) for i in range(6)],format='csr')
        rows.append(row);rhs.append(row@x-ev[ids,1])
        worst=max(worst,float(ev[ids,1].max()))
    return sparse.vstack(rows,format='csr'),np.concatenate(rhs),worst


def new_layout(X,cfg):
    base=previous.fresh.Current(X,cfg)
    control=prev.loadz('latest/accepted-pulse.npz')
    co,clock=control['coefficients'],control['clock']
    nr,na,nt=cfg['fresh_layout'];i=np.arange(nr)[:,None];j=np.arange(na)[None,:]
    s=(-X.pole+2*X.pole*(i+.566+.224*np.cos(2.337*j))/nr).ravel()
    u=(2*np.pi*(j+.713+.231*np.sin(1.173*i))/na).ravel()
    times=np.unique(np.r_[0.,.5,1.,(np.arange(nt)+.713)/nt])
    B=five.outer_basis(X,s,u,cfg['previous_plan'])
    D=np.stack([v@co for v in B.fields])
    J=np.stack([base.read(float(t),s,u)+D@previous.matrix(float(t),clock).T for t in times])
    pairs=[base.poles(float(t)) for t in times]
    mid=np.flatnonzero(times==.5)[0]
    return dict(s=s,u=u,times=times,world=J,poles=np.stack([p for p,n in pairs]),
                pole_normals=np.stack([n for p,n in pairs]),reference=cap.metric(J[mid]))


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048)
    X=cap.base.Movie.load('input/movie-0.npz')
    old=[prev.loadz(f'latest/final-six-{i}.npz') for i in range(5)]
    held=new_layout(X,cfg)
    np.savez_compressed(out/'sixth-unmoved-sphere.npz',**held)
    plan=cfg['plan'];r=cfg['target_reach'];eps=cfg['design_error']
    blocks=[]
    for z in old+[held]:
        B=five.outer_basis(X,z['s'],z['u'],plan)
        i=np.flatnonzero(z['times']==.5)[0]
        G=cap.metric(z['world'][i])
        if np.max(abs(G-z['reference']))>2e-9:raise ValueError('original anchor')
        C=tr(np.linalg.inv(np.linalg.cholesky(G)))
        P0=cap.tangent(z['world'][i])@C
        blocks.append((B,C,P0))
    n=blocks[0][0].n
    x=np.zeros(6*n);zero3=np.zeros(3*n);eye=sparse.eye(n)
    reg=sparse.block_diag([d.difference_regularizer(plan,blocks[0][0])]*2,format='csr')
    def add_slack(M,c):
        return sparse.hstack((M,sparse.csr_matrix(np.full((M.shape[0],1),c))),format='csr')
    cuts=[];right=[]
    base=[summary_metric(z,B,x) for z,(B,C,P0) in zip(old,blocks)]
    best=max(base)
    report=dict(scope=cfg['scope'],base_five=base,iterations=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();trust=cfg['trust']
    for it in range(cfg['steps']):
        geometries=[];geom_rhs=[];finite=[]
        for z,(B,C,P0) in zip(old,blocks):
            F=field(B,x)
            D=np.swapaxes(F[1:3].transpose(1,0,2),1,2)@C
            for j,t in enumerate(z['times']):
                P=cap.tangent(z['world'][j])@C
                row,rhs,_=metric_rows(B,D,P,P0,C,t,x,eps,cfg['ray_rows'])
                cuts.append(add_slack(row,-1.));right.append(rhs)
                M=frame(t);changed=z['world'][j]+F@M.T
                block,v,k,gap=d.geometry(B,changed,z['poles'][j],z['pole_normals'][j],np.eye(3),zero3,r,cfg['bend_design'])
                row=block@sparse.kron(M,eye,format='csr')
                geometries.append(add_slack(row,0.));geom_rhs.append(v+row@x)
        A=sparse.vstack([add_slack(reg,0.),*cuts,*geometries],format='csr')
        b=np.concatenate([np.full(reg.shape[0],cfg['second_difference']),*right,*geom_rhs])
        sparse.save_npz(out/'last-coupled-model.npz',A)
        np.savez_compressed(out/'last-coupled-rhs.npz',rhs=b,controls=x,trust=trust)
        bounds=np.column_stack((np.maximum(-cfg['limit'],x-trust),np.minimum(cfg['limit'],x+trust)))
        bounds=np.vstack((bounds,[-eps,1.]))
        res=linprog(np.r_[np.zeros(len(x)),1.],A_ub=A,b_ub=b,bounds=bounds,method='highs',
                    options={'time_limit':cfg['lp_seconds']})
        rec=dict(index=it,rows=A.shape[0],nonzeros=A.nnz,status=int(res.status),trust=trust,finite=finite)
        report['iterations'].append(rec);save()
        if not res.success:break
        step=res.x[:-1]-x
        np.savez_compressed(out/f'new-finite-direction-{it}.npz',origin=x,step=step)
        chosen=None
        for alpha in cfg['scales']:
            trial=x+alpha*step
            errors=[summary_metric(z,B,trial) for z,(B,C,P0) in zip(old,blocks)]
            val=max(errors);entry=dict(amplitude=alpha,errors=errors,geometry=[])
            finite.append(entry);save()
            if val>=best-2e-7:continue
            for j in (3,4,2,1,0):
                k,gap=real_geometry(old[j],blocks[j][0],trial,r)
                entry['geometry'].append([j,k,gap])
                if k>cfg['bend_accept'] or gap>0:break
            if len(entry['geometry'])==5 and all(y[1]<=cfg['bend_accept'] and y[2]<=0 for y in entry['geometry']):
                chosen=trial;best=val;entry['accepted']=True;break
        if chosen is None:
            trust*=.48
        else:
            x=chosen
            np.savez_compressed(out/'accepted-coupled-fields.npz',first=x[:3*n].reshape(3,n).T,
                                second=x[3*n:].reshape(3,n).T,controls=x)
        rec.update(objective=float(res.fun),best=best)
        save();print('TWO_CLOCKS_ACCEPTED_MODEL',json.dumps(rec),flush=True)
    for i,(z,(B,C,P0)) in enumerate(zip([*old,held],blocks)):
        f=field(B,x)
        for j,t in enumerate(z['times']):
            z['world'][j]+=f@frame(t).T
        iref=np.flatnonzero(z['times']==.5)[0]
        z['reference']=cap.metric(z['world'][iref])
        obj=prev.prev.field.Block(z,cfg,1)
        data=obj.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        data['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),r))
        report['final'].append(data)
        np.savez_compressed(out/f'final-six-{i}.npz',**z)
        save();print('TWO_CLOCKS_COMPLETE_WORLD',i,json.dumps(data),flush=True)
    from flint import arb,ctx
    ctx.prec=144
    end=x[3*n:].reshape(3,n).T
    displacement=max(sum(arb(float(q))**2 for q in row).sqrt().upper() for row in end)
    D1=arb('8.201116831')-2*displacement;D0=arb('7.151795023')
    report['directed_endpoints']=dict(end_displacement_upper=str(displacement),initial_D_upper='7.151795023',
                    final_D_lower=str(D1),delta_E_lower=str((D1-D0)/2),delta_mat_lower='2.288903162')
    save();print('TWO_CLOCKS_TRUE_ENDPOINTS',json.dumps(report['directed_endpoints']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
