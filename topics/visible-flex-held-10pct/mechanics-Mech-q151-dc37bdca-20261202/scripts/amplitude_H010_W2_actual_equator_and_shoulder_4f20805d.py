"""Relax the measured H010 alpha=5 W1 state on a nested seven-spline space."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile
import time
import traceback
from types import SimpleNamespace

import numpy as np

import amplitude_H010_W1_W2_source_supports_4f20805d as border
import amplitude_H010_W2_complete_whitening_4f20805d as white
import amplitude_H010_W2_signed_W1_inputs_4f20805d as inputs
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

W1,prior,radial,nested,require=inputs.W1,inputs.prior,inputs.radial,inputs.nested,inputs.require
corrector=W1.corrector
ROW=W1.ROW


def resume(a,tmp,ident):
    if not a.resume:return
    run,attempt,case,_,_=a.resume.split('/')
    manifest=json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
    require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different W2 continuation solver')
    approved=('reference_matrices/','natural_border/','correction/','G5/','G5_half/')
    simple=('W2_identity.json','W2_result.json','seed.json','seed_gradient.npz','G3_gradient.npz',
            'whitening_progress.json','full_metric_whitening.json','native_preconditioner.json','native_preconditioner.npz')
    keys=[k for k in manifest['outputs'] if k in simple or k.startswith(approved) or
          (k.startswith('W2_whitening_') and k.endswith('.npz'))]
    require('W2_identity.json' in keys,'Missing actual W2 state contract')
    folder,proof=inputs.loader.archives.fetch_members(a,a.resume,keys,tmp)
    require(json.loads((folder/'W2_identity.json').read_bytes())['contract']==ident,'Different W2 material history')
    for key in keys:
        dest=a.out/key
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(folder/key,dest)


def native_preconditioner(a,shell,sig):
    ptr=a.out/'native_preconditioner.json';path=a.out/'native_preconditioner.npz'
    if ptr.exists():
        rec=json.loads(ptr.read_bytes())
        require(rec['contract']==sig and radial.sha(path)==rec['sha256'],'Different native preconditioner')
        with np.load(path,allow_pickle=False) as f:A=f['H']
        require(A.shape==(shell.size,shell.size) and radial.digest(A)==rec['matrix_sha256'],'Wrong native preconditioner shape')
    else:
        A=cartesian_tangent(shell,np.zeros(shell.size));A=.5*(A+A.T)
        corrector.write_npz(path,H=A)
        radial.save(ptr,dict(contract=sig,sha256=radial.sha(path),matrix_sha256=radial.digest(A)))
    return A


def include_traces(obs,traces,level):
    merged=dict(obs)
    for k,label in zip(W1.PEAK,('mid','exterior','interior'),strict=True):
        merged[k]=max(float(obs[k]),*(r['peaks'][label]['value'] for r in traces if r['level']==level))
    merged['maximum_surface_abs']=max(merged[k] for k in W1.PEAK[1:])
    return merged


def named(record):
    ans=dict(record)
    ans['retained_W1_projected_inf']=ans.pop('retained_K57_projected_inf')
    return ans


def run(a,p,tmp):
    a.tmp=tmp
    require(all(radial.sha(a.base/k)==v for k,v in p['sources'].items()),'Changed W2 source')
    old,x,rules,prior_result,original_gradients,dist,source=inputs.restore(a,p,tmp)
    g3,g5,half=rules
    shell,y,b=border.build(old,x,g5,p)
    sig=nested.signature(dict(plan=a.plan_sha,solver=radial.sha(Path(__file__)),physical_source=source,
                              supports=b['signed_source_supports'],retained=b['retained_indices_sha256']))
    resume(a,tmp,sig)
    radial.save(a.out/'W2_identity.json',dict(contract=sig,source=source,representation=b,plan_sha=a.plan_sha))
    dest=a.out/'W2_result.json'
    if dest.is_file():
        previous=json.loads(dest.read_bytes())
        require(previous['contract']==sig,'Changed W2 result')
        if previous['complete']:return
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    lower=radial.PathSolver(old,opts)
    for g,ref in zip(original_gradients,('G3','G5','G5_odd'),strict=True):
        base=prior_result[ref]
        r=W1.solved.branches.qualify(old,lower,ROW,x,g,{k:base[k] for k in (*W1.ENERGY,*W1.PEAK,'min_area_ratio')})
        require(r['projected_inf']<=radial.GATE and r['constraint_pose_pass'] and
                abs(r['C_mm']-base['C_mm'])<1e-8 and abs(r['torque_Nm']-base['torque_Nm'])<1e-9,
                'Original W1 source equilibrium or torque changed on '+ref)
    cache=tmp/'W2-G3-material';cache.mkdir(exist_ok=True)
    safe={(label,side,radial.digest(q[j:j+8]),radial.digest(g3.u)) for label,(q,_) in g3.axes.items()
          for j in range(0,len(q),8) for side in (1,-1)}
    shell.registered_cache=dict(safe=safe,path=cache,bytes=0,budget=min(16*1024**3,max(0,shutil.disk_usage(cache).free-4*1024**3)))
    bank=W1.TrackG3(shell,g3,False);bank.args=a;bank.last=None
    components,metric=border.enlarged(a,bank,shell,old._reference,sig)
    H=components['direct']
    whitening=white.refine(shell,H,lower,a,dict(contract=sig,sha256=radial.digest(H)))
    solver=radial.PathSolver(shell,opts)
    a.current_G3_layout=g3.meta
    grad=a.out/'seed_gradient.npz';fp=a.out/'seed.json'
    if fp.exists():
        seed=json.loads(fp.read_bytes())
        require(seed['contract']==sig and radial.sha(grad)==seed['gradient_npz_sha256'],'Different W2 seed')
        with np.load(grad,allow_pickle=False) as f:g=f['gradient']
        obs=seed['source_G3']
    else:
        obs,g,_=bank.evaluate(y)
        measured=W1.measure(shell,solver,lower,y,g,obs)
        W1.checked_obs(prior_result['G3'],measured)
        inherited=g[shell.parent_indices]
        relative=float(np.linalg.norm(inherited-original_gradients[0])/max(1.,np.linalg.norm(original_gradients[0])))
        require(relative<=2e-8 and measured['retained_K57_projected_inf']<=radial.GATE and
                measured['constraint_pose_pass'] and abs(measured['C_mm']-prior_result['G3']['C_mm'])<1e-8,
                'Zero injection does not replay the actual W1 gradient or controls')
        corrector.write_npz(grad,gradient=g)
        seed=dict(contract=sig,source_G3=measured,retained_gradient_relative=relative,gradient_npz_sha256=radial.sha(grad))
        radial.save(fp,seed)
    pre=dict(identity=radial.digest(y),observables=obs,gradient=g)
    rec=dict(contract=sig,original=radial.digest(x),actual_previous_parent=source['field'],history=[])
    folder=a.out/'correction';folder.mkdir(exist_ok=True)
    native=None
    if not W1.usable(seed['source_G3']):
        native=native_preconditioner(a,shell,sig)
    z,rec=corrector.correct(a,folder,rec,y,ROW,solver,lower,bank,native,pre)
    del native
    if rec['status']=='G3_iteration_budget':raise TimeoutError('Current W2 iteration saved for continuation')
    if not rec['G3_valid']:
        radial.save(dest,dict(contract=sig,complete=True,source_stationary_all_rules=False,G3_status=rec['status'],
                physical_field=rec['field'],remaining_projected_gradient=rec['G3'],G5_evaluated=False))
        return
    zhash=radial.digest(z);gp=a.out/'G3_gradient.npz'
    if gp.exists():
        with np.load(gp,allow_pickle=False) as f:
            require(str(f['state'])==zhash and str(f['contract'])==sig,'Different final W2 G3 field')
            fg=f['gradient']
    else:
        if zhash==pre['identity']:fg=g
        elif bank.last and bank.last[0]==zhash:fg=bank.last[1]
        else:_,fg=bank.energy_gradient(z)
        corrector.write_npz(gp,gradient=fg,contract=sig,state=zhash)
    o3=W1.measure(shell,solver,lower,z,fg,{k:rec['G3'][k] for k in (*W1.ENERGY,*W1.PEAK,'min_area_ratio')})
    shell.registered_cache=None
    shutil.rmtree(cache)
    aligned,ge=W1.sweep(a,g5,shell,solver,lower,z,'G5',sig)
    shifted,go=W1.sweep(a,half,shell,solver,lower,z,'G5_half',sig)
    combined=W1.measure(shell,solver,lower,z,.5*(ge+go),W1.union(aligned,shifted))
    trace=inputs.loader.reader.peak_traces(shell,dict(levels=['W2'],xs=[z],h=.1),512)
    fine=include_traces(combined,trace,'W2')
    coarse=include_traces(prior_result['G5_combined512'],dist['exact_shoulder_traces'],'W1')
    compare=W1.solved.theta.compare
    gates=dict(source_G3_G5=compare(o3,aligned),source_G5_256_512=compare(aligned,combined),
               adjacent_W1_W2_512_including_physical_traces=compare(coarse,fine))
    qualified=all(W1.usable(v) for v in (o3,aligned,shifted,combined))
    radial.save(dest,dict(contract=sig,complete=True,actual_parent=source,actual_field=rec['field'],source_stationary_all_rules=qualified,
        control=ROW,M=5,F_degrees=1.875,h_mm=.1,native_material_rings=[48,128],
        representation=b,measured_G3_natural=metric,retained_W1_gram=old.local_whitening_error,W2_whitening=whitening,
        original_W1_with_traces=coarse,corrected_W2_with_traces=named(fine),corrected_W2_traces=trace,
        G3=named(o3),G5=named(aligned),G5_odd=named(shifted),G5_512=named(combined),
        embedded_G3=named(seed['source_G3']),G3_correction=rec['status'],comparisons=gates,
        all_required_adjacent_quantities_2pct=bool(qualified and all(r['all_primary_2pct'] for r in gates.values())),
        deformed_stability_evaluated=False,
        corrector_history_reference='old_L1 and retained_L1 in original corrector fields are the actual 2937-coordinate W1 subspace here.'))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=262.)
    parser.add_argument('--max-steps',type=int,default=60)
    a=parser.parse_args()
    p=prior.signed(a.base,str(a.plan),a.plan_sha)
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
