"""Complete the existing K81/M11 saddle measurement and pair it with the signed minimum."""
import inspect
from copy import copy
from pathlib import Path
from unittest.mock import patch

import fold_a30_K81_M11_from_measured_common_section_and_G5_partial_4f20805d as previous
import read_measured_a60_M11_fold_and_a30_K81_M11_saddle_with_its_well_4f20805d as reports

radial, branch, require = previous.radial, previous.branch, previous.require
read = previous.read
original_recover = previous.recover
NAMES = ['same_middle_M11','saddle-M11-01','saddle-M11-02','saddle-M11-03']


def restore_source(a,p,proof,registration,tmp):
    source=inspect.getsource(original_recover)
    branches=("    names = ['same_middle_M11']\n"
              "    if plan['role'] == 'minimum':\n"
              "        names.extend(['minimum-M11-01', 'minimum-M11-02'])")
    counts="expected=62 if (name,parts[2])==('minimum-M11-02','G5') else total"
    require(source.count(branches)==source.count(counts)==1,'Different K81 source-recovery interface')
    source=source.replace(branches,'    names = section_names').replace(counts,
        "expected=552 if (name,parts[2])==('saddle-M11-03','G5') else total")
    env=dict(original_recover.__globals__,section_names=NAMES)
    exec(compile(source,str(Path(__file__))+'::recover_four_sections','exec'),env)
    env['recover'](a,dict(role='saddle',nodes=p['nodes']),proof,registration,tmp)


def read_inputs(p):
    registration=read(p['two_original_archives'])['a30']
    require(radial.sha(Path(previous.__file__))==registration['producer_entry'][1] and
            radial.sha(Path(reports.__file__))==p['endpoint_reader_sha256'],'Different physical solver or endpoint comparison')
    physical=read(registration['producer_request'])
    proof=read(p['measured'])
    old=read(physical['parent_archive'])
    work=read(old['producer_request'])
    pair=read(read(work['work_request'])['pair'])['a30']['connected_pair']
    well=read(registration['registered_minimum'])
    require(registration['archive_id']==proof['archive_id'] and registration['archive_sha256']==proof['archive_sha256']
        and proof['role_execution']['request_sha256']==registration['producer_request'][1] and
        proof['role_execution']['original_request']==old['producer_request'] and
        (proof['h_mm'],proof['physical'],proof['fixed_C_S'],proof['natural_reference']['reference_h_mm'])
        ==(.00365,5628,5620,.05) and proof['contract']==well['contract']==proof['role_execution']['physical_contract']
        and proof['two_measured_endpoints'] is None and proof['incomplete']['status']=='time_budget'
        and set(proof['source_records'])==set(p['nodes'])==set(NAMES),'Different wall, source or archived stop')
    saddle=proof['branches']['saddle']
    stages=saddle['steps']
    middle=physical['middle']
    require(middle==proof['interior'][-1]['G5_state']==saddle['common_middle']==well['shared_middle']['G5_state']
        and proof['interior'][-1]['force_sign']==-1 and saddle['root'] is None and
        len(stages)==2 and stages[0]['parent']==middle and stages[1]['parent']==stages[0]['state'] and
        stages[0]['force_interval_N'][1]<0<stages[1]['force_interval_N'][0] and
        all(s['accepted'] and s['slope_interval_N_per_mm'][1]<0 for s in stages),
        'Different observed bracket or shared negative section')
    section=read(p['nodes'][NAMES[-1]])
    states=section['latest_states']
    coarse=states['points/saddle-M11-03/G3/progress.json']
    fine=states['points/saddle-M11-03/G5/progress.json']
    require(coarse['status']=='solved' and coarse['parent']['state_sha256']==stages[-1]['state']
        and fine['parent']['state_sha256']==coarse['checkpoint_sha256'] and fine['status']=='assembling_source_section'
        and coarse['x_sha256']==fine['x_sha256'] and coarse['C_mm']==fine['C_mm'] and
        stages[-1]['C_mm']<fine['C_mm']<stages[0]['C_mm'],'Different third physical section')
    return registration,physical,proof,well,pair


def run(a,p,tmp):
    registration,physical,proof,well,pair=read_inputs(p)
    contract=proof['contract']
    original=registration['producer_request']
    step=proof['branches']['saddle']['steps'][-1]
    radial.save(a.out/'actual_saddle_552_recovery.json',dict(request_sha256=a.request_sha,
        original_request=original,physical_contract=contract,actual_archive=registration,
        measured=p['measured'],incoming=step,restored_sources=p['nodes'],minimum=registration['registered_minimum']))
    if a.resume:
        branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    def recover(options,plan,old_proof,old_registration,temporary):
        require(plan==physical and old_proof['contract']==contract and
                old_registration['producer_request']==proof['role_execution']['original_request'],
                'Different preserved K81 section contract')
        if not a.resume:
            restore_source(options,p,proof,registration,temporary)

    saved=radial.save
    def save(path,value):
        saved(path,value)
        if Path(path).name!='a30_K81_connected_M11_pair.json':
            return
        side=value.get('branches',{}).get('saddle',{})
        root=side.get('accepted_root')
        if not root:
            return
        require(value['contract']==contract and value['h_mm']==well['h_mm'] and
                side['status']=='measured_connected_root' and root['from_same_M11_middle']==physical['middle']
                and root['radial_sign']==-1 and root['fixed_section']==5620,'Different completed saddle')
        measured=root['measurement']
        require(any(s.get('continuation_accepted') and s['G5_state']==root['source_state'] and
                    s['measurement']==measured for s in side['steps']) and
                all(measured['by_rule'][tag]['source_blocks']==n for tag,n in (('G3',328),('G5',556))),
                'Different completed material field or original source coverage')
        endpoint=dict(C_mm=measured['C_mm'],by_rule=measured['by_rule'],G5_state=root['source_state'],
                      accuracy=root['accuracy'])
        summary=reports.pair_at_wall(well,endpoint,physical['middle'],pair)
        summary.update(contract=contract,registered_minimum=registration['registered_minimum'],
                       angle_deg=30,K=81,M=11,fixed_C_S=5620,original_stop=p['measured'])
        saved(a.out/'actual_a30_M11_two_connected_roots_and_measured_barrier.json',summary)

    opts=copy(a)
    opts.request_sha=original[1]
    opts.resume=None
    with patch.object(previous,'recover',recover),patch.object(radial,'save',save):
        return previous.run(opts,physical,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
