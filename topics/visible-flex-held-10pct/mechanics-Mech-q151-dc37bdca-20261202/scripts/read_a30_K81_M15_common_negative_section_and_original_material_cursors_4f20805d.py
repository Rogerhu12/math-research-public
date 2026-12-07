"""Receive the two measured sources of a 30-degree M15 common section at h=.00365 mm."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as prior

source, require = prior.original, prior.require
REPORT = 'a30_K81_M15_measured_common_negative_section.json'
DERIVATIVE = 'common_M15_relaxed_amplitude_derivative.npz'
ORDERS = {'G3':328, 'G5':556}
OBS = ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')
STAGE = dict(old_native_columns=6600, added_columns=972, fixed_section_dimension=7564, h_mm=.00365, degree=30)


def raw(array):
    return hashlib.sha256(np.ascontiguousarray(array,dtype='<f8').view(np.uint8)).hexdigest()


def signature(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()


class Members:
    def __init__(self,z):
        self.z = z
        self.names = set(z.namelist())
        self.seen = {}
        require(len(self.names)==len(z.infolist()),'Repeated original material archive member')

    def receipt(self,name,expected=None):
        name = str(name)
        if name not in self.seen:
            h = hashlib.sha256()
            with self.z.open(name) as stream:
                for block in iter(lambda: stream.read(4*1024*1024), b''):
                    h.update(block)
            self.seen[name] = dict(member=name,bytes=self.z.getinfo(name).file_size,sha256=h.hexdigest())
        result = self.seen[name]
        require(expected is None or expected==result['sha256'],'Changed material member '+name)
        return result

    def document(self,name):
        return json.loads(self.z.read(str(name)))


def source_cursors(b,contract):
    states, indices = {}, {}
    for name in sorted(b.names):
        path = Path(name)
        parts = path.parts
        if (len(parts)<4 or parts[0]!='points' or parts[1] not in
                ('same_middle_M15','shifted_middle_M15_1','shifted_middle_M15_2') or parts[2] not in ORDERS):
            continue
        tag = parts[2]
        if (len(parts)==7 and parts[3:5]==('states','blocks') and parts[6]=='index.json'
                and parts[5] in ('full_section','line','directional_derivatives','roundoff_gradient','lowest_mode')):
            q = b.document(name)
            require(q['schema']=='q151-source-fold-blocks-v1' and q['phase']==parts[5]
                    and 0<=q['completed']<=q['total']==ORDERS[tag],'Different material block schedule')
            for group in q['members'].values():
                end = 0
                for part in group:
                    require(part['start']==end<=part['stop'] and part['file']==part['sha256']+'.npz',
                            'Different material shard sequence')
                    b.receipt(path.parent/part['file'],part['sha256'])
                    end = part['stop']
            cursor = dict(b.receipt(name),completed=q['completed'],total=q['total'],contract=q['contract_sha256'])
            timing = str(path.parents[3]/'source_phase_times.json')
            if timing in b.names:
                log = b.document(timing)
                last = [entry for entry in [*log['completed'],log.get('active')] if entry and
                        entry.get('contract_sha256')==q['contract_sha256'] and entry.get('phase')==q['phase']]
                if last:
                    cursor['field_sha256'] = last[-1]['field_sha256']
                    cursor['timing'] = b.receipt(timing)
            indices[name] = cursor
        if parts[3:]==('progress.json',):
            m = b.document(name)
            rel = Path(m['checkpoint_file'])
            require((m['profile_contract'],m['K'],m['M'],m['angle_deg'],m['h_mm'],m['order'])==
                    (contract,81,15,30,.00365,int(tag[1])) and rel.parts==('states',m['checkpoint_sha256']+'.npz'),
                    'Different M15 source progress')
            checkpoint = b.receipt(path.parent/rel,m['checkpoint_sha256'])
            states[name] = dict(b.receipt(name),checkpoint=checkpoint,**{key:m[key] for key in
                ('x_sha256','C_mm','status','parent','order')})
    return states,indices


def read_frame(b,r,old,tmp):
    nat,proof = r['actual_frame'],r['native_border']
    mat,ref = nat['matrix'],proof['natural_reference']
    require((ref['reference_h_mm'],ref['retained'],ref['added'],proof['new_size'],proof['old_fixed_rank'],
             proof['new_fixed_rank'],proof['added_rank'],proof['physical_new_columns']['cartesian_coordinates'])==
            (.05,6600,972,7572,6592,7564,972,972) and ref['old_sha256']==old['native_frame']['matrix']['matrix_sha256']
            and mat['matrix_sha256']==nat['matrix_sha256']==ref['new_sha256']
            and proof['fixed_basis_sha256']==nat['D_sha256'] and proof['lift_sha256']==nat['L_sha256'],
            'Different M13 to M15 native material border')
    key = signature(dict(run=r['contract'],role='native_K81_M15_plus24',h_mm=.05,
                         original=ref['old_sha256'],keep=r['retained_indices'],add=r['added_indices']))
    require(mat['member']==str(Path('reference_matrices')/key/'index.json'),'Different M15 natural operator')
    index = b.receipt(mat['member'],mat['sha256'])
    stored = b.document(mat['member'])['matrices']['direct']
    require(stored['dimension']==mat['dimension']==7572 and stored['matrix_sha256']==ref['new_sha256'],
            'Different stored M15 natural matrix')
    for part in stored['upper_parts']:
        b.receipt(Path(mat['member']).parent/part['file'],part['sha256'])
    coord = Path('reference_matrices')/r['contract']/'K81_M15_physical_coordinates.json'
    require(str(coord)==nat['coordinate_index'],'Different physical coordinate owner')
    ci = b.receipt(coord,nat['coordinate_index_sha256'])
    rec = b.document(coord)
    require(rec['contract']==r['contract'] and rec['natural_sha256']==ref['new_sha256']
            and rec['sha256']==nat['coordinate_npz_sha256'],'Different M15 fixed coordinate index')
    npz = b.receipt(coord.with_suffix('.npz'),rec['sha256'])
    # Unpack the saved matrices to inspect their entries and hashes; build no operators.
    physical = tmp/'saved_coordinates.npz'
    with b.z.open(npz['member']) as src,physical.open('wb') as dst:
        copyfileobj(src,dst,4*1024*1024)
    with np.load(physical,allow_pickle=False) as bank:
        D = bank['D']
        require(D.shape==(7572,7564) and raw(D)==nat['D_sha256'],'Different saved fixed basis')
        del D
        L = bank['L']
        require(L.shape==(7572,2) and raw(L)==nat['L_sha256'],'Different saved amplitude lift')
        lift = raw(L[:,0])
    return dict(matrix=index,matrix_sha256=ref['new_sha256'],upper_parts=len(stored['upper_parts']),
                coordinate_index=ci,coordinates=npz,D_sha256=nat['D_sha256'],L_sha256=nat['L_sha256'],
                one_mm_radial_lift_sha256=lift,reference_h_mm=.05,new_angular_orders=[14,15],added_columns=972)


def read_sections(b,result,r):
    parent = r['original_negative']
    completed = []
    for step in r.get('interior_steps',[]):
        if step['status']!='measured':
            result['last_section_status'] = step['status']
            break
        measured = step['measurement']
        require(step['parent_state']==parent,'Different M15 fixed-section predecessor')
        rows = {}
        for tag,n in ORDERS.items():
            row = measured['by_rule'][tag]
            m = source.read_state(b.z,row,int(tag[1]),measured['C_mm'],STAGE)
            ix = str(Path(row['state']).parent/'blocks/full_section/index.json')
            h,cur = m['source_block_coverage']['full_section'],result['source_cursors'][ix]
            ob = m['latest_observation']
            require((m['profile_contract'],m['K'],m['M'],m['status'],m['reference_seed_h_mm'])==
                    (r['contract'],81,15,'solved',.05) and m['parent']==step[tag+'_solver_parent']
                    and m['parent']['state_sha256']==parent and h['index_sha256']==cur['sha256']
                    and h['contract_sha256']==cur['contract'] and h['completed_blocks']==cur['completed']==cur['total']==n
                    and m['fixed_section_D_sha256']==r['actual_frame']['D_sha256']
                    and m['one_mm_radial_lift_sha256']==result['native_frame']['one_mm_radial_lift_sha256']
                    and ob['force_N']==row['force_N'] and ob['k_N_per_mm']==row['k_N_per_mm']
                    and all(ob[k]==row['source_observables'][k] for k in OBS),'Different completed M15 material section')
            rows[tag] = dict(state=row['state'],state_sha256=row['state_sha256'],x_sha256=row['x_sha256'],
                             parent=m['parent'],index=cur['sha256'],blocks=n,force_N=row['force_N'],
                             relaxed_force_N=row['relaxed_force_N'],k_N_per_mm=row['k_N_per_mm'],
                             fixed_section_positive=row['fixed_section_positive'],section_g_inf=row['section_g_inf'],
                             fixed_lambda_min=row['minimum_fixed_eigenvalue'],observables={k:ob[k] for k in OBS})
            parent = row['state_sha256']
        require(step['G5_state']==parent,'Different G5 section endpoint')
        completed.append(dict(C_mm=measured['C_mm'],G5_state=parent,by_rule=rows,
                              force_interval_N=measured['measured_force_interval_N'],sign=measured['measured_reaction_sign']))
    result['measured_sections'] = completed
    point = r['accepted_common_negative']
    if point is None:
        return
    last = completed[-1]
    step = r['shared_middle']
    require(step==r['interior_steps'][-1] and last['G5_state']==point['G5_state']
            and r.get('status')=='measured common negative M15 section'
            and point['C_mm']==last['C_mm'] and point['force_interval_N']==last['force_interval_N']
            and last['sign']==-1 and last['force_interval_N'][1]<0,'Different common negative M15 section')
    for tag,row in point['by_rule'].items():
        checked = last['by_rule'][tag]
        require(row==dict(step['measurement']['by_rule'][tag],index=checked['index'])
                and checked['fixed_section_positive'],'Different accepted fixed-section source')
    require(set(point['by_rule'])==set(ORDERS),'Missing accepted material source')
    deriv = r['relaxed_amplitude_derivative']
    finest = last['by_rule']['G5']
    require((deriv['member'],deriv['state'],deriv['x'],deriv['fixed_section'],deriv['radial_lift'])==
            (DERIVATIVE,finest['state_sha256'],finest['x_sha256'],r['actual_frame']['D_sha256'],
             result['native_frame']['one_mm_radial_lift_sha256']),'Different amplitude derivative owner')
    receipt = b.receipt(DERIVATIVE,deriv['sha256'])
    with np.load(io.BytesIO(b.z.read(DERIVATIVE)),allow_pickle=False) as bank:
        w = bank['w']
        require(w.shape==(7572,) and raw(w)==deriv['w_sha256'],'Different measured amplitude derivative')
    result['relaxed_amplitude_derivative'] = dict(deriv,bytes=receipt['bytes'])
    result['ready_for_two_roles'] = dict(common_report=[REPORT,result['report']['sha256']],M15_negative=point['G5_state'],
                                         C_mm=point['C_mm'],force_interval_N=point['force_interval_N'])


def receive(a,p,folder):
    reg = p['archive']
    job = prior.read_registered(p['producer_job'])
    req = prior.read_registered(p['producer_request'])
    source.original(prior.BASE/p['producer_entry'][0],p['producer_entry'][1])
    require(reg is not None and all(reg[k]==p[k] for k in ('run_id','job_id','source_commit'))
            and job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name
            and job['args'][job['args'].index('--request')+1]==p['producer_request'][0]
            and job['args'][job['args'].index('--request-sha')+1]==p['producer_request'][1]
            and reg['archive_name']=='q151-extension-'+str(p['run_id'])+'-1-'+job['name'],
            'Different M15 common-section physical registration')
    old = prior.read_registered(req['M13_negative_receipt'])
    previous = prior.read_registered(req['M13_physical_registration'])
    physics = prior.read_registered(previous['producer_request'])
    original = old['interior'][-1]
    require(old['archive']==previous['archive'] and original['force_sign']==-1
            and original['G5_state']==req['M13_negative'],'Different signed original M13 common field')
    contract = signature([p['producer_request'][1],p['producer_entry'][1],req['M13_negative'],
                          previous['archive']['archive_sha256'],physics['native_archive']['archive_sha256']])
    path = folder/'common.zip'
    source.archive_download(reg,path)
    with ZipFile(path) as z:
        b = Members(z)
        result = dict(archive=reg,contract=contract,original_negative=req['M13_negative'],
                      ready_for_two_roles=None,relaxed_amplitude_derivative=None)
        for name in sorted(b.names):
            if '/' not in name and name.endswith('.json') and any(s in name.lower() for s in ('stop','incomplete','failure','error')):
                result.setdefault('original_stops',{})[name] = dict(b.receipt(name),record=b.document(name))
        if 'identity.json' in b.names:
            require(b.document('identity.json')==dict(contract=contract,request_sha256=p['producer_request'][1]),
                    'Different physical calculation contract')
        result['latest_states'],result['source_cursors'] = source_cursors(b,contract)
        if REPORT not in b.names:
            result['status'] = 'original common report absent'
            result['saved_frame_indices'] = [b.receipt(name) for name in sorted(b.names)
                if name.startswith('reference_matrices/') and (name.endswith('/index.json') or name.endswith('/K81_M15_physical_coordinates.json'))]
            return result
        r = b.document(REPORT)
        require('identity.json' in b.names and r['contract']==contract
                and (r['K'],r['M'],r['degree'],r['h_mm'],r['physical'],r['fixed_C_S'])==(81,15,30,.00365,7572,7564)
                and r['original_source']==old['archive'] and r['original_negative']==original['G5_state'],
                'Different common-section geometry or original M13 source')
        for tag,entry in r['original_fields'].items():
            row = original['by_rule'][tag]
            require(entry['state']==row['state_sha256'] and entry['x_M13']==row['x_sha256']
                    and entry['source_index']==row['index'] and entry['C_mm']==original['C_mm']
                    and entry['source_blocks']==ORDERS[tag],'Different inherited M13 material source')
        require(set(r['original_fields'])==set(ORDERS),'Missing original material source')
        result.update(report=b.receipt(REPORT),status=r.get('status'),h_mm=r['h_mm'],K=81,M=15,degree=30,
                      physical=7572,fixed_C_S=7564,original_fields=r['original_fields'])
        result['native_frame'] = read_frame(b,r,old,folder)
        read_sections(b,result,r)
        return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('request','out','grid-dir'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    args.grid_dir.mkdir(parents=True,exist_ok=True)
    request=json.loads(source.original(args.request,args.request_sha))
    with TemporaryDirectory(dir=args.grid_dir) as scratch:
        result=receive(args,request,Path(scratch))
    (args.out/'actual_a30_K81_M15_common_negative_section_and_material_sources.json').write_text(
        json.dumps(result,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n')
