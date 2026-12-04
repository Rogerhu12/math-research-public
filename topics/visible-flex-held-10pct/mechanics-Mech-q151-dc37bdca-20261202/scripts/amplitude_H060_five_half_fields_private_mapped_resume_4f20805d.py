"""Resume five H.6 fixed-amplitude material corrections from their actual states and source samples."""
import json
from pathlib import Path

import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
import amplitude_H060_joint_half_from_measured_natural_cross_4f20805d as original
import amplitude_private_mapped_samples_4f20805d as mapped

require, sha = original.require, original.radial.sha
bind, proxy = original.native.bind, original.native.proxy


def retain_last_trial(correct):
    """A streamed source trial can reach the deadline inside energy_gradient(z)."""
    def run(*args, **kwargs):
        try:
            return correct(*args, **kwargs)
        except TimeoutError as exc:
            # The original arithmetic and exceptions run unchanged. Save only the
            # state that the physical solver has already written to progress.json.
            trace = exc.__traceback__
            while trace and trace.tb_frame.f_code is not correct.__code__:
                trace = trace.tb_next
            if trace:
                v = trace.tb_frame.f_locals
                if all(k in v for k in ('_resume_cache','rec','x','E','g','inv','i')):
                    saved = v['rec'].get('field', {})
                    actual = original.radial.digest(v['x'])
                    cache = v['_resume_cache']
                    if (saved.get('x_sha256') == actual and saved.get('iteration') == v['i'] and
                            cache.events.get('saved_state_sha256') != actual):
                        cache.save(v['x'], v['E'], v['g'], v['inv'], v['i'])
            raise
    return run


def run(a, config, tmp):
    require(a.resume and all(sha(a.base/path) == digest for path,digest in config['operators'].items()),
            'Different actual corrector or sample implementation')
    rid, attempt, case, _, _ = a.resume.split('/')
    folder = a.base/'results'/'runs'/rid/('extension-'+attempt+'-'+case)
    mf = json.loads((folder/'run.json').read_bytes())
    require((str(mf['run_id']),str(mf['attempt']),mf['case'],mf['solver_step']) == (rid,attempt,case,'success'),
            'Different actual physical checkpoint')
    if a.resume == config['first_parent']:
        require(sha(folder/'run.json') == config['first_manifest_sha256'] and
                mf['source_sha'] == config['first_source_sha'] and mf['script_sha256'] == config['first_entry_sha256'] and
                config['first_request_sha256'] in mf['job']['args'] and
                all(mf['outputs'][n]['sha256'] == v for n,v in config['first_members'].items()),
                'Different five measured physical states or source documents')
    else:
        require(mf['script_sha256'] == sha(Path(__file__)) and 'mapped_execution.json' in mf['outputs'],
                'Unknown material correction producer')
        local, proof = original.native.archive.fetch_members(a,a.resume,['mapped_execution.json'],tmp)
        history = json.loads((local/'mapped_execution.json').read_bytes())
        require(proof['members']['mapped_execution.json'] == mf['outputs']['mapped_execution.json']['sha256'] and
                history['execution_plan_sha256'] == a.plan_sha and
                history['physical_plan_sha256'] == config['physical_plan_sha256'], 'Wrong numerical resume contract')
    actual = a.base/config['physical_plan']
    require(sha(actual) == config['physical_plan_sha256'], 'Changed physical half-amplitude request')
    spec = dict(original_corrector_sha256=numeric.ORIGINAL_SHA256,adapter_sha256=sha(Path(numeric.__file__)),
                only_actual_same_state_resume=True,reserve_free_GiB=.6)
    corrected, evidence = numeric.adapted_corrector(dict(execution_entry_sha256=sha(Path(__file__)),
                                      execution_parameter_sha256=a.plan_sha),spec)
    corrected.correct = retain_last_trial(corrected.correct)
    original.radial.save(a.out/'mapped_execution.json',dict(execution_plan_sha256=a.plan_sha,
        physical_plan_sha256=config['physical_plan_sha256'],actual_parent=a.resume,
        parent_manifest_sha256=sha(folder/'run.json'),numerical_resume=evidence,
        first_parent_had_stored_inverse=False, first_parent_had_final_G5=False,
        source_arrays_are_runtime_local=True, inverse_is_preconditioner_only=True))
    a.plan,a.plan_sha=actual,config['physical_plan_sha256']
    point=bind(original.joint.point,corrector=corrected)
    joint=proxy(original.joint,point=point,run=bind(original.joint.run,FrozenSampleCache=mapped.MappedSampleCache))
    bind(original.run,joint=joint)(a,json.loads(actual.read_bytes()),tmp)


if __name__=='__main__':
    import py_compile
    for path in (__file__,mapped.__file__):
        py_compile.compile(path,doraise=True)
    bind(original.joint.main,run=run)()
