"""Continue the measured fixed-amplitude fields from their own wall and material dictionary."""
import hashlib
import json
from pathlib import Path

import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
import amplitude_actual_i12_measured_material_corrections_4f20805d as diameter
import amplitude_H150_actual_half_material_corrections_4f20805d as height
import amplitude_H150_actual_half_material_source_axes_4f20805d as confirmed
import amplitude_H060_five_half_fields_private_mapped_resume_4f20805d as saved
import amplitude_private_mapped_samples_4f20805d as mapped

radial,require,bind,proxy=saved.original.radial,saved.require,saved.bind,saved.proxy


def run(a,p,tmp):
    require(a.resume and all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),
            'Changed field correction or array implementation')
    r,attempt,case,_,_=a.resume.split('/')
    receipt=a.base/'results'/'runs'/r/('extension-'+attempt+'-'+case)/'run.json'
    data=receipt.read_bytes()
    m=json.loads(data)
    require((str(m['run_id']),str(m['attempt']),m['case'],m['solver_step'])==(r,attempt,case,'success'),
            'Different physical parent')
    kind=p['physical_family']
    impl={'H150':height,'H150_source_replay':confirmed,'D150':diameter}[kind]
    expected=radial.sha(Path(impl.__file__))
    if a.resume==p['first_parent']:
        original=p['first_manifest']
        require(len(data)==original['bytes'] and hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') +
                b'\0' + data).hexdigest()==original['git_blob_sha1'], 'Changed original physical manifest')
        require(('sha256' not in original or radial.sha(receipt)==original['sha256']) and
                m['source_sha']==p['first_source_commit'] and
                m['script_sha256']==p['first_entry_sha256']==expected and p['physical_plan_sha256'] in m['job']['args'] and
                all(m['outputs'][n]['sha256']==v for n,v in p['first_members'].items()),'Different measured field roster')
    else:
        require(m['script_sha256']==radial.sha(Path(__file__)) and 'mapped_execution.json' in m['outputs'],
                'Unknown physical continuation')
        folder,proof=diameter.native.archive.fetch_members(a,a.resume,['mapped_execution.json'],tmp)
        prior=json.loads((folder/'mapped_execution.json').read_bytes())
        require(proof['members']['mapped_execution.json']==m['outputs']['mapped_execution.json']['sha256'] and
                prior['execution_plan_sha256']==a.plan_sha and prior['physical_plan_sha256']==p['physical_plan_sha256']
                and prior['physical_family']==kind,'Wrong prior wall or numerical state')
    path=a.base/p['physical_plan']
    require(radial.sha(path)==p['physical_plan_sha256'],'Changed physical request')
    config=json.loads(path.read_bytes())
    spec=dict(original_corrector_sha256=numeric.ORIGINAL_SHA256,adapter_sha256=radial.sha(Path(numeric.__file__)),
              only_actual_same_state_resume=True,reserve_free_GiB=.6)
    adapted,proof=numeric.adapted_corrector(dict(execution_entry_sha256=radial.sha(Path(__file__)),
                                                 execution_parameter_sha256=a.plan_sha),spec)
    adapted.correct=saved.retain_last_trial(adapted.correct)
    radial.save(a.out/'mapped_execution.json',dict(execution_plan_sha256=a.plan_sha,actual_parent=a.resume,
        manifest_sha256=radial.sha(receipt),physical_plan_sha256=p['physical_plan_sha256'],physical_family=kind,
        numeric_resume=proof,physical_fields_recovered_from_actual_progress=True))
    a.plan,a.plan_sha=path,p['physical_plan_sha256']
    joint=proxy(diameter.joint,point=bind(diameter.joint.point,corrector=adapted))
    if kind=='D150':
        bind(impl.run,joint=joint,StridePreservingSampleCache=mapped.MappedSampleCache)(a,config,tmp)
    else:
        mcache=proxy(impl.measured,StridePreservingSampleCache=mapped.MappedSampleCache)
        bind(impl.run,joint=joint,measured=mcache)(a,config,tmp)


if __name__=='__main__':
    import py_compile
    for source in (__file__,mapped.__file__):
        py_compile.compile(source,doraise=True)
    bind(diameter.joint.main,run=run)()
