"""A full-field finite step on the existing spindle, in two actual labels and a spatial normal spline."""
import json,sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import minimize
from scipy.sparse.linalg import splu

import r939_move_a_partition_of_local_cartesian_affine_fields_on_the_actual_midpoint_anchored_spindle_movie as partition
import r939_stabilize_the_five_true_spindle_strain_components_with_all_metric_entries_and_an_extremal_bundle as stable
import r939_move_the_two_labels_and_all_three_world_components_together_on_the_curvature_repaired_spindle_movie as driver

cap=partition.prior
five=cap.five
prev=five.prior
bm=five.bm


def restore(X,cfg):
    rr=prev.loadz('repaired/normal-fields.npz')
    native=prev.loadz('repaired/used-labels.npz')['coefficients']
    regular=prev.loadz('retained/used-1.npz')['coefficients']
    polar=prev.loadz('new/family-0-controls.npz')
    layers=[prev.loadz(f'part/used-{i}.npz') for i in range(2)]
    def material(t,s,u):
        return prev.label.evaluate(X,s,u,t,rr['rows'],rr['coefficients'],native,cfg['label_plan'])
    def world(t,s,u):
        J=five.full_jet_fields(material,X,cfg['older_five_plan'],regular,t,s,u)
        J=cap.deformation(X,J,s,u,t,polar['anchors'],polar['coefficients'],None)
        for part in layers:
            J=partition.field(X,J,s,t,part['sites'],part['coefficients'])
        return J
    return world


def normal_controls(X,world,plan):
    radial,angular,nt=plan['radial'],plan['angular'],plan['temporal']
    B=five.outer_basis(X,np.array([0.]),np.array([0.]),plan)
    ss=np.repeat([np.mean(B.knots[i+1:i+4]) for i in range(radial+3)],angular)
    uu=np.tile(np.arange(angular)*2*np.pi/angular,radial+3)
    knots=np.r_[[0.]*4,np.linspace(0,1,nt-2)[1:-1],[1.]*4]
    times=[np.mean(knots[i+1:i+4]) for i in range(nt-1)]
    result=[];mats=[]
    for t in times:
        J=world(float(t),ss,uu)
        n=np.cross(J[1],J[2]);n/=np.linalg.norm(n,axis=1)[:,None]
        if not np.isfinite(n).all():raise ValueError('nonregular control frame')
        result.append(n)
        E=sparse.eye(B.n,format='csr')
        columns=sparse.vstack([sparse.diags(n[:,k]) for k in range(3)],format='csr')
        mats.append(sparse.block_diag([E,E,columns],format='csr'))
    return np.stack(result),sparse.block_diag(mats,format='csr')


def directions(X,blocks,plan,R):
    # Reduce the quadratic form before factorization, retaining normal/label cross terms.
    # Reuse the assembled five-field quadratic form before applying the new normal restriction.
    class Capture:
        def __init__(self,A):
            self.matrix=A
            self.rhs=None
        def solve(self,b):
            self.rhs=b.copy()
            return np.zeros_like(b)
    native=stable.splu
    try:
        stable.splu=Capture
        samples,captured,_,_=stable.assemble(X,blocks,plan)
    finally:
        stable.splu=native
    A,rhs=captured.matrix,captured.rhs
    mat=(R.T@A@R).tocsc()
    fac=splu(mat);b=R.T@rhs;ls=fac.solve(b);y=ls.copy();history=[]
    allA=[];loads=[];best=np.inf;winner=y.copy()
    for iteration in range(plan['bundle_rounds']+1):
        cuts,off,peak=stable.separated(samples,R@y,plan,plan['active'])
        if peak<best:best=peak;winner=y.copy()
        history.append(float(peak))
        if iteration==plan['bundle_rounds']:break
        allA.append(cuts@R);loads.append(off)
        M=sparse.vstack(allA,format='csr');d=np.concatenate(loads)+M@ls
        V=fac.solve(M.T.toarray())/plan['bundle_rate'];H=M@V;H=(H+H.T)/2
        weights=np.zeros(len(d));weights[np.argmax(d)]=1.
        fit=minimize(lambda w:(float(.5*w@H@w-d@w),H@w-d),weights,jac=True,
            bounds=[(0.,1.)]*len(d),constraints=[dict(type='eq',fun=lambda w:w.sum()-1.,jac=lambda w:np.ones(len(w)))],
            method='SLSQP',options=dict(ftol=1e-12,maxiter=160))
        w=np.maximum(fit.x,0.);w/=w.sum()
        y=.22*y+.78*(ls-V@w)
    B=samples[0][0]
    opts=[('quadratic',five.unpack(R@ls,plan,B)),('active_normals',five.unpack(R@winner,plan,B))]
    opt=[]
    for name,cs in opts:
        q=cs.copy()
        t0=five.time_coefficients(0.,plan)
        if abs(t0[0]-1)>1e-12:raise ValueError('unexpected initial time basis')
        shift=np.einsum('k,knj->nj',t0,q[:,:,2:])
        scale=min(1.,plan['initial_displacement']/max(1e-16,np.linalg.norm(shift,axis=1).max()))
        q[0,:,2:] -= (1-scale)*shift
        if not any(np.max(abs(q-a))<1e-10 for _,a in opt):opt.append((name,q))
    return opt,dict(samples=len(samples),unknowns=len(ls),normal_residual=float(np.linalg.norm(mat@ls-b)/np.linalg.norm(b)),history=history)


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048)
    X=cap.base.Movie.load('input/movie-0.npz')
    zz=[prev.loadz(f'part/final-six-{i}.npz') for i in range(4)]
    plan=cfg['normal_plan'];old=restore(X,cfg)
    report=dict(parent=cfg['source_run'],finite_trials=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda a:a.item())+'\n')
    save()
    check=[]
    for z in zz:
        idx=np.unique(np.linspace(0,len(z['s'])-1,38).astype(int))
        for it in [0,len(z['times'])//2,len(z['times'])-1]:
            J=old(float(z['times'][it]),z['s'][idx],z['u'][idx])
            check.append(np.max(abs(J-z['world'][it][:,idx]),axis=(1,2)))
    report['recovery_error']=np.max(check,axis=0).tolist();save()
    if max(report['recovery_error'])>2e-8:raise ValueError(('off-grid recovery',report['recovery_error']))
    n,R=normal_controls(X,old,plan);np.savez_compressed(out/'normal-controls.npz',axes=n)
    opts,report['solver']=directions(X,zz[:2],plan,R)
    use=[np.unique(np.r_[np.arange(0,len(z['times']),plan['trial_stride']),len(z['times'])-1]) for z in zz[:2]]
    best=max(float(abs(cap.metric_info(z['world'][i],z['reference'])[0]-1).max()) for z,ii in zip(zz[:2],use) for i in ii)
    report['before']=best;report['accepted']=None;winner=None;save()
    for name,c in opts:
        np.savez_compressed(out/f'proposed-{name}.npz',coefficients=c)
        for step in plan['scales']:
            d=step*c;gate=prev.label.guarded(d[:,:,:2],plan,X)
            rec=dict(name=name,scale=step,chart=gate);report['finite_trials'].append(rec)
            if max(gate['max_radial_derivative'],gate['max_angular_derivative'])>=.85:
                rec['status']='chart';save();continue
            val=[driver.read_field(old,X,z,plan,d,ii,cfg['target_reach'])[0] for z,ii in zip(zz[:2],use)]
            e,k,gap=np.max(val,axis=0);rec['work']=val
            if e<best-1e-7 and k<plan['finite_k'] and gap<2e-8:
                best=e;winner=d.copy();report['accepted']=[name,step]
            save();print('NORMAL_AND_LABEL_TRIAL',name,step,val,flush=True)
    report['final']=[]
    for i,z in enumerate(zz):
        if winner is not None:
            np.savez_compressed(out/'used-normal-and-labels.npz',coefficients=winner)
            _,values,_=driver.read_field(old,X,z,plan,winner,range(len(z['times'])),cfg['target_reach'])
            z['world']=np.stack(values)
        block=prev.prev.field.Block(z,cfg,1)
        data=block.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        data['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),cfg['target_reach']))
        data['extrema']=cap.worst(X,z,z['world'],z['reference'])
        report['final'].append(data);save()
        np.savez_compressed(out/f'final-six-{i}.npz',**z)
        print('NORMAL_AND_LABEL_FINAL',i,json.dumps(data),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
