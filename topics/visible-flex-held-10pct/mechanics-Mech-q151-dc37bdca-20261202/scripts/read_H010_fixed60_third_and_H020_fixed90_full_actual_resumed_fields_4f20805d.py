"""Read the H010 third control and the H020 full endpoint from their original numerical continuations."""
import argparse
import hashlib
import json
from copy import copy
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_H010_fixed60_third_resumed_source_and_H020_fixed45_full_intermediate_field_4f20805d as previous

archive, check = previous.archive, previous.check


def third(args, case):
    def read_sources(z, field, counts):
        result = {}
        for tag, total in [('G3', 328), ('G5', 556)]:
            name = 'fields/i03/sources/' + tag + '-128-' + field + '.npz'
            if name not in z.namelist():
                result[tag] = dict(available=False, total=total)
                continue
            buf, ref = archive.raw(z, name)
            with np.load(BytesIO(buf), allow_pickle=False) as bank:
                done = int(bank['done'])
                g = bank['gradient']
                check(0 <= done <= total and g.shape == (3045,) and np.isfinite(g).all(),
                      'Invalid saved material force')
                contract = bank['contract']
                # The producer manifest hashes only the array payload, excluding the NPY header.
                payload = hashlib.sha256(contract.tobytes(order='C')).hexdigest()
                if name == counts[tag]['member']:
                    check(payload == counts[tag]['contract_payload_sha256'],
                          'Different original source contract payload on ' + tag)
                result[tag] = dict(available=True, member=ref, done=done, total=total,
                    gradient=archive.digest(g), contract=str(contract), contract_payload_sha256=payload)
        return result

    read = previous.search.bind(previous.third, measured_sources=read_sources)
    result = read(args, case)
    archive.curve.save_summary(args.out/'actual_i03_source_and_field.json', result)


def full(args, case):
    plan = archive.original.registered(case['physical_plan'])
    job = archive.original.registered(case['job'])
    idx = archive.curve.inputs.document(args, plan['control_index'])
    field = idx['controls']['0']['current']
    check(archive.curve.radial.sha(args.base / case['worker'][0]) == case['worker'][1]
          and job['script'] == Path(case['worker'][0]).name and case['physical_plan'][1] in job['args']
          and case['archive']['archive_name'].endswith('-1-' + job['name'])
          and plan['priority'] == [0] and plan['degree'] == 90 and plan['maximum_actions'] == 24
          and idx['selected_controls'] == [0,24] and idx['recovered_stationary_controls'] == [24]
          and field['iteration'] == 80 and field['source'] == 'G3'
          and (field['x'], field['g']) == (plan['current_x'], plan['current_g']),
          'Different original full-amplitude field or physical continuation')
    result = dict(archive=case['archive'], physical_plan=case['physical_plan'], initial=field,
                  original_half=idx['reused_midpoint'], original_zero=idx['controls']['24']['response'],
                  new_source_integrations=0, new_equilibria=0, stationary=False)
    with TemporaryDirectory(dir=args.grid_dir) as directory:
        path = Path(directory)/'original_H020_90.zip'
        archive.original.archived.archive_download(case['archive'], path)
        with ZipFile(path) as z:
            names = set(z.namelist())
            check(len(names) == len(z.namelist()), 'Repeated original archive member')
            for name in ('failure_small.json','incomplete.json'):
                if name in names:
                    result.setdefault('original_stops',{})[name] = previous.document(z,name)[0]
            if 'curve_identity.json' not in names:
                result['stage'] = 'original identity absent'
            else:
                ident, result['identity'] = previous.document(z,'curve_identity.json')
                base, contract = ident['inputs'], ident['contract']
                check(contract == archive.signature(base) == idx['contract'] == plan['curve_contract']
                      and (base['body'],base['h_mm'],base['degree']) == ('H020',.2,90)
                      and base['old_reference'] == idx['natural_reference'] == plan['natural_reference']
                      and base['midpoint_transform'] == idx['midpoint_transform'] == plan['midpoint_transform']
                      and all(base['original_fields'][str(i)] == idx['controls'][str(i)]['original_x'] for i in (0,24)),
                      'Different two-row physical frame or source identity')
                result['source_bank'] = {}
                for tag, total in [('G3',328),('G5',556)]:
                    expected = idx['sources'][tag]
                    bank, ref = archive.arrays(z,'curve_sources/'+tag+'.npz',expected['sha256'])
                    with bank:
                        check(ref['bytes']==expected['bytes'] and int(bank['done'])==total and
                              bank['added_work'].shape==(2,60) and bank['missing_old_g'].shape==(2,2985) and
                              str(bank['contract'])==expected['contract'], 'Different original source rows')
                    result['source_bank'][tag] = dict(ref, done=total, contract=expected['contract'])
                member='fields/i00/previous_source_search.json'
                if member in names:
                    start, result['restored_start_member'] = previous.document(z,member)
                    check(start['iteration']==80 and start['source_x']==field['x'] and start['source_g']==field['g'],
                          'Different previous full-amplitude iterate')
                member='fields/i00/correction/progress.json'
                if member in names:
                    progress, result['progress_member'] = previous.document(z,member)
                    current = progress['field']
                    own = archive.signature([contract,0,base['original_fields']['0']])
                    bank, ref = archive.arrays(z,'fields/i00/'+current['member'],current['sha256'])
                    with bank:
                        check(progress['contract']==str(bank['contract'])==own and int(bank['iteration'])==current['iteration']
                              and current['iteration']>=80 and bank['x'].shape==bank['g'].shape==(3045,)
                              and archive.digest(bank['x'])==current['x_sha256']
                              and archive.digest(bank['g'])==current['g_sha256'], 'Different saved full endpoint')
                    result.update(current=current, current_member=ref, source=progress['source'], stage='saved original field')
                    rows={}
                    for tag,total in [('G3',328),('G5',556)]:
                        rule=next(r for r in base['source_rules'] if r['order']==int(tag[1]))
                        name='fields/i00/sources/%s-%d-%s.npz' % (tag,rule['nt'],current['x_sha256'])
                        rows[tag]=dict(available=name in names,member=name,total=total)
                        if name in names:
                            bank, sr=archive.arrays(z,name)
                            with bank:
                                g=bank['gradient']
                                check(g.shape==(3045,) and np.isfinite(g).all() and 0<=int(bank['done'])<=total,
                                      'Different source at the saved endpoint')
                                rows[tag].update(sr, done=int(bank['done']), gradient_sha256=archive.digest(g),
                                                 contract=str(bank['contract']))
                    result['current_sources']=rows
                    name='fields/i00/material_midpoint_responses.json'
                    if name in names:
                        raw, ref=archive.raw(z,name)
                        detail=json.loads(raw)
                        check(detail['contract']==own and detail['actual_field']==current and
                              (detail['h_mm'],detail['degree'],detail['physical_coefficients'],detail['measured_fixed_directions'])
                              ==(.2,90,3045,3037) and detail['original_2985_parent']['x_sha256']==base['original_fields']['0'],
                              'Different response or original field')
                        if detail['source_stationarity']:
                            for tag,total in [('G3',328),('G5',556)]:
                                obs=detail['measured_sources'][tag]
                                owner=obs['current_force_provenance']
                                check(obs['qualified'] and rows[tag]['done']==owner['coverage']['blocks']==total
                                      and rows[tag]['contract']==owner['coverage']['contract']
                                      and rows[tag]['sha256']==owner['sha256']
                                      and rows[tag]['gradient_sha256']==owner['gradient_sha256'],
                                      'Different qualified full-amplitude source')
                            result.update(stationary=True,stage='actual full amplitude stationary on both sources')
                        archive.store(args.out/'actual_i00_material_response.json',raw)
                        result['response']=ref
                name='H020_90_actual_fixed_curve_material_comparison.json'
                if name in names:
                    summary, result['summary_member']=previous.document(z,name)
                    check(summary['original_full_curve_contract']==contract and summary['new_controls']==[0]
                          and summary['action_limit']==24 and summary['results']['24']==result['original_zero'],
                          'Different resumed control or zero endpoint')
                    result['actual_results']=summary['results']
    archive.curve.save_summary(args.out/'actual_i00_source_and_field.json',result)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('request','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    args=cli.parse_args()
    args.base=archive.original.BASE
    p=archive.original.registered([str(args.request),args.request_sha])
    check(archive.curve.radial.sha(Path(previous.__file__))==p['original_reader'], 'Different original reader')
    failed=[]
    for label,method in [('H010_60_i03',third),('H020_90_i00',full)]:
        a=copy(args)
        a.out=args.out/label
        a.grid_dir=args.grid_dir/label
        a.out.mkdir(parents=True,exist_ok=True)
        a.grid_dir.mkdir(parents=True,exist_ok=True)
        try:
            method(a,p[label])
        except Exception as exc:
            import traceback
            failed.append(label)
            archive.curve.save_summary(a.out/'read_error.json',dict(error=str(exc),trace=traceback.format_exc()[-4000:]))
    if failed:
        raise RuntimeError('Incomplete original archive read: '+', '.join(failed))


if __name__=='__main__':
    main()
