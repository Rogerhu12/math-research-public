"""Continue the actual wall-specific half fields using up to three current-source Hessian actions."""
import inspect
import json
from pathlib import Path

import amplitude_actual_half_fields_mapped_material_resume_4f20805d as original
import amplitude_half_fields_mapped_source_trial_resume_4f20805d as screened
import amplitude_actual_source_short_krylov_search_4f20805d as search


def measured_parent_matches(a,p,m,expected):
    name=p['previous_mapped_entry']
    programs={Path(x.__file__).name:x for x in (original,screened)}
    original.require(name in programs and original.radial.sha(Path(programs[name].__file__))==
        m['script_sha256']==p['first_entry_sha256'],'Different mapped physical continuation')
    old=a.base/p['previous_execution_plan']
    original.require(original.radial.sha(old)==p['previous_execution_plan_sha256'] and
        p['previous_execution_plan_sha256'] in m['job']['args'],'Different measured iteration request')
    old_config=json.loads(old.read_bytes())
    original.require(old_config['physical_plan']==p['physical_plan'] and
        old_config['physical_plan_sha256']==p['physical_plan_sha256'] and
        p['operators'][p['physical_entry']]==expected and old_config['physical_family']==p['physical_family'],
        'Different physical case or material frame')
    root=a.base/'results'/'runs'/str(m['run_id'])/('extension-'+str(m['attempt'])+'-'+m['case'])/'output'
    prior=root/'mapped_execution.json'
    original.require(original.radial.sha(prior)==m['outputs']['mapped_execution.json']['sha256'],
                     'Changed original mapped execution')
    mark=json.loads(prior.read_bytes())
    original.require(mark['physical_family']==p['physical_family'] and mark['execution_plan_sha256']==p['previous_execution_plan_sha256']
        and mark['physical_plan_sha256']==p['physical_plan_sha256'],'Mixed material or execution registration')
    for row in p['measured_fields']:
        prefix='fields/a'+str(row['degree'])+'/'
        member=m['outputs'][prefix+'corrector_resume_cache.npz']
        original.require(member['npy_raw_payload_sha256']==row['numeric_payloads'] and
            m['outputs'][row['field']['member']]['sha256']==row['field']['npz_sha256'] and
            m['outputs'][row['witness']['file']]['sha256']==row['witness']['sha256'],
            'Different stored field, physical gradient or numerical inverse')
    return True


def run(a,p,tmp):
    # First activation reads the actual mapped predecessor. Later activations
    # retain the ordinary same-program, same-request and physical-family checks.
    text=inspect.getsource(original.run)
    old="m['script_sha256']==p['first_entry_sha256']==expected and p['physical_plan_sha256'] in m['job']['args']"
    original.require(text.count(old)==1,'Changed first-parent validation point')
    numerical,finish=search.adapter(a)
    try:
        scope=dict(original.run.__globals__,__file__=__file__,numeric=numerical,measured_parent_matches=measured_parent_matches)
        exec(compile(text.replace(old,'measured_parent_matches(a,p,m,expected)'),__file__+'::measured_parent','exec'),scope)
        scope['run'](a,p,tmp)
    finally:
        finish()


if __name__=='__main__':
    import py_compile
    for n in (__file__,original.__file__,search.__file__):py_compile.compile(n,doraise=True)
    original.bind(original.diameter.joint.main,run=run)()
