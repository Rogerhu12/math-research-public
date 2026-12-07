"""Keep a direction feasible for the entire current linearized geometry bank before pricing its true world field."""
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
import clarabel
from world import P,D,Body,compare_reference,eig,diagnostics,rwork


def direction(rows,cur):
    n=rows[0]['dG'].shape[1];N=3*n;aa=[];bb=[]
    def row(d,i):
        a=np.zeros((len(np.atleast_2d(d)),N));a[:,i*n:(i+1)*n]=d
        return a
    def add(a,b,x=0.):
        a=np.atleast_2d(a);aa.append(np.column_stack([a,np.full(len(a),x)]));bb.append(np.broadcast_to(b,len(a)))
    for j,z in enumerate(rows):
        for i in range(j):
            h=rows[i];e,V=eig(z['G'],h['G']);lev=np.max(abs(np.log(e)),axis=1)
            idx=np.argsort(lev)[-480:]
            for k in range(2):
                v=V[idx,:,k];lam=e[idx,k]
                der=row(np.einsum('ni,nbij,nj->nb',v,z['dG'][idx],v)/lam[:,None],j)-row(np.einsum('ni,nbij,nj->nb',v,h['dG'][idx],v),i)
                for sig in (-1,1):add(sig*der,-sig*np.log(lam),-2.)
            # At a repeated eigenvalue every direction in its eigenspace is active.
            close=idx[e[idx,1]/e[idx,0]<1.02]
            if len(close):
                for angle in (np.pi/8,np.pi/4,3*np.pi/8,5*np.pi/8,3*np.pi/4,7*np.pi/8):
                    v=np.cos(angle)*V[close,:,0]+np.sin(angle)*V[close,:,1]
                    lam=np.einsum('ni,nij,nj->n',v,z['G'][close],v)
                    der=row(np.einsum('ni,nbij,nj->nb',v,z['dG'][close],v)/lam[:,None],j)-row(np.einsum('ni,nbij,nj->nb',v,h['dG'][close],v),i)
                    for sig in (-1,1):add(sig*der,-sig*np.log(lam),-2.)
    k=cur['pair'];a,b=P.condensed_ij(k,len(rows[0]['X']))
    changes=[];ds=[]
    for j in (0,2):
        z=rows[j];ray=z['X'][a]-z['X'][b];d=np.linalg.norm(ray);ds.append(d)
        changes.append(row((z['dx'][a]-z['dx'][b])@(ray/d),j))
    sig=np.sign(ds[0]-ds[1]);add(-sig*(changes[0]-changes[1]),abs(ds[0]-ds[1])-.6*9.91)
    add(row(rows[0]['dD'],0),9.91-rows[0]['D']);add(-row(rows[-1]['dD'],2),rows[-1]['D']-9.94)
    active=[set() for _ in rows];pools=[z['pool'] for z in rows]
    box=np.tile(np.r_[np.full(n-2,.032),.009,.009],3);box[n-2:n]=0.
    bounds=[(-u,u) for u in box]+[(0,None)]
    for i,(K,g) in enumerate(pools):
        # Activate by derivatives as well as current slack.
        price=abs(K)@box[i*n:(i+1)*n]-g
        ids=np.argsort(price)[-150:];active[i].update(ids.tolist());add(row(K[ids],i),g[ids])
    rounds=[]
    best=None
    best_value=float(cur['log_half_diameter'])
    for it in range(8):
        fit=linprog(np.r_[np.zeros(N),1],A_ub=np.vstack(aa),b_ub=np.concatenate(bb),bounds=bounds,method="highs")
        if fit.x is None:
            if best is None:return None,dict(status=int(fit.status),message=fit.message,rounds=rounds)
            break
        ds=fit.x[:N].reshape(3,n)
        motions=[K@d for (K,g),d in zip(pools,ds)]
        shrink=1.
        bottleneck=None
        for i,((K,g),motion) in enumerate(zip(pools,motions)):
            if np.min(g)<0:raise ValueError('origin outside geometry cone')
            ids=np.flatnonzero(motion>g)
            if len(ids):
                ratios=g[ids]/motion[ids]
                j=int(np.argmin(ratios))
                if ratios[j]<shrink:
                    k=int(ids[j]);shrink=float(ratios[j]);bottleneck=[i,k,float(g[k]),float(motion[k])]
        if shrink<1:shrink*=.998
        feasible=shrink*ds
        full_violation=max(float(np.max(K@d-g)) for (K,g),d in zip(pools,feasible))
        goal=(1-shrink)*cur['log_half_diameter']+shrink*float(fit.fun)
        # All non-spectral rows are convex and include the origin; recheck them, too.
        trial_vector=np.r_[feasible.ravel(),goal]
        cut_violation=float(np.max(np.vstack(aa)@trial_vector-np.concatenate(bb)))
        if full_violation>2e-10 or cut_violation>4e-7:
            raise ArithmeticError(('scaled full LP guard',full_violation,cut_violation))
        if goal<best_value-1e-8:
            best=(feasible.copy(),dict(working_round=it,unscaled_epigraph=float(fit.fun),scale=shrink,
                                       bottleneck=bottleneck,largest_all_geometry_violation=full_violation,
                                       largest_other_violation=cut_violation))
            best_value=goal
        bad=0.;new=0
        for i,(K,g) in enumerate(pools):
            v=motions[i]-g;bad=max(bad,float(np.max(v)))
            ids=np.flatnonzero(v>8e-8);ids=ids[np.argsort(v[ids])[-350:]]
            ids=np.asarray([j for j in ids if j not in active[i]],dtype=int)
            if len(ids):
                active[i].update(ids.tolist());add(row(K[ids],i),g[ids]);new+=len(ids)
        rounds.append([it,new,bad,float(fit.fun),shrink,goal,full_violation])
        if not new or shrink>.96:break
    if best is None:return None,dict(status=4,message='no strictly decreasing full-bank scaled direction',rounds=rounds)
    # Strictly convex minimum trust-normalized displacement on the complete
    # accumulated face at fixed epigraph. The origin satisfies the geometry,
    # and the earlier full-bank direction satisfies this looser spectral bound.
    goal=cur['log_half_diameter']-.80*(cur['log_half_diameter']-best_value)
    M=np.vstack(aa);rhs=np.concatenate(bb)-M[:,-1]*goal
    use=box>0
    C=M[:,:-1][:,use]*box[None,use]
    possible=np.sum(abs(C),axis=1)>rhs+1e-12
    C=C[possible];rhs=rhs[possible];nonzero=np.linalg.norm(C,axis=1)>1e-13
    if np.any(rhs[~nonzero]<-1e-7):raise ArithmeticError('infeasible constant secondary row')
    C=C[nonzero];rhs=rhs[nonzero]
    norm=np.linalg.norm(C,axis=1);q=int(use.sum())
    A=sparse.vstack([sparse.csc_matrix(C/norm[:,None]),sparse.eye(q),-sparse.eye(q)],format='csc')
    h=np.r_[rhs/norm,np.ones(2*q)]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=160
    sol=clarabel.DefaultSolver(sparse.eye(q,format='csc'),np.zeros(q),A,h,[clarabel.NonnegativeConeT(len(h))],opts).solve()
    qp=dict(status=str(sol.status),rows=len(h),goal=float(goal),selected=False)
    if str(sol.status) in ('Solved','AlmostSolved') and sol.x is not None:
        vector=np.zeros(N);vector[use]=np.asarray(sol.x)*box[use]
        cand=vector.reshape(3,n)
        scale=1.
        for (K,g),d in zip(pools,cand):
            y=K@d;bad=y>g
            if np.any(bad):scale=min(scale,float(np.min(g[bad]/y[bad])))
        if scale<1:scale*=.998
        cand=scale*cand;pred=(1-scale)*cur['log_half_diameter']+scale*goal
        pb=float(np.max(M@np.r_[cand.ravel(),pred]-np.concatenate(bb)))
        gb=max(float(np.max(K@d-g)) for (K,g),d in zip(pools,cand))
        qa=float(np.linalg.norm(cand.ravel()[use]/box[use]))
        qb=float(np.linalg.norm(best[0].ravel()[use]/box[use]))
        qp.update(full_geometry_violation=gb,other_violation=pb,scale=scale,predicted=float(pred),
                  normalized_length=qa,linear_face_length=qb)
        if (gb<=2e-10 and pb<=4e-7 and qa<qb and
            pred<cur['log_half_diameter']-.37*(cur['log_half_diameter']-best_value)):
            qp['selected']=True;best=(cand,dict(working_round='strictly convex secondary projection',
                scale=scale,largest_all_geometry_violation=gb,largest_other_violation=pb));best_value=pred
    return best[0],dict(status=0,predicted=float(best_value),all_guard_rows=sum(len(K) for K,_ in pools),
                        rounds=rounds,strict_secondary=qp,**best[1])


def main():
    start=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    centres,width,original=compare_reference('nine-independent-whole-torus-normal-graph-fields.npz')
    Aref=D.Mass(0.,768).A;times=(0.,.375,.75);labels=P.grid(32,84)
    bs=[Body(t,45,96,centres,width) for t in times]
    n=centres.size+2;c=np.zeros((3,n))
    def train(C,der=False):return [b.evaluate(P.weights(b.t)@C,labels,Aref,der) for b in bs]
    rows=train(c,True);before=cur=diagnostics(rows)
    print('REAL_WORLD_LABEL_START',json.dumps(dict(train=before,previous_independent=original)),flush=True)
    with open('earlier-world-training-history.json') as src:
        original_history=json.load(src)
    fd=original_history['FD']
    previous=original_history['history'][0]
    if previous['model']['status']!=4 or previous['trials']:
        raise ValueError('unexpected parent optimisation result')
    print('RESTORED_DISTINCT_DERIVATIVE_CHECK',json.dumps(fd),flush=True)
    history=[]
    for it in range(5):
        step,model=direction(rows,cur);h=dict(it=it,model=model,trials=[]);history.append(h)
        if step is None:break
        np.savez_compressed(out/f'full-bank-feasible-direction-{it}.npz',step=step,base=c,centres=centres,widths=width)
        for alpha in (1.,.6,.35,.2,.1,.05,.025,.0125,.00625):
            new=c+alpha*step
            lip=1.25*np.max(np.sum(np.linalg.norm(new[:,:-2].reshape(3,-1,3),axis=-1)/width[None,:],axis=1))/np.sqrt(np.e)
            if lip>=.87:
                h['trials'].append([alpha,dict(global_lip=float(lip))]);continue
            zz=train(new);v0=diagnostics(zz);v0['global_lip']=float(lip);h['trials'].append([alpha,v0])
            if (v0['log_half_diameter']<cur['log_half_diameter']-1e-6 and v0['D0']<=9.91 and v0['Dend']>=9.94 and
                    v0['material_half_chord']>=.3*9.91 and v0['max_curv']<=1/rwork+1e-6 and v0['min_ball']>=-1e-7):
                c=new;cur=v0;h['accepted']=alpha;rows=train(c,True);break
        print('NEW_WORLD_SPECTRAL_STEP',json.dumps(h),flush=True)
        if 'accepted' not in h:break
    np.savez_compressed(out/'world-physical-fields-and-full-translation-coefficients.npz',controls=c,centres=centres,widths=width,t_train=times,target_area=Aref)
    (out/'full-world-training-history.json').write_text(json.dumps(dict(before=before,FD=fd,history=history,train=cur),indent=2)+'\n')
    if np.any(c):
        held=[];saved={};hg=P.grid(39,105,.413)
        for j,t in enumerate(np.linspace(0,.75,9)):
            b=Body(t,68,146,centres,width);z=b.evaluate(P.weights(t)@c,hg,Aref,False)
            for key in ('X','N','G','II','raw','native','guardX','guardN','E','offset'):saved[f'{key}{j}']=z[key]
            held.append({k:z[k] for k in ('X','G','D','curv','ball','chart_J','E')})
        independent=diagnostics(held)
        np.savez_compressed(out/'actual-nine-phase-complete-world-and-material-metrics.npz',**saved)
    else:
        independent=dict(**original,parent_artifact=16098076052,no_accepted_change=True)
    d=dict(train=cur,previous_independent=original,independent=independent,FD=fd,seconds=time.monotonic()-start)
    (out/'final-complete-world-physical-metric.json').write_text(json.dumps(d,indent=2)+'\n')
    print('COMPLETE_WORLD_FIELD_RESULT',json.dumps(d),flush=True)


if __name__=='__main__':main()
