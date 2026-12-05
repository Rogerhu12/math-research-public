"""Use a true zero-initial matrix clock and the positive part of each finite quadratic metric residual."""
import json,sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r939_reconstruct_the_common_field_spindle_at_arbitrary_material_points_and_read_a_fifth_shifted_whole_movie as fresh

d=fresh.design;cap=d.cap;prev=d.prev;five=d.five;bm=d.bm;tr=d.tr


def amplitude(t,mode):
    z=min(1.,2*t)
    if mode==0:return z**3*(10+z*(-15+6*z))
    if mode==1:return 2*t
    if mode==2:return 4*t*(1-t)
    return 2*t**3*(10+t*(-15+6*t))


def matrix(t,clock):
    return amplitude(float(t),clock[0])*d.rigid(t,np.asarray(clock[1:]))


def select(models):
    records=[]
    for z in models:
        J=z['world'];P=J[:,1:3].transpose(0,2,3,1);tm=z['times'];mid=np.flatnonzero(tm==.5)[0]
        H=P@tr(np.linalg.inv(np.linalg.cholesky(tr(P[mid])@P[mid])))[None]
        E=tr(H)@H-np.eye(2);a=abs(np.linalg.eigvalsh(E)).max(axis=(0,2))
        index=np.unique(np.r_[np.argsort(a)[-45:],np.argsort(a)[::max(1,len(a)//25)]])
        records.append((tm,H[:,index],H[mid,index],E[:,index]))
    clocks=d.clocks()[[0,1,2,3,5,8,9,10,11,16]]
    tests=[]
    for mode in range(4):
        for q in clocks:
            par=[mode,*q];errors=[]
            for tm,H,P0,E in records:
                l=np.array([amplitude(t,mode) for t in tm])
                H1=np.stack([matrix(t,par).T@p for t,p in zip(tm,H)])-P0[None]
                for i in range(H1.shape[1]):
                    v=H1[:,i];e=E[:,i];zero=np.zeros_like(v[:,:,0])
                    R=np.stack([np.hstack([2*v[:,:,0],zero]),np.hstack([v[:,:,1],v[:,:,0]]),
                                np.hstack([zero,2*v[:,:,1]])],axis=1).reshape(-1,6)
                    y=-e[:,[0,0,1],[0,1,1]].reshape(-1)
                    w=np.linalg.solve(R.T@R+.18*np.eye(6),R.T@y)
                    w/=max(1,np.linalg.norm(w)/.065)
                    u=w.reshape(2,3).T
                    F=e+tr(v)@u+u.T@v+(l**2-1)[:,None,None]*(u.T@u)
                    errors.append(float(np.max(abs(np.linalg.eigvalsh(F)))))
            tests.append(dict(clock=list(map(float,par)),maximum=max(errors),p90=float(np.percentile(errors,90)),median=float(np.median(errors))))
    best=min(tests,key=lambda z:z['maximum']+.5*z['p90']+.12*z['median'])
    return best['clock'],tests


def band(B,Jd,J0,Jt,C,t,clock,x,eps,peaks):
    l=amplitude(float(t),clock[0]);Q=matrix(t,clock)
    P0=cap.tangent(J0)@C;P=cap.tangent(Jt)@C;D=cap.tangent(Jd)@C
    H=Q.T@P-P0;E=tr(P)@P-tr(P0)@P0
    L0=tr(P0)@P0+tr(P0)@D+tr(D)@P0
    aff=E+tr(H)@D+tr(D)@H
    rows=[];rhs=[];worst=-100.
    for sign in (-1,1):
        k=max(0.,sign*(l*l-1)-eps)
        val,vec=np.linalg.eigh(sign*aff-eps*L0+k*tr(D)@D)
        err=val[:,1];idx=np.argsort(err)[-peaks:]
        v=vec[idx,:,1];u=(C[idx]@v[:,:,None])[:,:,0]
        vel=2*((sign*H[idx]-eps*P0[idx]+k*D[idx])@v[:,:,None])[:,:,0]
        b=bm.mul(B.fields[1][idx],u[:,0])+bm.mul(B.fields[2][idx],u[:,1])
        m=d.kronrows(b,vel)
        rows.append(m);rhs.append(m@x-err[idx]);worst=max(worst,float(err.max()))
    return sparse.vstack(rows,format='csr'),np.concatenate(rhs),worst


def fast_metric(J,g):
    P=cap.tangent(J);H=tr(P)@P
    det=np.linalg.det(H)/np.linalg.det(g)
    traced=(g[:,1,1]*H[:,0,0]+g[:,0,0]*H[:,1,1]-2*g[:,0,1]*H[:,0,1])/np.linalg.det(g)
    return (abs(traced-2)+np.sqrt(np.maximum(0.,traced**2-4*det)))/2


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048)
    X=cap.base.Movie.load('input/movie-0.npz')
    zs=[prev.loadz(f'chosen/final-six-{i}.npz') for i in range(4)]
    cur=fresh.Current(X,cfg)
    report=dict(scope=cfg['scope'],steps=[],trials=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda v:v.item())+'\n')
    save();report['reconstruction']=cur.check(zs);save()
    # Persist this newly evaluated independent surface before any optimization.
    new=cur.independent(cfg);np.savez_compressed(out/'unmoved-fresh-parent.npz',**new)
    clock,tests=select(zs);report['clock']=clock;report['clock_tests']=tests;save()
    plan=cfg['plan'];r=cfg['target_reach'];eps=cfg['design_error']
    data=[]
    for z in [*zs,new]:
        B=five.outer_basis(X,z['s'],z['u'],plan);idx=np.flatnonzero(z['times']==.5)[0]
        J0=z['world'][idx];G=cap.metric(J0);C=tr(np.linalg.inv(np.linalg.cholesky(G)))
        if max(abs(G-z['reference']).flat)>2e-10:raise ArithmeticError('anchor')
        data.append((B,idx,J0,C))
    B=data[0][0];nv=3*B.n;x=np.zeros(nv)
    def slack(m,v):return sparse.hstack([m,sparse.csr_matrix(np.full((m.shape[0],1),v))],format='csr')
    L=d.difference_regularizer(plan,B);mats=[slack(L,0.)];rights=[np.full(L.shape[0],cfg['second_difference'])]
    solutions=[]
    for it in range(cfg['exchanges']):
        stats=[]
        for z,(B,im,J0,C) in zip(zs,data):
            D=d.common(B,x)
            for j,t in enumerate(z['times']):
                # All times on all four archived clouds now have the same curvature and contact status.
                M,b,e=band(B,D,J0,z['world'][j],C,t,clock,x,eps,cfg['peaks'])
                Q=matrix(t,clock)
                R,f,k,gap=d.geometry(B,z['world'][j]+D@Q.T,z['poles'][j],z['pole_normals'][j],Q,x,r,cfg['bend_design'])
                mats.extend([slack(M,-1.),slack(R,0.)]);rights.extend([b,f]);stats.append([e,k,gap])
        M=sparse.vstack(mats,format='csr');b=np.concatenate(rights)
        sparse.save_npz(out/'latest-separated-model.npz',M)
        np.savez_compressed(out/'latest-separated-rhs.npz',rhs=b,x=x,clock=np.array(clock))
        res=linprog(np.r_[np.zeros(nv),1.],A_ub=M,b_ub=b,
                    bounds=[(-cfg['coefficient'],cfg['coefficient'])]*nv+[(-eps,1.)],
                    method='highs',options={'time_limit':150.})
        rec=dict(index=it,rows=len(b),nonzeros=M.nnz,largest=np.max(stats,axis=0).tolist(),status=res.status)
        report['steps'].append(rec);save()
        if not res.success:break
        x=.75*res.x[:-1]+.25*x;solutions.append(x.copy());rec['LP']=float(res.fun)
        np.savez_compressed(out/'all-completed-pulse-controls.npz',controls=np.stack(solutions),clock=np.array(clock))
        print('ZERO_INITIAL_PULSE_EXCHANGE',json.dumps(rec),flush=True);save()
    def measure(z,data,coef,with_cloud):
        B,im,J0,C=data;D=d.common(B,coef);G=cap.metric(J0+D)
        e=0.;k=0.;ball=-100.
        for j,t in enumerate(z['times']):
            J=z['world'][j]+D@matrix(t,clock).T
            e=max(e,float(fast_metric(J,G).max()))
            if with_cloud:
                k=max(k,float(abs(prev.shape.principal(J)[0]).max()))
                ball=max(ball,float(prev.prev.pair_gap(J,z['poles'][j],z['pole_normals'][j],r)))
        return [e,k,ball]
    zero=np.zeros(nv);base=[measure(z,b,zero,False)[0] for z,b in zip(zs,data)]
    report['parent_full_metrics']=base;best=max(base);chosen=zero
    ranked=[]
    for j in (sorted(set([len(solutions)//2,len(solutions)-1])) if solutions else []):
        for amp in cfg['scales']:
            coef=amp*solutions[j]
            errors=[measure(z,a,coef,False)[0] for z,a in zip(zs,data)]
            ranked.append((max(errors),j,amp));report['trials'].append(dict(exchange=j,amplitude=amp,full_metrics=errors));save()
    for e,j,amp in sorted(ranked):
        if e>=best-1e-7:continue
        coef=amp*solutions[j];vals=[]
        for k in (3,2,1,0):
            stat=measure(zs[k],data[k],coef,True);vals.append([k,*stat])
            if stat[1]>cfg['bend_accept'] or stat[2]>0:break
        report.setdefault('finite_geometry',[]).append(dict(exchange=j,amplitude=amp,reads=vals));save()
        if len(vals)==4 and all(v[2]<=cfg['bend_accept'] and v[3]<=0 for v in vals):
            best=e;chosen=coef;report['accepted']=[j,amp];np.savez_compressed(out/'accepted-pulse.npz',coefficients=coef.reshape(3,-1).T,clock=np.array(clock));break
    for j,(z,(B,im,J0,C)) in enumerate(zip([*zs,new],data)):
        D=d.common(B,chosen);z['reference']=cap.metric(J0+D)
        for i,t in enumerate(z['times']):z['world'][i]+=D@matrix(t,clock).T
        block=prev.prev.field.Block(z,cfg,1);details=block.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        details['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),r))
        report['final'].append(details);np.savez_compressed(out/f'final-six-{j}.npz',**z);save()
        print('ZERO_INITIAL_PULSE_FULL',j,json.dumps(details),flush=True)
    report['initial_displacement_identically_zero']=True
    report['max_control_norm']=float(np.linalg.norm(chosen.reshape(3,-1),axis=0).max());save()


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
