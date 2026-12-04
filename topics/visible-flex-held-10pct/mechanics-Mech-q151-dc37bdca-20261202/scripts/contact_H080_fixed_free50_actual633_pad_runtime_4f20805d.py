"""Match the archived pad quadrature before continuing the fixed 50-degree field."""
import argparse
import json
from pathlib import Path
import traceback
import contact_H060_softfree_270_exact_original_pad_runtime_4f20805d as profiles


def execute(a, registration):
    import contact_H080_fixed_free50_actual633_current_tangent_4f20805d as solver
    profiles.require(profiles.digest(Path(solver.__file__))==registration['newton_solver_sha256'],
                     'Different current Newton or actual source registration')
    a.verify_only=False
    return solver.main(a)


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
        profiles.execute=execute
        raise SystemExit(profiles.run(a))
    except Exception as exc:
        profiles.publish(a.out/('failure_'+a.stage+'.json'),dict(type=type(exc).__name__,error=str(exc),
                         profile=a.profile,traceback=traceback.format_exc()[-4400:]))
        raise
