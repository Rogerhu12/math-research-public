"""Choose different real world step lengths at all saved time nodes while keeping one spatial target, one diameter and one positive harmonic measure."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,load_npz
import geometry as E
from local_world_exchange import fixed_constraints
from all_time_positive_shape_gate import full_time_density
from sparse_cartesian_world import SiteRows
from spatial_target import frame,matrix,exact_positive
from coupled_physical_world import CoupledPhysicalWorld
from canonical_joint_normal import report


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    raw=dict(np.load(p/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz'))
    bank=dict(np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz'))
    end=dict(np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz'))
    parent=json.loads((p/'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json').read_text())
    ts=bank['times'];nt=len(ts);cap=float(bank['cap']);z=bank['sites'];shape=tuple(bank['shape'])
    pc=np.c_[raw['xyz'].transpose(0,3,1,2).reshape(nt,-1),raw['return_derivative']]
    dc=raw['target_increment'];nc=len(dc);nw=pc.shape[1];ng=nt*nw+3*nc+4
    # alpha[phase], one target factor, two auxiliary terminal character shifts,
    # one physical diameter-budget variation and the common eigenvalue margin.
    ny=nt+5;P=np.zeros((ng,ny))
    for t in range(nt):P[t*nw:(t+1)*nw,t]=pc[t]
    P[nt*nw:nt*nw+3*nc,nt]=dc.T.ravel()
    P[-4:,-4:]=np.eye(4);P=csr_matrix(P)
    phases=[]
    for t in range(nt):
        n=p/f'sparse-actual-phase-{t:02d}'
        w=dict(np.load(str(n)+'-metric-frame-and-global-multipliers.npz'))
        st=SiteRows.restore(w['q'],w['Y'],shape,w['affine'])
        phases.append((st,w,load_npz(str(n)+'-focal-chord-diameter.npz')))
    world=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    M,b,eq,_,_=fixed_constraints(end,phases,cap,world,nw,nc)
    if np.max(abs((eq@P).toarray()))>3e-7:raise ArithmeticError('phase scaling broke a first-order invariant')
    wave,wb=full_time_density(p,ts,nw,ng);fixed=(M@P).toarray();wv=(wave@P).toarray()
    Aeq=np.vstack([fixed,wv]);brhs=np.r_[b,wb]
    B=E.Basis(z,*bank['target_shape'],0).b[0];L=frame(B,bank['frame'])
    H=L@matrix(B@bank['target'])@L.swapaxes(1,2);Q=np.linalg.inv(np.linalg.cholesky(H));F=Q@L
    A=Q@bank['gram']@Q.swapaxes(1,2);dT=F@matrix(B@dc)@F.swapaxes(1,2)
    dA=[];e0=float(np.max(abs(np.linalg.eigvalsh(A)-1.)))
    for t,(st,w,_) in enumerate(phases):
        v=st.eval_coeff(pc[t]);T=Q@w['J'].swapaxes(1,2)@w['Y'][:,1:3];V=Q@w['J'].swapaxes(1,2)@v[:,1:3]
        dA.append(V@T.swapaxes(1,2)+T@V.swapaxes(1,2))
    dA=np.asarray(dA)
    # Conservative local trust proposals from the actual uniform trials at
    # each knot. They are only bounds for this new tangent problem.
    limits=np.ones(nt);actual=[]
    for j,row in enumerate(parent['rows']):
        r=dict(np.load(p/f'actual-complete-local-torus-world-step-{j}.npz'));h=float(r['step'])
        ii=np.searchsorted(r['time'],ts)
        if np.max(abs(r['time'][ii]-ts))>1e-13:raise ArithmeticError('original actual knot subset differs')
        actual.append((h,r['geometry'][ii],r['geometry'],r['time']))
    for t in range(nt):
        valid=[h for h,g,_,_ in actual if max(g[t])<=.99990]
        if valid:limits[t]=min(1.,max(.075,1.15*max(valid)))
    # At held times with a true failed uniform geometry trial, limit the same
    # positive interpolation of the new node factors. The nonlinear family is
    # subsequently evaluated at its actual intervening times.
    trust_rows=[];trust_bounds=[]
    for k,time in enumerate(actual[0][3]):
        valid=[h for h,_,g,_ in actual if max(g[k])<=.99990]
        if not valid or max(valid)>=.99:continue
        it=int(np.clip(np.searchsorted(ts,time,side='right')-1,0,nt-2))
        s=(time-ts[it])/(ts[it+1]-ts[it]);s=s*s*(3-2*s)
        row=np.zeros(ny);row[it:it+2]=[1-s,s];trust_rows.append(row);trust_bounds.append(max(.075,1.15*max(valid)))
    if trust_rows:Aeq=np.vstack([Aeq,trust_rows]);brhs=np.r_[brhs,trust_bounds]
    candidate=np.zeros(ny);history=[];best=None;objective=np.zeros(ny);objective[-1]=1.
    bounds=[(0.,float(a)) for a in limits]+[(0.,1.),(-.004,.004),(-.004,.004),(-.0015,.002),(-.10,.015)]
    for iteration in range(24):
        add=[];right=[];maximum=0.
        for sign in (-1.,1.):
            error=sign*(A+candidate[:nt,None,None,None]*dA-np.eye(2))-(sign+e0)*candidate[nt]*dT-(e0+candidate[-1])*np.eye(2)
            lam,U=np.linalg.eigh(error);values=lam[...,1];maximum=max(maximum,float(values.max()))
            arg=np.argmax(values,axis=0);score=values[arg,np.arange(len(z))]
            pp=np.argsort(-score)[:180];tt=arg[pp]
            jj=np.argmax(values,axis=1);tt=np.r_[tt,np.arange(nt)];pp=np.r_[pp,jj]
            for t,i in zip(tt,pp):
                v=U[t,i,:,1]
                r=np.zeros(ny);r[t]=sign*(v@dA[t,i]@v);r[nt]=-(sign+e0)*(v@dT[i]@v);r[-1]=-1.
                add.append(r);right.append(e0-sign*(v@A[t,i]@v-1.))
        safe=float(candidate[-1]+max(0.,maximum));history.append([iteration,e0+safe,float(candidate[-1]),maximum])
        if best is None or safe<best[0]:best=(safe,candidate.copy())
        if iteration and maximum<3e-8:break
        Aeq=np.vstack([Aeq,add]);brhs=np.r_[brhs,right]
        sol=linprog(objective,A_ub=Aeq,b_ub=brhs,bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9})
        if not sol.success:raise ArithmeticError((iteration,sol.message))
        candidate=sol.x
    loss,x=best;alpha=x[:nt]
    a=raw.copy();a['xyz']=raw['xyz']*alpha[:,None,None,None]
    a['return_derivative']=raw['return_derivative']*alpha[:,None];a['target_increment']=x[nt]*dc
    a['relative_cap']=x[-2];a['endpoint_translation_increment']=x[-4:-2]
    np.savez_compressed(out/'true-gate-informed-nonuniform-time-shape-and-target-direction.npz',**a)
    positivity=exact_positive(raw['target']+a['target_increment'])
    rep=dict(original=e0,linear_upper=e0+loss,alpha=alpha,target_factor=x[nt],relative_diameter=x[-2],
             target_positive=positivity,history=history,original_true_per_node_trust=limits,removed_uniform_time_assumption=True,
             inequalities=len(brhs),all_time_positive_row_excess=float(np.max(wv@x-wb)))
    report(out,'actual-geometry-informed-nonuniform-local-time-factors-and-positive-area-comparison.json',rep)
    print('actual gate-informed nonuniform world continuation on the whole torus',rep,flush=True)


if __name__=='__main__':main()
