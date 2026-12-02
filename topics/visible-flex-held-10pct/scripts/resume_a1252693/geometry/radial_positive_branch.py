"""Continue an already positive fixed-height annulus to the unforced refined equations in its regular chart."""
import shutil
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from annulus_lobatto import R,W,assemble
from fixed_native_reduced_annulus import step,system
from radial_paid_return import sha,read,word,put,peak
from radial_positive_lift import arguments,prepare,screen
from radial_regular_roots import run as rigorous_regular

def checkpoint(path,t,y,v,tau,binding,trial):
    temp=path.with_suffix('.part.npz')
    np.savez_compressed(temp,x=t,y=y.T,dy=v.T,tau=tau,binding=binding,trial=trial)
    temp.replace(path)

def solve(a):
    md,t,y,v,B,upper,initial=prepare(a);m=md.M;k=y.shape[1];work=a.out
    work.mkdir(parents=True,exist_ok=False)
    given=None;history=[];tau=0.;advance=.25;previous=None
    if a.resume:
        saved=read(a.resume/'source.json');key=sha(a.resume/'source.json')
        for name in ('L1_field','geometry','metric','old_native','old_cut','native_J','outer_height','positive_L1_certificate',
                     'grid','new_grid_words','exact_old_state_words','exact_old_derivatives_words'):
            assert initial[name]==saved[name]
        with np.load(a.resume/'original-forcing.npz') as z:
            paid_B=z['B'];assert word(paid_B)==saved['forcing'] and peak(paid_B-B)<2e-12
        B=paid_B;initial=saved;history=read(a.resume/'continuation.json')
        def load_saved(name):
            with np.load(a.resume/name) as z:
                assert z['binding'].item()==key and word(z['x'])==word(t)
                return float(z['tau']),z['y'].T,z['dy'].T
        tau,y,v=load_saved('last-completed-parameter.npz')
        F,D=assemble(md,t,np.c_[y,v],1.);assert D>0 and peak(F.reshape(B.shape)-(1-tau)*B)<a.tol
        assert screen(t,y,v,upper)[0]>0
        if tau<1. and history:
            last=history[-1]
            if last['start']==tau:
                advance=last['target']-tau
                if 'reason' in last:advance/=2
                elif (a.resume/'latest-iterate.npz').exists():
                    pt,py,pv=load_saved('latest-iterate.npz')
                    if pt==last['target']:
                        original,_=assemble(md,t,np.c_[py,pv],1.)
                        if np.isfinite(original).all() and screen(t,py,pv,upper)[0]>0:given=py
            elif last['target']==tau:advance=min(1.-tau,(last['target']-last['start'])*(1.5 if len(last['newton'])<=5 else 1.))
        put(work/'resumed.json',dict(source=key,history=sha(a.resume/'continuation.json'),last_completed=sha(a.resume/'last-completed-parameter.npz'),tau=tau,continue_trial=given is not None))
    put(work/'source.json',initial);binding=sha(work/'source.json');np.savez_compressed(work/'original-forcing.npz',B=B)
    put(work/'continuation.json',history)
    zero=np.zeros_like(B)
    checkpoint(work/'last-completed-parameter.npz',t,y,v,tau,binding,False)
    while tau<1.:
        target=min(1.,tau+advance)
        if target<=tau:raise ArithmeticError('Continuation exhausted representable parameter increments')
        base=y
        if given is not None:trial=given;given=None
        elif previous is None:trial=base.copy()
        else:trial=base+(target-tau)/(tau-previous[0])*(base-previous[1])
        row=dict(start=tau,target=target,newton=[]);history.append(row);put(work/'continuation.json',history)
        completed=False;radius=target-tau
        for seed in (trial,base):
            try:tv,tr,td,tn=system(md,t,seed,target,B);sb=screen(t,seed,tv,upper)
            except (FloatingPointError,np.linalg.LinAlgError):continue
            if td>0 and sb[0]>0:trial=seed.copy();break
        else:
            row['reason']='predictor and last accepted state outside the numerical regular chart';put(work/'continuation.json',history)
            advance=radius/2;continue
        while True:
            residual=max(tn,peak(tr))
            current=dict(residual=residual,retained=float(np.sum(tr*tr)),S_screen=sb,D=td,node=tn)
            row['newton'].append(current);put(work/'continuation.json',history)
            if residual<a.tol:
                F,d=assemble(md,t,np.c_[trial,tv],1.);forced=F.reshape(B.shape)-(1-target)*B
                if peak(forced)>=a.tol or min(d,sb[0])<=0:raise ArithmeticError('Original finite continuation replay or chart check failed')
                row.update(all_original_forced=peak(forced),all_original_unforced=peak(F),original_rows=F.size,original_D=d,
                           all_original_forced_words=word(forced),all_original_words=word(F))
                previous=(tau,base);y,v,tau=trial,tv,target;completed=True
                checkpoint(work/'last-completed-parameter.npz',t,y,v,tau,binding,False);break
            try:
                delta,dt,audit=step(md,t,trial,tv,target,B,zero,1.,0.)
                if abs(dt)>=3e-9:raise ArithmeticError('Original Newton phase failed')
            except (FloatingPointError,np.linalg.LinAlgError,ArithmeticError) as exc:
                row['reason']='original bordered derivative';row['detail']=str(exc);break
            current['original_direction']=audit
            for j in range(16):
                amp=2.**-j;candidate=trial-amp*delta[:,:k]
                try:vv,rr,dd,nn=system(md,t,candidate,target,B)
                except (FloatingPointError,np.linalg.LinAlgError):continue
                merit=float(np.sum(rr*rr))
                if dd<=0 or merit>=(1-1e-5*amp)*current['retained']:continue
                candidate_screen=screen(t,candidate,vv,upper)
                if candidate_screen[0]<=0:continue
                current['damping']=amp;trial,tv,tr,td,tn,sb=candidate,vv,rr,dd,nn,candidate_screen
                checkpoint(work/'latest-iterate.npz',t,trial,tv,target,binding,True);break
            else:
                row['reason']='original merit or positive chart rejected all trial step sizes';break
            # If the local Newton corrector is stalling, retry a smaller continuation increment from the last achieved parameter.
            if len(row['newton'])>=4 and current['damping']<=1/32 and merit>.95*row['newton'][-3]['retained']:
                row['reason']='slow corrector; switch to a shorter parameter interval';break
        put(work/'continuation.json',history)
        if completed:
            if tau<1.:advance=min(1.-tau,radius*(1.5 if len(row['newton'])<=5 else 1.))
        else:advance=radius/2
    F,D=assemble(md,t,np.c_[y,v],1.);assert peak(F)<a.tol and D>0 and word(md.H)==initial['outer_height']
    old=read(a.ring/'final.json');candidate=work/'finite-unit';candidate.mkdir();geom=candidate/'geometry-000.json'
    shutil.copyfile(a.ring/old['geometry'],geom);f=candidate/'field-000.npz'
    with np.load(a.ring/old['field']) as z:extra={name:z[name] for name in ('coefficients','scale','base_field','geometry','R','W','fraction','Hphysical')}
    A=md.background(t[-1:])[2][0]
    np.savez_compressed(f,x=t,y=y.T,dy=v.T,slope=W*y[-1,m:],second=W/R*(v[-1,m:]+A*y[-1,m:]),**extra)
    result=dict(accepted=True,field=f.name,field_sha256=sha(f),geometry=geom.name,geometry_file_sha256=sha(geom),metric=old['metric'],
                theta_modes=m,levels_radial='level2',original_node_mid_boundary_residual=peak(F),original_D=D,source=initial,
                frozen_load=word(B),all_original_rows=F.size,unforced_words=word(F),tau=tau,actual_new_U=word(y[0,:m]),script=sha(Path(__file__)),
                new_U_distance=peak(y[0,:m]-md.U0),outer_height=word(md.H),physical_R=R,physical_W=W,continuation=sha(work/'continuation.json'))
    put(candidate/'final.json',result)
    exact=work/'all-angle-regular.json'
    rigorous_regular(SimpleNamespace(ring=candidate,field=sha(f),out=exact))
    proof=read(exact)
    assert proof['field']==sha(f) and proof['all_S_lower']['display']>0 and proof['all_D_lower']['display']>0
    put(work/'regular-unit.json',dict(source=sha(Path(__file__)),finite_unit=sha(candidate/'final.json'),field=sha(f),regularity=sha(exact),
                                      exact_S_lower=proof['all_S_lower'],exact_D_lower=proof['all_D_lower'],U=word(y[0,:m]),residual=peak(F)))

if __name__=='__main__':
    p=arguments();p.add_argument('--resume',type=Path);p.add_argument('--tol',type=float,default=2e-9);a=p.parse_args()
    assert 0<a.tol<=2e-9;solve(a)
