"""Re-equilibrate the signed H010 5-degree K57 field after adding free meridian splines."""
import argparse
from copy import copy
import json
from pathlib import Path
import shutil
import tempfile
import time
import traceback
from types import SimpleNamespace

import numpy as np

import amplitude_H010_registered_local_source_basis_4f20805d as enriched
import amplitude_multithickness_source_corrector_4f20805d as corrector
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

located=enriched.located
solved=located.solved
radial,nested,require=located.radial,located.nested,located.require
ROW=dict(degree=5.,target_mm=None)
ENERGY=('membrane_J','bending_J','total_J')
PEAK=('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')


def guard(a):
    if time.monotonic()>=a.deadline:raise TimeoutError('Saved progress at the registered meridian time limit')


def resume(a,tmp,sig):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results/runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Different local continuation entry')
    outputs=mf['outputs']
    keys=[n for n in outputs if n in ('identity.json','local_result.json','seed.json','seed_gradient.npz','G3_gradient.npz',
        'correction/progress.json','natural_prefix/cursor.json') or n.startswith(('reference_matrices/','natural_prefix/reference_matrices/',
        'correction/states/','G5/','G5_half/'))]
    require('identity.json' in keys,'Missing signed prior stage')
    folder,_=solved.spectra.fetch_members(a,a.resume,keys,tmp)
    require(json.loads((folder/'identity.json').read_bytes())['contract']==sig,'Different registered physical continuation')
    for key in keys:
        dest=a.out/key
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/key,dest)


class TrackG3(radial.SplitQuadrature):
    def energy_gradient(self,x):
        guard(self.args)
        E,g=super().energy_gradient(x)
        self.last=(radial.digest(x),g)
        return E,g

    def evaluate(self,x):
        guard(self.args)
        obs,g,meta=super().evaluate(x)
        self.last=(radial.digest(x),g)
        return obs,g,meta


def checked_obs(doc,obs):
    for k in (*ENERGY,*PEAK,'min_area_ratio'):
        require(abs(float(doc[k])-float(obs[k]))<=1e-12+1.e-8*abs(doc[k]),'Physical field replay differs in '+k)


def measure(shell,solver,oldsolver,x,g,obs):
    r=solved.branches.qualify(shell,solver,ROW,x,g,obs)
    p=oldsolver.control(5.,False)[6].T@g[shell.parent_indices]
    if r['active_C_nonnegative']:p[0]=min(0.,p[0])
    r['retained_K57_projected_inf']=float(max(abs(p)))
    return r


def usable(r):
    return bool(solved.theta.usable(r) and r['retained_K57_projected_inf']<=radial.GATE)


def union(even,odd):
    obs={k:(even[k]+odd[k])*.5 for k in ENERGY}
    obs.update({k:max(even[k],odd[k]) for k in PEAK})
    obs['min_area_ratio']=min(even['min_area_ratio'],odd['min_area_ratio'])
    return obs


def raw(path,sig,size):
    with np.load(path,allow_pickle=False) as arr:
        require(str(arr['contract'])==sig and int(arr['position'])==278,'Wrong signed G5 material accumulator')
        totals=arr['totals']
        g=arr['gradient']
    require(totals.shape==(6,) and g.shape==(size,) and np.isfinite(totals).all() and np.isfinite(g).all(),
            'Incomplete G5 physical arrays')
    return dict(membrane_J=totals[0],bending_J=totals[1],total_J=totals[0]+totals[1],
                **dict(zip(PEAK,totals[2:5],strict=True)),min_area_ratio=totals[5]),g


def previous_g5(a,tmp,common,doc,model,oldsolver,x,rules):
    src=common['K57']
    prod='/'.join(src[k] for k in ('run','attempt','case','artifact','ZIP_SHA256'))
    names=[f'{k}/states/g5_readback_partial.npz' for k in ('G5','G5_half')]
    base,proof=solved.spectra.fetch_members(a,prod,names,tmp)
    require(proof['receipt_sha256']==src['receipt_sha256'],'Different signed parent G5 halves')
    obs=[];gs=[];projected={}
    for name,rule,lab in zip(names,rules,('G5','G5_half'),strict=True):
        sig=nested.signature(dict(state=radial.digest(x),rule=rule.meta,contract=doc['contract']))
        values,g=raw(base/name,sig,len(x))
        checked_obs(doc[lab],values)
        adj=solved.branches.qualify(model,oldsolver,ROW,x,g,values)
        projected[lab]=dict(historical_infinity=doc[lab]['projected_inf'],reconstructed_infinity=adj['projected_inf'],
            historical_l2=doc[lab]['projected_l2'],reconstructed_l2=adj['projected_l2'],
            current_and_historical_gate=radial.GATE)
        require(max(adj['projected_inf'],doc[lab]['projected_inf'])<=radial.GATE and
                abs(adj['torque_Nm']-doc[lab]['torque_Nm'])<1e-9,'Signed parent G5 stationarity or physical torque changed')
        obs.append(values);gs.append(g)
    proof=dict(proof,projected_parent_residuals=projected)
    return solved.branches.qualify(model,oldsolver,ROW,x,.5*(gs[0]+gs[1]),union(*obs)),proof


def sweep(a,rule,shell,solver,oldsolver,x,label,sig):
    folder=a.out/label
    folder.mkdir(exist_ok=True)
    token=nested.signature(dict(state=radial.digest(x),rule=rule.meta,contract=sig,chunk=32))
    timed=copy(rule)
    def integrate(chart,side):
        guard(a)
        return rule.integration(chart,side)
    timed.integration=integrate
    obs,g,n,restored=solved.finish.readback(timed,shell,x,SimpleNamespace(out=folder,chunk=32),token)
    require(n==278,'Different source panel count')
    r=measure(shell,solver,oldsolver,x,g,obs)
    r.update(source_chunks=n,restored_source_chunks=restored,
             full_g_npz_sha256=radial.sha(folder/'states/g5_readback_partial.npz'))
    return r,g


def run(a,p,tmp):
    loc=located.signed_json(a.base,p['locator_plan'],p['locator_plan_sha256'])
    require(all(radial.sha(a.base/k)==v for group in (loc['sources'],p['sources']) for k,v in group.items()),
            'Different registered material, basis, or source solver')
    evidence=located.signed_json(a.base,p['location'],p['location_sha256'])
    require(evidence['complete'] and evidence['new_equilibria']==0 and evidence['material_blocks']==1110
            and evidence['new_Hessians']==0,'Need measured redistribution of the actual two fields')
    old,(_,x),_,g5,common=located.restore_fields(a,loc,tmp)
    require(common['K57_x_sha256']==p['field']==evidence['actual_sources']['K57_x_sha256'] and
            common['actual_phase_chart']==evidence['actual_sources']['actual_phase_chart'],'Different true K57 or registered phase chart')
    source=common['K57']
    prior=json.loads((tmp/(source['run']+'-'+source['case'])/'K57_result.json').read_bytes())
    seal=located.signed_json(a.base,loc['signed_G5_progress'][1]['path'],loc['signed_G5_progress'][1]['sha256'])
    (g3,again),_=located.source_rules(old,seal,radial.digest(x),prior['contract'])
    require(g5.meta==again.meta,'Different G5 material registration')
    half=copy(g5)
    half.u=g5.u+np.pi/256
    half.meta=dict(g5.meta,u_sha256=radial.digest(half.u),angular_offset_radian=float(np.pi/256))
    require(np.max(abs(half.u-(2*np.arange(256)+1)*2*np.pi/512))<2e-15,'Different interlaced azimuths')
    new,y,b= enriched.build(old,x,g5,np.asarray(p['source_knot_target_q']))
    sig=nested.signature(dict(request=a.plan_sha,code=radial.sha(Path(__file__)),actual_old=radial.digest(x),
        original_G5=source,phase=common['actual_phase_chart'],retained=b['retained_indices_sha256'],
        positive_knots=b['positive_knots'],rules=[r.meta for r in (g3,g5,half)]))
    resume(a,tmp,sig)
    radial.save(a.out/'identity.json',dict(contract=sig,plan_sha256=a.plan_sha,source=source,actual_transfer=b,
        source_rules=[r.meta for r in (g3,g5,half)],source_phase=common['actual_phase_chart']))
    dest=a.out/'local_result.json'
    if dest.exists():
        done=json.loads(dest.read_bytes())
        require(done['contract']==sig,'Different final material state')
        if done.get('complete'):return
    guard(a)
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    native=cartesian_tangent(new,np.zeros(new.size));native=.5*(native+native.T)
    ids=new.parent_indices
    old._reference=native[np.ix_(ids,ids)].copy()
    old.parent._reference=old._reference[:old.parent.size,:old.parent.size].copy()
    action=old.hessian_action(np.zeros(old.size))
    errors=[solved.cp.max_relative(old._reference@v,action(v)) for v in solved.cp.reference_probes(old.size).T]
    require(max(errors)<=2e-8,'Inherited native natural reference or physical K57 field changed')
    rank=solved.rank.check(old,radial.PathSolver(old.parent,opts),None,lambda:guard(a))
    require(rank['identified'],'Historical K57 phase carriers lost rank')
    oldsolver=radial.PathSolver(old,opts)
    old_union,pointers=previous_g5(a,tmp,common,prior,old,oldsolver,x,(g5,half))
    cache=tmp/'G3-local-tiles';cache.mkdir(exist_ok=True)
    safe={(label,side,radial.digest(q[i:i+8]),radial.digest(g3.u))
          for label,(q,_) in g3.axes.items() for side in (1,-1) for i in range(0,len(q),8)}
    new.registered_cache=dict(safe=safe,path=cache,bytes=0,budget=min(16*1024**3,max(0,shutil.disk_usage(cache).free-4*1024**3)))
    H,metric=enriched.metric(a,new,g3,sig)
    whitening=enriched.install_metric(new,H,oldsolver)
    solver=radial.PathSolver(new,opts)
    q=TrackG3(new,g3,False);q.args=a;q.last=None
    a.current_G3_layout=g3.meta
    fp=a.out/'seed.json';grad=a.out/'seed_gradient.npz'
    if fp.is_file():
        seed=json.loads(fp.read_bytes())
        require(seed['contract']==sig and radial.sha(grad)==seed['gradient_npz_sha256'],'Different archived seed')
        with np.load(grad,allow_pickle=False) as f:g=f['gradient']
        observations=seed['source_G3']
    else:
        observations,g,_=q.evaluate(y)
        measured=measure(new,solver,oldsolver,y,g,observations)
        checked_obs(prior['G3'],measured)
        require(measured['constraint_pose_pass'] and measured['retained_K57_projected_inf']<=radial.GATE and
                abs(measured['C_mm']-prior['G3']['C_mm'])<=1e-8,'Actual K57 source equilibrium was not embedded')
        corrector.write_npz(grad,gradient=g)
        seed=dict(contract=sig,source_G3=measured,gradient_npz_sha256=radial.sha(grad))
        radial.save(fp,seed)
    pre=dict(identity=radial.digest(y),observables=observations,gradient=g)
    folder=a.out/'correction';folder.mkdir(exist_ok=True)
    rec=dict(contract=sig,original=common['K57_x_sha256'],actual_previous_parent=source,history=[])
    z,rec=corrector.correct(a,folder,rec,y,ROW,solver,oldsolver,q,native,pre)
    if rec['status']=='G3_iteration_budget':raise TimeoutError('Saved unresolved G3 iterate for further physical correction')
    zhash=radial.digest(z)
    gp=a.out/'G3_gradient.npz'
    if gp.exists():
        with np.load(gp,allow_pickle=False) as arch:
            require(str(arch['contract'])==sig and str(arch['state'])==zhash,'Different final G3 gradient')
            fg=arch['gradient']
    else:
        if zhash==pre['identity']:fg=g
        elif q.last and q.last[0]==zhash:fg=q.last[1]
        else:_,fg=q.energy_gradient(z)
        corrector.write_npz(gp,contract=sig,state=zhash,gradient=fg)
    coarse=measure(new,solver,oldsolver,z,fg,{k:rec['G3'][k] for k in (*ENERGY,*PEAK,'min_area_ratio')})
    del new.registered_cache
    shutil.rmtree(cache)
    aligned,even=sweep(a,g5,new,solver,oldsolver,z,'G5',sig)
    shift,odd=sweep(a,half,new,solver,oldsolver,z,'G5_half',sig)
    combined=measure(new,solver,oldsolver,z,.5*(even+odd),union(aligned,shift))
    tests={'source_G3_to_G5':solved.theta.compare(coarse,aligned),'G5_256_to_combined_512':solved.theta.compare(aligned,combined),
           'K57_to_local_same_G5_256':solved.theta.compare(prior['G5'],aligned),
           'K57_to_local_same_G5_512':solved.theta.compare(old_union,combined)}
    all_stationary=all(usable(r) for r in (coarse,aligned,shift,combined))
    result=dict(complete=True,contract=sig,source_K57=source,actual_parent=common['K57_x_sha256'],control=ROW,
        M=5,F_spacing_deg=1.875,material_ring_old_nq_nt=[48,128],h_mm=.1,added_physical_directions=b['added_cubic_dof'],
        representation=b,native_reference_old_HVP_rel=errors,actual_K57_phase_native_rank=rank,
        physical_source_metric=metric,whitening=whitening,embedded_source_G3=seed['source_G3'],
        corrected_field=rec['field'],G3_termination=rec['status'],G3_source_gradient_npz_sha256=radial.sha(gp),
        G3=coarse,G5=aligned,G5_odd=shift,G5_combined512=combined,actual_K57_combined512=old_union,
        original_K57_two_G5_raw_partitions=pointers,measurements=tests,
        source_stationary_all_rules=all_stationary,primary_quantities_adjacent_2pct=bool(all_stationary and
        all(v['all_primary_2pct'] for v in tests.values())),deformed_spectrum_evaluated=False)
    radial.save(dest,result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=262.)
    parser.add_argument('--max-steps',type=int,default=60)
    a=parser.parse_args()
    p=located.signed_json(a.base,a.plan,a.plan_sha)
    require(np.isfinite(a.minutes) and 0<a.minutes<=295 and a.max_steps>0,'Invalid run limits')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as td:run(a,p,Path(td))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='resumable_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',type=type(exc).__name__,reason=str(exc),
            frames=[dict(module=Path(f.filename).name,line=f.lineno,method=f.name) for f in traceback.extract_tb(exc.__traceback__)[-10:]]))
        raise


if __name__=='__main__':main()
