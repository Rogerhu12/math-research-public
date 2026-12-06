"""Receive the K81/M13 new material work at both measured M11 endpoints without evaluating any source."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a30_K81_M13_new_material_work_at_the_measured_M11_well_and_saddle_4f20805d as study
import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as signed

archive, require, radial=signed.original, signed.require, study.radial
REPORT='a30_K81_M13_added_work_at_the_actual_M11_well_and_saddle.json'
PHASE='two_M11_endpoints_actual_M12_M13_work'


def collect(z,p,physical,old):
    names=set(z.namelist())
    require(len(names)==len(z.infolist()),'Repeated archived member')
    digest=lambda data:sha256(data).hexdigest()
    identity=study.branch.nested.signature([p['producer_request'][1],p['producer_entry'][1],physical['measured_pair']])
    result=dict(archive={k:p[k] for k in ('run_id','job_id','archive_id','archive_sha256','archive_bytes')},
                contract=identity,sources={},stops={})
    for key in ('incomplete.json','physical_stop.json'):
        if key in names:result['stops'][key]=json.loads(z.read(key))
    for tag,total in (('G3',328),('G5',556)):
        prefix=Path('points/M11_actual_endpoints')/tag/'states/blocks'/PHASE
        member=(prefix/'index.json').as_posix()
        if member not in names:continue
        raw=z.read(member)
        ix=json.loads(raw)
        require(ix['phase']==PHASE and 0<=ix['completed']<=ix['total']==total,'Different source quadrature')
        for parts in ix['members'].values():
            end=0
            for part in parts:
                require(part['file']==part['sha256']+'.npz' and part['start']==end<=part['stop'] and
                        digest(z.read((prefix/part['file']).as_posix()))==part['sha256'],'Different original source part')
                end=part['stop']
        result['sources'][tag]=dict(member=member,sha256=digest(raw),completed=ix['completed'],total=total,
                                   contract=ix['contract_sha256'],endpoints={})
    if REPORT not in names:
        result['stage']='source report absent'
        return result,None
    raw=z.read(REPORT)
    report=json.loads(raw)
    require(report['physical_contract']==identity and report['h_mm']==.00365 and report['degree']==30 and
        report['original_M11_pair']==physical['measured_pair'] and report['original_common_middle']==physical['negative_middle']
        and report['natural_reference']==physical['original_M13_frame'] and report['physical']==[5628,6600] and
        report['fixed_section']==[5620,6592] and report['original_M11_barrier_J']==physical['measured_M11_barrier_J'] and
        old['measured_branch']['common_M11_middle']==physical['negative_middle'],'Different signed endpoint pair or source frame')
    added=np.arange(23*81*3,27*81*3)
    keep=np.r_[np.arange(23*81*3),np.arange(27*81*3,6600)]
    require(radial.digest(added)==report['added_sha256'] and radial.digest(keep)==report['keep_sha256'],
            'Different material coordinate ordering')
    for tag,m in report['sources'].items():
        cur=result['sources'][tag]
        require(m['coverage']['index_sha256']==cur['sha256'] and
                m['coverage']['contract_sha256']==cur['contract'] and
                m['coverage']['completed_blocks']==cur['completed']==cur['total'],'Incomplete or different measured rule')
        for role in ('minimum','saddle'):
            r=m['endpoints'][role]
            src=r['source'];original=old[role]['by_rule'][tag]
            data=z.read(r['member'])
            require(digest(data)==r['sha256'] and src['state']==original['state_sha256'] and
                    src['x']==original['x_sha256'] and r['C_mm']==original['C_mm'] and
                    r['expected_energy_J']==original['source_observables']['energy_J'] and src['blocks']==cur['total'],
                    'Different original well or saddle member')
            with np.load(BytesIO(data),allow_pickle=False) as bank:
                x,g=bank['x'],bank['physical_g']
                require(x.shape==g.shape==(6600,) and not np.any(x[added]) and
                        radial.digest(x[keep])==src['x'] and radial.digest(x)==r['embedded_x'] and
                        radial.digest(g)==r['complete_force'] and radial.digest(g[keep])==src['original_gradient'] and
                        np.max(abs(g[added]))==r['added_work_inf'] and
                        np.isclose(np.linalg.norm(g[added]),r['added_work_l2'],rtol=2e-14,atol=0),
                        'Different measured first variation or field')
            cur['endpoints'][role]={k:r[k] for k in ('C_mm','embedded_x','complete_force','member','sha256',
                'measured_energy_J','added_work_inf','added_work_l2','retained_witness_error','minimum_area_ratio')}
    result['work_report']=[REPORT,digest(raw)]
    result['stage']=report.get('stage','partial measured source')
    return result,raw


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    for key in ('grid-dir','out'):parser.add_argument('--'+key,required=True,type=Path)
    a=parser.parse_args()
    p=signed.read_registered([a.registration,a.sha256])
    physical=signed.read_registered(p['producer_request'])
    job=signed.read_registered(p['producer_job'])
    archive.original(signed.BASE/p['producer_entry'][0],p['producer_entry'][1])
    require(job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name and
            p['producer_request'][1] in job['args'],'Changed original work registration')
    old=signed.read_registered(physical['measured_pair'])
    a.out.mkdir(exist_ok=True,parents=True)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        target=Path(tmp)/'K81_actual_work.zip'
        archive.archive_download(p,target)
        with ZipFile(target) as z:
            report,raw=collect(z,p,physical,old)
    if raw is not None:(a.out/REPORT).write_bytes(raw)
    archive.save(a.out/'actual_K81_M13_field_work_and_completed_sources.json',report)


if __name__=='__main__':
    main()
