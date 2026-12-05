"""Continue the measured 0.1-mm five-degree displacement chord at its saved iterate."""
import json
from pathlib import Path
import shutil

import amplitude_H010_first_phase_actual_chord_relaxation_4f20805d as physical
import amplitude_H060_five_half_fields_private_mapped_resume_4f20805d as saved
import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
import amplitude_private_mapped_samples_4f20805d as mapped
import amplitude_source_trial_energy_read_4f20805d as trials

radial, require = physical.radial, physical.require


def correct(a, config, tmp, numeric_adapter):
    require(a.resume and all(radial.sha(a.base/n)==s for n,s in config['operators'].items()),
            'Different measured displacement or numerical implementation')
    r, attempt, case, _, _ = a.resume.split('/')
    path = a.base/'results/runs'/r/('extension-'+attempt+'-'+case)/'run.json'
    m = json.loads(path.read_bytes())
    require((str(m['run_id']), str(m['attempt']), m['case'], m['solver_step'])==(r,attempt,case,'success'),
            'Different numerical checkpoint')
    names = [n for n in m['outputs'] if n in ('identity.json','natural_border.npz','mapped_execution.json')
             or n.startswith(('correction/','sources/'))]
    require('identity.json' in names and 'natural_border.npz' in names and 'correction/progress.json' in names,
            'Missing physical field, reference column or source history')
    src, proof = physical.data.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(path) and
            all(proof['members'][n]==m['outputs'][n]['sha256'] for n in names),
            'Changed archived physical or optimizer state')
    prior = json.loads((src/'mapped_execution.json').read_bytes())
    require(prior['physical_plan_sha256']==config['physical_plan_sha256'],'Different physical chord')
    if a.resume==config['first_parent']:
        require(radial.sha(path)==config['first_manifest_sha256'] and m['source_sha']==config['first_source']
                and m['script_sha256']==config['first_entry_sha256']
                and prior['execution_plan_sha256']==config['previous_execution_plan_sha256']
                and prior['execution_plan_sha256'] in m['job']['args'] and
                all(m['outputs'][n]['sha256']==v for n,v in config['first_members'].items()),
                'Different measured source iteration')
        rec=json.loads((src/'correction/progress.json').read_bytes())
        inv=json.loads((src/'correction/corrector_resume_cache.json').read_bytes())
        obs=config['observed_iterate']
        require(rec['field']==obs['field'] and rec['history'][-1]==obs['last_G3'] and
                not rec['G3_valid'] and rec['status']=='G3_iteration_budget' and
                inv['has_BFGS_inverse'] and inv['iteration']==rec['field']['iteration'] and
                inv['array']==obs['optimizer'] and inv['owner']['physical_state_sha256']==rec['field']['x_sha256'],
                'Different field, full physical gradient or numerical inverse')
    else:
        require(m['script_sha256']==radial.sha(Path(__file__)) and prior['execution_plan_sha256']==a.plan_sha,
                'Different energy-read execution chain')
    original = a.base/config['physical_plan']
    require(radial.sha(original)==config['physical_plan_sha256'],'Different physical request')

    def restore_checked(args, node, temporary):
        require(json.loads((src/'identity.json').read_bytes())['contract']==node and
                json.loads((src/'correction/progress.json').read_bytes())['contract']==node,
                'Different measured field, controls, rule or natural reference')
        for n in names:
            if n in ('identity.json','mapped_execution.json'):
                continue
            target=args.out/physical.native.safe(n)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src/n,target)

    spec=dict(original_corrector_sha256=numeric.ORIGINAL_SHA256,adapter_sha256=radial.sha(Path(numeric.__file__)),
              only_actual_same_state_resume=True,reserve_free_GiB=.6)
    opt, checks=numeric_adapter.adapted_corrector(dict(execution_entry_sha256=radial.sha(Path(__file__)),
                                               execution_parameter_sha256=a.plan_sha),spec)
    opt.correct=saved.retain_last_trial(opt.correct)
    radial.save(a.out/'mapped_execution.json',dict(execution_plan_sha256=a.plan_sha,
        physical_plan_sha256=config['physical_plan_sha256'],actual_parent=a.resume,manifest_sha256=radial.sha(path),
        numerical_state=checks,first_parent_had_stored_inverse=True,old_natural_border_reused=True))
    a.plan,a.plan_sha=original,config['physical_plan_sha256']
    joint=saved.proxy(physical.joint,corrector=opt)
    saved.bind(physical.run,restored=restore_checked,joint=joint,StridePreservingSampleCache=mapped.MappedSampleCache)(
        a,json.loads(original.read_bytes()),tmp)


def run(a,config,tmp):
    numeric_adapter,finish=trials.adapter(a)
    try:
        correct(a,config,tmp,numeric_adapter)
    finally:
        finish()


if __name__=='__main__':
    import py_compile
    for source in (__file__,trials.__file__):
        py_compile.compile(source,doraise=True)
    saved.bind(physical.joint.main,run=run)()
