"""Run the D150 local outgoing two-increment phase comparison on its measured 40-degree parent."""
import argparse
import json
from pathlib import Path
import tempfile
import time

import numpy as np

import amplitude_D150_actual45_control_replayed_event_4f20805d as measured
import amplitude_D150_local_phase_transition_4f20805d as transition
import amplitude_actual_corrector_numeric_resume_4f20805d as numerical
import amplitude_cached_canonical_history_resume_4f20805d as transport

physical=measured.original.physical
native=measured.original.native
radial,require=physical.radial,physical.require


def run(a,p,tmp):
    require(a.plan_sha==radial.sha(a.plan) and p['size']=='D150' and p['h_mm']==.6 and
            p['stationarity_gate']==radial.GATE and p['local_degrees']==[40.,42.5,45.],
            'Changed D150 local phase-increment request')
    for name,expected in p['operators'].items():
        require(radial.sha(a.base/'scripts'/name)==expected,'Changed registered operator '+name)
    ep=transport.read_signed(a.base,*p['original_event_plan'])
    hp=transport.read_signed(a.base,*ep['original_history_plan'])
    env=transport.read_signed(a.base,*p['history_envelope'])
    upper=env['underlying_history']
    require(upper['plan']==ep['original_history_plan'][0] and upper['plan_sha256']==ep['original_history_plan'][1]
            and hp['size']==p['size'] and hp['scale']==p['scale'] and ep['stopped']['producer']==p['parent']['producer']
            and ep['physical_history_contract']==p['parent']['contract'] and
            p['reference_45']['event_contract']==env['zero_face_event']['event_contract'],
            'Different original D150 parents, angle, geometry or natural map')
    a.execution_entry_sha256=radial.sha(Path(__file__))
    a.D150_parameters=hp
    a.D150_control_replay=ep['complete_control_replay']
    native.install(a,ep['archived_frame'],tmp,hp['first_point'])
    original,docs,_,_,_=physical.incoming(a,hp,tmp)
    source,_=measured.original.own_reference(a,ep,hp,tmp)
    driver=dict(execution_entry_sha256=a.execution_entry_sha256,execution_parameter_sha256=a.plan_sha,
        underlying_entry=dict(file=upper['entry'],sha256=upper['entry_sha256']),
        underlying_parameter=dict(file=upper['plan'],sha256=upper['plan_sha256']))
    old_inherited=physical.inherited
    old_prepare=physical.prepared_model
    finish=None
    try:
        physical.inherited=native.proxy(old_inherited,prepared_model=measured.original.harmonic.prepare)
        def target(*args,**kwargs):
            return measured.replay.prepare(*args,**kwargs,module=physical,implementation=old_prepare)
        physical.prepared_model=target
        finish=transport.install_transport(physical,a,env,driver)
        model,solver,lower,rules,chart,_,_=physical.prepared_model(a,original,docs,tmp,.6)
        require(model.size==3009 and np.array_equal(model.parent_indices,np.arange(2985)) and
                model.target_reference_contract==source['target_reference_contract'] and
                model.target_thickness_references==source['target_thickness_references'] and
                model.D150_phase_coordinate_map==source['D150_phase_coordinate_map'] and chart==source['fixed_dictionary_chart']
                and [r.meta for r in rules]==source['physical_rules'],'Different D150 target or source rules')
        corrector,corrector_info=numerical.adapted_corrector(driver,env['corrector_numeric_resume'])
        _,predictor_info=transition.increment.adapted_work(physical,driver,env['material_increment_predictor'])
        radial.save(a.out/'local_execution.json',dict(physical_model_source=source['contract'],
            same_target_reference=model.target_reference_contract,corrector=corrector_info,
            predictor=predictor_info,window_operator_sha256=radial.sha(Path(transition.__file__)),
            source_gradients_for_old_angles_reintegrated=False,repeated_natural_factorizations=0,
            first_increment_source='accepted outgoing 40-degree D150 field',
            second_increment_source='accepted outgoing 42.5-degree field of this local calculation',
            deformed_hessians_used_for_complete_spectra=0))
        transition.advance(a,p,tmp,model,solver,lower,rules,corrector,predictor_info)
    finally:
        if finish is not None:
            finish()
        physical.prepared_model=old_prepare
        physical.inherited=old_inherited


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--max-steps',type=int,default=65)
    parser.add_argument('--resume')
    a=parser.parse_args()
    if not a.plan.is_absolute():
        a.plan=a.base/a.plan
    require(a.max_steps>0 and a.minutes>0,'Invalid correction or time budget')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir,prefix='D150-local-two-steps-') as temp:
            run(a,json.loads(a.plan.read_bytes()),Path(temp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',reason=str(exc),exception=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
