"""Use the completed 4239-dimensional reference and its two embedded physical gradients."""
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
import json
import shutil
import numpy as np

import amplitude_H010_joint_support_knot_assignment_4f20805d as joint
import amplitude_H010_six_rigid_coordinate_gauge_4f20805d as reference

physical=joint.physical
require=joint.archived.require
radial=physical.radial


def bind(fn, **changes):
    return FunctionType(fn.__code__,dict(fn.__globals__,**changes),fn.__name__,fn.__defaults__,fn.__closure__)


def run(a,spec,tmp):
    caller=Path(__file__)
    code_sha=radial.sha(caller)
    outer_request=a.plan_sha
    old_plan=physical.signed(a.base,*spec['original_request'])
    old_entry=Path(joint.__file__)
    require(radial.sha(old_entry)==spec['original_entry_sha256'] and
            radial.sha(Path(reference.__file__))==spec['coordinate_helper_sha256'],'Changed reference implementation')
    prior=spec['producer']
    if not a.resume:
        a.resume=prior
    def run_folder(producer):
        run,attempt,name,_,_=producer.split('/')
        return a.base/'results'/'runs'/run/f'extension-{attempt}-{name}'
    original_manifest=physical.signed(run_folder(prior),'run.json',spec['manifest_sha256'])
    require(original_manifest['source_sha']==spec['source_commit'] and original_manifest['script_sha256']==spec['original_entry_sha256']
            and original_manifest['solver_step']=='failure' and original_manifest['outputs']['incomplete.json']['sha256']==spec['original_failure_sha256'],
            'Wrong previous conditioning stop')
    grid=spec['native_grid']
    folder,_=physical.original.spectra.fetch_members(a,prior,[grid['member']],tmp)
    native=folder/grid['member']
    require(radial.sha(native)==grid['sha256'],'Different native material grid')
    a.grid_dir=a.grid_dir/'actual_shoulder_source'
    a.grid_dir.mkdir(exist_ok=True)
    destination=a.grid_dir/native.name
    if not destination.exists():
        shutil.copy2(native,destination)
    require(radial.sha(destination)==grid['sha256'],'Incompatible material cache')
    original_restore=physical.restore
    old_reader=physical.angles.fields.physical
    old_numeric=physical.numeric.adapted_corrector
    measure=physical.measured
    original_whitener=physical.inputs.refinement.mer.LocalShell.whitener
    def checked_restore(arg,contract,td):
        mf=json.loads((run_folder(arg.resume)/'run.json').read_bytes())
        expected=spec['original_entry_sha256'] if arg.resume==prior else code_sha
        require(contract==spec['physical_contract'] and mf['script_sha256']==expected,'Different physical ancestry')
        if arg.resume!=prior:
            args=mf['job']['args']
            require(args[args.index('--plan-sha')+1]==outer_request,'Changed resumed numerical request')
        chosen=old_entry if arg.resume==prior else caller
        bind(original_restore,__file__=str(chosen))(arg,contract,td)
        for part,sha in spec['initial_accumulators'].items():
            require(radial.sha(arg.out/part)==sha,'Different embedded field gradient')
    def signed_reference(arg,bank,shell,Hsmall,_,ident):
        require(ident==spec['metric_reference'] and radial.digest(Hsmall)==spec['parent_reference_sha256'],
                'This layout is incompatible with the actual archived natural metric')
        recovered=physical.paths.sweeps.take_metric(arg.out,ident,shell.size)
        require(recovered is not None,'Missing signed natural reference shards')
        arrays,audit=recovered
        require(audit['source_rule']==bank.rule.meta and audit['source_blocks']==328 and audit['new_columns']==264 and
                audit['component_sha256']['direct']==radial.digest(arrays['direct'])==spec['reference_sha256']
                and audit['maximum_block_action_relative']['direct']<=2e-8 and audit['complete_action_relative']['direct']<=2e-8,
                'Different natural matrix or physical actions')
        return arrays,audit
    def certified_fields(arg,root,shell,rule,origin,jobs,prepared=None):
        if root==arg.out/'embedded_G3':
            layout=physical.nested.signature(dict(contract=origin,rule=rule.meta,geometry=physical.paths.sweeps.bank.layout(shell)))
            signatures={physical.nested.signature(dict(layout=layout,x=radial.digest(v['x']),h=v['h'])) for v in jobs.values()}
            require(signatures=={Path(n).parent.name for n in spec['initial_accumulators']},
                    'Cannot reuse original gradients for a different physical field or rule')
        return old_reader(arg,root,shell,rule,origin,jobs,prepared)
    def actual_whitener(shell,gauge=None):
        if shell.size!=4239:
            return original_whitener(shell,gauge)
        require(radial.digest(shell._reference)==spec['reference_sha256'],'Different metric passed to pose elimination')
        return reference.whiten(shell,gauge,a.out/'complete_gauge_metric.json',physical.write)
    def measure_both(model,solver,lower,item,x,raw):
        values,valid=measure(model,solver,lower,item,x,raw)
        g=raw['gradient']
        fixed=item['row']['target_mm'] is not None
        _,_,_,_,_,_,D,_=lower.control(item['row']['degree'],fixed)
        reduced=D.T@g[model.parent_indices]
        if not fixed and values['C_mm']<=1e-7:
            reduced[0]=min(0.,reduced[0])
        values['retained_3975_projected_l2']=float(np.linalg.norm(reduced))
        values['physical_gauge_residuals']=(model.gauge@x).tolist()
        values['complete_gradient_sha256']=radial.digest(g)
        values['natural_gram_infinity_error']=model.local_reference_audit['measured_whitening_identity_infinity_norm']
        require(abs(values['retained_3975_projected_inf']-max(abs(reduced)))<=1e-12 and
                values['projected_l2']+1e-14>=values['projected_inf'],
                'Retained or complete physical projected gradient changed')
        return values,valid
    def numeric(identity,adapter):
        return old_numeric(dict(identity,execution_entry_sha256=code_sha,execution_parameter_sha256=outer_request),adapter)
    physical.write(a.out/'reference_recovery.json',dict(physical_contract=spec['physical_contract'],
        original_producer=prior,actual_resume=a.resume,numerical_entry=code_sha,numerical_request=outer_request,
        original_source_entry=spec['original_entry_sha256'],original_source_request=spec['original_request']))
    a.plan_sha=spec['original_request'][1]
    try:
        with patch.object(physical,'__file__',str(old_entry)),patch.object(physical,'restore',checked_restore), \
             patch.object(physical.border,'enlarged',signed_reference),patch.object(physical.angles.fields,'physical',certified_fields), \
             patch.object(physical.inputs.refinement.mer.LocalShell,'whitener',actual_whitener), \
             patch.object(physical.numeric,'adapted_corrector',numeric), patch.object(physical,'measured',measure_both):
            return joint.run(a,old_plan,tmp)
    finally:
        a.plan_sha=outer_request


if __name__=='__main__':
    with patch.object(physical,'run',run):
        physical.main()
