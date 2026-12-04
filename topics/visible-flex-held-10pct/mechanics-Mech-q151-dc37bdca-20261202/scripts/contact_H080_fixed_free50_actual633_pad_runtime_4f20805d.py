"""Match the archived pad quadrature before continuing the fixed 50-degree field."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
import traceback
import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles


def execute(a, registration):
    import contact_H080_fixed_free50_actual633_current_tangent_4f20805d as solver
    profiles.require(profiles.digest(Path(solver.__file__))==registration['newton_solver_sha256'],
                     'Different current Newton or actual source registration')
    a.verify_only=False
    return solver.main(a)


def run(a):
    profiles.require(profiles.digest(a.registration)==a.registration_sha256, 'Different physical recovery registration')
    reg=json.loads(a.registration.read_bytes())
    if a.stage=='probe':
        return profiles.probe(a,reg)
    if a.stage=='execute':
        return execute(a,reg)
    probes=[]
    for profile, overrides in [('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512}),
                               ('native',{}), ('haswell_only',{'OPENBLAS_CORETYPE':'Haswell'}),
                               ('native_avx2',{'NPY_DISABLE_CPU_FEATURES':profiles.DISABLE_AVX512})]:
        env=os.environ.copy()
        for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(k,None)
        env.update(overrides)
        for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
            env[k]='1'
        argv=[sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], '--profile', profile]
        probe_status=subprocess.run([*argv,'--stage','probe'],env=env).returncode
        if probe_status not in (0,3):
            raise RuntimeError('Source-weight probe failed for '+profile+' with exit '+str(probe_status))
        probes.append(dict(profile=profile,screen_passed=probe_status==0))
        profiles.publish(a.out/'numeric_profile_selection.json',dict(attempts=probes,
                criterion='First interior band on each grid is a prefilter. All 38 signed bands and both centers are verified during physical construction.'))
        if probe_status==0:
            return subprocess.run([*argv,'--stage','execute'],env=env).returncode
    raise ValueError('No tested numeric runtime reproduced the two original interior-band SHA values')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--registration-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--stage',choices=('select','probe','execute'),default='select')
    parser.add_argument('--profile',default='selection')
    a=parser.parse_args()
    try:
        profiles.require(profiles.digest(a.registration)==a.registration_sha256,'Different fixed-finger registration')
        signed=json.loads(a.registration.read_bytes())
        profiles.require(profiles.digest(Path(profiles.__file__))==signed['numeric_profile_sha256'],
                         'Different numerical dispatch probe')
        raise SystemExit(run(a))
    except Exception as exc:
        profiles.publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                         profile=a.profile,traceback=traceback.format_exc()[-4400:]))
        raise
