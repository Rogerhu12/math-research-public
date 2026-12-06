"""Recover the actual K81/M13 local fold or its saved source cursor after the 115-block restart."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a30_K81_M13_measured_fold_and_native_frame_in_the_same_archive_4f20805d as previous

archive, signed, require = previous.archive, previous.signed, previous.require
TAGS = ('G3', 'G5')


def comparison(first, second):
    return dict(first=first, second=second, absolute_difference=abs(second-first),
                relative_to_second=abs(second-first)/abs(second), passes_2pct=abs(second-first)<=.02*abs(second))


def run(a, p):
    archive.original(Path(previous.__file__),p['original_reader'])
    archive.original(signed.BASE/p['resumed_worker'][0],p['resumed_worker'][1])
    resume = signed.read_registered(p['resumed_request'])
    job = signed.read_registered(p['resumed_job'])
    original = signed.read_registered(resume['physical_registration'])
    physical = signed.read_registered(original['producer_request'])
    old_job = signed.read_registered(original['producer_job'])
    prior = signed.read_registered(resume['measured_report'])
    native = signed.read_registered(resume['native'])
    start = resume['progress']
    zreg = p['archive']
    require(resume['case']=='K81_M13' and job['script']==Path(p['resumed_worker'][0]).name and
            p['resumed_request'][0] in job['args'] and p['resumed_request'][1] in job['args'] and
            zreg['archive_name']=='q151-extension-'+str(zreg['run_id'])+'-1-'+job['name'] and
            resume['contract']==prior['identity']['contract'] and
            (start['phase'],start['completed'],start['total'])==('full_section',115,556) and
            native['complete'] and native['matrix']['dimension']==6600,
            'Different continued K81/M13 source, predecessor or registered natural frame')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    small = dict(archive=zreg,resumed_request=p['resumed_request'],original_request=original['producer_request'],
                 starting_source=start,original_M11_h_mm=physical['old_h_mm'],original_M11_C_mm=physical['old_C_mm'],
                 native_frame=resume['native'],measured_centers={},new_equilibria=0,new_integrations=0)
    with TemporaryDirectory(dir=a.grid_dir) as root:
        file=Path(root)/'resumed_K81_fold.zip'
        archive.archive_download(zreg,file)
        with ZipFile(file) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Repeated physical archive member')
            marker='actual_original_material_continuation.json'
            if marker not in names:
                small.update(stage='original source restoration not recorded',stops={
                    n:json.loads(z.read(n)) for n in ('failure_small.json','incomplete.json','physical_stop.json') if n in names})
                archive.save(a.out/'actual_K81_M13_fold_after_G5_continuation.json',small)
                return
            raw=z.read(marker)
            actual=json.loads(raw)
            require(actual['source']==original and actual['physical_contract']==resume['contract'] and
                    actual['starting_source']==start and actual['original_report']==resume['measured_report'] and
                    actual['restored_material_members']>0,'Different restored 115-block G5 source')
            small['continuation']=dict(member=marker,sha256=hashlib.sha256(raw).hexdigest(),
                restored_material_members=actual['restored_material_members'],
                restored_members_sha256=actual['restored_members_sha256'])
            original_owner=dict(original,**{k:v for k,v in zreg.items() if k in
                ('run_id','job_id','archive_id','archive_name','archive_bytes','archive_sha256','source_commit')})
            result=previous.collector()(z,physical,original_owner,old_job)
            require(result['contract']==resume['contract'] and
                    (result['K'],result['M'],result['physical'],result['fixed_C_S'])==(81,13,6600,6592),
                    'Different measured physical fold')
            small.update(stage=result.get('status','source in progress'),contract=result['contract'],
                original_report_sha256=result.get('report_sha256'),stops=result['stops'],
                measured_centers=result['measured_centers'],latest_trials=[{key:value for key,value in trial.items()
                    if key in ('order','h_mm','C_mm','npz_sha256','x_sha256','source_parent','state','r_N','k_N_per_mm')}
                    for trial in result['trials']])
            if 'G3' in result['measured_centers']:
                require(result['measured_centers']['G3']['npz_sha256']==start['parent']['state_sha256'] and
                        result['measured_centers']['G3']['x_sha256']==start['parent']['x_sha256'],
                        'Different measured G3 predecessor')
            if result.get('status')=='two_source_local_fold_candidates':
                g5=result['measured_centers']['G5']
                require(result['local_fold_h_mm']==g5['h_mm'] and g5['physical_rank']['fold_rank_resolved'],
                        'Different measured local G5 fold')
                small.update(local_fold_h_mm=g5['h_mm'],local_fold_C_mm=g5['C_mm'],
                    h_M11_to_M13=comparison(physical['old_h_mm'],g5['h_mm']),
                    C_M11_to_M13=comparison(physical['old_C_mm'],g5['C_mm']),
                    adjacent_M11_M13=result['adjacent_M11_M13'],source_G3_G5_at_same_h_C=result['source_G3_G5_at_same_h_C'],
                    source_h_relative_difference=result['source_h_relative_difference'],
                    source_C_relative_difference=result['source_C_relative_difference'],
                    source_h_pass_2pct=result['source_h_pass_2pct'],
                    local_source_linear_h_envelope_mm=result['local_source_linear_h_envelope_mm'])
            small['source_sections']={}
            for node,group in result['source_cursors'].items():
                state=group.get('state',{})
                if state.get('fixed_section_D_sha256'):
                    require(state['fixed_section_D_sha256']==native['D_sha256'] and
                            state['one_mm_radial_lift_sha256']==native['one_mm_radial_lift_sha256'],
                            'Different material section or radial lift')
                curves={kind:entry for kind,entry in group.items() if kind in ('full_section','directional_derivatives')}
                small['source_sections'][node]=dict(state=state.get('checkpoint_sha256'),x=state.get('x_sha256'),
                    progress_sha256=state.get('progress_sha256'),source_indices=curves)
                if result.get('status')!='two_source_local_fold_candidates':
                    member='source_cursors/'+node.replace('/','_')+'.json'
                    archive.save(a.out/member,group)
                    raw=(a.out/member).read_bytes()
                    small['source_sections'][node]['details']=dict(member=member,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    archive.save(a.out/'actual_K81_M13_fold_after_G5_continuation.json',small)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    args=parser.parse_args()
    run(args,signed.read_registered([args.registration,args.sha256]))
