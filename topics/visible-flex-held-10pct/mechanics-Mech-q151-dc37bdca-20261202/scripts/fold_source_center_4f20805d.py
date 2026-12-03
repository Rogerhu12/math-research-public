"""Correct one actual alpha=90 K25 fold or side state on one signed source-aligned integration rule."""
import argparse
import hashlib
import inspect
import json
import subprocess
import sys
import tempfile
import time
from zipfile import ZipFile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_nested_equilibria_4f20805d import nested_shell,transfer
from amplitude_paths_4f20805d import PathSolver
from amplitude_radial_equilibrium_4f20805d import RadialRule,SplitQuadrature,digest,save,sha
from fold_source_derivatives_4f20805d import curvature_derivatives,full_section,wall
from free_shell_4f20805d import FreeShell
from q151_geometry import Q151Geometry


SCHEMA='q151-source-K25-fold-continuation-v1'
PLAN_SHA='218a997fcb4f6640b2cf177f9af524de2f585f1955b975254f780488020792d8'


def require(value,msg):
    if not value:
        raise ValueError(msg)


def native_state(path,idn):
    require(sha(path)==idn['npz_sha256'],'The native coefficient NPZ differs from its signed member')
    with np.load(path,allow_pickle=False) as f:
        hashes={k+'.npy':hashlib.sha256(f[k].tobytes()).hexdigest() for k in f.files}
        rec=json.loads(str(f['record']))
        require(hashes==idn['raw_npy_sha256'] and int(f['order'])==idn['order'] and
                json.loads(str(f['key']))==idn['key'],'Coefficient payload, native state record or order differs')
        x=f['x'].copy()
    return x,idn['key'][0],float(rec['C_mm'])


def archived_center(a,plan):
    source=plan['source_archive']
    receipt=a.base/'results'/'runs'/str(source['run'])/('extension-1-'+source['case'])/'run.json'
    require(sha(receipt)==source['receipt_sha256'],'Original Actions output manifest differs')
    info=plan['initial_states']['center']
    member=json.loads(receipt.read_bytes())['outputs'][info['path']]
    require(member['sha256']==info['npz_sha256'] and member['npy_raw_payload_sha256']==info['raw_npy_sha256'],
            'The center member is not in its signed original Actions receipt')
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        tmp=Path(temp)
        arc=a.original_archive
        if a.fetch_original:
            subprocess.run([sys.executable,str(a.base.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                            '--out',str(tmp),str(source['artifact_id'])],check=True)
            arc=tmp/(str(source['artifact_id'])+'.zip')
        require(sha(arc)==source['sha256'],'Original archived fold run digest differs')
        with ZipFile(arc) as z:
            state=tmp/'center.npz'
            state.write_bytes(z.read(info['path']))
        return native_state(state,info)


def save_state(out,x,metadata):
    out.mkdir(parents=True,exist_ok=True)
    metadata=dict(metadata,x_sha256=digest(x))
    path=out/'states'/'latest.npz'
    path.parent.mkdir(exist_ok=True)
    tmp=path.with_suffix('.tmp')
    with tmp.open('wb') as stream:
        np.savez_compressed(stream,x=x,metadata=json.dumps(metadata,allow_nan=False,sort_keys=True))
    tmp.replace(path)
    save(out/'progress.json',dict(metadata,checkpoint_sha256=sha(path)))
    return path


def load_state(path,checksum):
    require(sha(path)==checksum,'Unexpected continuation-file SHA')
    with np.load(path,allow_pickle=False) as f:
        x=f['x'].copy()
        m=json.loads(str(f['metadata']))
    require(m['schema']==SCHEMA and m['plan_sha256']==PLAN_SHA and digest(x)==m['x_sha256'] and np.isfinite(x).all(),
            'State count, payload or model differs')
    return x,m


def source_id(a,plan):
    root=a.base.resolve().parents[2]
    for name,want in plan['frozen_geometry_and_shell'].items():
        require(sha(root/name)==want,'Original geometry/operator source differs: '+name)
    for name,want in plan['material'].items():
        require(sha(a.cache/name)==want,'Original material geometry differs: '+name)
    require(hashlib.sha256(inspect.getsource(PathSolver).encode()).hexdigest()==plan['original_PathSolver_class_sha256'],
            'Original PathSolver constraints and normalization changed')
    require(Path(inspect.getfile(FreeShell)).resolve()==(a.base/'scripts/free_shell_4f20805d.py').resolve()
            and Path(inspect.getfile(Q151Geometry)).resolve()==(a.base/'scripts/q151_geometry.py').resolve(),
            'The imported shell or geometry differs from the verified source location')
    files=(Path(__file__).name,'fold_source_derivatives_4f20805d.py','koiter_block_tangent_kernel_4f20805d.py',
           'amplitude_nested_equilibria_4f20805d.py','amplitude_radial_equilibrium_4f20805d.py',
           'amplitude_source_section_4f20805d.py')
    return {k:sha(Path(__file__).with_name(k)) for k in files}


def prepare(a,plan):
    sources=source_id(a,plan)
    model=FreeShell(a.cache,64,128,25,5,.024,grid_dir=a.grid_dir)
    require(len(model.enrichment)==15 and abs(model.natural_C-plan['C0_mm'])<1.e-10,
            'Native 64x128 normalization or enrichment differs')
    parent={}
    if a.from_state:
        x,m=load_state(a.from_state,a.from_sha)
        old=m['K']
        require(m['source_sha256']==sources and m['M']==5 and
                (a.K==old or (old,a.K) in ((25,33),(33,49))),'Unverified source or non-nested parent')
        if a.K>old or a.order!=m['order'] or a.mode!=m['mode']:
            require(m['status']=='solved','A new space, rule or mode needs a solved parent')
        if old!=25:
            model=nested_shell(model,old)
        h,C=m['h_mm'],m['C_mm']
        parent=dict(checkpoint_sha256=a.from_sha,x_sha256=digest(x),prior_status=m['status'],
                    prior_mode=m['mode'],prior_order=m['order'],prior_K=old,prior_h=h,prior_C=C)
        if a.K>old:
            new=nested_shell(model,a.K)
            x,parent['six_jet_transfer']=transfer(model,new,x,{'degree':90.})
            model=new
    else:
        require(a.K==25,'A richer level requires a signed corrected preceding physical space')
        state=plan['initial_states'][a.native_label]
        if a.native_member:
            x,h,C=native_state(a.native_member,state)
        else:
            require(a.native_label=='center','Only the center belongs to the originally published 1261-state ZIP')
            x,h,C=archived_center(a,plan)
        parent=dict(native_label=a.native_label,order=state['order'],npz_sha256=state['npz_sha256'],x_sha256=digest(x))
    require(x.shape==(model.size,),'Coefficient count differs')
    # Construct and freeze the original metric at h=.024 before changing the physical wall.
    wall(model,.024)
    solver=PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2.e-5))
    off,rows,_,_,_,lift,D,_=solver.control(90.,True)
    require(max(abs(off+rows@x-[C,0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,
            'Initial physical field or preserved material ring differs')
    model._geom=Q151Geometry.from_cache(a.cache)
    spec=next(r for r in plan['rules'] if r['order']==a.order)
    rule=RadialRule(model._geom,a.order,spec['angular'],spec['cap_panels'])
    require(rule.meta['axes']['shoulder']['panels']==855,'Original shoulder partition differs')
    q=SplitQuadrature(model,rule,False)
    if a.h_mm is not None:
        h=a.h_mm
    if a.c_fraction is not None:
        C=a.c_fraction*model.natural_C
    x=x+lift@([C,0.]-off-rows@x)
    metadata=dict(schema=SCHEMA,K=a.K,M=5,order=a.order,mode=a.mode,source_sha256=sources,plan_sha256=PLAN_SHA,
         parent=parent,original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
         fixed_section_D_sha256=digest(D),one_mm_radial_lift_sha256=digest(lift[:,0]),axes=rule.meta)
    return model,q,off,rows,lift,D,x,float(h),float(C),metadata


def run(a,plan):
    model,q,off,rows,lift,D,x,h,C,meta=prepare(a,plan)
    meta.update(complete_physical_fold_certificate=False,local_bracket_verified=False,
                radial_rule_convergence_verified=False,displacement_space_convergence_verified=False)
    C0=model.natural_C
    log=[]
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Time budget ended; continue from the last stored field')
    def snapshot(stage,observation=None):
        state=dict(meta,h_mm=float(h),C_mm=float(C),C_over_C0=float(C/C0),status=stage,
                   trace=log,latest_observation=observation)
        return save_state(a.out,x,state)
    def valid():
        require(.001<=h<=1.3 and .38<=C/C0<=1.03,'Fold continuation left the original parameter bounds')
        require(max(abs(off+rows@x-[C,0.]))<1e-8 and max(abs(model.gauge@x))<1e-8,
                'Iterate left the original registered fixed-C section')
        require(model.strains(x)['registration_min_eigen_mm2']>0,'Proper registered pose is unavailable')
    for outer in range(a.outer_steps+1):
        guard()
        valid()
        wall(model,h)
        for inner in range(a.inner_steps+1):
            valid()
            snapshot('assembling_source_section')
            rec,dx,sens=full_section(q,x,D,lift[:,0],guard)
            observed=off+rows@x
            rec.update(outer=outer,inner=inner,h_mm=h,C_mm=C,x_sha256=digest(x),
                       actual_C_S_mm=observed.tolist(),gauge_inf=float(max(abs(model.gauge@x))),
                       registration_min_eigen_mm2=float(model.strains(x)['registration_min_eigen_mm2']))
            log.append(rec)
            snapshot('assessed_source_section',rec)
            if rec['projected_inf']<=a.inner_target:
                break
            require(inner<a.inner_steps,'Requested section Newton budget exhausted; use the saved field')
            steps=np.power(.5,np.arange(12))
            energies,areas=q.line(x,dx,steps)
            accepted=None
            for j,t in enumerate(steps):
                if np.isfinite(energies[j]) and areas[j]>0 and energies[j] < 1000*rec['energy_J']:
                    accepted=float(t)
                    break
            require(accepted is not None,'Section descent failed; the last field and original inertia are preserved')
            rec['newton_step']=accepted
            x=x+accepted*dx
        if sens is None:
            snapshot('nonpositive_fixed_section',rec)
            return
        w,vh=sens
        r,k=rec['force_N'],rec['k_N_per_mm']
        if a.mode=='section':
            snapshot('solved',rec)
            return
        if a.mode=='reaction_root':
            require(abs(k)>1e-13,'Radial root corrector is singular')
            dh,dc=0.,-r/k
            hit=abs(r)<a.force_target_N
        else:
            deriv,detail=curvature_derivatives(q,x,w,vh,.001*C0,.001*h,guard)
            rec['directional_hessian_derivatives']=detail
            kc,kh=deriv
            require(np.isfinite(deriv).all() and abs(kc)>1e-13,'Local radial curvature derivative is singular')
            if a.mode=='reaction_minimum':
                dh,dc=0.,-k/kc
                hit=abs(k)<a.curvature_target
            else:
                J=np.array([[rec['dr_dh_N_per_mm'],k],[kh,kc]])
                dh,dc=np.linalg.solve(J,-np.array([r,k]))
                hit=(abs(r)<a.force_target_N and abs(k)<a.curvature_target)
            half,coarse=np.asarray(detail['half']),np.asarray(detail['coarse'])
            # The directional truncation diagnostic is retained independently
            # of central-root convergence and the two-sided physical bracket.
            rec['derivative_relative_half_full']=[float(abs(u-v)/abs(u)) if u else None for u,v in zip(half,coarse)]
        rec['predicted_correction_h_C_mm']=[float(dh),float(dc)]
        if hit and abs(dh)<=.001*h and abs(dc)<=.001*C0:
            if a.mode=='reaction_minimum' and min(float(detail['coarse'][0]),float(detail['half'][0]),float(kc))<=0:
                snapshot('force_minimum_curvature_unresolved',rec)
                return
            if a.mode=='reaction_root':
                rec['radial_type']='minimum' if k>0 else 'saddle'
            if a.mode=='fold':
                rec['transversality_observed']=dict(dr_dh_N_per_mm=rec['dr_dh_N_per_mm'],
                    dk_dC_N_per_mm2=float(kc),coarse_dk_dC_N_per_mm2=detail['coarse'][0],
                    half_dk_dC_N_per_mm2=detail['half'][0])

            # A stationary source section plus solved local scalar equations is a
            # candidate. Lower/upper side confirmation and adjacent K remain separate.
            snapshot('solved',rec)
            return
        if outer==a.outer_steps:
            snapshot('outer_iteration_budget',rec)
            return
        scale=min(1.,.03*h/max(abs(dh),1.e-30),.03*C0/max(abs(dc),1.e-30))
        old_h,old_c=h,C
        h=float(h+scale*dh)
        C=float(C+scale*dc)
        x=x+scale*(dh*vh+dc*w)
        x=x+lift@([C,0.]-off-rows@x)
        rec['trial_to_h_C_mm']=[h,C]
        rec['damping']=scale
        require((h,C)!=(old_h,old_c),'Fold corrector made no representable step')
    raise AssertionError('unreachable')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--K',type=int,choices=(25,33,49),required=True)
    p.add_argument('--order',type=int,choices=(3,5),required=True)
    p.add_argument('--mode',choices=('section','fold','reaction_root','reaction_minimum'),default='fold')
    src=p.add_mutually_exclusive_group(required=True)
    src.add_argument('--native-member',type=Path)
    src.add_argument('--original-archive',type=Path)
    src.add_argument('--fetch-original',action='store_true')
    src.add_argument('--from-state',type=Path)
    p.add_argument('--from-sha')
    p.add_argument('--native-label',choices=('center','saddle','high_min'),default='center')
    p.add_argument('--h-mm',type=float)
    p.add_argument('--c-fraction',type=float)
    p.add_argument('--inner-target',type=float,default=1e-8)
    p.add_argument('--force-target-N',dest='force_target_N',type=float,default=1e-7)
    p.add_argument('--curvature-target',type=float,default=3e-6)
    p.add_argument('--outer-steps',type=int,default=8)
    p.add_argument('--inner-steps',type=int,default=8)
    p.add_argument('--minutes',type=float,default=260.)
    a=p.parse_args()
    if bool(a.from_state)!=bool(a.from_sha) or not 0<a.inner_target<=2e-5 or min(a.outer_steps,a.inner_steps)<0 or min(a.minutes,a.force_target_N,a.curvature_target)<=0:
        p.error('A continuation state requires its exact SHA; positive stationarity target and nonnegative limits are required')
    planpath=a.base/'parameters/fold_source_center_4f20805d.json'
    require(sha(planpath)==PLAN_SHA,'Source manifest differs')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+a.minutes*60
    try:
        run(a,json.loads(planpath.read_bytes()))
    except TimeoutError as exc:
        save(a.out/'incomplete.json',dict(schema=SCHEMA,mode=a.mode,K=a.K,order=a.order,
             status='time_budget',message=str(exc)))
    except Exception as exc:
        save(a.out/'incomplete.json',dict(schema=SCHEMA,mode=a.mode,K=a.K,order=a.order,
             status='incomplete',exception=type(exc).__name__,message=str(exc)))
        raise


if __name__=='__main__':
    main()
