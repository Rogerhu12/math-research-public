"""Read the measured finite-chord saddle archive and compare equal-thickness M11 endpoints."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import publish_original_small_numerical_documents_from_completed_298_readers_4f20805d as ordinary

BASE = Path(__file__).resolve().parents[1]
require = ordinary.require
signed = ordinary.original.previous.signed
MAIN = 'finite_M11_free_chord_local_branch.json'
RULES = {'G3':328, 'G5':556}
ENERGIES = ('energy_J','membrane_J','bending_J')


def small_json(path, value):
    data = json.dumps(value, separators=(',', ':'), allow_nan=False).encode() + b'\n'
    require(len(data) < ordinary.LIMIT, 'Oversized numerical summary')
    ordinary.save(path, data)


def receive(a, p, physical):
    job = signed(p['producer_job'])
    script, script_sha = p['producer_entry']
    request_path, request_sha = p['producer_request']
    args = job['args']
    arc = p['archive']
    require(ordinary.digest((BASE/script).read_bytes()) == script_sha and job['script'] == Path(script).name
            and args[args.index('--request')+1] == request_path and args[args.index('--request-sha')+1] == request_sha
            and physical['role'] == 'saddle' and arc['run_id'] == 47717105722 and arc['job_id'] == 146295903384
            and arc['archive_name'] == 'q151-extension-47717105722-1-'+job['name'], 'Different physical saddle request')
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp)/'original.zip'
        ordinary.original.source.archive.archive_download(arc,path)
        with ZipFile(path) as z:
            available = set(z.namelist())
            require(len(available) == len(z.namelist()), 'Duplicate numerical member')
            members = {}
            def copy(name):
                data, doc = ordinary.document(z,name)
                if name in (MAIN,'incomplete.json'):
                    ordinary.save(a.out/name,data)
                members[name] = {'bytes':len(data),'sha256':ordinary.digest(data)}
                return doc
            identity = copy('identity.json')
            main = copy(MAIN)
            require(identity['contract'] == main['contract'] and identity['request_sha256'] == request_sha and
                    main['role'] == 'saddle' and main['original_source'] == physical['measured_chord'],
                    'Different saved saddle identity')
            absent = []
            for tag, count in RULES.items():
                row = main['by_rule'].get(tag)
                hist = 'finite_'+tag+'_source_history.json'
                mapped = 'finite_original_chord_'+tag+'_mapped_samples.json'
                if row is not None:
                    history = copy(hist)
                    ref = row['history']
                    require(ref['member'] == hist and ref['sha256'] == members[hist]['sha256'] and
                            ref['bytes'] == members[hist]['bytes'] and
                            ref['measured_iterations'] == len(history.get('iterations',[])) and
                            row.get('accepted') == history.get('accepted'), 'Different source history '+tag)
                    if 'accepted' in row:
                        end = row['accepted']
                        require(end['source']['completed_blocks'] == count and
                                end['state'] == history['iterations'][-1]['state'], 'Different accepted saddle source '+tag)
                elif hist in available:
                    copy(hist)
                else:
                    absent.append(hist)
                if mapped in available:
                    copy(mapped)
                else:
                    absent.append(mapped)
            if 'incomplete.json' in available:
                copy('incomplete.json')
    small_json(a.out/'original_finite_saddle_document_sources.json',
               dict(archive=arc,producer_entry=p['producer_entry'],producer_request=p['producer_request'],
                    producer_job=p['producer_job'],original_documents=members,absent_documents=absent))
    return main


def measured_endpoint(main, fixed, tag, role):
    original = fixed['sources'][tag]['state']
    a = main['by_rule'][tag]['accepted']
    entry = main['accepted_two_source']['by_rule'][tag]
    require(fixed['role'] == main['role'] == role and main['original_source'][1] and
            fixed['sources'][tag]['order'] == int(tag[1]) and a['source']['completed_blocks'] == RULES[tag] and
            all(a[key] == value for key,value in entry.items()) and a['h_mm'] == original['h'] and
            a['fixed_section_stationary'] and a['radial_tangent_resolved'] and a['expected_branch_slope'] and
            (a['measured_slope_N_per_mm'] > 0 if role == 'minimum' else a['measured_slope_N_per_mm'] < 0),
            'Different accepted '+role+' '+tag)
    keys = ('C_mm','h_mm','state','source','measured_slope_N_per_mm','relaxed_amplitude_force_N',
            'radial_local_energy_scale_J','fixed_section_correction_J',*ENERGIES)
    return original, {key:a[key] for key in keys}


def compare(a,p,saddle):
    result = dict(role='saddle',space='M11',angle_deg=60,
                  same_thickness_released_pair=None,original_minimum=p['released_minimum'],
                  fixed_minimum=p['fixed_minimum'],fixed_saddle=p['fixed_saddle'],
                  saddle_source_stages={t:r.get('stage') for t,r in saddle['by_rule'].items()})
    if saddle['accepted_two_source'] is not None:
        minimum = signed(p['released_minimum'])
        old_min,old_sad = signed(p['fixed_minimum']),signed(p['fixed_saddle'])
        require(minimum['accepted_two_source'] is not None and minimum['original_source'] == p['fixed_minimum']
                and saddle['original_source'] == p['fixed_saddle'] and
                old_min['affine_coefficient'] == old_sad['affine_coefficient'], 'Different fixed-chord endpoints')
        by_rule = {}
        for tag in RULES:
            m0,m = measured_endpoint(minimum,old_min,tag,'minimum')
            s0,s = measured_endpoint(saddle,old_sad,tag,'saddle')
            require(s['h_mm'] == m['h_mm'] == old_min['sources'][tag]['state']['h'], 'Different wall thickness')
            fixed = {k:s0['observed'][k]-m0['observed'][k] for k in ENERGIES}
            free = {k:s[k]-m[k] for k in ENERGIES}
            diff = {k:free[k]-fixed[k] for k in ENERGIES}
            by_rule[tag] = dict(h_mm=s['h_mm'],minimum=m,saddle=s,
                fixed_M11_saddle_minus_well_J=fixed,released_M11_saddle_minus_well_J=free,
                released_minus_fixed_M11_barriers_J=diff,
                relative_to_released={k:abs(diff[k])/abs(free[k]) if free[k] else None for k in ENERGIES},
                local_root_energy_scale_sum_J=sum(x[k] for x in (m,s)
                    for k in ('radial_local_energy_scale_J','fixed_section_correction_J')))
        require(by_rule['G3']['h_mm'] == by_rule['G5']['h_mm'], 'Different integration-source thicknesses')
        values = {tag:row['released_M11_saddle_minus_well_J'] for tag,row in by_rule.items()}
        result['same_thickness_released_pair'] = dict(by_rule=by_rule,
            source_difference_J={k:values['G3'][k]-values['G5'][k] for k in ENERGIES},
            relative_source_difference_to_G5={k:abs(values['G3'][k]-values['G5'][k])/abs(values['G5'][k])
                                              if values['G5'][k] else None for k in ENERGIES})
    small_json(a.out/'measured_a60_M11_released_pair_and_fixed_chord_comparison.json',result)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    a = parser.parse_args()
    p = signed([str(a.plan),a.plan_sha256])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    saddle = receive(a,p,signed(p['producer_request']))
    compare(a,p,saddle)
