"""Recover the affine 60-degree M11 fold and the separate K81 saddle archive in sequence."""
import argparse
import hashlib
import json
import traceback
from copy import copy
from pathlib import Path
from unittest.mock import patch

import read_K81_and_affine60_actual_M11_fold_source_sections_4f20805d as fold
import read_a30_K81_M11_actual_connected_pair_and_material_cursors_4f20805d as roots

archive, signed, require = roots.archive, roots.previous, roots.require
ENERGIES = ('energy_J','membrane_J','bending_J')


def pair_at_wall(well, saddle, parent, before):
    branch = well['branches']['minimum']
    root = branch['accepted_root']
    require(well['shared_middle']['G5_state'] == branch['common_M11_middle'] == root['from_same_M11_middle'] == parent
            and branch['status'] == 'measured_connected_root' and root['radial_sign'] == 1
            and root['fixed_section'] == 5620, 'Different registered minimum or interior')
    connected = {parent:well['shared_middle']['measurement']['C_mm']}
    observed = {}
    for step in branch['steps']:
        if step['status'] != 'measured' or not step.get('continuation_accepted'):
            continue
        by_rule = step['measurement']['by_rule']
        predecessor = step['parent_state']
        state = step['G5_state']
        require(predecessor in connected and connected[predecessor] == step['parent_C_mm']
                and step['G3_solver_parent']['state_sha256'] == predecessor
                and step['G5_solver_parent']['state_sha256'] == by_rule['G3']['state_sha256']
                and state == by_rule['G5']['state_sha256'] and step['oriented_increment'] > 0
                and step['correction_ratio'] <= 1, 'Different minimum continuation')
        connected[state] = step['actual_C_mm']
        observed[state] = step['measurement']
    m = root['measurement']
    require(observed[root['source_state']] == m and connected[root['source_state']] == m['C_mm']
            and m['C_mm'] > saddle['C_mm'], 'The two measured endpoints are not ordered')
    result = dict(common_M11_middle=parent,h_mm=well['h_mm'],minimum_state=root['source_state'],
                  saddle_state=saddle['G5_state'],minimum_C_mm=m['C_mm'],saddle_C_mm=saddle['C_mm'],
                  minimum_accuracy=root['accuracy'],saddle_accuracy=saddle['accuracy'],by_rule={})
    for tag, count in (('G3',328),('G5',556)):
        w, s = m['by_rule'][tag], saddle['by_rule'][tag]
        require(w['fixed_section_dimensions'] == 5620 and w['h_mm'] == well['h_mm'] and
                w['source_blocks'] == count and w['fixed_section_positive'] and s['fixed_section_positive']
                and s['k_N_per_mm'] < 0 < w['k_N_per_mm'], 'Different measured endpoint stiffness')
        ow, os = w['source_observables'], s['source_observables']
        delta = {key:os[key]-ow[key] for key in ENERGIES}
        old = before['by_rule'][tag]
        fraction = abs(delta['energy_J']-old['delta_U_J'])/abs(delta['energy_J']) if delta['energy_J'] else None
        family = old['normalized']['whole_family']['reference_J']
        compare = {}
        for role, now, old_role in (('minimum',w,'well'),('saddle',s,'saddle')):
            compare[role] = {}
            for key in ('C_mm','k_N_per_mm',*ENERGIES,'mid_abs','exterior_abs','interior_abs'):
                value = now[key] if key in ('C_mm','k_N_per_mm') else now['source_observables'][key]
                prior = (before[old_role+'_C_mm'] if key=='C_mm' else old[old_role+'_k_N_per_mm']
                         if key=='k_N_per_mm' else old[old_role][key])
                change = abs(value-prior)/abs(value) if value else None
                compare[role][key] = dict(M9=prior,M11=value,absolute_difference=abs(value-prior),
                                          relative_to_M11=change,passes_2pct=change<=.02 if change is not None else None)
        result['by_rule'][tag] = dict(M11_saddle_minus_minimum=delta,M9_net_barrier_J=old['delta_U_J'],
            relative_to_M11=fraction,passes_2pct=fraction<=.02 if fraction is not None else None,
            reference_whole_family_bending_J=family,R=delta['energy_J']/family,
            envelope_dR_dlnh=-2*delta['membrane_J']/family,endpoint_responses=compare)
    return result


def read_saddle(a, p):
    entry, request = p['producer_entry'], p['producer_request']
    archive.original(signed.BASE/entry[0],entry[1])
    role = signed.read_registered(request)
    job = signed.read_registered(p['producer_job'])
    require(job['name']==p['case'] and job['script']==Path(entry[0]).name and
            request[0] in job['args'] and request[1] in job['args'] and role['role']=='saddle',
            'Different saddle execution')
    ancestor = signed.read_registered(role['parent_archive'])
    middle = signed.read_registered(role['actual_readback'])
    well = signed.read_registered(p['registered_minimum'])
    require(well['contract']==middle['contract'] and well['h_mm']==ancestor['h_mm']==.00365 and
            (well['K'],well['M'],well['angle_deg'],well['physical'],well['fixed_C_S'])==(81,11,30,5628,5620)
            and well['shared_middle']['G5_state']==role['middle']==middle['interior'][-1]['G5_state'] and
            well['original_M9_middle']==middle['original_M9_middle'] and
            well['shared_middle']['measurement']['measured_reaction_sign']==-1,
            'Different original well and saddle calculation')
    # Per-role sources use their own ZIP and keep the physical contract and state parent of the original two-branch execution.
    selected = dict(ancestor,**{key:p[key] for key in
                    ('run_id','job_id','source_commit','archive_id','archive_name','archive_bytes','archive_sha256')})
    original = roots.collector()
    def collect(z, phys_reg, original_job, physics, work, pair):
        names = set(z.namelist())
        if 'execution.json' not in names:
            return dict(status='role_execution_missing',contract=middle['contract'],archive_sha256=p['archive_sha256'],
                        original_stops={m:json.loads(z.read(m)) for m in ('incomplete.json','physical_stop.json') if m in names},
                        members=len(names),accepted_pair=None)
        execution = json.loads(z.read('execution.json'))
        require(execution==dict(request_sha256=request[1],physical_contract=middle['contract'],
                original_request=ancestor['producer_request'],role='saddle',original_readback=role['actual_readback']),
                'Different measured saddle numerical execution')
        result = original(z,phys_reg,original_job,physics,work,pair)
        result['role_execution'] = execution
        result['registered_minimum'] = p['registered_minimum']
        if result.get('interior'):
            require(result['interior'][-1]['G5_state']==role['middle'] and
                    result['interior'][-1]['force_sign']==-1,'Different saddle predecessor')
        side = result.get('branches',{}).get('saddle',{})
        result['two_measured_endpoints'] = None
        if side.get('root'):
            require(side['common_middle']==role['middle'],'Different measured saddle parent')
            result['two_measured_endpoints'] = pair_at_wall(well,side['root'],role['middle'],pair)
        return result
    with patch.object(roots,'collector',lambda:collect):
        return roots.run(a,selected)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=signed.read_registered([a.registration,a.sha256])
    a.out.mkdir(parents=True,exist_ok=True)
    result={}
    for label,fn,owner in (('a60',fold.run,fold),('a30',read_saddle,roots)):
        args=copy(a)
        args.out=a.out/label
        args.grid_dir=a.grid_dir/label
        source=p[label]
        archive.original(Path(owner.__file__),p['readers'][label])
        try:
            output=fn(args,source)
            result[label]=dict(archive_id=source['archive_id'],success=True,
                               status=output.get('status'),files=sorted(f.relative_to(args.out).as_posix()
                               for f in args.out.rglob('*.json')))
        except Exception as error:
            args.out.mkdir(parents=True,exist_ok=True)
            result[label]=dict(archive_id=source['archive_id'],success=False,error=repr(error),
                               traceback=traceback.format_exc())
        archive.save(a.out/'original_fold_and_wall_archives.json',result)
    require(all(row['success'] for row in result.values()),'See the retained original archive reports')


if __name__=='__main__':
    main()
