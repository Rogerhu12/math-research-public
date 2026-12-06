"""Read the H010/90 third-control continuation and the H020/45 intermediate full amplitude."""
import argparse
from copy import copy
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_H040_resumed_positive_controls_and_H020_resumed_60_intermediate_field_4f20805d as resumed

middle=resumed.middle
archive=middle.archive
require=resumed.require


def middle45(a,case):
    source=inspect.getsource(resumed.full)
    for before,after,count in [
        ("previous['identity']['degree'] == 60","previous['identity']['degree'] == 45",1),
        ('actual_60_intermediate_after_80','actual_45_intermediate_after_80',3),
        ("        (entry,'            continuation", """        ('(.2, 60, 0)', '(.2, 45, 0)'),
        ('original_H020_a60_middle.zip', 'original_H020_a45_middle.zip'),
        ('H020_fixed60_full_intermediate_material_response.json', 'H020_fixed45_full_intermediate_material_response.json'),
        ('degree=60, h_mm=.2', 'degree=45, h_mm=.2'),
        ('target=dict(degree=60, target_mm=', 'target=dict(degree=45, target_mm='),
        (entry,'            continuation""",1)]:
        require(source.count(before)==count,'Different original 3009 continuation receiver')
        source=source.replace(before,after)
    scope=dict(resumed.full.__globals__)
    exec(compile(source,__file__+'::H020_45','exec'),scope)
    return scope['full'](a,case)


def inspect_90(a,p,z):
    physical=archive.original.registered(p['resumed_request'])
    job=archive.original.registered(p['resumed_job'])
    index=archive.curve.inputs.document(a,physical['source_index'])
    original=archive.curve.inputs.document(a,physical['third_state'])
    before=original['current']
    require(job['script']==Path(p['resumed_worker'][0]).name and p['resumed_request'][1] in job['args']
            and p['archive']['archive_name'].endswith('-1-'+job['name'])
            and archive.curve.radial.sha(a.base/p['resumed_worker'][0])==p['resumed_worker'][1]
            and index['original_bank']==[0,2,3,4,5,24] and index['unresolved_requested_controls']==[3]
            and index['controls']['3']['current']==before and index['physical_archive']==physical['archive']
            and before['iteration']==82 and before['source']=='G3' and not original['qualified'],
            'Different 90-degree source selection or earlier third control')
    names=set(z.namelist())
    require(len(names)==len(z.infolist()),'Duplicate original material archive member')
    doc=lambda name:middle.document(z,name)
    out=dict(archive=p['archive'],producer=p['resumed_worker'],request=p['resumed_request'],previous_field=before,
        stationary=False,original_source_cursors=original['source_cursors'],new_source_integrations=0,new_equilibria=0)
    for key in ('incomplete.json','failure_small.json'):
        if key in names:out.setdefault('original_stops',{})[key]=doc(key)[0]
    screen='two_saved_90_degree_G3_states_at_controls_2_and_5.json'
    if screen in names:
        analysis,record=doc(screen)
        require(analysis['degree']==90 and analysis['h_mm']==.1 and analysis['new_equilibria']==analysis['new_integrations']==0,
                'Different passive material comparison')
        if 'accepted_references' in analysis:
            for i in ('0','4'):
                fine=archive.curve.inputs.document(a,physical['measured_comparison_fields'][i])
                for tag,values in analysis['accepted_references'][i].items():
                    require(fine['measured_sources'][tag]['qualified'] and all(fine['measured_sources'][tag][k]==v
                            for k,v in values.items()),'Different qualified comparison response')
        for i,row in analysis['controls'].items():
            require(i in ('2','5') and row['current_source']=='G3' and row['field']['iteration']==80 and
                    not row['stationary_on_both_sources'],'Different unqualified field')
            if 'G3' in row:
                require(row['completed_blocks']==row['total_blocks']==328 and row['source_available'] and
                        all(all(row['G3'][k]-value==row['difference_from_accepted_G3'][known][k]
                          for k,value in ref['G3'].items()) for known,ref in analysis['accepted_references'].items()),
                        'Different original unrelaxed G3 measurement or difference')
        out['passive_candidate_comparison']=analysis
        out['passive_candidate_member']=record
    marker='third_control_original_source_resume.json'
    if marker not in names:
        return dict(out,stage='original source restoration did not record completion')
    restored,out['restoration_member']=doc(marker)
    expected=dict(source=index['physical_archive'],control=3,degree=90,previous_iteration=82,
                  previous_x=before['x'],previous_gradient=before['g'],completed_G3=328,completed_G5=445,remaining_G5=111)
    require(restored==expected,'Different saved source continuation')
    ident,out['identity_member']=doc('curve_identity.json')
    require(ident['contract']==index['contract']==archive.signature(ident['inputs']) and
            ident['inputs']['original_fields']['3']==original['original_x'] and
            (ident['inputs']['body'],ident['inputs']['degree'],ident['inputs']['h_mm'])==('H010',90,.1),
            'Different 90-degree curve or original field')
    for tag,limit in [('G3',328),('G5',556)]:
        reg=index['source_banks'][tag]
        bank,ref=archive.arrays(z,reg['member'],reg['sha256'])
        with bank:
            require(ref['bytes']==reg['bytes'] and int(bank['done'])==reg['completed']==limit and
                    bank['added_work'].shape==(6,60) and bank['missing_old_g'].shape==(6,2985)
                    and str(bank['contract'])==reg['contract'],'Different original six-row source bank')
    prefix='fields/i03/'
    state,out['progress_member']=doc(prefix+'correction/progress.json')
    f=state['field']
    contract=archive.signature([ident['contract'],3,original['original_x']])
    require(state['contract']==contract==original['contract'] and f['iteration']>=82,'Different measured correction')
    bank,ref=archive.arrays(z,prefix+f['member'],f['sha256'])
    with bank:
        require(int(bank['iteration'])==f['iteration'] and str(bank['contract'])==contract and
                bank['x'].shape==bank['g'].shape==(3045,) and archive.digest(bank['x'])==f['x_sha256']
                and archive.digest(bank['g'])==f['g_sha256'],'Different saved 3045 field or force')
    out.update(stage='saved material field',current=f,current_member=ref,source=state['source'],source_cursors={})
    for tag,total in [('G3',328),('G5',556)]:
        name=prefix+'sources/'+tag+'-128-'+f['x_sha256']+'.npz'
        row=dict(available=name in names,total=total)
        if name in names:
            bank,ref=archive.arrays(z,name)
            with bank:
                done=int(bank['done'])
                require(0<=done<=total and bank['gradient'].shape==(3045,) and np.isfinite(bank['gradient']).all(),
                        'Different current source coverage')
                row.update(completed=done,gradient_sha256=archive.digest(bank['gradient']),member=ref,contract=str(bank['contract']))
                if f['x_sha256']==before['x']:
                    old=original['source_cursors'][tag]
                    require(row['contract']==old['contract'] and done>=old['completed'],'Lost earlier measured source')
        out['source_cursors'][tag]=row
    name=prefix+'material_midpoint_responses.json'
    if name in names:
        detail,out['response_member']=doc(name)
        require(detail['contract']==contract and detail['degree']==90 and detail['h_mm']==.1 and
                detail['physical_coefficients']==3045 and detail['measured_fixed_directions']==3037
                and detail['original_2985_parent']['x_sha256']==original['original_x'],'Different measured response')
        if detail['source_stationarity']:
            require(detail['actual_field']==f and set(detail['measured_sources'])=={'G3','G5'},'Different final field')
            for tag,ob in detail['measured_sources'].items():
                row=out['source_cursors'][tag]
                own=ob['current_force_provenance']
                require(ob['qualified'] and ob['projected_inf']<=2.e-5 and row['completed']==row['total']==own['coverage']['blocks']
                        and row['gradient_sha256']==own['gradient_sha256'] and row['contract']==own['coverage']['contract']
                        and row['member']['member']==prefix+own['member'] and row['member']['sha256']==own['sha256'],
                        'Different qualified material-force member')
            out.update(stationary=True,stage='third control stationary on both measured sources')
        archive.store(a.out/'H010_fixed90_i03_material_response.json',z.read(name))
    return out


def main(a):
    p=archive.original.registered([str(a.request),a.request_sha])
    a.base=archive.original.BASE
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    completed={}
    for key in ('H010_90_i03','H020_45_i00'):
        child=copy(a);child.out=a.out/key;child.grid_dir=a.grid_dir/key
        child.out.mkdir(exist_ok=True);child.grid_dir.mkdir(exist_ok=True)
        try:
            if key=='H010_90_i03':
                with TemporaryDirectory(dir=child.grid_dir) as tmp:
                    path=Path(tmp)/'numerical.zip'
                    archive.original.archived.archive_download(p[key]['archive'],path)
                    with ZipFile(path) as z:result=inspect_90(child,p[key],z)
                file=child.out/'actual_90_third_material_field.json'
                archive.curve.save_summary(file,result)
                completed[key]=dict(file=file.name,sha256=archive.curve.radial.sha(file))
            else:
                completed[key]=middle45(child,p[key])
        except Exception as exc:
            import traceback
            completed[key]=dict(error=type(exc).__name__,reason=str(exc),trace=traceback.format_exc()[-3200:])
        archive.curve.save_summary(a.out/'two_actual_resumed_fields.json',completed)
    require(all('error' not in row for row in completed.values()),'A numerical archive could not be read')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('request','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    main(cli.parse_args())
