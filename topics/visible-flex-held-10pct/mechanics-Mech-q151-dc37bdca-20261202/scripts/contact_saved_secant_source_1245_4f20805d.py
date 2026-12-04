"""Continue descent at one accepted signed-source hand point, saving the actual gradient and secant pairs."""
from pathlib import Path
import json
import os
import tempfile
from time import monotonic

import numpy as np
from scipy.linalg import cho_factor,cho_solve
from contact_F15_30deg_fine_4f20805d import check,digest,raw
from contact_loaded_tangent_4f20805d import assemble_loaded


def state_path(folder,x,d):
    return folder/('optimizer_'+raw(x)+'_'+raw(d)+'.npz')


def bind(folder,control,rule,x,d):
    path=state_path(folder,x,d)
    if not path.is_file():return None
    with np.load(path,allow_pickle=False) as data:
        meta=json.loads(data['metadata'].item())
        gs=data['shell_gradient'].copy();s=data['steps'].copy();y=data['gradient_changes'].copy()
    check(meta['owner']==[control.operator_identity,rule.name,raw(x),raw(d)] and
          meta['implementation']==digest(__file__) and all(raw(v)==meta[k] for k,v in
             [('shell_gradient_sha256',gs),('steps_sha256',s),('gradient_changes_sha256',y)]) and
          s.shape==y.shape and s.ndim==2 and s.shape[1]==control.W.shape[1]+2*int(control.soft) and len(s)<=16 and
          gs.shape==x.shape and np.isfinite(s).all() and np.isfinite(y).all(),
          'The saved hand optimizer has different coordinates, source or arrays')
    rule.bind_signed(x,meta['shell_energy_Nmm'],gs,meta['material'])
    pairs=[]
    for step,dg in zip(s,y):
        sy=float(step@dg)
        check(sy>0 and np.isfinite(sy),'Nonpositive saved secant curvature')
        pairs.append((step,dg,1./sy))
    return pairs,float(meta['radius'])


def write(folder,control,rule,x,d,pairs,radius):
    u,gs,mat=rule(x);n=control.W.shape[1]+2*int(control.soft)
    s=np.asarray([p[0] for p in pairs],dtype=float).reshape(-1,n)
    y=np.asarray([p[1] for p in pairs],dtype=float).reshape(-1,n)
    meta=dict(owner=[control.operator_identity,rule.name,raw(x),raw(d)],implementation=digest(__file__),
              shell_energy_Nmm=float(u),material=mat,shell_gradient_sha256=raw(gs),steps_sha256=raw(s),
              gradient_changes_sha256=raw(y),radius=float(radius))
    path=state_path(folder,x,d)
    with tempfile.NamedTemporaryFile(dir=folder,delete=False) as fp:
        tmp=Path(fp.name)
        np.savez_compressed(fp,metadata=json.dumps(meta,sort_keys=True),shell_gradient=gs,steps=s,gradient_changes=y)
        fp.flush();os.fsync(fp.fileno())
    tmp.replace(path)
    return path


def correct(folder,control,rule,x,d,first,keep,record,guard):
    """Use the signed natural Koiter metric and current contact tangent only as a descent preconditioner."""
    n=control.W.shape[1]
    check(control.W.shape==(1251,1245) and len(first[1])==n and not control.soft and not np.any(d) and
          (control.shell.K,control.shell.M,control.shell.h,control.p.end)==(24,8,.2,'free'),
          'Different registered shell, chart, or allowed hand')
    pairs,radius=bind(folder,control,rule,x,d) or ([],4.)
    current=first;cf=None;bad=0;recent=[]
    if not state_path(folder,x,d).exists():write(folder,control,rule,x,d,pairs,radius)
    for iteration in range(4096):
        guard()
        if control.allowed(current[2]):return x,d,current
        if cf is None:
            t=monotonic();W=control.W
            H,_,_,act=assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,W,guard=guard)
            H+=W.T@(control.shell._reference@W);H=(H+H.T)*.5
            scale=max(1.,np.max(abs(H.diagonal())))
            for shift in [0.,scale*1.e-11,scale*1.e-8,scale*1.e-5,scale*1.e-2,scale,2*np.linalg.norm(H,np.inf)]:
                try:cf=cho_factor(H+shift*np.eye(n),lower=True,check_finite=False);break
                except np.linalg.LinAlgError:continue
            check(cf is not None,'Directional preconditioner could not be factored')
            record(dict(kind='search_metric_only',active_set=act['active_set_sha256'],x=raw(x),shift=float(shift),
                        elapsed_s=monotonic()-t))
        g=current[1];q=g.copy();alphas=[]
        for s,y,rho in reversed(pairs):
            alpha=rho*float(s@q);q-=alpha*y;alphas.append(alpha)
        v=cho_solve(cf,q,check_finite=False)
        for (s,y,rho),alpha in zip(pairs,reversed(alphas)):v+=s*(alpha-rho*float(y@v))
        v=-v; slope=float(g@v)
        if not np.isfinite(slope) or slope>=0:
            pairs=[];v=-cho_solve(cf,g,check_finite=False);slope=float(g@v)
        check(slope<0 and np.isfinite(v).all(),'Nonfinite or ascending direction')
        norm=np.linalg.norm(v)
        if norm>radius:v*=radius/norm;slope=float(g@v)
        event=dict(kind='G5_true_gradient_search',iteration=iteration,x=raw(x),before_J=current[0]/1000,
                   projected_inf=current[2]['projected_inf'],trial_steps=[],secants=len(pairs))
        ok=False
        for j in range(16):
            guard();alpha=2.**(-j);step=alpha*v;tx,td=control.trial(x,d,step)
            try:trial=control.read(rule,tx,td)
            except ValueError as err:
                if str(err)!='Degenerate or nonfinite fine-rule field':raise
                event['trial_steps'].append(dict(alpha=alpha,degenerate=True));continue
            E,dg,ob=trial
            ok=(np.isfinite(E) and np.isfinite(dg).all() and ob['proper_pose'] and
                ob['constraint_residual']<1.e-7 and E<=current[0]+1.e-4*alpha*slope)
            event['trial_steps'].append(dict(alpha=alpha,energy_J=E/1000,projected_inf=ob['projected_inf'],accepted=bool(ok)))
            if not ok:continue
            y=dg-g;sy=float(step@y)
            if sy>1e-12*np.linalg.norm(step)*np.linalg.norm(y):pairs=(pairs+[(step,y,1./sy)])[-16:]
            if j==0 and norm>.8*radius:radius=min(100.,2*radius)
            elif j>3:radius=max(1e-6,radius/2)
            recent.append((np.linalg.norm(dg),current[0]-E));recent=recent[-32:]
            x,d,current=tx,td,trial
            latest=write(folder,control,rule,x,d,pairs,radius)
            keep(x,d,ob)
            for previous in folder.glob('optimizer_*.npz'):
                if previous!=latest:previous.unlink()
            break
        record(event)
        if not ok:bad+=1
        elif len(recent)==32:
            grad=np.array([p[0] for p in recent]);drop=sum(p[1] for p in recent)
            if np.min(grad[16:])>=.95*np.min(grad[:16]) and drop<1e-7*max(1.,abs(current[0])):bad+=1
            else:recent=[];bad=0;continue
        else:continue
        if bad>=2:break
        pairs=[];cf=None;radius=max(1e-7,radius/2);recent=[]
    return x,d,current
