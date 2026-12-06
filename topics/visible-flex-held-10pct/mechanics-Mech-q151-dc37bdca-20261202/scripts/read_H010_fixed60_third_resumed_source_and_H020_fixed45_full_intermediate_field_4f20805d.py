"""Read the H.1 third-control continuation and the H.2 intermediate full endpoint from their own archives."""
import argparse
from copy import copy
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as search
import read_H020_fixed60_actual_full_endpoint_at_3009_material_coordinates_4f20805d as middle

archive, check = middle.archive, middle.check
document = middle.document


def measured_sources(z, field, counts):
    rows = {}
    for tag, total in (('G3',328),('G5',556)):
        name = 'fields/i03/sources/' + tag + '-128-' + field + '.npz'
        if name not in z.namelist():
            rows[tag] = dict(available=False, total=total)
            continue
        buf, ref = archive.raw(z, name)
        with ZipFile(BytesIO(buf)) as parts:
            check(archive.checksum(parts.read('contract.npy')) == counts[tag]['contract_payload_sha256']
                  if name == counts[tag]['member'] else True, 'Different resumed partial source identity')
        with np.load(BytesIO(buf),allow_pickle=False) as bank:
            done = int(bank['done'])
            check(0 <= done <= total and bank['gradient'].shape == (3045,) and np.isfinite(bank['gradient']).all(),
                  'Different material source at the saved field')
            rows[tag] = dict(available=True, member=ref, done=done, total=total,
                             gradient=archive.digest(bank['gradient']), contract=str(bank['contract']))
    return rows


def third(a, p):
    physical = archive.original.registered(p['physical_plan'])
    previous = archive.original.registered(physical['receipt'])
    saved = previous['latest_partial_source']
    own = saved['field']
    check(archive.curve.radial.sha(a.base/p['worker'][0]) == p['worker'][1] and
          previous['archive'] == physical['archive'] and saved['control'] == 3 and own['iteration'] == 81
          and own['source'] == 'G3' and not saved['stationary_on_both_sources'], 'Different original third control')
    expected = dict(source=previous['archive'],control=3,previous_iteration=81,previous_x=own['x_sha256'],
                    completed_G3=328,completed_G5=468,remaining_G5=88)
    out = dict(archive=p['archive'],worker=p['worker'],physical_plan=p['physical_plan'],
               previous_field=own,previous_source_counts=saved['source_counts'], new_source_integrations=0,new_equilibria=0)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp)/'third_control.zip'
        archive.original.archived.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            check(len(z.namelist())==len(set(z.namelist())), 'Duplicate original member')
            for name in z.namelist():
                if '/' not in name and 'fail' in name.lower() and name.endswith('.json') and z.getinfo(name).file_size < 50000:
                    out.setdefault('original_stops',{})[name]=document(z,name)[0]
            marker = 'third_control_original_source_resume.json'
            if marker not in z.namelist():
                out.update(stage='original source restoration did not record its completion',stationary=False)
                return out
            received, out['restoration_member'] = document(z, marker)
            check(received==expected,'Different actual original G3 and G5 cursor')
            ident, out['identity_member'] = document(z, 'curve_identity.json')
            sig = ident['inputs']
            check(ident['contract']==archive.signature(sig) and (sig['body'],sig['h_mm'],sig['degree'])==('H010',.1,60)
                  and sig['fine_fixed_directions']==3037, 'Different fixed-amplitude curve')
            contract = archive.signature([ident['contract'],3,sig['original_fields']['3']])
            prefix='fields/i03/'
            ptr, out['progress_member'] = document(z, prefix+'correction/progress.json')
            f=ptr['field']
            check(ptr['contract']==contract and f['iteration']>=81,'Different current material field')
            data,out['current_member']=archive.arrays(z,prefix+f['member'],f['sha256'])
            with data:
                check(data['x'].shape==data['g'].shape==(3045,) and np.isfinite(data['x']).all() and
                      np.isfinite(data['g']).all() and str(data['contract'])==contract and int(data['iteration'])==f['iteration']
                      and archive.digest(data['x'])==f['x_sha256'] and archive.digest(data['g'])==f['g_sha256'],
                      'Different current displacement or material force')
            initial_sources=measured_sources(z,own['x_sha256'],saved['source_counts'])
            check(initial_sources['G3']['done']==328 and initial_sources['G3']['gradient']==own['g_sha256']
                  and initial_sources['G5']['done']>=468, 'Different source continuation at original field')
            latest=initial_sources if own['x_sha256']==f['x_sha256'] else measured_sources(z,f['x_sha256'],saved['source_counts'])
            out.update(stage='saved actual correction',contract=contract,curve_contract=ident['contract'],
                       current=f,current_source=ptr['source'],original_field=sig['original_fields']['3'],
                       initial_source_continuation=initial_sources,latest_sources=latest,stationary=False)
            summary='H010_60_actual_fixed_curve_material_comparison.json'
            if summary in z.namelist():
                doc,out['curve_summary_member']=document(z,summary)
                check(doc['new_controls']==[3] and doc['original_full_curve_contract']==ident['contract']
                      and doc['action_limit']==24,'Different continuation scope')
                out['actual_control_summary']=doc['results'].get('3')
            name=prefix+'material_midpoint_responses.json'
            if name in z.namelist():
                buf,ref=archive.raw(z,name)
                doc=json.loads(buf)
                check(doc['contract']==contract and (doc['h_mm'],doc['degree'],doc['physical_coefficients'],
                      doc['measured_fixed_directions'])==(.1,60,3045,3037),'Different actual third-control response')
                if doc['source_stationarity']:
                    check(doc['actual_field']==f and doc['original_2985_parent']['x_sha256']==out['original_field'],
                          'Different original or stationary field')
                    for tag in ('G3','G5'):
                        obs=doc['measured_sources'][tag]
                        owner=obs['current_force_provenance']
                        row=latest[tag]
                        check(obs['qualified'] and row['done']==row['total']==owner['coverage']['blocks']
                              and row['member']['member']==prefix+owner['member'] and row['member']['sha256']==owner['sha256']
                              and row['contract']==owner['coverage']['contract'] and row['gradient']==owner['gradient_sha256'],
                              'Different complete material force at actual field')
                    out.update(stationary=True,stage='actual third control stationary on both measured sources')
                archive.store(a.out/'actual_i03_material_response.json',buf)
                out['response']=ref
    return out


def full(a, case):
    edits = [
        ('p = archive.original.registered([str(a.request), a.request_sha])', 'p = case_parameters'),
        ('(.2, 60, 0)', '(.2, 45, 0)'),
        ('original_H020_a60_middle.zip','original_H020_a45_middle.zip'),
        ('H020_fixed60_full_intermediate_material_response.json','H020_fixed45_full_intermediate_material_response.json'),
        ('degree=60, h_mm=.2', 'degree=45, h_mm=.2'),
        ('target=dict(degree=60, target_mm=', 'target=dict(degree=45, target_mm='),
        ('H020_fixed60_actual_3009_field_and_comparisons.json','H020_fixed45_actual_3009_field_and_comparisons.json')]
    search.translate(middle.main,edits,case_parameters=case)(a)


def main(a):
    a.base=archive.original.BASE
    p=archive.original.registered([str(a.request),a.request_sha])
    check(archive.curve.radial.sha(Path(middle.__file__))==p['middle_reader'],'Different intermediate source reader')
    for key,read in [('H010_60_i03',third),('H020_45_i00',full)]:
        b=copy(a)
        b.out=a.out/key
        b.grid_dir=a.grid_dir/key
        b.out.mkdir(parents=True,exist_ok=True)
        b.grid_dir.mkdir(parents=True,exist_ok=True)
        try:
            result=read(b,p[key])
            if key=='H010_60_i03':
                archive.curve.save_summary(b.out/'actual_i03_source_and_field.json',result)
        except Exception as exc:
            import traceback
            archive.curve.save_summary(b.out/'read_error.json',dict(error=str(exc),trace=traceback.format_exc()[-3500:]))
    if any((a.out/key/'read_error.json').is_file() for key in ('H010_60_i03','H020_45_i00')):
        raise RuntimeError('Original measurement receipt incomplete')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    main(cli.parse_args())
