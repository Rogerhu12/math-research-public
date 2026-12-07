"""Read the fixed-grip return-310 archive resumed from the measured 3599-direction field."""
import argparse
from pathlib import Path
from unittest.mock import patch

import read_current_held_fields_material_searches_and_source_cursors_directly_from_their_physical_archives_4f20805d as direct


def registration(case, old):
    check = direct.small.check
    signed = direct.small.signed
    key = direct.physical.RETURN
    arc = case['archive']
    check(case['key'] == old['key'] == key and case['request'] == old['request'],
          'Different original return-310 physical request')
    check(case['expected_execution'] == [arc['run_id'], arc['job_id'], arc['source_commit']]
          and arc['source_commit'] == case['physical_commit'],
          'Different resumed return-310 execution')

    receipt = case['resumed_measurement']
    baseline = signed(receipt)
    parent = baseline['archive']
    job = signed(case['job'])
    first_job = signed(old['job'])
    request = signed(old['request'])
    original = signed(request['measurement'])
    check(baseline['case'] == original['case'] == request['case'] == key
          and baseline['archive_read_complete'] and original['archive_read_complete']
          and parent == case['parent_archive'] and parent['job_id'] == old['job_id']
          and parent['archive_name'] == 'q151-extension-%d-1-%s' % (parent['run_id'], first_job['name'])
          and parent['archive_id'] != arc['archive_id'] and parent['run_id'] != arc['run_id'],
          'Different measured parent archive')
    check(baseline['starting_measurement'] == request['measurement']
          and baseline['material_frame'] == original['material_frame']
          and baseline['frame_A_W'] == original['frame_A_W'] and baseline['restart_receipt']
          and original['material_frame']['shell_and_allowed'] == [3606,3599]
          and original['material_frame']['constraints'] == 7 and original['material_frame']['spring_coordinates'] == 0,
          'Different original return field, allowed frame or fixed fixture')
    check(job['script'] == first_job['script'] and 'scripts/' + job['script'] == old['worker'][0]
          and job['args'] == first_job['args'] + ['--later','{task}/'+receipt[0],'--later-sha256',receipt[1]],
          'Different return-310 executable or continuation arguments')
    row = dict(key=key, job_id=arc['job_id'], archive=arc, worker=old['worker'],
               job=case['job'], request=case['request'])
    return row, baseline


def run(args):
    plan = direct.small.signed([str(args.plan), args.plan_sha256])
    module = plan['direct_reader']
    direct.small.signed(module, False)
    direct.small.check((direct.small.BASE / module[0]).resolve() == Path(direct.__file__).resolve()
                       and len(plan['cases']) == 1 and plan['cases'][0]['key'] == direct.physical.RETURN,
                       'Different original reader or return-310 case')
    compare = direct.compare_restart

    def same_return(out, baseline):
        compare(out, baseline)
        for field in ('starting_measurement','restart_receipt','material_frame','frame_A_W'):
            if out.get(field) is not None and out[field] != baseline[field]:
                out['archive_read_complete'] = False
                out.setdefault('read_error', dict(reason='Different return-310 '+field))
                break

    with patch.object(direct,'registration',registration), patch.object(direct,'compare_restart',same_return):
        direct.run(args)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
