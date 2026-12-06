"""Read the actual M13 interior, two connected traces and saved source cursors."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as original

require = original.require
BASE = original.BASE


def read_registered(spec):
    return json.loads(original.original(BASE / spec[0], spec[1]))


def collect(z, p, job, physical, work, pair):
    names = set(z.namelist())
    require(len(names) == len(z.namelist()), 'Duplicate M13 archive member')
    hashes = {}

    def digest(name):
        if name not in hashes:
            h = hashlib.sha256()
            with z.open(name) as item:
                while data := item.read(4 * 1024 * 1024):
                    h.update(data)
            hashes[name] = h.hexdigest()
        return hashes[name]

    def document(name):
        raw = z.read(name)
        hashes[name] = hashlib.sha256(raw).hexdigest()
        return json.loads(raw)

    def owner(tag):
        require(tag in ('G3', 'G5'), 'Unknown source')
        return 328 if tag == 'G3' else 556

    def source_index(name):
        q = document(name)
        require(q['schema'] == 'q151-source-fold-blocks-v1' and q['phase'] == 'full_section' and
                0 <= q['completed'] <= q['total'] == owner(Path(name).parts[2]), 'Different M13 source cursor')
        for group in q['members'].values():
            end = 0
            for part in group:
                require(part['file'] == part['sha256'] + '.npz' and part['start'] == end <= part['stop'] and
                        digest(str(Path(name).parent / part['file'])) == part['sha256'], 'Different retained source shard')
                end = part['stop']
        return dict(member=name, sha256=digest(name), completed=q['completed'], total=q['total'], contract=q['contract_sha256'])

    ident = document('identity.json')
    require(ident['request_sha256'] == p['producer_request'][1] and job['name'] == p['case'] and
            job['script'] == Path(p['producer_entry'][0]).name and p['producer_request'][1] in job['args'],
            'Different original M13 execution')
    contract = hashlib.sha256(json.dumps([p['producer_request'][1],p['producer_entry'][1],physical['work_receipt']],
                                        sort_keys=True).encode()).hexdigest()
    require(ident['contract'] == contract, 'Different M13 calculation contract')
    report_name = 'connected_M13_pair.json'
    if report_name not in names:
        return dict(run_id=p['run_id'],job_id=p['job_id'],archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],
                    status='original_pair_report_absent',identity=ident,accepted_pair=None,
                    original_cursors={n:digest(n) for n in sorted(names) if n.startswith('points/') and n.endswith(
                    ('/progress.json','/index.json'))},incomplete=document('incomplete.json') if 'incomplete.json' in names else None)
    r = document(report_name)
    require(r['contract'] == contract and r['actual_source'] == physical['work_receipt'] and
            r['measured_M11_pair'] == read_registered(physical['work_request'])['pair'] and
            r['original_M11_middle'] == work['common_M11_middle_G5'] == pair['common_middle_G5'] and
            r['h_mm'] == work['h_mm'] == p['h_mm'] and r['angle_deg'] == p['degree'] == 90 and
            (r['physical'], r['fixed_C_S']) == (5304,5296) and r['critical_h_mm'] is None,
            'Different M13 pair, wall, or measured M11 predecessor')
    result = dict(run_id=p['run_id'],job_id=p['job_id'],archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],
                  archive_bytes=p['archive_bytes'],source_commit=p['source_commit'],contract=contract,
                  report_sha256=digest(report_name),report_bytes=z.getinfo(report_name).file_size,
                  h_mm=r['h_mm'],physical=5304,fixed_C_S=5296,natural_reference=work['actual_natural_reference'],
                  original_M11_middle=r['original_M11_middle'],status=r.get('status'),source_cursors={},
                  latest_states={},interior=[],branches={},accepted_pair=None,critical_h_mm=None)
    if 'incomplete.json' in names:
        result['incomplete'] = document('incomplete.json')
    for name in sorted(names):
        parts = Path(name).parts
        if len(parts) < 4 or parts[0] != 'points' or parts[2] not in ('G3','G5'):
            continue
        if not ('M13' in parts[1]):
            continue
        if parts[3:] == ('states','blocks','full_section','index.json'):
            result['source_cursors'][name] = source_index(name)
        if parts[3:] == ('progress.json',):
            m = document(name)
            require(m['profile_contract'] == contract and m['K'] == 65 and m['M'] == 13 and m['order'] == int(parts[2][1]) and
                    m['angle_deg'] == 90 and m['h_mm'] == r['h_mm'], 'Different M13 section progress')
            rel = Path(m['checkpoint_file'])
            require(rel.parts == ('states',m['checkpoint_sha256']+'.npz') and
                    digest(str(Path(name).parent / rel)) == m['checkpoint_sha256'], 'Different saved current state')
            result['latest_states'][name] = dict(member=str(Path(name).parent/rel),progress_sha256=digest(name),
                **{k:m[k] for k in ('checkpoint_sha256','x_sha256','C_mm','h_mm','order','status','parent')})

    def measured(step, parent):
        require(step['parent_state'] == parent,'Different chronological fixed-section predecessor')
        ob = step['measurement']
        previous = parent
        details = {}
        for tag in ('G3','G5'):
            s = ob['by_rule'][tag]
            m = original.read_state(z,s,int(tag[1]),ob['C_mm'],p)
            ix = str(Path(s['state']).parent / 'blocks/full_section/index.json')
            cur = result['source_cursors'][ix]
            h = m['source_block_coverage']['full_section']
            obs = m['latest_observation']
            require(m['K'] == 65 and m['M'] == 13 and m['profile_contract'] == contract and m['status'] == 'solved' and
                    m['parent'] == step[tag+'_solver_parent'] and m['parent']['state_sha256'] == previous and
                    h['index_sha256'] == cur['sha256'] and h['contract_sha256'] == cur['contract'] and
                    cur['completed'] == cur['total'] == s['source_blocks'] == owner(tag) and
                    obs['force_N'] == s['force_N'] and obs['k_N_per_mm'] == s['k_N_per_mm'] and
                    all(obs[k] == s['source_observables'][k] for k in ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')),
                    'Changed M13 section equilibrium, source tangent or energy')
            previous = s['state_sha256']
            details[tag] = dict(state=s['state'],state_sha256=previous,x_sha256=s['x_sha256'],index=cur['sha256'],
                C_mm=s['C_mm'],force_N=s['force_N'],relaxed_force_N=s['relaxed_force_N'],k_N_per_mm=s['k_N_per_mm'],
                fixed_section_positive=s['fixed_section_positive'],section_g_inf=s['section_g_inf'],
                fixed_lambda_min=s['minimum_fixed_eigenvalue'],source_observables={k:s['source_observables'][k] for k in
                ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')})
        require(previous == step['G5_state'], 'Different corrected G5 state')
        return dict(parent=parent,C_mm=ob['C_mm'],G5_state=previous,by_rule=details,force_interval_N=ob['measured_force_interval_N'],
                    slope_interval_N_per_mm=ob['measured_slope_interval_N_per_mm'],force_sign=ob['measured_reaction_sign'])

    parent = r['original_M11_middle']
    for step in r.get('interior_steps',[]):
        if step['status'] != 'measured':
            result['interior'].append(step)
            continue
        entry = measured(step,parent)
        result['interior'].append(entry)
        parent = entry['G5_state']
    roots = {}
    for role, branch in r['branches'].items():
        require(role in ('minimum','saddle') and result['interior'] and result['interior'][-1].get('force_sign') == -1 and
                r['shared_middle']['G5_state'] == branch['common_M13_middle'] == parent,'Different M13 common interior')
        accepted = {parent: result['interior'][-1]['C_mm']}
        observations = {}
        small = dict(common_middle=parent,status=branch.get('status'),steps=[],root=None)
        result['branches'][role] = small
        for step in branch['steps']:
            if step['status'] != 'measured':
                small['steps'].append(step)
                continue
            prev = step['parent_state']
            require(prev in accepted, 'Unconnected M13 trial')
            item = measured(step,prev)
            valid = step.get('continuation_accepted')
            if valid:
                require(step['parent_C_mm'] == accepted[prev] and step['oriented_increment']>0 and step['correction_ratio']<=1 and
                        item['C_mm'] == step['actual_C_mm'],'Different accepted continuation')
                state = item['G5_state']
                accepted[state] = item['C_mm']
                observations[state] = (item,step['measurement'])
            small['steps'].append(dict(parent=prev,state=item['G5_state'],C_mm=item['C_mm'],accepted=valid,
                force_interval_N=item['force_interval_N'],slope_interval_N_per_mm=item['slope_interval_N_per_mm']))
        root = branch['accepted_root']
        if root is None:
            continue
        sign = 1 if role == 'minimum' else -1
        item, observation = observations[root['source_state']]
        require(root['measurement'] == observation and root['fixed_section'] == 5296 and root['radial_sign'] == sign and
                root['from_same_M13_middle'] == parent and branch['status'] == 'measured_connected_root' and
                all(s['fixed_section_positive'] and sign*s['k_N_per_mm']>0 for s in item['by_rule'].values()),
                'Different qualified M13 root or source tangent')
        small['root'] = dict(**item,accuracy=root['accuracy'],sign_bracket_mm=branch['observed_opposite_sign_interval_mm'])
        roots[role] = item

    if r['accepted_pair'] is not None:
        full = r['accepted_pair']
        require(set(roots)=={'minimum','saddle'} and roots['minimum']['C_mm']>roots['saddle']['C_mm'] and
                full['common_M13_middle']==parent, 'Different paired branches')
        result['accepted_pair'] = dict(common_M13_middle=parent,by_rule={})
        for tag, v in full['by_rule'].items():
            well = roots['minimum']['by_rule'][tag]['source_observables']
            saddle = roots['saddle']['by_rule'][tag]['source_observables']
            delta = {k:saddle[k]-well[k] for k in ('energy_J','membrane_J','bending_J')}
            before = pair['by_rule'][tag]['delta_U_J']
            rel = abs(delta['energy_J']-before)/abs(delta['energy_J']) if delta['energy_J'] else None
            require(v['M13_saddle_minus_well']==delta and v['retained_M11_barrier_J']==before and
                    v['relative_change_to_M13']==rel,'Changed paired source energies')
            for role, old in (('minimum','well'),('saddle','saddle')):
                s = roots[role]['by_rule'][tag]
                for k, entry in v['endpoint_responses'][role].items():
                    value = s[k] if k in ('C_mm','k_N_per_mm') else s['source_observables'][k]
                    require(entry['M13']==value and entry['M11']==pair['by_rule'][tag][old][k],'Different adjacent-space endpoint')
            den = pair['reference']['whole_family_J']
            result['accepted_pair']['by_rule'][tag]=dict(**v,whole_family_bending_J=den,
                R_deltaU_over_family_bending=delta['energy_J']/den,
                envelope_dR_dlnh=-2*delta['membrane_J']/den)
    return result


def run(a,p):
    job = read_registered(p['producer_job'])
    original.original(BASE/p['producer_entry'][0],p['producer_entry'][1])
    physical = read_registered(p['producer_request'])
    work = read_registered(physical['work_receipt'])
    request = read_registered(physical['work_request'])
    pair = read_registered(request['pair'])['a90_M11']
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        arc = Path(folder)/'source.zip'
        original.archive_download(p,arc)
        with ZipFile(arc) as z:
            result = collect(z,p,job,physical,work,pair)
    # Each numerical source has its own original index. Keep their file identities in short case-specific records.
    folders={}
    for kind in ('source_cursors','latest_states'):
        for path, item in result.pop(kind,{}).items():
            name=Path(path).parts[1]
            folders.setdefault(name,{}).setdefault(kind,{})[path]=item
    result['source_records']={}
    target=a.out/'M13_original_sections'
    if folders:
        target.mkdir(parents=True,exist_ok=True)
    for name, values in sorted(folders.items()):
        path=target/(name+'.json')
        original.save(path,values)
        result['source_records'][name]=dict(member=str(path.relative_to(a.out)),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    original.save(a.out/'actual_M13_connected_pair_and_source_cursors.json',result)
    return result
