"""Read both signed H020 free-yaw continuations from their two original 85-degree parents."""
import argparse
from pathlib import Path
from unittest.mock import patch

import read_H020_fixed_and_soft_free_actual_248_held_fields_4f20805d as prior

register = prior.thin_registration
require = prior.require


def registered_source(z, cfg, registration, request, model, nodes):
    count, ref = register(z, cfg, registration, request, model, nodes)
    require(count == request['accepted_count'] == 18, 'Different accepted 85-degree parent')
    formal = prior.original.previous.signed(request['source_formal'])
    case, = [row for row in formal['cases'] if row['original_archive']['archive_id'] == request['archive_id']]
    require(case['accepted_count'] == count and case['verified_original_pointer']['sha256'] == request['pointer_sha256']
            and case['original_archive']['archive_sha256'] == request['archive_sha256']
            and case['waist'] == cfg['key'].removeprefix('H020_').removesuffix('_free').replace('soft','compliant')
            and case['lower_pole'] == 'free_yaw', 'Different actual earlier held field')
    if 'actual_incomplete_90_source.json' in z.namelist():
        doc, marker = prior.original.checked.recorded(z, 'actual_incomplete_90_source.json')
        require(doc['pointer'] == request['pointer_sha256'] and doc['accepted_count'] == count
                and doc['archive'] == request['archive_sha256'] and doc['last_endpoint'] == case['current_endpoint']
                and doc['pending'] == case['next_candidates']['18/source_predecessor']
                and doc['material_rule'] == 'g5t512', 'Different saved 90-degree trial used on entry')
        ref = dict(ref, confirmed_original_trial=marker)
    return count, ref


def run(a):
    fixtures = {key: (*value[:-1],18) for key,value in prior.expected.items()}
    with patch.object(prior,'expected',fixtures), patch.object(prior,'thin_registration',registered_source):
        prior.run(a)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for field in ('plan','out','grid-dir'):
        parser.add_argument('--'+field,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
