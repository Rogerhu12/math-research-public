"""Separate the complete saved halfspaces in a nested set of actual shape controls."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog


def basis(nr,na,nrmode,nangle):
    radial=np.sin(np.pi*np.arange(1,nr+1)[:,None]*np.arange(1,nrmode+1)/(nr+1))
    u=2*np.pi*np.arange(na)/na
    angular=np.column_stack([np.ones(na)]+[f(k*u) for k in range(1,nangle+1) for f in (np.cos,np.sin)])
    return sparse.csr_matrix(np.kron(radial,angular))


def solve_saved(matrix,rhs,box,spatial,blocks,steps,tag,output,report):
    dim=spatial.shape[0]
    nper=spatial.shape[1]
    zero=sparse.csr_matrix((dim,nper))
    lift=sparse.bmat([[spatial if i==j else zero for j in blocks] for i in range(9)],format='csr')
    transform=sparse.block_diag((lift,sparse.eye(1)),format='csr')
    design=(matrix@transform).tocsr()
    realbox=sparse.hstack((lift,sparse.csr_matrix((len(box),1))),format='csr')
    operator=sparse.vstack((design,realbox,-realbox),format='csr')
    limits=np.r_[rhs,box,box]
    m=design.shape[0]
    variable=operator.shape[1]-1
    objective=np.r_[np.zeros(variable),1.]
    slack_rows=abs(matrix[:,-1].toarray().ravel())>.5
    baseline=max(-rhs[slack_rows])
    y=np.zeros(variable+1);y[-1]=baseline+1e-10
    selected=np.zeros(len(limits),bool)
    initial=np.where(slack_rows)[0]
    selected[initial[np.argsort(rhs[initial])[:64]]]=True
    # All coefficient bounds on the reduced coordinates are enforced at every solve.
    # They only regularize the finite trial. The full control boxes are also checked.
    bounds=[(-.018,.018)]*variable+[(-.10,.3)]
    solutions=[]
    for it in range(steps):
        answer=linprog(objective,A_ub=operator[selected],b_ub=limits[selected],bounds=bounds,
                       method='highs-ipm',options={'time_limit':40.0})
        row=dict(tag=tag,cycle=it,columns=variable+1,selected=int(selected.sum()),status=int(answer.status))
        if answer.x is None:
            row['message']=answer.message;report.append(row);break
        y=answer.x
        d=operator@y-limits
        true_x=np.asarray(transform@y).ravel()
        fixed=np.r_[~slack_rows,np.ones(2*len(box),bool)]
        # x=0 satisfies all fixed rows; keep the largest fraction feasible for every row.
        violation=operator[fixed,:-1]@y[:-1]
        near=(violation>limits[fixed])&(violation>0)
        scale=min(1.,float(np.min(np.maximum(0,limits[fixed][near])/violation[near]))) if np.any(near) else 1.
        feasible=true_x[:-1]*scale
        slack=float(np.max((matrix[slack_rows,:-1]@feasible-rhs[slack_rows])))
        row.update(max_residual=float(d.max()),radial_scale=scale,feasible_slack=slack,initial_slack=baseline)
        if slack<baseline-1e-8:
            solutions.append((slack,feasible))
            np.savez_compressed(output/f'feasible-{tag}-{it}.npz',x=feasible,slack=slack)
        report.append(row)
        (output/'masters.json').write_text(json.dumps(report,indent=2)+'\n')
        if d.max()<2e-7:break
        for index in (np.flatnonzero(~fixed),np.flatnonzero(fixed)):
            ids=index[(d[index]>2e-8)&~selected[index]]
            selected[ids[np.argsort(d[ids])[-55:]]]=True
    if solutions:return min(solutions,key=lambda pair:pair[0])[1]
    return None


def solve(frames,cfg,report,out,save):
    matrix=sparse.load_npz('prepaid/moving-schur-matrix-0.npz')
    with np.load('prepaid/moving-schur-data-0.npz') as data:
        rhs=data['rhs'];box=data['component_box'];band=float(data['band'])
    assert abs(band-report['band'])<1e-9 and matrix.shape==(25066,2836) and matrix.nnz==617291
    records=[];dim=len(box)//9
    for block_name,blocks in [('fixed',[0,1,2,6,7,8]),('moving',list(range(9)))]:
        for j,(rm,am) in enumerate(cfg['nested_modes']):
            modes=basis(dim//cfg['deform_angles'],cfg['deform_angles'],rm,am)
            tag=f'{block_name}-{rm}-{am}'
            x=solve_saved(matrix,rhs,box,modes,blocks,cfg['cut_iterations'],tag,out,records)
            (out/'masters.json').write_text(json.dumps(records,indent=2)+'\n')
            if x is None:continue
            # Give the parent true verification loop all attained reduced directions.
            number=len(report['models'])
            report['models'].append(dict(cycle=number,status=0,tag=tag,selected_before_validation=False))
            np.savez_compressed(out/f'moving-schur-solution-{number}.npz',x=x)
            save()
    report['recovered_matrix']=dict(shape=matrix.shape,nonzero=matrix.nnz,models=records)
    report['independent_candidate_reads']=[]
    benchmark=max(v['e'] for v in report['before'])
    for item in report['models']:
        with np.load(out/f"moving-schur-solution-{item['cycle']}.npz") as z:
            direction=z['x']
        for amp in cfg['moving_scales']:
            x=amp*direction
            vals=[f.read(x,cfg['radius']) for f in frames]
            e=max(v['e'] for v in vals);k=max(v['k'] for v in vals)
            test=dict(tag=item['tag'],scale=amp,e=e,k=k)
            report['independent_candidate_reads'].append(test);save()
            if e>=benchmark-1e-7 or k>cfg['verify_k']:continue
            gaps=[f.read(x,cfg['radius'],True)['ball'] for f in frames if f.p is not None]
            test['ball']=max(gaps);save()
            if max(gaps)<=0:break
    save();print('INDEPENDENT_FIXED_AND_MOVING_NESTED_TRIALS',json.dumps(report['independent_candidate_reads']),flush=True)
    save();print('RECOVERED_SCHUR_EXCHANGES',json.dumps(records),flush=True)


if __name__=='__main__':
    import r939_move_three_true_time_sections_and_refit_the_induced_middle_metric_on_the_complete_closed_latitude_spindle as parent
    parent.solve=solve
    parent.run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
