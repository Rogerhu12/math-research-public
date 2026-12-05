"""Change the globally defined isometric differential using its anchored circulation duals."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r939_solve_the_three_anchored_period_potentials_on_every_spindle_graph_and_fit_one_smooth_cartesian_world_on_the_fixed_metric as period

rotor,lie,lib,des=period.rotor,period.lie,period.lib,period.des


def reopen(z,i,it,cfg):
    old=Path(f'rotfilm/actual-rotation-coframe-{i}-{it}.npz')
    gfile=Path(f'periods/period-potentials-{i}-{it}.npz')
    with np.load(old) as a,np.load(gfile) as g:
        ids=g['ids']
        if not np.array_equal(ids,a['ids']):raise ValueError('coframe and graph materials disagree')
        left=g['left'];right=g['right'];length=g['length'];fixed=g['fixed']
        original=g['integrals']/length[:,None]
        A=a['final_position_form'];D=a['final_derivative']
        W=g['dual_normalized'];V=g['anchored']
    m=len(left);ii=np.arange(m)
    E=sparse.csr_matrix((np.r_[-1/length,1/length],(np.tile(ii,2),np.r_[left,right])),shape=(m,len(ids)))
    # The last physical correction changes the exact position increment by a node coboundary.
    with np.load(f'rotfilm/global-rotor-physical-spindle-{i}.npz') as a:
        prev=a['jets'][it,0,ids]
    current=z['jets'][it,0,ids]
    change=current-prev
    if abs(change[fixed]).max()>3e-12:raise ArithmeticError('a hard cap position moved')
    y=original-E@change
    V=V-change
    primal=np.max(abs(y-E@V),axis=0)
    dual=np.sum(y*W,axis=0)
    if np.max(abs(primal-dual))>1e-5:raise ArithmeticError('previous anchored optimality was lost')
    return dict(ids=ids,hard=fixed,left=left,right=right,lengths=length,E=E,val=y,initial=y.copy(),
                V=V,W=W,eta=primal,it=it,t=float(z['times'][it]),A=A,D=D,
                B=[b[ids].toarray() for b in z['rotbasis']],
                s=z['s'][ids],u=z['u'][ids],p=np.zeros_like(A),h=np.zeros_like(D))


def edge_value(f,A,D):
    a,_=rotor.edge(f,A,D,f['left'],f['right'],False)
    return a/f['lengths'][:,None]


def cycle_plane(f,w,j):
    mask=np.abs(w)>1e-11
    i=np.flatnonzero(mask)
    _,der=rotor.edge(f,f['A'],f['D'],f['left'][i],f['right'][i],True)
    q=np.einsum('e,ep->p',w[i]/f['lengths'][i],der[:,j])
    return float(w@f['val'][:,j]),np.concatenate([v*q for v in lie.temporal(f['t'])])


def trial(f,x):
    A,D,angle=rotor.rotate(f,x)
    vals=f['val']+edge_value(f,A,D)-f['base_edge']
    a,V,W=period.potentials({**f,'val':vals})
    eta=np.array([q['eta'] for q in a])
    return dict(val=vals,eta=eta,V=V,W=W,A=A,D=D,angle=angle)


def solve_subproblem(cuts,box,pen):
    b=np.array([a for a,g in cuts]);J=np.array([g for a,g in cuts]);n=J.shape[1]
    # Split the signed coefficients so a small one-norm cost selects bounded, sparse angular changes.
    M=sparse.hstack((sparse.csr_matrix(J),sparse.csr_matrix(-J),-np.ones((len(cuts),1))),format='csr')
    sol=linprog(np.r_[np.full(2*n,pen),1.],A_ub=M,b_ub=-b,
           bounds=[(0,box)]*(2*n)+[(0,None)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n]-sol.x[n:2*n],float(sol.x[-1]),float(sol.fun)


def move_rotations(groups,cfg,out,report,save):
    fit=[f for fs in groups[:3] for f in fs];all_frames=sum(groups,[])
    steps=[];n=9*fit[0]['B'][0].shape[1]
    for stage in range(cfg['dual_cycle_stages']):
        for f in all_frames:f['base_edge']=edge_value(f,f['A'],f['D'])
        base=max(float(f['eta'].max()) for f in fit)
        rec=dict(before=base,trials=[]);report['rotation_steps'].append(rec)
        cuts=[cycle_plane(f,f['W'][:,j],j) for f in fit for j in range(3)]
        if stage==0:
            f=fit[-1];j=int(np.argmax(f['eta']));w=f['W'][:,j]
            v=np.random.default_rng(939101).normal(size=n);v/=np.linalg.norm(v);h=2e-5
            ap,dp,_=rotor.rotate(f,h*v);am,dm,_=rotor.rotate(f,-h*v)
            fd=(w@(edge_value(f,ap,dp)[:,j]-edge_value(f,am,dm)[:,j]))/(2*h)
            rec['cycle_derivative_absolute_error']=abs(float(fd-cycle_plane(f,w,j)[1]@v))
            if rec['cycle_derivative_absolute_error']>1e-7:raise ArithmeticError('bad circulation derivative')
        best=base;win=None
        for rnd in range(cfg['dual_cycle_exchanges']):
            direction,model,fobj=solve_subproblem(cuts,cfg['dual_cycle_box'],cfg['dual_cycle_one_norm'])
            np.savez_compressed(out/f'cycle-rotation-model-{stage}-{rnd}.npz',offset=[c for c,v in cuts],
                              rows=[v for c,v in cuts],direction=direction,predicted=model,objective=fobj)
            for scale in cfg['dual_cycle_scales']:
                dx=scale*direction;res=[trial(f,dx) for f in fit]
                peak=max(float(g['eta'].max()) for g in res);angle=max(g['angle'] for g in res)
                rec['trials'].append(dict(round=rnd,scale=scale,peak=peak,angle=angle,
                                          cuts=len(cuts),predicted=model))
                if peak<best-1e-6 and angle<=cfg['dual_rotation_max_angle']:
                    best=peak;win=(dx,res)
                if scale==1:
                    for f,ans in zip(fit,res):
                        for j in range(3):
                            # This circulation is feasible at every rotation of this graph.
                            # Its plane is based at the current field, not at the trial angle.
                            if ans['eta'][j]>.70*base:
                                cuts.append(cycle_plane(f,ans['W'][:,j],j))
            save()
        if win is None:
            print('DUAL_CIRCULATION_STAGE',json.dumps(rec),flush=True);break
        dx,res=win;steps.append(dx)
        held=[trial(f,dx) for f in sum(groups[3:],[])]
        for f,ans in zip(all_frames,res+held):f.update(ans)
        rec.update(accepted=best,held=[[float(max(g['eta'].max() for g in fs)),
                    float(max(np.linalg.norm(g['eta']) for g in fs))] for fs in groups[3:]])
        np.save(out/'accepted-circulation-rotations.npy',np.stack(steps))
        for i,fs in enumerate(groups):
            for f in fs:
                np.savez_compressed(out/f'actual-dual-coframe-{i}-{f["it"]}.npz',ids=f['ids'],t=f['t'],
                    A=f['A'],D=f['D'],normalized=f['val'],dual=f['W'],potential=f['V'],
                    eta=f['eta'],left=f['left'],right=f['right'],length=f['lengths'],fixed=f['hard'])
        save();print('DUAL_CIRCULATION_STAGE',json.dumps(rec),flush=True)
    return steps


def run(cfg,out):
    rep=dict(parent=47538533565,rotation_steps=[],complete=[],finite_lp_calls_per_trial=36)
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    prev=json.loads(Path('periods/summary.json').read_text())
    rep['baseline_physical']=[{k:v['physical'][k] for k in ('e','k','ball','k0')} for v in prev['final']]
    allg=[];zs=[];save()
    for i in range(5):
        z=des.arrays(f'periods/anchored-period-physical-spindle-{i}.npz')
        z['whiten']=des.whiten(z['jets'][0]);z['basis']=lie.basis(z,cfg)
        kn=lib.knots(dict(deform_end=6.26,deform_cells=cfg['cycle_rotation_cells']))
        z['rotbasis']=lib.material_basis(z['s'],z['u'],kn,cfg['cycle_rotation_angles'],[(0,0),(1,0),(0,1)])
        fs=[reopen(z,i,it,cfg) for it in lie.select_times(z,cfg['rotation_times'])]
        zs.append(z);allg.append(fs)
    rep['restored_sixty_dual_supports']=[[v['eta'].tolist() for v in fs] for fs in allg];save()
    steps=move_rotations(allg,cfg,out,rep,save)
    if steps:
        # A changed exact rotation field prescribes new edge targets to the physical minimax and geometry rows.
        dx=period.world_step(zs,allg,cfg,out,rep,save)
        if dx is not None:np.save(out/'physical-step-after-dual-rotation.npy',dx)
    else:dx=None
    for i,(z,fs) in enumerate(zip(zs,allg)):
        if dx is not None:z=lie.advance(z,dx,1.)
        val=lie.repair.maxima(z,cfg)[0]
        edge=[]
        for f in fs:
            this=f['val'].T.ravel()
            resid=this-period.world_graph(zs[i],f)@dx if dx is not None else this
            edge.append(dict(t=f['t'],component_optima=f['eta'].tolist(),edge_peak=float(abs(resid).max()),
                             old_edge_peak=float(abs(f['initial']).max())))
        np.savez_compressed(out/f'dual-cycle-physical-spindle-{i}.npz',
              **{k:v for k,v in z.items() if k not in ('basis','rotbasis','whiten')})
        row=dict(layout=i,edges=edge,physical=val);rep['complete'].append(row);save()
        print('DUAL_CIRCULATION_PHYSICAL',json.dumps(dict(layout=i,terminal=edge[-1],
            physical={k:val[k] for k in ('e','k','ball','k0')})),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
