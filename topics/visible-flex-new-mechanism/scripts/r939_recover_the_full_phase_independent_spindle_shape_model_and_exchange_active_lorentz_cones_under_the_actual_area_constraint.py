"""Exchange complete Lorentz cones for the finite area-eliminated phase-free spindle shape model."""
from pathlib import Path
import numpy as np
from r939_lower_the_actual_curvature_peaks_of_eight_spindle_layouts_with_compact_normal_quadratics_and_two_global_upper_annulus_fields import sparse,assemble,prev,ball_rows,audit,dual_covectors
from r939_solve_exact_active_lorentz_subsets_of_the_retained_material_models_and_check_every_original_primal_and_dual_row import exchange

def solve(F,G0,hard,en,ef,old,systems,cal,op,trust,it,out,geom,cfg,folder,counts):
    nvar=sum(f.size for f in systems)
    S=systems+cal
    if it==0:
        A=sparse.load_npz(folder/'conditional-integrated-cones-0.npz')
        with np.load(folder/'conditional-integrated-conic-direction-0.npz') as saved:
            b,units,obj,ids,kid,ag,az,raw=(saved[k].copy() for k in ('b','units','objective','ids','bend_ids','area_column','area_derivative','reduced_boundary_rows'))
            seed=dict(primal=saved['primal'].copy(),dual=saved['dual'].copy())
        if len(units)!=nvar:raise ArithmeticError('Restored spatial fields differ from the retained model')
        L=np.linalg.inv(np.linalg.cholesky(G0[ids]));meta=dict(points=len(ids),linear_rows=A.shape[0]-6*len(ids))
    else:
        S=systems+cal;nvar=sum(s.size for s in systems);nv=nvar+4;r=op['r']
        rows,ag=en.rows(ef,old[1],old[2],S);az=ag[-2:].sum()
        if abs(az)<1e-5:raise ArithmeticError('Vanishing partial derivative in the area elimination')
        def red(D):return D[...,:-2]-D[...,-2:].sum(axis=-1,keepdims=True)*ag[:-2]/az
        units=np.concatenate([np.full(s.size,op['horizontal_bound'] if j<2 else op['vertical_bound'])*trust for j,s in enumerate(systems)])
        L=np.linalg.inv(np.linalg.cholesky(G0));G=L@F['G']@L.transpose(0,2,1);err=abs(np.linalg.eigvalsh(G)-1).max(axis=1)
        ids=np.unique(np.r_[np.argsort(-err)[:400],np.arange(0,len(err),op['stride'])])
        H,L,D=prev.derivatives(prev.cut(F,ids),G0[ids],S)
        ED=[sparse.hstack((sparse.csr_matrix(red(d)*units),sparse.csr_matrix((len(ids),4)))) for d in D]
        ineq=[];rss=[]
        def add(d,i,base):
            l=np.zeros(nv);l[:nvar]=red(d)*units
            if i is not None:l[nvar+i]=-1
            ineq.append(l);rss.append(-base)
        for k,j,val,d in rows:
            add(d,2,val-1)
            if j==-1:add(d,None,op['energy_fraction']*(val-1))
        kid,kv,kd=prev.bends(geom,S,op['bend_points'])
        top=float(abs(geom['K']).max())
        for v,d in zip(kv,kd):
            if v>=top-op['near_peak']:add(d,None,(v-top)*.6+op['bend_descent'])
        for v,d in zip(kv,kd):add(r*d,1,r*v-1)
        ps,g,n=prev.pairs(geom,hard,r,op['ball_work'],817);B=ball_rows(g,n,ps,S,r)
        for v,d in zip(ps,B):add(100*d,3,100*v[0])
        obj=np.r_[np.zeros(nvar),op['spectrum_weight'],op['bend_weight'],op['energy_weight'],op['ball_weight']]
        lo=np.r_[-np.ones(nvar),np.zeros(4)];hi=np.r_[np.ones(nvar),err.max()+op['strain_room'],2,.4,.6]
        A,b,meta=assemble(H,ED,obj,lo,hi,nvar,sparse.csr_matrix(ineq),np.asarray(rss))
        raw=np.array([red(row[-1]) for row in rows])
        seed=dict(primal=np.r_[np.zeros(nvar),float(err.max()),max(0.,r*top-1),max(0.,max(val for _,_,val,_ in rows)-1),max(0.,100*max(v[0] for v in ps))],dual=np.zeros(len(b)))
    if it==0 and cfg.get('accepted_active_subset'):
        from types import SimpleNamespace
        with np.load(folder/cfg['accepted_active_subset']) as recovered:
            z=recovered['primal'];ids_row=recovered['original_row_indices']
            dual=np.zeros(len(b));dual[ids_row]=recovered['reduced_dual']
            slack=b-A@z;slack[ids_row]=recovered['reduced_slack']
        ans=SimpleNamespace(status='Solved');logs=[{'prior_solved_subset':cfg['accepted_active_subset']}]
    else:
        ans,z,dual,slack,ns,secs,logs=exchange(A,b,obj,meta,seed,cfg,out,f'ordered-{it}',counts)
    ch=audit(A,b,obj,z,dual,slack,meta);gate=max(ch['maximum_stationarity'],abs(ch['signed_primal_dual_gap']),ch['maximum_primal_equation'],-ch['minimum_actual_soc_margin'],-ch['minimum_actual_linear_margin'],-ch['minimum_dual_soc_margin'],-ch['minimum_dual_linear_margin'])
    sol=z[:nvar]*units;area_col=-ag[:-2]@sol/az
    # Check true first-variation eigenvalues on the exact model material sites, independently of the affine slack.
    H,_,D=prev.derivatives(prev.cut(F,ids),G0[ids],S);full=np.r_[sol,area_col,area_col]
    for col,(i,j) in zip(D,[(0,0),(0,1),(1,1)]):
        H[:,i,j]+=col@full;H[:,j,i]=H[:,i,j]
    errspec=float(abs(np.linalg.eigvalsh(H)).max())-z[nvar]
    pressure=dual_covectors(dual,meta,L,F['G'][ids])
    np.savez_compressed(out/f'ordered-checked-model-{it}.npz',primal=z,dual=dual,slack=slack,objective=obj,b=b,units=units,ids=ids,coeff=sol,area_column=az,area_derivative=ag,reduced_boundary_rows=raw,independent_full_spectrum_error=errspec,**pressure)
    if it>0:sparse.save_npz(out/f'ordered-new-model-{it}.npz',A)
    return sol,dict(**ch,gate=max(gate,errspec),status=str(ans.status),full_spectral_violation=errspec,active_rounds=len(logs),restored_parent_matrix=it==0),raw@sol,area_col
