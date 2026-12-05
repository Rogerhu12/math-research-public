"""Follow the measured H040 synchronous fixed-gap branch after its own real control checkpoint."""
import argparse
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H040_fixed_free_H080_soft_sync_archived_first_return_4f20805d as archived
import contact_H020_soft_sync_H080_soft_free_chronological_source_resume_4f20805d as measured

BASE = Path(__file__).resolve().parents[1]


def main(a):
    import importlib
    check, digest = archived.check, archived.digest
    check(digest(archived.__file__) == '9d1cb198e32b18155365a97cec3ab3fe4944cc3621091da487a27a149e4a1b68' and
          digest(measured.__file__) == archived.carry.ORIGINAL_SHA and
          digest(archived.shared.__file__) == archived.SHARED_SHA and
          digest(archived.previous.__file__) == archived.DIRECT_SHA and
          digest(archived.carry.__file__) == archived.previous.CARRY and
          digest(archived.carry.MATRIX) == archived.carry.MATRIX_SHA,
          'Different restart, material or search implementation')
    check(digest(a.registration) == a.registration_sha256 and digest(a.resume) == a.resume_sha256 and
          a.through_index == 144, 'Different measured continuation')
    reg = json.loads(a.resume.read_bytes())
    physical = json.loads(a.registration.read_bytes())
    pp,expected = reg['producer_weight_plan']
    check(digest(BASE/pp) == expected, 'Different source quadrature registration')
    original = json.loads((BASE/pp).read_bytes())
    mod = reg['physical_model']
    check(reg['owner_module'] == measured.H020 and reg['source_registration_sha256'] == a.registration_sha256 and
          reg['producer_entry'][1] == '5aae79e0f7b402b1886d3807a0b6878254c2e71421a717d337eb223b81b8f481' and
          (physical['h_mm'],physical['gap']) == (.4,'fixed') and mod['fixture'] == original['fixture'] == 'fixed-sync'
          and mod['h_mm'] == .4 and mod['source_rule'] == 'g5t512' and mod['contact'] == [96,3072,128.]
          and mod['spring_coordinates'] == reg['spring_coordinates'] == 0 and
          mod['allowed_shell'] == reg['allowed_shell'] == 632 and original['source_geometry'] == mod['source_geometry']
          and original['own_centers_sha256'] == mod['centers'] and original['bank'] == reg['weight_archive'],
          'Different H040 fixed-gap, two-pad seven-control problem')
    owner = importlib.import_module(reg['owner_module'])
    check(digest(owner.__file__) == original['owner_sha256'] == measured.OWNERS[measured.H020] and
          len(reg['coarse_weights']) == 13 and reg['fine_weights'] == mod['bands'] and len(mod['bands']) == 25,
          'Different original operator or loaded pad rule')
    for path, value in archived.shared.HELPERS.items():
        check(digest(BASE/'scripts'/path) == value, 'Different history helper '+path)
    # Both fixtures have this same signed execute function. It checks its own geometry, seven rows,
    # independent reference field, and each contact derivative before validating the actual path.
    make = archived.changed(measured.measured_owner,[
        ("model['fixture']=='compliant-sync' and model['h_mm']==.2 and",
         "model['fixture']=='fixed-sync' and model['h_mm']==.4 and model['spring_coordinates']==0 and"),
        ('Different H020 synchronous fixture','Different fixed H040 synchronous fixture')])
    target = make(owner,reg)
    with patch.object(archived.shared,'restore_path',archived.restore):
        return archived.carry.execute_with_previous_material(archived.shared,a,reg,owner,physical,None,target)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','registration','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:
        main(args)
    except Exception as err:
        archived.shared.save(args.out/'failure_fixed_sync_archive.json',
                             dict(type=type(err).__name__,error=str(err),trace=traceback.format_exc()[-6000:]))
        raise
