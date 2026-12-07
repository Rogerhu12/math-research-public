"""Read the measured 30-degree M13 well, including its two material sources and incoming section."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M13_actual_connected_sections_at_the_measured_M11_pair_thickness_4f20805d as prior

archive,require = prior.archive,prior.require
signed = prior.common.read_registered
ROLE = 'minimum'
TAGS = ('G3','G5')


def source_files(plan):
    spec = signed(plan['producer_request'])
    job = signed(plan['producer_job'])
    path,sha = plan['producer_entry']
    archive.original(prior.common.BASE/path,sha)
    args = job['args']
    require((args[args.index('--request')+1],args[args.index('--request-sha')+1]) == tuple(plan['producer_request'])
            and job['script'] == Path(path).name and spec['role'] == ROLE and spec['case'] == 'K81_M13_connected_pair'
            and plan['archive']['archive_name'] == 'q151-extension-47714984157-1-'+job['name'],
            'Different independent K81 minimum request')
    reg = signed(spec['physical_registration'])
    physics = signed(reg['producer_request'])
    before = signed(spec['measured_report'])
    expected = hashlib.sha256(json.dumps([reg['producer_request'][1],reg['producer_entry'][1],
        physics['actual_work_archive']['archive_sha256'],physics['native_archive']['archive_sha256']],sort_keys=True).encode()).hexdigest()
    require(reg['archive'] == before['archive'] and expected == spec['contract'] == before['contract']
            and spec['progress']['completed'] == 224 and spec['progress']['total'] == 328 and
            before['interior'][-1]['G5_state'] == spec['common_negative'] and before['interior'][-1]['force_sign'] == -1,
            'Different incoming material progress or common negative parent')
    return spec,reg,physics,before


def collect(z,plan,spec,reg,physics,before):
    names = set(z.namelist())
    require(len(names) == len(z.infolist()),'Duplicate physical member')
    files = {}
    def document(name):
        raw = z.read(name)
        files[name] = dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
        return json.loads(raw)
    out = dict(archive=plan['archive'],producer_entry=plan['producer_entry'],producer_job=plan['producer_job'],
               producer_request=plan['producer_request'],degree=30,h_mm=.00365,K=81,M=13,physical=6600,fixed_C_S=6592,
               role=ROLE,contract=spec['contract'],common_negative=spec['common_negative'],original_M11_pair=before['original_pair'],
               original_documents=files,accepted_minimum=None,accepted_pair=None,
               new_source_integrations=0,new_equilibria=0)
    stops = {}
    for name in ('incomplete.json','failure.json','failure_small.json'):
        if name in names:
            value = document(name)
            stops[name] = {k:value[k] for k in ('status','stage','type','error','reason','message') if k in value}
    out['original_stops'] = stops
    marker = 'actual_original_material_continuation.json'
    if marker not in names:
        out['stage'] = 'restored original source unreported'
        return out
    audit = document(marker)
    parent = dict(reg['archive'],**{k:reg[k] for k in ('producer_request','producer_entry','producer_job')})
    require(audit['source'] == parent and audit['starting_source'] == spec['progress'] and audit['physical_contract'] == spec['contract']
            and audit['original_report'] == spec['measured_report'] and audit['restored_material_members'] > 0,
            'Different original section restoration')
    out['restoration'] = {k:audit[k] for k in ('starting_source','original_report','restored_material_members','restored_members_sha256')}
    name = spec['numerical_report']
    if name not in names:
        out['stage'] = 'physical section report absent'
        return out
    identity = document('identity.json')
    report = document(name)
    require(identity == dict(contract=spec['contract'],request_sha256=reg['producer_request'][1])
            and report['contract'] == spec['contract'] and (report['degree'],report['h_mm'],report['K'],report['M'],
            report['physical'],report['fixed_C_S']) == (30,.00365,81,13,6600,6592)
            and report['original_M11_middle'] == before['original_middle']
            and report['native_frame']['natural_reference']['new_sha256'] == physics['native_M13']['matrix']['matrix_sha256']
            and set(report['branches']) <= {ROLE} and report['accepted_pair'] is None,
            'Different wall, frame, parent, or branch')
    working = dict(source_cursors={},latest_states={},interior=[],branches={})
    roots = prior.receive_sections(z,plan['archive'],spec['contract'],report,working)
    out['stage'] = report.get('status')
    hist = working['branches'].get(ROLE)
    out['minimum_stage'] = hist.get('status') if hist else None
    out['corrected_sections'] = []
    if hist:
        require(hist['common_middle'] == spec['common_negative'],'Different M13 negative middle')
        for step in hist['steps']:
            out['corrected_sections'].append({k:step[k] for k in ('status','parent','state','C_mm','accepted',
                'force_interval_N','slope_interval_N_per_mm') if k in step})
        measured = [step for step in report['branches'][ROLE]['steps'] if step['status'] == 'measured']
        if measured:
            step = measured[-1]
            observation = step['measurement']
            out['latest_measured_fixed_section'] = dict(parent=step['parent_state'],state=step['G5_state'],
                continuation_accepted=step.get('continuation_accepted'),C_mm=observation['C_mm'],
                force_interval_N=observation['measured_force_interval_N'],by_rule={})
            for tag in TAGS:
                row = observation['by_rule'][tag]
                out['latest_measured_fixed_section']['by_rule'][tag] = dict(state=row['state_sha256'],
                    x=row['x_sha256'],source_blocks=row['source_blocks'],force_N=row['force_N'],
                    relaxed_force_N=row['relaxed_force_N'],k_N_per_mm=row['k_N_per_mm'],
                    source_observables={k:row['source_observables'][k] for k in prior.OBSERVABLES})
    if ROLE in roots:
        root = hist['root']
        require(root['G5_state'] == roots[ROLE]['G5_state'] and root['G5_state'] == root['by_rule']['G5']['state_sha256']
                and all(r['fixed_section_positive'] and r['k_N_per_mm'] > 0 for r in root['by_rule'].values()),
                'Different accepted minimum')
        out['accepted_minimum'] = root
    # The full member and shard identities were checked by receive_sections. Keep only the most advanced state per source.
    latest = working['latest_states']
    out['latest_minimum_progress'] = {}
    for tag in TAGS:
        candidates = [(int(Path(p).parts[1].rsplit('-',1)[1]),p) for p in latest
                      if Path(p).parts[1].startswith('minimum-M13-') and Path(p).parts[2] == tag]
        if candidates:
            _,p = max(candidates)
            index = str(Path(p).parent/'states/blocks/full_section/index.json')
            out['latest_minimum_progress'][tag] = dict(progress=p,field=latest[p],full_section=working['source_cursors'].get(index))
    out['checked_source_indices'] = len(working['source_cursors'])
    out['checked_progress_documents'] = len(latest)
    return out


def main(a):
    plan = signed([str(a.request),a.request_sha])
    spec,reg,physics,before = source_files(plan)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as temp:
        path = Path(temp)/'physical.zip'
        archive.archive_download(plan['archive'],path)
        with ZipFile(path) as z:
            result = collect(z,plan,spec,reg,physics,before)
    data = json.dumps(result,separators=(',',':'),allow_nan=False).encode()+b'\n'
    (a.out/'actual_a30_K81_M13_minimum_and_source_observables_at_00365.json').write_bytes(data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())
