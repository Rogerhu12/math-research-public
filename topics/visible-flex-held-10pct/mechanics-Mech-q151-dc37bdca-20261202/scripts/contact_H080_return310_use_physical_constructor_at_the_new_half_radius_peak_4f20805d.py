"""Apply the material-window constructor to the additional shoulder support at return 310 degrees."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch

import contact_H080_fixed_sync_return310_half_radius_at_common_surface_extremum_4f20805d as half

HERE=Path(__file__).resolve()
check,digest,save=half.check,half.digest,half.save


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different half-radius request')
    p=json.loads(a.plan.read_bytes())
    old_path,old_sha=p['original_plan']
    check(digest(half.BASE/old_path)==old_sha,'Different original three-direction source')
    original=json.loads((half.BASE/old_path).read_bytes())
    for k in ('parent_plan','accepted','archive','members','study'):
        check(p[k]==original[k],'Changed underlying 3596-coordinate material field')
    check(all(p['operators'].get(k)==v for k,v in original['operators'].items()),
          'Different earlier material source')
    failure_path,expected=p['startup_stop']
    failure=half.BASE/failure_path
    check(digest(failure)==expected and json.loads(failure.read_bytes())['error']==
          'Wrong pressure patches requested by the original assembly',
          'Different original material-constructor stop')
    previous=half.retained.measure
    common_peak=half.common_peak
    def measured(a0,p0,archive,ctrl,old,make_rule,guard,contract,from_pressure,solve):
        # The 12-direction producer saved the physical constructor before restoring the old pressure patches.
        def narrow(bulk,foot,face):
            from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
            with patch.object(PeakWindows,'from_pressure',classmethod(from_pressure)):
                return common_peak(bulk,foot,face)
        with patch.object(half,'common_peak',narrow):
            return previous(a0,p0,archive,ctrl,old,make_rule,guard,contract,from_pressure,solve)
    with patch.object(half.retained,'measure',measured),patch.object(half,'HERE',HERE):
        return half.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        import traceback
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_narrow_shoulder_constructor.json',dict(type=type(exc).__name__,error=str(exc),
              trace=traceback.format_exc()[-5500:]))
        raise
