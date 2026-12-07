"""Read the actual third M17 saddle section, subsequent trace and same-wall M15 comparison."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a90_M17_resumed_saddle_and_same_thickness_signed_barrier_from_the_155_block_field_4f20805d as preceding

require,read,archive=preceding.require,preceding.read,preceding.archive
original=preceding.original
REPORT='a90_M17_actual_third_saddle_section_and_same_thickness_signed_pair.json'
MARKER='restored_M17_saddle_from_the_third_measured_G3_source.json'
THIRD='points/saddle-M17-03/G3'
INDEX=THIRD+'/states/blocks/full_section/index.json'


def inspect_archive():
    # Preserve the original role, source-shard, orientation, root, frame and signed-pair checks.
    code=inspect.getsource(preceding.read_archive)
    for before,after in (("well = prior['branches']['minimum']['root']","well = prior['accepted_minimum']"),
                         ('original_completed=155','original_completed=108'),
                         ("current['completed']>=155","current['completed']>=108")):
        require(code.count(before)==1,'Different original continuation reader')
        code=code.replace(before,after)
    scope=dict(preceding.read_archive.__globals__,MARKER=MARKER,FIRST=INDEX)
    exec(compile(code,preceding.__file__+'::third_source','exec'),scope)
    return scope['read_archive']


def other_phases(z):
    # Full-section progress and states have already been verified by the preceding reader.
    rx=re.compile(r'points/saddle-M17-\d{2}/(G[35])/states/blocks/(line|directional_derivatives|roundoff_gradient|lowest_mode)/index\.json')
    rows={}
    names=set(z.namelist())
    for name in sorted(names):
        match=rx.fullmatch(name)
        if not match:continue
        tag,phase=match.groups()
        q,ref=preceding.small(z,name)
        require(q['schema']=='q151-source-fold-blocks-v1' and q['phase']==phase and
                0<=q['completed']<=q['total']=={'G3':328,'G5':556}[tag],'Different material phase')
        for group in q['members'].values():
            end=0
            for part in group:
                require(part['file']==part['sha256']+'.npz' and part['start']==end<=part['stop'],'Different source block sequence')
                end=part['stop']
                h=hashlib.sha256()
                with z.open(str(Path(name).parent/part['file'])) as stream:
                    for block in iter(lambda:stream.read(4*1024*1024),b''):h.update(block)
                require(h.hexdigest()==part['sha256'],'Changed source phase block')
        row=dict(ref,completed=q['completed'],total=q['total'],contract=q['contract_sha256'])
        timing=str(Path(name).parents[3]/'source_phase_times.json')
        if timing in names:
            log,tref=preceding.small(z,timing)
            matches=[e for e in [*log['completed'],log.get('active')] if e and
                     e.get('phase')==phase and e.get('contract_sha256')==row['contract']]
            if matches:row.update(field_sha256=matches[-1]['field_sha256'],source_timing=tref)
        rows[name]=row
    return rows


def verified_inputs(p):
    worker,extra=p['producer_entry'],p['producer_request']
    req,job=read(extra),read(p['producer_job'])
    rec=p['archive']
    require(rec and (rec['run_id'],rec['job_id'],rec['source_commit'])==(p['run_id'],p['job_id'],p['source_commit'])
            and job['script']==Path(worker[0]).name and job['args'][job['args'].index('--request')+1]==extra[0]
            and job['args'][job['args'].index('--request-sha')+1]==extra[1] and re.fullmatch(
                'q151-extension-'+str(rec['run_id'])+r'-[1-9][0-9]*-'+re.escape(job['name']),rec['archive_name']),
            'Different third-section producer or physical archive')
    previous=read(req['previous_request'])
    incoming=read(req['measured_source'])
    earlier=read(previous['measured_source'])
    physical=read(previous['original_request'])
    for path,sha in (worker,p['reader'],req['previous_entry'],previous['original_entry'],physical['frame_worker'],physical['M15_worker']):
        archive.original(original.previous.BASE/path,sha)
    well=incoming['accepted_minimum']
    sections=incoming['saddle_trace']['steps']
    state=incoming['latest_states'][THIRD+'/progress.json']
    index=incoming['source_cursors'][INDEX]
    contract=original.digest(json.dumps([previous['original_request'][1],previous['original_entry'][1],
                             physical['frame_worker'][1],physical['M15_pair']],sort_keys=True).encode())
    require(incoming['archive']==req['archive'] and incoming['original_request']==previous['original_request']
            and incoming['continuation_source']==previous['measured_source'] and earlier['archive']==previous['archive']
            and earlier['producer_request']==previous['original_request'] and incoming['contract']==previous['original_contract']==contract
            and incoming['original_M15_pair']==physical['M15_pair'] and incoming['original_M15_roles']==physical['M15_roles']
            and (incoming['degree'],incoming['K'],incoming['M'],incoming['h_mm'],incoming['physical'],incoming['fixed_C_S'])
                ==(90,65,17,.00218,6864,6856)
            and well==earlier['branches']['minimum']['root'] and well['G5_state']==previous['minimum_state']
            and well['parent']==incoming['common_M17_middle']==previous['middle_state']
            and incoming['accepted_saddle'] is None and incoming['accepted_pair'] is None and
            len(sections)==2 and all(s['accepted'] and s['slope_interval_N_per_mm'][1]<0 for s in sections) and
            sections[0]['parent']==incoming['common_M17_middle'] and sections[1]['parent']==sections[0]['state']
            and sections[0]['force_interval_N'][1]<0<sections[1]['force_interval_N'][0]
            and state['parent']['state_sha256']==sections[0]['state'] and state['status']=='assembling_source_section'
            and state['C_mm']==(sections[0]['C_mm']+sections[1]['C_mm'])/2
            and (index['completed'],index['total'])==(108,328),'Different original 108-block field or signed bracket')
    source=dict(previous,archive=req['archive'],measured_source=req['measured_source'],saddle_state=state['checkpoint_sha256'],
                saddle_x=state['x_sha256'],saddle_index=index['sha256'])
    pair=read(physical['M15_pair'])
    roles={r:read(v) for r,v in physical['M15_roles'].items()}
    require(pair['accepted_roles']==['minimum','saddle'] and pair['accepted_pair'] is not None and all(
        pair['branches'][r]['sha256']==physical['M15_roles'][r][1] and
        (d['degree'],d['h_mm'],d['physical'],d['fixed_C_S'])==(90,.00218,6084,6076) and
        d['branches'][r]['common_middle']==d['interior'][-1]['G5_state']==pair['accepted_pair']['common_M15_middle']
        for r,d in roles.items()),'Different same-wall M15 roots')
    return source,physical,incoming,pair,roles


def compact(out,result):
    # Keep the branch and signed energies in one plain file even when many sections or phases were written.
    keys=('source_cursors','latest_states','other_material_phases')
    size=sum(len(json.dumps(result.get(k,{}),separators=(',',':'))) for k in keys)
    if size>32000:
        families={k:result.pop(k,{}) for k in keys}
        nodes=sorted({Path(name).parts[1] for group in families.values() for name in group})
        result['material_records_by_section']={}
        for node in nodes:
            one={k:{n:v for n,v in group.items() if Path(n).parts[1]==node} for k,group in families.items()}
            data=(json.dumps(one,separators=(',',':'),allow_nan=False)+'\n').encode()
            name=node+'_verified_material_records.json'
            (out/name).write_bytes(data)
            result['material_records_by_section'][node]=dict(member=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())


def receive(a):
    p=read([str(a.request),a.request_sha])
    req,physical,incoming,pair,roles=verified_inputs(p)
    inspect_result=inspect_archive()
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'current.zip'
        archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            result=inspect_result(z,req,physical,p['archive'],incoming,pair,roles)
            result['incoming_two_fixed_sections']=incoming['saddle_trace']['steps']
            result['incoming_third_material_field']=incoming['latest_states'][THIRD+'/progress.json']
            result['verified_two_root_signed_differences_J']=None
            if result['restoration'] is not None:
                result['other_material_phases']=other_phases(z)
                # A fresh branch report can lag behind the restored states on disk.
                for n,step in enumerate(result.get('saddle_trace',{}).get('steps',[])[:2]):
                    before=incoming['saddle_trace']['steps'][n]
                    if step.get('accepted') is True:
                        require(step==before,'Different replayed accepted saddle section')
                    elif 'state' in step:
                        require(all(step[k]==before[k] for k in ('state','parent','C_mm','force_interval_N','slope_interval_N_per_mm')),
                                'Different measured section during in-progress replay')
                for i in ('01','02'):
                    for tag in ('G3','G5'):
                        name='points/saddle-M17-'+i+'/'+tag+'/states/blocks/full_section/index.json'
                        old=incoming['source_cursors'][name]
                        now=result['source_cursors'][name]
                        require(now['sha256']==old['sha256'] and now['completed']==now['total']==old['completed'],
                                'Different retained complete M17 section')
            if result['accepted_saddle'] is not None:
                # The original writer can stop between accepting both roots and publishing its pair.
                result['verified_two_root_signed_differences_J']=result.pop('two_accepted_roots_signed_changes_J')
                amounts=result['verified_two_root_signed_differences_J']
                result['signed_energy_source_comparison_J']={}
                for key in original.ENERGIES:
                    left,right=amounts['G3'][key]['M17'],amounts['G5'][key]['M17']
                    result['signed_energy_source_comparison_J'][key]=dict(G3=left,G5=right,G5_minus_G3=right-left,
                        relative_to_G5=abs(right-left)/abs(right) if right else None,
                        within_2pct=abs(right-left)<=.02*abs(right))
    compact(a.out,result)
    (a.out/REPORT).write_text(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('request','out','grid-dir'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    args=cli.parse_args()
    args.out.mkdir(parents=True,exist_ok=True);args.grid_dir.mkdir(parents=True,exist_ok=True)
    receive(args)
