"""Receive the 30-degree third saddle section and the signed same-thickness M11/M13 comparison."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M13_saddle_and_same_thickness_signed_pair_after_the_independent_continuation_4f20805d as previous

archive = previous.well_reader.archive
signed, require = previous.signed, previous.require
MARKER = 'restored_third_M13_saddle_section.json'
THIRD = 'points/saddle-M13-03/G3'
OUTPUT = 'a30_K81_M13_actual_third_saddle_section_and_signed_pair_at_00365.json'


def collect(z,p,proof,reg,physics,before,spec,out):
    files = out.setdefault('documents',{})
    def read(name):
        raw = z.read(name)
        files[name] = dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
        return json.loads(raw)
    names = set(z.namelist())
    require(len(names)==len(z.infolist()),'Duplicate source member')
    out['stops'] = {name:read(name) for name in sorted(names) if name in ('incomplete.json','failure.json','failure_small.json')
                    or (name.startswith('points/saddle-M13-') and name.endswith('/physical_stop.json'))}
    if MARKER not in names:
        out['stage'] = 'Third source restoration not recorded'
        out['available_before_restoration'] = {n:sha256(z.read(n)).hexdigest() for n in sorted(names)
            if n.startswith('points/saddle-M13-') and n.endswith(('/progress.json','/full_section/index.json'))}
        return None
    marker = read(MARKER)
    start = proof['latest_saddle_progress']['G3']
    require(marker['original_archive']==proof['archive'] and marker['measured']==p['original_proof']
            and marker['contract']==proof['contract'] and marker['accepted_well']==proof['accepted_well']
            and marker['well_G5_state']==proof['well_G5_state'] and
            marker['completed_sections']==proof['corrected_sections'] and marker['current']==start
            and marker['restored_members']>0 and len(marker['members_sha256'])==64, 'Different restored material source')
    out['restoration'] = dict(restored_members=marker['restored_members'],members_sha256=marker['members_sha256'])
    if 'identity.json' in names:
        require(read('identity.json')==dict(contract=proof['contract'],request_sha256=reg['producer_request'][1]),
                'Different original 292 section contract')
    name = spec['numerical_report']
    if name in names:
        require('identity.json' in names,'Missing original M13 identity')
        report = read(name)
        require((report['K'],report['M'],report['degree'],report['h_mm'],report['physical'],report['fixed_C_S'])==
                (81,13,30,.00365,6600,6592) and report['contract']==proof['contract'] and
                report['original_M11_middle']==before['original_middle'] and report['accepted_pair'] is None and
                set(report['branches'])<={'saddle'} and report['native_frame']['natural_reference']['new_sha256']==
                physics['native_M13']['matrix']['matrix_sha256'],'Different saddle branch, wall or native frame')
    else:
        # Blocks and fields can already exist even before the new physical report was written.
        report = dict(h_mm=.00365,original_M11_middle=before['original_middle'],branches={})
    seen = dict(source_cursors={},latest_states={},interior=[],branches={})
    roots = previous.prior.receive_sections(z,p['archive'],proof['contract'],report,seen)
    out['stage'] = report.get('status') or 'Physical pair status not yet recorded'
    out['saddle_source_cursors'] = {n:v for n,v in seen['source_cursors'].items() if n.startswith('points/saddle-M13-')}
    out['saddle_fields'] = {n:v for n,v in seen['latest_states'].items() if n.startswith('points/saddle-M13-')}
    index = out['saddle_source_cursors'].get(start['full_section']['member'])
    if index and index['contract']==start['full_section']['contract']:
        require(index['completed']>=39 and index['total']==328,'Third section lost part of its original source')
    branch = seen['branches'].get('saddle')
    if not branch:
        return None
    require(branch['common_middle']==proof['common_negative'],'Different M13 negative middle')
    out['saddle_stage'] = branch['status']
    out['corrected_sections'] = branch['steps']
    accepted = [s for s in branch['steps'] if s.get('accepted')]
    for row,old in zip(accepted,proof['corrected_sections']):
        require(all(row[k]==v for k,v in old.items()),'Changed previously accepted connected section')
    measured = [s for s in report['branches']['saddle']['steps'] if s['status']=='measured']
    if measured:
        step = measured[-1]
        obs = step['measurement']
        out['latest_measured_fixed_section'] = dict(parent=step['parent_state'],state=step['G5_state'],
            C_mm=obs['C_mm'],force_interval_N=obs['measured_force_interval_N'],by_rule={})
        for tag,row in obs['by_rule'].items():
            out['latest_measured_fixed_section']['by_rule'][tag] = {k:row[k] for k in
                ('state_sha256','x_sha256','source_blocks','force_N','relaxed_force_N','k_N_per_mm','source_observables')}
    if 'saddle' not in roots:
        return None
    root = branch['root']
    require(root['G5_state']==roots['saddle']['G5_state']==root['by_rule']['G5']['state_sha256'] and
            all(r['fixed_section_positive'] and r['k_N_per_mm']<0 for r in root['by_rule'].values()),
            'Different accepted M13 saddle')
    return root


def run(a):
    p = signed([str(a.request),a.request_sha])
    request, job, orig = (signed(p[k]) for k in ('request','job','previous_registration'))
    for path,sig in (p['worker'],p['previous_reader'],orig['receiver'],orig['section_receiver']):
        archive.original(previous.prior.common.BASE/path,sig)
    args = job['args']
    require(job['script']==Path(p['worker'][0]).name and args[args.index('--request')+1]==p['request'][0]
            and args[args.index('--request-sha')+1]==p['request'][1] and
            p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],
            'Different resumed K81/M13 job')
    loader,_ = previous.saddle_reader()
    spec,reg,physics,before = loader(orig)
    proof = signed(request['measured_source'])
    latest = proof['latest_saddle_progress']['G3']
    steps = proof['corrected_sections']
    require(orig['archive']==proof['archive']==request['archive'] and orig['producer_entry']==request['previous_entry']
            and orig['minimum']==proof['accepted_well'] and proof['accepted_saddle'] is None and proof['accepted_pair'] is None
            and proof['contract']==spec['contract'] and proof['common_negative']==spec['common_negative']
            and latest['progress']==THIRD+'/progress.json' and (latest['full_section']['completed'],latest['full_section']['total'])==(39,328)
            and len(steps)==2 and steps[0]['parent']==proof['common_negative'] and steps[1]['parent']==steps[0]['state']
            and latest['field']['parent']['state_sha256']==steps[0]['state'],'Different measured 39-block section or predecessors')
    old, well_doc = signed(before['original_pair']), signed(orig['minimum'])
    require((old['degree'],old['h_mm'],old['K'],old['M'])==(30,.00365,81,11) and
            old['measured_branch']['common_M11_middle']==before['original_middle'] and
            well_doc['contract']==proof['contract'] and well_doc['common_negative']==proof['common_negative'] and
            well_doc['accepted_minimum']['G5_state']==proof['well_G5_state'],'Different same-wall well or M11 pair')
    out = dict(archive=p['archive'],producer_request=p['request'],producer_entry=p['worker'],original_proof=request['measured_source'],
               original_M11=before['original_pair'],contract=proof['contract'],degree=30,h_mm=.00365,K=81,M=13,
               physical=6600,fixed_C_S=6592,common_negative=proof['common_negative'],accepted_well_source=orig['minimum'],
               well_G5_state=proof['well_G5_state'],incoming_third_source=latest,accepted_saddle=None,accepted_pair=None,
               new_equilibria=0,new_source_integrations=0)
    p = dict(p,original_proof=request['measured_source'])
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        temp = Path(folder)
        well = previous.established_well(well_doc,temp)
        out['accepted_minimum'] = well
        path = temp/'saddle.zip'
        archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            saddle = collect(z,p,proof,reg,physics,before,spec,out)
        if saddle is not None:
            out['accepted_saddle'] = saddle
            out['accepted_pair'] = previous.compare(well,saddle,old)
    (a.out/OUTPUT).write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('out','grid-dir','request'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    a=cli.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        run(a)
    except Exception as err:
        (a.out/'saddle_read_stop.json').write_text(json.dumps(dict(type=type(err).__name__,reason=str(err)))+'\n')
        raise
