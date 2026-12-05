"""Test isotropic, axial and fully affine expanding flows using only the archived Cartesian two-jets."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog


def frame(z,i):
    J=z['world'][i]
    n=np.cross(J[2],J[1])
    n/=np.linalg.norm(n,axis=1)[:,None]
    return np.r_[J[0],z['poles'][i]],np.r_[n,z['pole_normals'][i]]


def matrices():
    out=[]
    for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)):
        A=np.zeros((3,3));A[i,j]=A[j,i]=1.;out.append(A)
    for i,j in ((0,1),(0,2),(1,2)):
        A=np.zeros((3,3));A[i,j]=1.;A[j,i]=-1.;out.append(A)
    return np.stack(out)


def optimize(x,n,r,sign,mode):
    n=n*sign;y=x-r*n
    B=matrices()
    if mode=='isotropic':B=np.eye(3)[None]
    if mode=='axial':B=np.array([np.diag([1.,1.,0.]),np.diag([0.,0.,1.])])
    if mode=='symmetric':B=B[:6]
    rows=np.column_stack([np.einsum('ni,mij,nj->nm',n,B,y),n,-np.ones(len(x))])
    eq=np.r_[np.trace(B,axis1=1,axis2=2),0.,0.,0.,0.][None]
    # Every true positive symmetric part satisfies all the inequalities in cuts.
    dirs=list(np.eye(3))
    if mode in ['symmetric','affine']:
        dirs.extend([v/np.linalg.norm(v) for v in [[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]] if np.linalg.norm(v)>0])
    cuts=[np.r_[np.einsum('i,mij,j->m',v,B,v),0.,0.,0.,0.] for v in dirs]
    indices=np.arange(0,len(x),max(1,len(x)//360))
    sol=None
    for count in range(24):
        A=np.vstack((rows[indices],cuts))
        fit=linprog(np.r_[np.zeros(A.shape[1]-1),-1.],A_ub=-A,b_ub=np.zeros(len(A)),
            A_eq=eq,b_eq=[3.],bounds=[(None,None)]*A.shape[1],method='highs',
            options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        if not fit.success:return dict(status=fit.status,description=fit.message)
        sol=fit.x;M=np.einsum('i,ijk->jk',sol[:len(B)],B)
        ev,V=np.linalg.eigh((M+M.T)/2)
        error=rows@sol
        # The outer LP already bounds all admissible matrices from above even before convergence.
        if sol[-1]<-2e-5:
            active=np.flatnonzero(abs(fit.ineqlin.marginals)>1e-10)
            data=[]
            for j in active:
                data.append([int(indices[j]) if j<len(indices) else -int(j-len(indices)+1),float(-fit.ineqlin.marginals[j])])
            return dict(status='negative outer optimum',upper=float(sol[-1]),sample_min=float(error.min()+sol[-1]),
                eigen=ev.tolist(),active=data,positive_cone_cuts=np.asarray(cuts).tolist(),
                trace_dual=float(fit.eqlin.marginals[0]),tested=len(indices))
        bad=np.flatnonzero(error< -2e-8)
        if not len(bad) and ev[0]>2e-7:
            break
        if len(bad):
            pick=bad[np.argsort(error[bad])[:36]]
            indices=np.unique(np.r_[indices,pick])
        if ev[0]<0:
            v=V[:,0];cuts.append(np.r_[np.einsum('i,mij,j->m',v,B,v),0.,0.,0.,0.])
        elif not len(bad):break
    gamma=float((rows@sol).min()+sol[-1])
    return dict(status='finite positive' if gamma>0 and ev[0]>0 else 'undecided',
                upper=float(sol[-1]),sample_min=gamma,eigen=ev.tolist(),matrix=M.tolist(),b=sol[len(B):len(B)+3].tolist(),tested=len(indices))


def run(cfg,out):
    blocks=[]
    for i in range(4):
        with np.load(f'repaired/final-six-{i}.npz') as f:blocks.append({k:f[k] for k in ['times','world','poles','pole_normals']})
    report=dict(source_run=cfg['source_run'],r=cfg['target_reach'],states=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    for ti in cfg['times']:
        data=[frame(z,int(np.flatnonzero(z['times']==ti)[0])) for z in blocks if np.any(z['times']==ti)]
        if not data:continue
        x=np.concatenate([a for a,b in data]);n=np.concatenate([b for a,b in data])
        entry=dict(time=ti,points=len(x),fits={});report['states'].append(entry)
        for sg in [-1,1]:
            for mode in ['isotropic','axial','symmetric','affine']:
                entry['fits'][f'{sg}/{mode}']=optimize(x,n,cfg['target_reach'],sg,mode)
        print('CLOSED_SPINDLE_AFFINE_FLOW',ti,json.dumps({k:(d['status'],d.get('upper'),d.get('sample_min')) for k,d in entry['fits'].items()}),flush=True)
        save()
    report['additional_coordinate_equations']=0;report['new_shape_steps']=0;save()

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
