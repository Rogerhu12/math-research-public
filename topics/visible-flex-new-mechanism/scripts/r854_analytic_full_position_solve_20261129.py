"""R854 analytic whole-column search from an actual naturally completed R847 field.

All physical step, freeze, tilt, cap and material conditions are the unmodified
R847 ones. Changes of differential have a new journal and a separate frontier.
"""
import argparse
import json
import os
from pathlib import Path
import time

import numpy as np
from r726_closed_spinor_fourier import public
from r785_actual_nonlinear_cap_continuation_20261128 import pack,Pause
from r785_actual_matched_pose_search import arrays,finite_json
from r825_paid_cap_and_material_carrier import token
from r847_actual_finite_tilt_scalar_material_solve_20261129 import (
    Field,space_for,prolong,make_source,admissible,qualifies,parsed,improves,sha)
from r854_complete_analytic_householder import complete_analytic
from r854_verified_natural_field_and_native_units import Parent,Overlay,PhysicalStation,restore_station


def new_offset(b,field,stage,y,previous,cfg,frozen):
    stub=PhysicalStation(b,field,stage,0,{},'pending',0.,cfg,frozen,False)
    candidates=[y.copy()];source_hash=token(previous['work'],previous['independent'])
    if frozen is None:
        for eta in cfg['domain_recovery_eta']:
            v=y.copy();v[3]=eta/field.space.scales[3]
            if not any(np.array_equal(v,q) for q in candidates):candidates.append(v)
    failures=[]
    for trial in candidates:
        payload=stub.state(trial)
        if not bool(payload['regular']):
            failures.append(dict(x=trial.tolist(),reason=bytes(payload['reason']).decode()));continue
        key=f'r854_s{stage}_same_material_offset_'+source_hash+'_'+token(trial)
        def build():
            out=dict(regular=np.array(True),x=trial)
            for label in ('work','independent'):
                new=field.physical(payload,label)['world']
                if new.shape!=previous[label].shape:raise ValueError('different real material grids in transfer')
                out[label]=previous[label]-new
            return out
        off=arrays(b,key,lambda:admissible(build))
        if bool(off['regular']):return trial.copy(),off,key,failures
        failures.append(dict(x=trial.tolist(),reason=bytes(off['reason']).decode()))
    return y,None,None,failures


def spend_step(b,st,x,trust,pair,obs,key,cfg):
    active=x[st.active]
    model,why=complete_analytic(b,key,active,st,pair,cfg)
    if model is None:return None,dict(status='actual_complete_analytic_differential_unverified',detail=why)
    for idx,h in enumerate(cfg['fractions']+cfg['recovery_fractions']):
        for ridge,d in enumerate(model['directions']):
            step=d*model['scale']*min(1.,trust/max(np.linalg.norm(d),1e-290))
            trial=st.expand(active+h*step);p=st.pair(trial);real=parsed(p)
            def decision():
                return dict(x=trial.tolist(),ridge=ridge,fraction=h,obs=real,
                            admitted=bool(improves(obs,real,cfg)),trust=min(cfg['max_trust'],1.3*trust))
            event=b.once(key+f'_physical_trial_{idx}_{ridge}',decision)
            if event['admitted']:
                return b.once(key+'_accepted',lambda:event),None
    return None,dict(status='all_actual_full_trials_exhausted')


def run(b,cfg):
    parent=b.parent
    src,info=make_source(parent.directory/'source-data',b,cfg)
    hist=[];reference=None;old_space=None;x=parent.x.copy();frozen=parent.frozen
    for stage in range(parent.stage,len(cfg['stages'])):
        opt=cfg['stages'][stage];space=space_for(src,opt);field=Field(space,info,opt)
        inherited=stage==parent.stage;start=parent.level if inherited else 0
        if inherited:
            installed,offset_key,p=restore_station(b,field,cfg);off=installed.offset
            b.once('r854_verified_parent_station',lambda:dict(**parent.info(),offset_key=offset_key,
                scalar_key=f'r847_s{stage}_complete_scalar_'+token(x),
                actual_original_observations=parsed(p),no_new_parent_acceptance=True))
        else:
            x=prolong(old_space,space,x)
            x,off,offset_key,failures=new_offset(b,field,stage,x,reference,cfg,frozen)
            if off is None:return dict(history=hist,status='no_positive_transfer_at_actual_new_stage',
                        stage=stage,failures=failures,x=x.tolist(),frozen=frozen)
        last=None
        for j in range(start,len(opt['offset_levels'])):
            mu=opt['offset_levels'][j];basis=token(off['work'],off['independent'])[:32]
            st=PhysicalStation(b,field,stage,j,off,basis,mu,cfg,frozen,inherited)
            pair=st.pair(x);obs=parsed(pair)
            line=dict(stage=stage,j=j,offset_fraction=1-mu,installed_offset_key=offset_key,
                full_coordinate_count=space.dim,active_coordinate_count=len(st.active),
                scalar_columns=field.basis.columns,initial_q=x.tolist(),begin=obs,accepted=[],status='iteration_limit')
            hist.append(line)
            if not obs['regular']:line.update(status='initial_actual_field_unavailable');continue
            trust=parent.trust if inherited and j==start and parent.trust is not None else opt['initial_trust']
            for i in range(opt['iterations']):
                if mu==1. and frozen is None and qualifies(obs,cfg['metric_goal'],cfg):
                    frozen=float(space.components(x)[1])
                    b.once(f'r854_s{stage}_j{j}_frozen',lambda:dict(eta=frozen,x=x.tolist(),obs=obs))
                    st=PhysicalStation(b,field,stage,j,off,basis,mu,cfg,frozen,inherited)
                if mu==1. and frozen is not None and qualifies(obs,cfg['solver_tolerance'],cfg):
                    line.update(status='fixed_metric_solver_tolerance');break
                key=f'r854_s{stage}_j{j}_i{i}_'+token(x)+('_fixed' if frozen is not None else '_design')
                if key+'_accepted' in b.data:event=b.data[key+'_accepted']
                else:
                    event,failure=spend_step(b,st,x,trust,pair,obs,key,cfg)
                    if event is None:line.update(failure);break
                x=np.asarray(event['x'],float);trust=event['trust']
                pair=st.pair(x);obs=parsed(pair)
                if obs!=event['obs']:raise ValueError('accepted observation changed on re-entry')
                line['accepted'].append(event)
            if mu==1. and frozen is None and qualifies(obs,cfg['metric_goal'],cfg):
                frozen=float(space.components(x)[1])
                b.once(f'r854_s{stage}_j{j}_frozen',lambda:dict(eta=frozen,x=x.tolist(),obs=obs))
            line.update(last=obs,last_q=x.tolist(),trust=trust)
            last=(x.copy(),float(mu),st)
        if last is None:return dict(history=hist,status='no_regular_actual_stage',stage=stage,x=x.tolist(),frozen=frozen)
        x,mu,st=last
        native=f'r847_s{stage}_actual_complete_new_scalar_world_'+mu.hex()+'_'+token(x)
        key=native if inherited else f'r854_s{stage}_actual_world_'+basis+'_'+mu.hex()+'_'+token(x)
        def position():
            q=st.state(x)
            return {l:field.physical(q,l)['world']+(1.-mu)*off[l] for l in ('work','independent')}
        reference=arrays(b,key,position);old_space=space
    return dict(history=hist,final_q=x.tolist(),frozen=frozen,status='terminal',
        finite_shell_achieved=bool(frozen is not None and qualifies(hist[-1].get('last',{}),cfg['solver_tolerance'],cfg)),
        ordinary_continuous_enclosure=None)


def main():
    public();p=argparse.ArgumentParser();p.add_argument('--configuration',type=Path,required=True)
    p.add_argument('--source-dir',type=Path,required=True);p.add_argument('--max-seconds',type=float,required=True)
    args=p.parse_args();rq=json.loads(Path(os.environ['R854_REQUEST']).read_bytes())
    provider=json.loads(Path(rq['completed_r847_provider']).read_bytes())
    original_raw=Path(rq['completed_r847_request']).read_bytes()
    if sha(original_raw)!=provider['original_request_sha256']:
        raise ValueError('different official original scientific request')
    original_request=json.loads(original_raw)
    if not all(rq['source_sha256'].get(k)==v for k,v in original_request['source_sha256'].items()):
        raise ValueError('original source bindings missing or changed')
    parent=Parent(args.source_dir,provider)
    cfg_bytes=args.configuration.read_bytes();cfg=json.loads(cfg_bytes)
    path=rq['original_scientific_configuration']
    if sha(cfg_bytes)!=original_request['source_sha256'][path]:
        raise ValueError('changed original fixed-tilt physical configuration')
    inherited=json.loads((parent.directory/'source-data'/'receipt.json').read_bytes())
    old_fp=sha(pack(dict(source=original_request['source_sha256'],input=inherited['source_files'],cfg=cfg)))
    if old_fp!=parent.final['fingerprint']:raise ValueError('source, native configuration and paid field do not match')
    cfg=dict(cfg,baseline_roundoff=rq['baseline_roundoff'])
    if not 0.<cfg['baseline_roundoff']<=2.e-12:raise ValueError('invalid baseline roundoff gate')
    fp=sha(pack(dict(source=rq['source_sha256'],parent=provider['fingerprint'],actual=parent.info(),cfg=cfg)))
    b=Overlay(Path(os.environ['RUNNER_TEMP'])/'r854-paid',fp,args.max_seconds,parent)
    kind='terminal';error=None;actual=None
    try:actual=run(b,cfg)
    except Pause:kind='paid_partial'
    except Exception as ex:kind='scientific_error';error=type(ex).__name__+': '+str(ex);raise
    finally:
        b.file.close();parent.archive.close()
        acc=[k for k in b.data if k.endswith('_accepted')]
        out=dict(fingerprint=fp,kind=kind,error=error,next=b.next,actual=actual,
            original_parent=parent.info(),original_archive=provider['archive'],original_costs_unchanged=True,
            native_units=len(b.data),native_parent_arrays_used=len(b.parent_keys),parent_copy_io_seconds=b.read_seconds,
            new_accepted=len(acc),last_new_acceptance=b.data[acc[-1]] if acc else None,
            full_columns=sum(isinstance(v,dict) and v.get('kind')=='accepted_column' for v in b.data.values()),
            spectra=sum(k.endswith('_full_spectrum') for k in b.data),
            science_seconds=sum(b.costs.values()),allocation_wall=time.monotonic()-b.start)
        raw=pack(finite_json(out));(b.root/'final.json').write_bytes(raw);print('R854_FINAL',raw.decode(),flush=True)


if __name__=='__main__':main()
