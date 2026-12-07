"""Read both connected 90-degree sections at h=.00218 mm from the completed M17 material calculation."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as previous

archive = previous.original
require = previous.require
TAGS = ('G3', 'G5')
ENERGIES = ('energy_J', 'membrane_J', 'bending_J')
PEAKS = ('mid_abs', 'exterior_abs', 'interior_abs')
REPORT = 'a90_M17_connected_equilibria_and_signed_barrier_at_00218.json'


def digest(body):
    return hashlib.sha256(body).hexdigest()


def replay_sections(z, parameters, contract, report, result, predecessor):
    # Reuse the previously accepted block, field, continuation and force/slope checks.
    # M17 retains 6084 M15 coordinates and adds 780. Its fixed section has 6856 columns.
    source = inspect.getsource(previous.collect)
    identity = "    ident = document('identity.json')"
    cursors = '    for name in sorted(names):'
    pair = "    if r['accepted_pair'] is not None:"
    signature = 'def collect(z, p, job, physical, work, pair):'
    require(all(source.count(mark) == 1 for mark in (identity, cursors, pair, signature)),
            'The original material source reader changed')
    header = source[:source.index(identity)].replace(signature,
        'def check(z, p, contract, r, result, predecessor):')
    core = source[source.index(cursors):source.index(pair)].replace('M13', 'M17')
    # The original M15 common negative state is the genuine parent of the first M17 section.
    for old, new, count in (("m['M'] == 13", "m['M'] == 17", 2),
                            ("root['fixed_section'] == 5296", "root['fixed_section'] == 6856", 1),
                            ("r['original_M11_middle']", "predecessor", 1)):
        require(core.count(old) == count, 'The original connected-section checks changed')
        core = core.replace(old, new)
    scope = dict(previous.collect.__globals__)
    exec(compile(header + core + '    return roots\n', previous.__file__+'::M17', 'exec'), scope)
    return scope['check'](z, parameters, contract, report, result, predecessor)


def quantity(row, key):
    return row[key] if key in ('k_N_per_mm', 'C_mm') else row['source_observables'][key]


def pair_checks(report, roots, old, roles):
    pair = report['accepted_pair']
    if pair is None:
        return None
    require(set(roots) == {'minimum', 'saddle'} and set(pair['by_rule']) == set(TAGS)
            and roots['saddle']['C_mm'] < roots['minimum']['C_mm']
            and pair['common_M17_middle'] == report['shared_middle']['G5_state'],
            'Missing connected M17 role or shared middle')
    result = {}
    for tag in TAGS:
        before = old['accepted_pair']['by_rule'][tag]
        measured = pair['by_rule'][tag]
        end = {role: row['by_rule'][tag] for role,row in roots.items()}
        amounts = {key: quantity(end['saddle'], key) - quantity(end['minimum'], key) for key in ENERGIES}
        net = amounts['energy_J']
        reference = before['M15_saddle_minus_well_J']['energy_J']
        gap = abs(net - reference)
        target = .02*abs(net)
        require(measured['M17_saddle_minus_well_J'] == amounts and measured['M15_barrier_J'] == reference
                and measured['absolute_barrier_difference_J'] == gap
                and measured['relative_to_M17'] == (gap/abs(net) if net else None)
                and measured['two_percent_of_actual_M17_barrier_J'] == target
                and measured['adjacent_barrier_within_2pct'] == (net > 0 and gap <= target),
                'Different same-thickness signed energy comparison')
        scales = {}
        for role, label in (('minimum','well'), ('saddle','saddle')):
            prior = roles[role]['branches'][role]['root']['by_rule'][tag]
            for key in ENERGIES + PEAKS + ('C_mm','k_N_per_mm'):
                a, b = quantity(prior,key), quantity(end[role],key)
                row = measured['endpoint_comparisons'][label][key]
                require(row['M15'] == a and row['M17'] == b and row['absolute_difference'] == abs(a-b)
                        and row['relative_to_M17'] == (abs(a-b)/abs(b) if b else None)
                        and row['within_2pct'] == (abs(a-b) <= .02*abs(b)), 'Different adjacent endpoint response')
            scales[role] = report['branches'][role]['accepted_root']['accuracy']['local_energy_correction_scales'][tag]
        scale = sum(value for info in scales.values() for value in
                    (info['fixed_face_residual_J'], info['radial_residual_J']))
        require(scales == measured['endpoint_local_correction_scales_J']
                and scale == measured['combined_local_quadratic_scale_J']
                and measured['local_scale_over_2pct'] == (scale/target if target else None),
                'Different residual energy scales')
        for family in ('same_angle','whole_family'):
            den = before[family+'_reference_J']
            require(measured[family+'_reference_J'] == den and measured[family+'_ratio'] == net/den
                    and measured[family+'_local_dR_dlnh'] == -2*amounts['membrane_J']/den,
                    'Different reference at the original thickness')
        result[tag] = measured
    g3 = result['G3']['M17_saddle_minus_well_J']
    g5 = result['G5']['M17_saddle_minus_well_J']
    comparison = {key: dict(G3=g3[key], G5=g5[key], difference_J=g5[key]-g3[key],
                            relative_to_G5=abs(g5[key]-g3[key])/abs(g5[key]) if g5[key] else None,
                            within_2pct=abs(g5[key]-g3[key]) <= .02*abs(g5[key])) for key in ENERGIES}
    return dict(common_M17_middle=pair['common_M17_middle'], by_rule=result, between_integrations=comparison)


def receive(a):
    p = previous.read_registered([str(a.request), a.request_sha])
    physical = previous.read_registered(p['producer_request'])
    job = previous.read_registered(p['producer_job'])
    for path, signature in (p['producer_entry'], physical['frame_worker'], physical['M15_worker'], p['original_reader']):
        archive.original(previous.BASE/path, signature)
    rec = p['archive']
    argv = job['args']
    require(argv[argv.index('--request')+1] == p['producer_request'][0]
            and argv[argv.index('--request-sha')+1] == p['producer_request'][1]
            and job['script'] == Path(p['producer_entry'][0]).name
            and rec['archive_name'] == 'q151-extension-'+str(rec['run_id'])+'-1-'+job['name'],
            'Different registered physical run')
    contract = digest(json.dumps([p['producer_request'][1],p['producer_entry'][1],
                                  physical['frame_worker'][1],physical['M15_pair']],sort_keys=True).encode())
    old = previous.read_registered(physical['M15_pair'])
    roles = {role: previous.read_registered(spec) for role,spec in physical['M15_roles'].items()}
    common = old['accepted_pair']['common_M15_middle']
    require(old['accepted_roles'] == ['minimum','saddle'] and all(
            physical['M15_roles'][role][1] == old['branches'][role]['sha256'] and
            (doc['degree'],doc['h_mm'],doc['physical'],doc['fixed_C_S']) == (90,.00218,6084,6076) and
            doc['branches'][role]['common_middle'] == doc['interior'][-1]['G5_state'] == common
            for role, doc in roles.items()), 'Different source M15 pair at the registered thickness')
    result = dict(archive=rec, producer_request=p['producer_request'], contract=contract,
                  K=65, M=17, degree=90, h_mm=.00218, dimensions=[6084,6864,6856],
                  original_M15_pair=physical['M15_pair'], original_M15_roles=physical['M15_roles'],
                  original_M15_middle=common, interior=[], branches={}, source_cursors={}, latest_states={},
                  accepted_pair=None, new_integrations=0, new_equilibria=0)
    with TemporaryDirectory(dir=a.grid_dir) as workdir:
        path = Path(workdir)/'M17.zip'
        archive.archive_download(rec,path)
        with ZipFile(path) as z:
            names = set(z.namelist())
            require(len(names) == len(z.infolist()), 'Duplicate original material archive member')
            for name in ('incomplete.json','failure.json'):
                if name in names:
                    raw = z.read(name)
                    result.setdefault('original_stops',{})[name] = dict(bytes=len(raw),sha256=digest(raw),
                                                                      record=json.loads(raw))
            if REPORT not in names:
                result['status'] = 'Original M17 report absent'
                return result
            ident = json.loads(z.read('identity.json'))
            require(ident == dict(contract=contract,request_sha256=p['producer_request'][1]),
                    'Different original M17 execution identity')
            body = z.read(REPORT)
            report = json.loads(body)
            require(report['contract'] == contract and report['previous_pair'] == physical['M15_pair']
                    and report['previous_fields'] == physical['M15_roles']
                    and (report['K'],report['M'],report['degree'],report['h_mm'],report['dimensions']) ==
                        (65,17,90,.00218,[6084,6864,6856]), 'Different M17 fields or controls')
            result['original_report'] = dict(member=REPORT,bytes=len(body),sha256=digest(body))
            result['status'] = report.get('status','Original material sources still incomplete')
            stage = dict(degree=90,h_mm=.00218,old_native_columns=6084,added_columns=780,fixed_section_dimension=6856)
            roots = replay_sections(z,stage,contract,report,result,common)
            result['accepted_pair'] = pair_checks(report,roots,old,roles)
            result['source_comparisons'] = {}
            for role, root in roots.items():
                lo, hi = (root['by_rule'][tag] for tag in TAGS)
                source = {}
                for key in ENERGIES+PEAKS:
                    x,y = quantity(lo,key),quantity(hi,key)
                    source[key] = dict(G3=x,G5=y,absolute_difference=abs(x-y),
                                       relative_to_G5=abs(x-y)/abs(y) if y else None,
                                       within_2pct=abs(x-y)<=.02*abs(y))
                result['source_comparisons'][role] = source
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('request','out','grid-dir'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    args.grid_dir.mkdir(exist_ok=True,parents=True)
    measured = receive(args)
    output = args.out/'a90_actual_M17_connected_pair_and_same_thickness_M15_comparison.json'
    output.write_text(json.dumps(measured,separators=(',',':'),allow_nan=False)+'\n')
