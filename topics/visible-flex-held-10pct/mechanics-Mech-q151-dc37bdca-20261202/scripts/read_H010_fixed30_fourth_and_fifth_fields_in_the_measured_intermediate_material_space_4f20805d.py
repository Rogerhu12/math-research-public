"""Read both saved H010/30-degree intermediate material fields from their signed archive."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

check = archive.require


def document(z, member):
    body, reference = archive.raw(z, member)
    return json.loads(body), reference


def collect(a, case, z):
    i = case['index']
    key = str(i)
    prefix = 'fields/i%02d/' % i
    physical = archive.original.registered(case['physical_plan'])
    fine = archive.curve.inputs.document(a, case['accepted_fine'])
    job = case['physical_job']
    check(archive.curve.radial.sha(a.base / case['worker'][0]) == case['worker'][1] and
          job['script'] == Path(case['worker'][0]).name and case['physical_plan'][1] in job['args'] and
          case['archive']['archive_name'].endswith('-1-' + job['name']) and physical['controls'] == [4,5] and
          fine['degree'] == 30 and fine['h_mm'] == .1 and fine['source_stationarity'] and
          fine['actual_field'] == physical['fine_fields'][key] and fine['actual_field']['iteration'] == {4:4,5:5}[i] and fine['original_2985_parent']['i'] == i and
          fine['original_2985_parent']['x_sha256'] == case['original_x'], 'Different original material calculation')
    names = set(z.namelist())
    check(len(names) == len(z.namelist()), 'Duplicate archive member')
    result = dict(index=i, degree=30, h_mm=.1, archive=case['archive'], physical_plan=case['physical_plan'],
                  accepted_fine=case['accepted_fine'], fine_field=fine['actual_field'],
                  target_C_mm=fine['target_C_mm'], original_x=case['original_x'], stationary=False,
                  recorded_stops={n:document(z,n)[0] for n in ('incomplete.json','failure_small.json') if n in names})
    identity_name = 'intermediate_identity.json'
    if identity_name not in names:
        return dict(result, stage='no intermediate identity was saved')
    ident, result['identity_member'] = document(z, identity_name)
    result['identity'] = ident
    c = ident['controls'][key]
    check(ident['request'] == case['physical_plan'][1] and (ident['degree'], ident['h_mm']) == (30,.1) and
          ident['dimensions'] == [2985,3009,3045] and ident['fixed_C_S'] == 3001 and
          ident['natural_H0'] == case['natural_H0'] and set(ident['controls']) == {'4','5'} and
          c['legacy_x'] == case['original_x'] and c['fine_x'] == fine['actual_field']['x_sha256'] and
          c['target'] == dict(degree=30,target_mm=fine['target_C_mm']), 'Different fixed section')
    contract = archive.signature([ident,i])
    if prefix+'original_embedded_state.json' not in names:
        return dict(result,stage='identity saved before the original embedded state')
    original, result['original_member'] = document(z,prefix+'original_embedded_state.json')
    result['original_sources'] = original['source']
    result['original_observed'] = original['observed']
    check(original['contract'] == contract, 'Different embedded contract')
    for tag,count in (('G3',328),('G5',556)):
        v = original['source'][tag]
        owner = v['measured_original_source']
        check(owner['original_field'] == v['original_published_field'] == case['original_x'] and
              owner['completed_blocks'] == count and owner['gradient_3045_sha256'] == case['original_full_gradients'][tag] and
              v['embedded_3009_x'] == c['embedded_x'] and c['gradient'][tag] == v['retained_3009_gradient_sha256'],
              'Different zero-extended original field or full source')
    summary_name = 'H010_fixed30_fourth_and_fifth_intermediate_material_responses.json'
    summary = {}
    if summary_name in names:
        summary, result['summary_member'] = document(z,summary_name)
        check(set(summary).issubset({'4','5'}), 'Different measured response table')
        if key in summary:
            result['summary'] = summary[key]
    progress = prefix+'correction/progress.json'
    if progress not in names:
        return dict(result,stage='initial source read before a correction pointer was saved')
    ptr, result['progress_member'] = document(z,progress)
    f = ptr['field']
    check(ptr['contract'] == contract, 'Different current field contract')
    b, result['field_member'] = archive.arrays(z,prefix+f['member'],f['sha256'])
    with b:
        check(b['x'].shape == b['g'].shape == (3009,) and np.isfinite(b['x']).all() and np.isfinite(b['g']).all()
              and archive.digest(b['x']) == f['x_sha256'] and archive.digest(b['g']) == f['g_sha256']
              and int(b['iteration']) == f['iteration'] and str(b['contract']) == contract,'Different actual current field')
    result.update(stage='saved current intermediate field',current=f,source=ptr['source'],
                  last_accepted=ptr.get('history',[])[-2:],source_cursors={})
    for tag,count in (('G3',328),('G5',556)):
        rule=original['source'][tag]['measured_original_source']['source_rule']
        member=prefix+'sources/%s-%d-%s.npz' % (tag,rule['nt'],f['x_sha256'])
        if member not in names:
            result['source_cursors'][tag]=dict(available=False,total=count)
            continue
        b,ref=archive.arrays(z,member)
        with b:
            done=int(b['done'])
            check(0<=done<=count and b['gradient'].shape==(3009,) and np.isfinite(b['gradient']).all(),
                  'Different source cursor at saved intermediate field')
            result['source_cursors'][tag]=dict(available=True,member=ref,done=done,total=count,
                        contract=str(b['contract']),gradient_sha256=archive.digest(b['gradient']))
    response_name=prefix+'material_midpoint_responses.json'
    if response_name not in names:
        check(key not in summary or not summary[key]['stationary'],'Missing recorded stationary field response')
        return result
    v,result['response_member']=document(z,response_name)
    check(v['contract']==contract and v['physical_coefficients']==3009 and v['measured_fixed_directions']==3001 and
          v['target_C_mm']==fine['target_C_mm'] and v['degree']==30 and v['h_mm']==.1,'Different intermediate response')
    result.update(measured_sources=v['measured_sources'],response_field=v['actual_field'])
    if not v['source_stationarity']:
        return result
    check(v['actual_field']==f and (key not in summary or (summary[key]['stationary'] and
          summary[key]['current']==f and summary[key]['actual_field']==f)), 'Different stationary field pointer')
    for tag,count in (('G3',328),('G5',556)):
        obs=v['measured_sources'][tag]; owner=obs['current_force_provenance']; cur=result['source_cursors'][tag]
        check(obs['qualified'] and obs['projected_inf']<=2e-5,'Unqualified final field')
        if 'member' in owner:
            check(cur['available'] and cur['done']==count and cur['member']['sha256']==owner['sha256'] and
                  cur['contract']==owner['coverage']['contract'] and cur['gradient_sha256']==owner['gradient_sha256'] and
                  prefix+owner['member']==cur['member']['member'],'Different final field source')
        else:
            check(f['x_sha256']==c['embedded_x'],'Different reused embedded field')
    result.update(stationary=True,stage='stationary intermediate field',G3_to_G5=v['between_two_integrations'])
    if key in summary:
        rec=summary[key]
        check(rec['G3_to_G5']==result['G3_to_G5'],'Different integration comparison')
        for tag in ('G3','G5'):
            for quantity, pair in rec['actual_3009_to_actual_3045'][tag].items():
                check(pair['first']==v['measured_sources'][tag][quantity] and pair['second']==fine['measured_sources'][tag][quantity],
                      'Different intermediate or accepted fine comparison')
        for name in ('original_2985_to_3009','actual_3009_to_actual_3045'):
            result[name]=rec[name]
    return result


def main(a):
    a.base=archive.original.BASE
    p=archive.original.registered([str(a.request),a.request_sha])
    check(set(p['accepted_fine']) == {'4','5'}, 'Different original H010/30 controls')
    physical = archive.original.registered(p['physical_plan'])
    request = archive.original.registered(physical['fine_request'])
    check(physical['controls'] == [4,5] and request['priority'] == [4,5] and
          request['source_plan'] == physical['curve_plan'] and set(request['controls']) == {'4','5'},
          'Different original physical selection')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp)/'original.zip'
        archive.original.archived.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            for i in physical['controls']:
                key = str(i)
                field = request['controls'][key]
                fine = p['accepted_fine'][key]
                check(fine['sha256'] == physical['fine_responses'][key], 'Different accepted 3045 field')
                case = dict(p,index=i,accepted_fine=fine,original_x=field['x'],
                            original_full_gradients={tag:field[tag] for tag in ('G3','G5')},natural_H0=request['H0_reference'])
                result = collect(a,case,z)
                archive.curve.save_summary(a.out/('H010_fixed30_i%02d_actual_3009_and_3045.json'%i),result)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('out','grid-dir','request'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    main(cli.parse_args())
