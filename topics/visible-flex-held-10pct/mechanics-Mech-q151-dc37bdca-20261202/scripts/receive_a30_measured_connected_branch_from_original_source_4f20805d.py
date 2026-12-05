"""Recover one 30-degree measured branch from the original fixed-wall numerical archive."""
import argparse
import json
import tempfile
from pathlib import Path
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as source
from receive_a60_measured_minimum_from_original_affine_sections_4f20805d import cursors


def registered(spec):
    return source.original(source.BASE / spec[0], spec[1])


def measured_state(z, row, order, target, parent, registration, contract):
    meta = source.read_state(z, row, order, target, registration)
    index_path = Path(row['state']).parent / 'blocks/full_section/index.json'
    index_raw = z.read(str(index_path))
    index = json.loads(index_raw)
    coverage = meta['source_block_coverage']['full_section']
    source.require(meta['parent'] == parent and meta['profile_contract'] == contract
                   and meta['K'] == 81 and meta['M'] == 9 and meta['status'] == 'solved'
                   and meta['latest_observation']['x_sha256'] == row['x_sha256']
                   and source.digest(index_raw) == coverage['index_sha256']
                   and index['phase'] == 'full_section' and index['contract_sha256'] == coverage['contract_sha256']
                   and index['completed'] == index['total'] == row['source_blocks'] == coverage['completed_blocks'],
                   'Changed original fixed section or numerical parent')
    return dict(state=row['state'], state_sha256=row['state_sha256'], x_sha256=row['x_sha256'],
                H_index=str(index_path), H_index_sha256=coverage['index_sha256'],
                source_contract=coverage['contract_sha256'], source_blocks=row['source_blocks'])


def collect(z, p, req, bracket):
    source.require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate archive member')
    expected = source.digest(json.dumps([p['producer_request'][1],p['producer_entry'][1],
                                        req['role'], req['bracket_receipt']],sort_keys=True).encode())
    ident = json.loads(z.read('identity.json'))
    source.require(ident['request_sha256'] == p['producer_request'][1] and ident['contract'] == expected,
                   'Different connected root producer')
    role = req['role']
    direction = -1 if role == 'saddle' else 1
    lower, mid, upper = bracket['sections']
    flank = lower if role == 'saddle' else upper
    source.require([s['label'] for s in (lower,mid,upper)] == ['adaptive','middle','upper']
                   and [s['force_sign'] for s in (lower,mid,upper)] == [1,-1,1]
                   and (bracket['angle_deg'],bracket['K'],bracket['M'],bracket['native_grid']) == (30,81,9,[48,128])
                   and (bracket['physical_coordinates'],bracket['fixed_section_coordinates']) == (4656,4648)
                   and bracket['h_mm'] == p['h_mm'] == .00365, 'Different original wall and finite material coordinates')
    m = mid['by_rule']['G5']
    report = dict(role=role, h_mm=p['h_mm'], degree=30, run_id=p['run_id'], job_id=p['job_id'],
                  archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],archive_bytes=p['archive_bytes'],
                  original_wall_receipt=req['bracket_receipt'], material_scope=bracket['material_scope'],
                  physical_dimension=4656, fixed_section_dimension=4648, control_contract=expected,
                  common_middle_C_mm=mid['C_mm'], common_middle_x=m['field'],common_middle_state=m['state_sha256'],
                  source_status='source_report_absent', measured_steps=[], qualified_root=None, paired_barrier=None)
    members = set(z.namelist())
    for name in ('incomplete.json','physical_stop.json'):
        if name in members:
            raw=z.read(name)
            report.setdefault('stop',{})[name]=dict(bytes=len(raw),sha256=source.digest(raw),record=json.loads(raw))
    if 'connected_root.json' not in members:
        report['original_cursors']=cursors(z)
        return report
    original = z.read('connected_root.json')
    root = json.loads(original)
    seed = json.loads(z.read('connected_seed.json'))
    reg = json.loads(z.read('material_registration.json'))
    oldreg = json.loads(registered(req['original_material_registration']))
    source.require(root['role'] == role and root['contract'] == expected and root['h_mm'] == p['h_mm']
                   and root['starting_x'] == seed['same_middle_field_for_both_branches'] == m['field']
                   and root['starting_C_mm'] == mid['C_mm'] and root['trial_endpoint_C_mm'] == flank['C_mm']
                   and seed['prior_h_C']['G5']['state_sha256'] == m['state_sha256']
                   and seed['source'] == bracket['source'] and seed['distant_flank_role'] == flank['label']
                   and seed['distant_flank_used_as_field_parent'] is False
                   and reg['natural_h_mm'] == .05 and reg['retained'] == 4632 and len(reg['added_physical_labels']) == 24
                   and reg['reference_sha256'] == oldreg['reference_sha256']
                   and reg['direct_K81_reference'] == oldreg['direct_K81_reference'],
                   'Different material frame or initial point')
    states = {m['state_sha256']:(m['field'],mid['C_mm'])}
    report.update(source_status=root['status'], result_member_sha256=source.digest(original),
                  result_member_bytes=len(original), bracket_mm=root['same_branch_opposite_sign_bracket_mm'])
    for i, step in enumerate(root['measured_neighbor_steps'],1):
        accepted = bool(step.get('continuation_accepted'))
        row = dict(index=i,status=step['status'],accepted=accepted)
        if 'measurement' in step:
            link = step['local_continuation']
            p3,p5 = link['literal_G3_parent'],link['literal_G5_parent']
            ob = step['measurement']
            g3,g5 = (ob['by_rule'][tag] for tag in ('G3','G5'))
            c=ob['C_mm']
            source.require(states[p3['state_sha256']] == (p3['x_sha256'],p3['C_mm']) ==
                           (link['parent_x'],link['parent_C_mm']) and link['parent_checkpoint']==p3['state_sha256']
                           and (p5['state_sha256'],p5['x_sha256'],p5['C_mm'])==(g3['state_sha256'],g3['x_sha256'],c)
                           and link['source_path']=='section-'+str(i).zfill(3), 'Different branch edge')
            stages={tag:measured_state(z,r,o,c,prev,p,expected) for tag,r,o,prev in
                    [('G3',g3,3,p3),('G5',g5,5,p5)]}
            row.update(C_mm=c,prior=p3['state_sha256'],by_rule=stages,force_interval_N=ob['measured_force_interval_N'],
                       slope_interval=ob['measured_slope_interval_N_per_mm'],orientation=link['oriented_actual_increment'],
                       correction_ratio=link['correction_to_predictor_ratio'])
            if accepted:
                source.require(row['orientation']>0 and row['correction_ratio']<=1,'Different accepted continuation')
                states[g5['state_sha256']]=(g5['x_sha256'],c)
        report['measured_steps'].append(row)
    qr=root['qualified_root']
    if qr is None:
        report['original_cursors']=cursors(z)
        return report
    ob=qr['measurement']
    g5=ob['by_rule']['G5']
    source.require(root['status']=='solved_on_traced_finite_material_branch' and qr['candidate_class']==role
                   and qr['fixed_section_positive'] and qr['radial_inertia_sign']==direction
                   and ob['measured_slope_sign']==direction and len(root['same_branch_opposite_sign_bracket_mm'])==2
                   and all(r['fixed_section_positive'] and r['k_N_per_mm']*direction>0 for r in ob['by_rule'].values())
                   and qr['actual_G5_checkpoint']==g5['state_sha256']
                   and states[g5['state_sha256']]==(g5['x_sha256'],ob['C_mm']), 'Different qualified measured root')
    report['qualified_root']=dict(C_mm=ob['C_mm'],by_rule=ob['by_rule'],resolution=qr['resolution'],
        measured_force_interval_N=ob['measured_force_interval_N'],k_interval_N_per_mm=ob['measured_slope_interval_N_per_mm'],
        state=qr['actual_G5_member'],state_sha256=qr['actual_G5_checkpoint'])
    return report


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    a=parser.parse_args()
    p=json.loads(registered([a.registration,a.sha256]))
    registered(p['producer_entry'])
    for spec in p['archive_operators']:
        registered(spec)
    job=json.loads(registered(p['producer_job']))
    req=json.loads(registered(p['producer_request']))
    source.require(job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name
                   and p['producer_request'][1] in job['args'] and req['role']==p['role'], 'Different original source request')
    bracket=json.loads(registered(req['bracket_receipt']))
    a.out.mkdir(exist_ok=True,parents=True); a.grid_dir.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        path=Path(temp)/'numerical.zip'
        source.archive_download(p,path)
        with ZipFile(path) as z:
            result=collect(z,p,req,bracket)
    source.save(a.out/('actual_30deg_connected_'+p['role']+'.json'),result)
    print(json.dumps(dict(status=result['source_status'],branch=p['role'],archive=p['archive_sha256'],
                         measured_steps=len(result['measured_steps']),qualified_root=result['qualified_root']),
                     allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
