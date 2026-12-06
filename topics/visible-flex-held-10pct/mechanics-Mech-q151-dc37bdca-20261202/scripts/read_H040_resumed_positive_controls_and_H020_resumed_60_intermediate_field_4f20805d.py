"""Read the measured H040 positive controls and H020/60 intermediate endpoint after continuation."""
import argparse
from copy import copy
from pathlib import Path
from tempfile import TemporaryDirectory

import read_H010_4035_well_and_H080_resumed_positive_fields_from_their_archives_4f20805d as saved
import read_H020_fixed60_actual_full_endpoint_at_3009_material_coordinates_4f20805d as middle
import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as search

require = middle.check


def old_checkpoint(z, registration, name, digest, tmp):
    if name in z.namelist():
        return saved.thick.arrays(z, name, digest)
    # The corrector keeps its latest NPZ. Its signed input archive owns the earlier iterate.
    path = Path(tmp) / ('incoming_archive_' + str(registration['archive_id']) + '.zip')
    if not path.exists():
        saved.thick.thin.original.archived.archive_download(registration, path)
    with saved.thick.ZipFile(path) as incoming:
        return saved.thick.arrays(incoming, name, digest)


def thick(a, p):
    def array(z, name, digest):
        return old_checkpoint(z, p['incoming_archive'], name, digest, a.grid_dir)
    require(p['incoming_archive']==saved.thick.peak.inputs.document(a,p['producer_request'])['archive'],
            'Different original H040 archive')
    block = search.translate(saved.read_block, [
        ("old['body']=='H080'", "old['body']=='H040'"),
        ("thick.arrays(z,prior['current']['member']['member'],prior['current']['member']['sha256'])",
         "array(z,prior['current']['member']['member'],prior['current']['member']['sha256'])"),
    ], array=array)
    receive = search.translate(saved.read_thicker, [
        ("cli['body']=='H080' and cli['remaining_controls']==[6000,9000] and cli['accepted_controls']==[3000,4500]",
         "cli['body']=='H040' and cli['remaining_controls']==[4500,6000,9000] and cli['accepted_controls']==[3000,3003]"),
    ], read_block=block)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        return receive(a, p, Path(tmp))


def full(a, case):
    plan = middle.archive.original.registered(case['resumed_request'])
    job = middle.archive.original.registered(case['resumed_job'])
    previous = middle.archive.curve.inputs.document(a, plan['actual_intermediate'])
    before = previous['current']
    fine = previous['previously_accepted_3045_field']
    require(middle.archive.curve.radial.sha(a.base/case['resumed_worker'][0]) == case['resumed_worker'][1]
            and job['script'] == Path(case['resumed_worker'][0]).name and case['resumed_request'][1] in job['args']
            and case['archive']['archive_name'].endswith('-1-'+job['name'])
            and plan['archive'] == previous['archive'] and plan['current'] == before
            and before['iteration'] == 80 and previous['current_source'] == 'G3' and not previous['stationary']
            and previous['physical_plan'] == plan['physical_plan'] and previous['worker'] == plan['physical_worker']
            and previous['identity']['degree'] == 60 and previous['identity']['h_mm'] == .2
            and fine['iteration'] == 81, 'Different saved actual 3009-coordinate field or finer endpoint')
    p = dict(archive=case['archive'], accepted_fine=previous['accepted_higher_source'],
             physical_plan=plan['physical_plan'], worker=plan['physical_worker'])
    def restored(z):
        name='continued_intermediate_state.json'
        if name not in z.namelist():
            record=dict(stage='continuation has no measured restoration record', archive=case['archive'],
                        original_field=before,stationary=False,original_stops={})
            for leaf in ('incomplete.json','failure_small.json'):
                if leaf in z.namelist():
                    record['original_stops'][leaf]=middle.document(z,leaf)[0]
            middle.archive.curve.save_summary(a.out/'actual_60_intermediate_after_80.json',record)
            return None
        marker, source=middle.document(z,name)
        require(marker==dict(original_archive=previous['archive'],original_field=before,
            contract=middle.archive.signature([previous['identity'],0]),previous_iterations=80,source='G3',
            previous_HVP_cap=3,maximum_HVPs=24), 'Different restored intermediate field or search limit')
        old,ref=old_checkpoint(z,previous['archive'],'fields/i00/'+before['member'],before['sha256'],a.grid_dir)
        with old:
            require(ref==previous['current_member'] and int(old['iteration'])==80 and
                    str(old['contract'])==marker['contract'] and middle.digest(old['x'])==before['x_sha256'] and
                    middle.digest(old['g'])==before['g_sha256'], 'Different previous intermediate iterate')
        return dict(marker=marker,member=source,resumed_worker=case['resumed_worker'],
                    resumed_request=case['resumed_request'],original_fine=fine)
    entry='            ident, iref = document(z, "intermediate_identity.json")'
    target='            name = prefix + "material_midpoint_responses.json"'
    receive=search.translate(middle.main,[
        ('p = archive.original.registered([str(a.request), a.request_sha])','p = actual'),
        (entry,'            continuation = restored(z)\n            if continuation is None:\n                return\n'+entry),
        (target,"            check(result['identity'] == original_identity and f['iteration'] >= 80, 'Different resumed intermediate state')\n"
                "            result['actual_continuation']=continuation\n"+target),
        ('H020_fixed60_actual_3009_field_and_comparisons.json','actual_60_intermediate_after_80.json'),
    ],actual=p,restored=restored,original_identity=previous['identity'])
    receive(a)
    path=a.out/'actual_60_intermediate_after_80.json'
    return dict(file=path.name,sha256=middle.archive.curve.radial.sha(path))


def main(a):
    a.base=middle.archive.original.BASE
    p=middle.archive.original.registered([str(a.request),a.request_sha])
    require(all(middle.archive.curve.radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Different original source reader')
    results={}
    for label,read in [('H040',thick),('H020_60',full)]:
        case=copy(a)
        case.out=a.out/label
        case.grid_dir=a.grid_dir/label
        case.out.mkdir(parents=True,exist_ok=True)
        case.grid_dir.mkdir(parents=True,exist_ok=True)
        try:
            results[label]=read(case,p[label])
        except Exception as exc:
            import traceback
            results[label]=dict(error=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-3500:])
        middle.archive.curve.save_summary(a.out/'actual_resumed_fields_from_both_archives.json',results)
    require(all('error' not in x for x in results.values()),'An original numerical archive could not be read')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('request','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    main(cli.parse_args())
