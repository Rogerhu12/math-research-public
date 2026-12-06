"""Continue the 4035-coordinate positive-amplitude H010 field from its measured G3 iterate."""
import json
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import amplitude_H010_low30_nested_field_with_saved_physical_midpoint_border_4f20805d as signed
import read_H010_low30_4035_saved_material_state_and_radial_residual_4f20805d as recorded

require,radial=signed.require,signed.radial
physical=signed.original
G3='G3'
REPORT='H010_low30_combined_shoulder_and_material_response.json'


def original_identity(a,identity,tmp):
    require(a.original_identity==identity,'Different 4035-coordinate source, phase, geometry or natural reference')


def load(a,plan,spec,tmp):
    recorded.registered(spec)
    done=recorded.archive.original(a.base/plan['actual_short_read'][0],plan['actual_short_read'][1])
    accepted=json.loads(done)
    target=tmp/'incoming.zip'
    recorded.archive.archive_download(spec,target)
    with ZipFile(target) as z:
        source=recorded.measured(z,spec,a.out)
        require(source==accepted,'The independent short receipt and the numerical source disagree')
        a.original_identity=json.loads(z.read('combined_identity.json'))
        for info in z.infolist():
            path=PurePosixPath(info.filename)
            require(not path.is_absolute() and '..' not in path.parts,'Unsafe numerical member')
            if not path.parts or path.parts[0] not in ('joined_source','correction','actual_sources'):
                continue
            if info.is_dir() or path.suffix not in ('.npz','.json'):continue
            dest=a.out/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            raw=z.read(info)
            if dest.is_file():require(dest.read_bytes()==raw,'Duplicate source with different contents')
            else:dest.write_bytes(raw)
    target.unlink()
    latest=source['history']['last']
    return source, latest


def work(a,p,tmp):
    require(radial.sha(a.plan)==a.plan_sha and all(radial.sha(a.base/name)==h for name,h in p['operators'].items()),
            'Different saved-field continuation source')
    current_request=a.plan_sha
    spec=json.loads(recorded.archive.original(a.base/p['source_registration'][0],p['source_registration'][1]))
    source,latest=load(a,p,spec,tmp)
    require(source['actual_field']['x_sha256']==p['current']['x_sha256'] and source['actual_field']==p['current']
            and latest['maximum_projected_force']==p['projected_inf'] and latest['index']==p['current']['iteration'],
            'Different G3 current field or outgoing measured residual')
    old_path,old_sha=spec['producer_request']
    previous=recorded.registered(spec)
    a.plan,a.plan_sha=a.base/old_path,old_sha
    # The stored field and original chart retain precisely the request identity used in its source-bank contract.
    a.resume=None
    solver=physical.correct.krylov.krylov
    target=p['maximum_actions']
    if target==24:
        require(latest['HVP']==3 and latest['final_linear_ratio'] is not None and latest['final_linear_ratio']>.25,
                'The original three actions reached their source linear residual target')
        solver=signed.translate(solver,[('for j in range(3):','for j in range(24):'),
                                        ('if j==2 or relative<=.25:','if j==23 or relative<=.25:')])
    else:require(target==3,'Unexpected Krylov action count')
    radial.save(a.out/'measured_G3_continuation.json',dict(new_request=current_request,physical_plan=spec['producer_request'],
        saved_field=p['current'],source_npz=source['actual_G3']['source_sha256'],G3_steps=latest['index'],
        projected_inf=latest['maximum_projected_force'],last_three_action_linear_ratio=latest['final_linear_ratio'],
        maximum_actions=target,linear_residual_target=.25))
    with patch.object(physical,'restore',original_identity),patch.object(physical.correct.krylov,'krylov',solver):
        return signed.work(a,previous,tmp)


if __name__=='__main__':
    signed.bind(physical.retained.event.main,work=work,__file__=__file__)()
