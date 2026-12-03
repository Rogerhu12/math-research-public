"""Continue the genuine K25/G5 fold in K33/G3 using the same signed 64x128 material ring."""
import argparse
import gc
import json
import shutil
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_source_portable_G5_4f20805d import independent_native_rule,signature

PRODUCER='47054153314/1/fold-source-a90-K25-G5-portable-center/15693737703/83dc51f2d305bbfddd5819ba16de7b0720e087bc8ec0e4535718786f8564ac94'
PARENT='54a571886ecdfe3d1e348d4d31b8c83e02b42c78095b641a860bd10e2ace7395'
FIELD='4d6d60b56e05ae36652b84e134d6a087d7579de1b2cd80b9ea2d0e5142334316'
G3='abcd611456b015aa0e0439eb629cacf8cfe69b713b8b6bb6f859669a4e5b5bf2'
require=fold.require


def restored(a,tmp,which,numeric,parent):
    name='states/'+numeric+'.npz'
    loc,proof=spectrum.fetch_members(a,which,['progress.json',name],tmp)
    d=json.loads((loc/'progress.json').read_bytes())
    x,m,e=cp.load_state(loc/name,numeric,fold.SCHEMA,a.plan_sha)
    require(d['checkpoint_sha256']==numeric and d['checkpoint_file']==name
            and d['x_sha256']==m['x_sha256'] and d['status']==m['status'],'Invalid progress pointer')
    if parent:
        require(proof['receipt_sha256']=='14c71567043b9d669b88412685d725f1c9dacfb667a45e87e2fbbf72ec85f29d'
                and proof['members']['progress.json']=='68858afe13d02333ffcc57a82f89dce667174d3563ed16a80672b4d9000682a4'
                and m['x_sha256']==FIELD and m['K']==25 and m['order']==5 and m['mode']=='fold'
                and m['parent']['checkpoint_sha256']==G3,'Unexpected G5 numerical parent or G3 ancestry')
        fold.trusted_parent(m)
    return loc/name,x,m,e,proof


def fixed_order_replay(model,solver,x,m):
    fold.wall(model,m['h_mm'])
    rule=radial.RadialRule(model._geom,m['order'],128,16 if m['order']==3 else 32)
    axes=m['axes']
    require(rule.meta['original_shoulder_knots_sha256']==axes['original_shoulder_knots_sha256']
            and rule.meta['u_sha256']==axes['u_sha256'] and all(
              rule.meta['axes'][c]['edges_sha256']==axes['axes'][c]['edges_sha256'] for c in ('cap','shoulder')),
            'Source spans, hemispheres or angular nodes changed')
    obs,g,_=radial.SplitQuadrature(model,rule,False).evaluate(x)
    _,_,_,_,_,lift,D,_=solver.control(90.,True)
    p=D.T@g
    rec=m['latest_observation']
    values={'energy_J':obs['total_J'],'membrane_J':obs['membrane_J'],'bending_J':obs['bending_J'],
         'mid_abs':obs['quadrature_mid_abs'],'exterior_abs':obs['quadrature_exterior_abs'],
         'interior_abs':obs['quadrature_interior_abs'],'min_area_ratio':obs['min_area_ratio'],
         'force_N':float(lift[:,0]@g),'projected_inf':float(max(abs(p))),'projected_l2':float(np.linalg.norm(p)),
         'registration_min_eigen_mm2':model.strains(x)['registration_min_eigen_mm2']}
    differences={}
    for k,v in values.items():
        limit=(1e-9 if k in ('force_N','projected_inf','projected_l2') else 1e-7*max(abs(rec[k]),1e-12))
        error=abs(v-rec[k])
        differences[k]=dict(current=v,old=rec[k],absolute_difference=error,limit=limit)
        require(np.isfinite(v) and error<=limit,'Fixed signed G5 observable differs '+k)
    require(values['projected_inf']<=m['solver_tolerances']['inner'] and
            abs(values['force_N'])<=m['solver_tolerances']['force'],'Signed G5 first-order gates changed')
    return differences


def portable(a,plan,candidate,tag,require_original_replay):
    path,x,m,e,proof=candidate
    digest=radial.sha(path)
    require(fold.source_id(a,plan)==m['source_sha256'],'Incompatible physical model or source kernel')
    model=fold.FreeShell(a.cache,*plan['original_grid'],plan['seed_h_mm'],grid_dir=a.fresh_native_grid)
    if m['K']!=25:
        model=fold.nested_shell(model,m['K'])
    old=m['native_grid']
    raw=cp.grid_identity(model)
    report=dict(producer=proof,original_state_sha256=digest,original_x_sha256=radial.digest(x),
        previous_grid=old,current_grid=raw,previous_grid_manifest_sha256=signature(old),
        current_grid_manifest_sha256=signature(raw),previous_K=m['K'],previous_order=m['order'],
        differing_signatures=[k for k in sorted(old) if old[k]!=raw.get(k)],raw_parent_arrays_available=False)
    target=a.out/(tag+'_parent_transfer.json')
    radial.save(target,report)
    if old==raw:
        report.update(status='exact_grid_and_original_state',accepted_state_sha256=digest)
        radial.save(target,report)
        return path,digest
    require(set(old)==set(raw) and all(old[k]['shape']==raw[k]['shape'] and old[k]['dtype']==raw[k]['dtype']
            for k in old) and raw['u']==old['u'] and raw['side']==old['side'],'Native coordinates or buffer types differ')
    report['closed_form_native_axes']=independent_native_rule(model.grid)
    model._geom=fold.Q151Geometry.from_cache(a.cache)
    fold.wall(model,plan['seed_h_mm'])
    solver=fold.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    off,rows,_,_,_,_,_,_=solver.control(90.,True)
    rep=dict(m,native_grid=raw)
    witness=cp.check_parent(model,x,off,rows,e,rep,raw)
    witness.pop('native_grid_raw_equal')
    witness.update(gauge_rows_relative=cp.max_relative(model.gauge,e['gauge']),
          ring_q_max_abs=float(max(abs(model.grid.q[model.rings]-np.asarray(m['original_ring_q'])))),
          C0_abs_mm=abs(model.natural_C-m['natural_C_mm']),gauge_inf=float(max(abs(model.gauge@x))),
          actual_C_S_error_mm=float(max(abs(off+rows@x-[m['C_mm'],0.]))))
    require(witness['gauge_rows_relative']<=1e-9 and witness['ring_q_max_abs']<=1e-13
            and witness['C0_abs_mm']<=1e-10 and witness['gauge_inf']<1e-8 and witness['actual_C_S_error_mm']<1e-8,
            'Original control or complete body-frame rows differ')
    report['retained_physical_witnesses']=witness
    if require_original_replay:
        report['original_order_fixed_field_replay']=fixed_order_replay(model,solver,x,m)
    else:
        report['same_run_G5_validation_file']='G5_parent_transfer.json'
    rep['portable_transfer']=dict(original_state_sha256=digest,original_grid=old,original_x_unchanged=True,
                original_grid_manifest_sha256=signature(old),current_grid_manifest_sha256=signature(raw))
    new=cp.save_state(a.out/('portable_'+tag),x,rep,e)
    ck=radial.sha(new)
    recovered,metadata,_=cp.load_state(new,ck,fold.SCHEMA,a.plan_sha)
    require(np.array_equal(x,recovered) and metadata['native_grid']==raw,'Changed signed coefficients')
    report.update(status='portable_physical_witnesses_accepted',accepted_state_sha256=ck)
    radial.save(target,report)
    return new,ck


def run(a,tmp,plan):
    g5=restored(a,tmp,PRODUCER,PARENT,True)
    a.from_state,a.from_sha=portable(a,plan,g5,'G5',True)
    if a.resume:
        runid,attempt,case,_,_=a.resume.split('/')
        fp=a.base/'results'/'runs'/runid/f'extension-{attempt}-{case}'/'run.json'
        manifest=json.loads(fp.read_bytes())
        require(manifest['script_sha256']==radial.sha(Path(__file__)),'Different resumed solver')
        earlier,nproof=spectrum.fetch_members(a,a.resume,['G5_parent_transfer.json','progress.json'],tmp)
        gdoc=json.loads((earlier/'G5_parent_transfer.json').read_bytes())
        pointer=json.loads((earlier/'progress.json').read_bytes())
        require(gdoc['original_state_sha256']==PARENT and pointer['K']==33 and pointer['order']==3 and
                pointer['mode']=='fold','Different original center or continuation target')
        prev=restored(a,tmp,a.resume,pointer['checkpoint_sha256'],False)
        if pointer['status']=='solved':
            fold.trusted_parent(prev[2])
            state=a.out/pointer['checkpoint_file']
            state.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(prev[0],state)
            shutil.copy2(earlier/'progress.json',a.out/'progress.json')
            radial.save(a.out/'resumed_K33.json',dict(producer=nproof,restored_solved_state=pointer['checkpoint_sha256']))
            return
        a.from_state,a.from_sha=portable(a,plan,prev,'K33_partial',False)
        require(pointer['status'] in ('assembling_source_section','assessed_source_section','outer_iteration_budget'),
                'Previous center stopped for a physical reason needing inspection')
        names=[n for n in manifest['outputs'] if n=='source_block_receipts.json' or n.startswith('states/blocks/')]
        if 'source_block_receipts.json' in names:
            bank,_=spectrum.fetch_members(a,a.resume,names,tmp)
            a.from_block_index=bank/'source_block_receipts.json'
            a.from_block_sha=radial.sha(a.from_block_index)
        radial.save(a.out/'resumed_K33.json',dict(producer=nproof,verified_parent_state=a.from_sha))
    del g5
    gc.collect()
    fold.run(a,plan)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out'):
        p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--minutes',type=float,default=250)
    p.add_argument('--resume',help='Previous same projection run/attempt/case/artifact/SHA')
    a=p.parse_args()
    if not np.isfinite(a.minutes) or a.minutes<=0:
        p.error('Positive finite time budget required')
    a.angle,a.K,a.order,a.mode=90,33,3,'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    a.outer_steps=a.inner_steps=8
    a.deadline=time.monotonic()+a.minutes*60
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    name,a.plan_sha=fold.PLANS[90]
    plan_file=a.base/'parameters'/name
    require(radial.sha(plan_file)==a.plan_sha,'Wrong original 64-ring fold plan')
    plan=json.loads(plan_file.read_bytes())
    fold.verify_one_ulp_replay()
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            tmp=Path(temp)
            a.fresh_native_grid=tmp/'fresh-native'
            a.fresh_native_grid.mkdir()
            run(a,tmp,plan)
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',message=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(exc).__name__,message=str(exc)))
        raise
    finally:
        fold.save_block_manifest(a.out)


if __name__=='__main__':
    main()
