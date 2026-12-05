"""Continue the actual 837-coordinate H080 radial test from its retained, verified native frame."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback

import contact_H080_fixed_free50_measured_phase_K12_K16_4f20805d as producer

profiles=producer.profiles
BASE=producer.BASE


def restore(a, q):
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    expected=q['actual_frame']
    rr,archive=branch_archive(expected,a.grid_dir/'measured_frame')
    with archive as z:
        profiles.require(rr['script_sha256']==q['original_producer']==profiles.digest(Path(producer.__file__)) and
                rr['job']==q['original_job'] and rr['solver_step']==expected['producer_solver_step'],
                'Different state of the radial calculation')
        failure=json.loads(member(z,rr,'failure_execute.json'))
        profiles.require(rr['outputs']['failure_execute.json']==q['failure'] and
                failure['type']=='AttributeError' and failure['error']=="'str' object has no attribute 'read_bytes'" and
                'implementation=digest(__file__)' in failure['trace'] and 'field/progress.json' not in rr['outputs'] and
                'initial_embedded_shell.npz' not in rr['outputs'],'Different stopping point')
        frame=json.loads(member(z,rr,'natural_radial_frame.json'))
        profiles.require([frame[k] for k in ('A','W','H0')]==q['frame_raw'] and
                frame['native_combination']['target_allowed']==837 and frame['native_combination']['original_allowed']==633 and
                frame['native_combination']['new_shell_directions']==204,'Different actual native space or controls')
        needed={'natural_radial_frame.json',*(row['path'] for row in frame['files'].values())}
        profiles.require(needed==set(q['members']) and len(needed)==10,'Incomplete physical frame')
        for name in sorted(needed):
            path=Path(name)
            profiles.require(not path.is_absolute() and '..' not in path.parts and rr['outputs'][name]==q['members'][name],
                    'Different frame member '+name)
            dest=a.out/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            contents=member(z,rr,name)
            dest.write_bytes(contents)
            profiles.require(profiles.digest(dest)==q['members'][name]['sha256'],'Frame extraction changed '+name)
    if a.partial:
        profiles.require(profiles.digest(a.partial)==a.partial_sha256,'Different subsequent restart registration')
        partial=json.loads(a.partial.read_bytes())
        run,pz=branch_archive(partial,a.grid_dir/'actual_iterate')
        with pz as zz:
            profiles.require(run['script_sha256']==profiles.digest(Path(__file__)) and
                    a.frame_sha256 in run['job']['args'] and a.registration_sha256 in run['job']['args'],
                    'Different subsequent radial iterate')
            for name in run['outputs']:
                path=Path(name)
                if (path.parts[0]=='field' and path.suffix in ('.npz','.json')) or name=='initial_embedded_shell.npz':
                    profiles.require(not path.is_absolute() and '..' not in path.parts,'Invalid restored member')
                    dest=a.out/path
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(member(zz,run,name))


def main(a):
    profiles.require(profiles.digest(a.frame)==a.frame_sha256,'Different original partial run')
    q=json.loads(a.frame.read_bytes())
    profiles.require(profiles.digest(a.registration)==a.registration_sha256==q['physical_registration_sha256'] and
            profiles.digest(Path(__file__))==q['adapter_sha256'] and profiles.digest(Path(producer.__file__))==q['original_producer'],
            'Different physical registration or executed solver')
    registration=json.loads(a.registration.read_bytes())
    operator=BASE/registration['pad_profile']
    profiles.require(profiles.digest(operator)==registration['pad_profile_sha256'] and
           profiles.digest(Path(profiles.__file__))==registration['implementations'][Path(profiles.__file__).name],
           'Different fingertip owner')
    numeric=json.loads(operator.read_bytes())
    if a.stage=='probe':
        return profiles.probe(a,numeric)
    if a.stage=='execute':
        a.out.mkdir(parents=True,exist_ok=True)
        a.grid_dir.mkdir(parents=True,exist_ok=True)
        restore(a,q)
        producer.digest=lambda path: profiles.digest(Path(path))
        a.resume=None
        return producer.execute(a,registration,numeric)
    for name,overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
            ('native',{}),('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for key in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(key,None)
        env.update(overrides)
        for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):env[key]='1'
        child=[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:],'--profile',name]
        status=subprocess.run([*child,'--stage','probe'],env=env).returncode
        if status not in (0,3):return status
        if status==0:return subprocess.run([*child,'--stage','execute'],env=env).returncode
    raise ValueError('No tested profile matched the actual fingertip rule')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','frame','cache','grid-dir','out'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--frame-sha256',required=True)
    parser.add_argument('--partial',type=Path)
    parser.add_argument('--partial-sha256')
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    if bool(a.partial)!=bool(a.partial_sha256):parser.error('Supply both subsequent restart arguments')
    try:sys.exit(main(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        profiles.publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4400:]))
        raise
