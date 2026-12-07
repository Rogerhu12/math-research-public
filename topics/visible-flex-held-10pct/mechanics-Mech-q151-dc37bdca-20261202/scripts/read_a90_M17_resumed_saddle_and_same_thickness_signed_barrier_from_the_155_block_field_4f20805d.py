"""Read the actual 90-degree M17 saddle continuation at the M15 pair thickness."""
import argparse
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_M17_same_thickness_connected_roots_and_measured_signed_barrier_4f20805d as original

read = original.previous.read_registered
archive = original.archive
require = original.require
MARKER = 'restored_M17_saddle_from_the_first_measured_G3_source.json'
SADDLE = 'points/saddle-M17-'
FIRST = SADDLE + '01/G3/states/blocks/full_section/index.json'


def small(z, name):
    raw = z.read(name)
    return json.loads(raw), dict(member=name, bytes=len(raw), sha256=original.digest(raw))


def difference(before, after):
    gap = abs(before-after)
    return dict(M15=before, M17=after, signed_change=after-before, absolute_difference=gap,
                relative_to_M17=gap/abs(after) if after else None, within_2pct=gap<=.02*abs(after))


def read_archive(z, request, physical, rec, prior, oldpair, oldroles):
    names = z.namelist()
    require(len(names)==len(set(names)), 'Duplicate continuation archive member')
    names = set(names)
    well = prior['branches']['minimum']['root']
    start = prior['source_cursors'][FIRST]
    report_name = original.REPORT
    middle = request['middle_state']
    contract = request['original_contract']
    result = dict(archive=rec, continuation_source=request['measured_source'], original_request=request['original_request'],
                  h_mm=.00218, degree=90, K=65, M=17, physical=6864, fixed_C_S=6856,
                  common_M17_middle=middle, accepted_minimum=well, accepted_saddle=None, accepted_pair=None,
                  original_M15_pair=physical['M15_pair'], original_M15_roles=physical['M15_roles'],
                  contract=contract, incoming_saddle_source=start, incoming_saddle_x=request['saddle_x'],
                  incoming_saddle_state=request['saddle_state'], original_stops={}, new_source_integrations=0)
    for name in sorted(names):
        if name in ('failure.json','incomplete.json') or (name.startswith(SADDLE) and name.endswith('/physical_stop.json')):
            body, info = small(z,name)
            result['original_stops'][name] = dict(info, record=body)
    if MARKER not in names:
        # An interruption while copying the parent can leave incomplete files on disk.
        # List their identities, retaining the signed incoming well and cursor separately.
        result['restoration'] = None
        result['available_saddle_records_before_restore'] = {
            n:dict(member=n, bytes=z.getinfo(n).file_size, sha256=original.digest(z.read(n)))
            for n in sorted(names) if n.startswith(SADDLE) and n.endswith(('/progress.json','/full_section/index.json'))}
        result['status'] = 'No completed continuation restoration recorded'
        return result
    marker, info = small(z,MARKER)
    expected = dict(archive=request['archive'], measured=request['measured_source'], contract=contract, middle=middle,
                    minimum=request['minimum_state'], saddle=request['saddle_state'], saddle_x=request['saddle_x'],
                    source_index=request['saddle_index'], original_completed=155, original_total=328)
    require(all(marker[k]==v for k,v in expected.items()), 'Different restored saddle source or measured well')
    result['restoration'] = dict(info, registered_resume=marker.get('registered_resume'))
    if report_name in names:
        ident, _ = small(z,'identity.json')
        require(ident==dict(contract=contract,request_sha256=request['original_request'][1]), 'Different original M17 identity')
        report, result['original_report'] = small(z,report_name)
        require(report['contract']==contract and report['previous_pair']==physical['M15_pair'] and
                report['previous_fields']==physical['M15_roles'] and
                (report['K'],report['M'],report['degree'],report['h_mm'],report['dimensions'])==
                (65,17,90,.00218,[6084,6864,6856]), 'Different M17 field or thickness')
    else:
        # Only verify the archived fields/blocks; no branch root is inferred from them.
        report = dict(h_mm=.00218, branches={}, accepted_pair=None)
        result['original_report'] = None
    scanned = dict(interior=[], branches={}, latest_states={}, source_cursors={})
    shape = dict(degree=90,h_mm=.00218,old_native_columns=6084,added_columns=780,fixed_section_dimension=6856)
    m15_middle = oldpair['accepted_pair']['common_M15_middle']
    # The trace can save an endpoint before the parent writes its final status.
    # Preserve such a candidate and its measured steps without promoting it to a root.
    checked_report = dict(report, branches={})
    for role, branch in report['branches'].items():
        entry = dict(branch)
        candidate = entry.get('accepted_root')
        if candidate is not None and entry.get('status') is None:
            require(report['accepted_pair'] is None,'Pair and branch status disagree')
            result.setdefault('unconfirmed_endpoints',{})[role] = {
                k:candidate.get(k) for k in ('source_state','fixed_section','radial_sign','from_same_M17_middle')}
            entry['accepted_root'] = None
        checked_report['branches'][role] = entry
    roots = original.replay_sections(z,shape,contract,checked_report,scanned,m15_middle)
    result['status'] = report.get('status') or 'Original M17 pair not yet recorded'
    result['source_cursors'] = {n:v for n,v in scanned['source_cursors'].items() if n.startswith(SADDLE)}
    result['latest_states'] = {n:v for n,v in scanned['latest_states'].items() if n.startswith(SADDLE)}
    current = result['source_cursors'].get(FIRST)
    if current and current['contract']==start['contract']:
        require(current['completed']>=155 and current['total']==328,'Retained source lost its original blocks')
    if scanned['interior']:
        actual = scanned['interior'][-1]
        if actual.get('G5_state'):
            require(actual['G5_state']==middle and actual['force_sign']==-1, 'Different shared negative middle')
    if 'minimum' in roots:
        require(scanned['branches']['minimum']['root']==well,'Different replayed well')
    saddle = scanned['branches'].get('saddle', {})
    result['saddle_trace'] = {k:v for k,v in saddle.items() if k!='root'}
    if 'saddle' in roots:
        require('minimum' in roots and saddle['common_middle']==middle and
                roots['saddle']['C_mm']<well['C_mm'], 'Different accepted well or oriented saddle')
        result['accepted_saddle'] = saddle['root']
    pair = original.pair_checks(report,roots,oldpair,oldroles)
    if pair is not None:
        result['accepted_pair'] = pair
    if result['accepted_saddle'] is not None:
        same_wall = {}
        for tag in original.TAGS:
            # Only subtract the saddle and well measured on this same integration rule and wall.
            prior_role = {r:oldroles[r]['branches'][r]['root']['by_rule'][tag] for r in oldroles}
            current_role = {r:roots[r]['by_rule'][tag] for r in roots}
            signed = {}
            for key in original.ENERGIES:
                before = original.quantity(prior_role['saddle'],key)-original.quantity(prior_role['minimum'],key)
                after = original.quantity(current_role['saddle'],key)-original.quantity(current_role['minimum'],key)
                require(before==oldpair['accepted_pair']['by_rule'][tag]['M15_saddle_minus_well_J'][key],
                        'Different same-thickness M15 signed component')
                if pair is not None:
                    require(after==pair['by_rule'][tag]['M17_saddle_minus_well_J'][key], 'Different M17 signed component')
                signed[key] = difference(before,after)
            same_wall[tag] = signed
        result['two_accepted_roots_signed_changes_J'] = same_wall
    # A saved pair already contains both roles' complete M15-to-M17 endpoint comparisons.
    if pair is not None:
        return result
    endpoints = {'minimum':well}
    if result['accepted_saddle'] is not None:
        endpoints['saddle'] = result['accepted_saddle']
    result['endpoint_comparisons'] = {}
    for role, endpoint in endpoints.items():
        prior_role = oldroles[role]['branches'][role]['root']
        result['endpoint_comparisons'][role] = {tag:{
            key:difference(original.quantity(prior_role['by_rule'][tag],key),original.quantity(endpoint['by_rule'][tag],key))
            for key in original.ENERGIES+original.PEAKS+('C_mm','k_N_per_mm')} for tag in original.TAGS}
    return result


def receive(args):
    p = read([str(args.request),args.request_sha])
    rec = p['archive']
    require(isinstance(rec,dict) and (rec['run_id'],rec['job_id'])==(p['run_id'],p['job_id']),
            'A completed archive registration is required')
    request, job, old = (read(p[k]) for k in ('producer_request','producer_job','original_reader_request'))
    newargs = job['args']
    require(job['script']==Path(p['producer_entry'][0]).name and
            newargs[newargs.index('--request')+1]==p['producer_request'][0] and
            newargs[newargs.index('--request-sha')+1]==p['producer_request'][1] and
            re.fullmatch('q151-extension-'+str(rec['run_id'])+r'-[1-9][0-9]*-'+re.escape(job['name']),rec['archive_name']),
            'Different registered M17 saddle job')
    physical = read(request['original_request'])
    prior = read(request['measured_source'])
    for name, sha in (p['producer_entry'],p['reader'],old['original_reader'],request['original_entry'],
                      physical['frame_worker'],physical['M15_worker']):
        archive.original(original.previous.BASE/name,sha)
    identity = original.digest(json.dumps([request['original_request'][1],request['original_entry'][1],
                               physical['frame_worker'][1],physical['M15_pair']],sort_keys=True).encode())
    well = prior['branches']['minimum']['root']
    start = prior['source_cursors'][FIRST]
    require(prior['archive']==old['archive']==request['archive'] and
            old['producer_request']==request['original_request']==prior['producer_request'] and
            old['producer_entry']==request['original_entry'] and prior['contract']==request['original_contract']==identity and
            (prior['K'],prior['M'],prior['degree'],prior['h_mm'],prior['dimensions'])==(65,17,90,.00218,[6084,6864,6856]) and
            prior['accepted_pair'] is None and start['sha256']==request['saddle_index'] and
            (start['completed'],start['total'])==(155,328) and well['G5_state']==request['minimum_state'] and
            well['parent']==prior['interior'][-1]['G5_state']==request['middle_state'] and
            prior['interior'][-1]['force_sign']==-1, 'Different 155-block M17 source, well or common middle')
    oldpair = read(physical['M15_pair'])
    oldroles = {role:read(doc) for role,doc in physical['M15_roles'].items()}
    require(oldpair['accepted_roles']==['minimum','saddle'] and all(
        oldpair['branches'][role]['sha256']==physical['M15_roles'][role][1] and
        (doc['degree'],doc['h_mm'],doc['physical'],doc['fixed_C_S'])==(90,.00218,6084,6076) and
        doc['branches'][role]['common_middle']==doc['interior'][-1]['G5_state']==oldpair['accepted_pair']['common_M15_middle']
        for role,doc in oldroles.items()),'Different same-wall M15 equilibria')
    with TemporaryDirectory(dir=args.grid_dir) as tmp:
        path = Path(tmp)/'continuation.zip'
        archive.archive_download(rec,path)
        with ZipFile(path) as z:
            return read_archive(z,request,physical,rec,prior,oldpair,oldroles)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    result = receive(args)
    name = 'a90_M17_actual_resumed_saddle_and_same_thickness_signed_barrier.json'
    (args.out/name).write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n',encoding='utf-8')
