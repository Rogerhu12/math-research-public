"""Measure the unresolved zero-degree membrane-energy candidate at its saved eighth control."""
from copy import copy
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_H010_H020_zero_angle_curves_from_own_saved_fields_4f20805d as zero
import read_H010_fixed45_iteration80_with_original_natural_blocks_and_physical_rows_4f20805d as frame

archive=frame.original.archive
shared,radial,require=zero.shared,zero.radial,zero.require
translate=frame.physical.translate
bind=shared.held.native.bind


def restore(a,tmp,index,record,new_plan):
    if a.resume:
        child=copy(a);child.plan_sha=new_plan
        identity=bind(zero.restore,__file__=__file__)(child,tmp)
        require(identity['contract']==index['contract'],'Different resumed curve')
        return identity
    state=record['state'];current=state['current']
    signed=index['archive']
    path=tmp/'actual_H010_fixed_zero.zip'
    shared.received.source.archive_download(signed,path)
    try:
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Repeated numerical member')
            def take(ref):
                name=ref['member']
                data,got=archive.raw(z,name,ref['sha256'])
                require(got=={k:ref[k] for k in got},'Different archived member')
                archive.store(a.out/name,data)
                return data
            identity=json.loads(take(index['original_identity']))
            require(identity['contract']==archive.signature(identity['inputs'])==index['contract'] and
                    identity['inputs']['plan']==a.plan_sha and identity['inputs']['degree']==0 and
                    identity['inputs']['original_fields']['8']==state['original_x'] and
                    state['contract']==archive.signature([index['contract'],8,state['original_x']]),
                    'Different original control or material source')
            for tag,total in [('G3',328),('G5',556)]:
                ref=index['sources'][tag]
                take(ref)
                with np.load(a.out/ref['member'],allow_pickle=False) as bank:
                    require(int(bank['done'])==ref['completed']==total and str(bank['contract'])==ref['contract'] and
                            bank['added_work'].shape==(23,60),'Incomplete original fixed-amplitude force bank')
            ptr=json.loads(take(current['progress']))
            take(current['member'])
            with np.load(a.out/current['member']['member'],allow_pickle=False) as saved:
                require(str(saved['contract'])==ptr['contract']==state['contract'] and
                        ptr['source']==current['source']=='G3' and
                        int(saved['iteration'])==current['iteration']==ptr['field']['iteration']==7 and
                        saved['x'].shape==saved['g'].shape==(3045,) and
                        radial.digest(saved['x'])==current['x']==ptr['field']['x_sha256'] and
                        radial.digest(saved['g'])==current['g']==ptr['field']['g_sha256'] and
                        float(saved['energy_N_mm'])/1000.==current['energy_J'] and
                        current['member']['sha256']==ptr['field']['sha256'],'Different seventh accepted iterate')
            cursors={}
            for rule in identity['inputs']['source_rules']:
                order,nt=rule['order'],rule['nt']
                tag='G'+str(order)
                name='fields/i08/sources/'+tag+'-'+str(nt)+'-'+current['x']+'.npz'
                if name not in names:
                    require(order==5,'Missing completed G3 source at the current field')
                    cursors[tag]=dict(completed_blocks=0,member=None)
                    continue
                buf,ref=archive.raw(z,name)
                archive.store(a.out/name,buf)
                with np.load(a.out/name,allow_pickle=False) as saved:
                    done=int(saved['done'])
                    require(saved['gradient'].shape==(3045,) and np.isfinite(saved['gradient']).all() and
                            0<done<=(328 if order==3 else 556),'Different physical source cursor')
                    if order==3:
                        require(done==328 and radial.digest(saved['gradient'])==current['g'],
                                'Different completed G3 source at the actual seventh iterate')
                    cursors[tag]=dict(completed_blocks=done,member=ref,source_contract=str(saved['contract']))
            zero.radial.save(a.out/'original_seventh_iterate_and_partial_sources.json',
                dict(archive=signed,field=current,control_contract=state['contract'],source_cursors=cursors,
                     original_stop=index['original_stops']['incomplete.json']))
            return identity
    finally:
        path.unlink(missing_ok=True)


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Different original physical solver')
    index=shared.document(a,p['index'])
    record=shared.document(a,p['control'])
    fine=zero.inputs.document(a,p['previous_fine_comparisons'])
    near=zero.inputs.document(a,p['previous_intermediate_comparisons'])
    current=record['state']['current']
    plan=shared.document(a,index['producer_plan'])
    require(index['selected_controls']==list(zero.inputs.TARGETS) and index['producer_plan']==index['curve_plan'] and
            plan['body']=='H010' and plan['degree']==0 and plan['h_mm']==.1 and record['control']==8 and
            p['control'][1]==index['control_files']['8']['sha256'] and index['archive']==fine['original_physical_archive'] and
            index['original_stops']['incomplete.json']['reason']=='Reached physical read budget at G5-128-'+current['x']+'.npz' and
            current['iteration']==7 and not record['state']['qualified'] and
            next(row for row in fine['partial_controls'] if row['index']==8)['current']==current,
            'Different unresolved membrane candidate or original fine field')
    anchors={r['index']:r for r in fine['rows'] if r['index'] in (6,7,24)}
    for i in (6,7):
        row=next(row for row in near['controls'] if row['control']==i)
        require(row['actual_3045']['field']['x']==anchors[i]['field']['x'] and
                row['G5_values_and_comparisons']['membrane_J'][2]==anchors[i]['G5']['membrane_J'] and
                row['G5_values_and_comparisons']['membrane_J'][5][2],'Different previously verified peak neighbor')
    child=copy(a)
    child.plan=a.base/index['producer_plan'][0]
    child.plan_sha=index['producer_plan'][1]
    def previous(case,root):
        return restore(case,root,index,record,a.plan_sha)
    def summary(path,value):
        value['new_controls']=[8]
        value['pending']=[] if value['results'].get('8',{}).get('stationary') else [8]
        zero.save_summary(path,value)
    order='order = complete+[i for i in rest if qualified(i)]+[i for i in rest if not qualified(i)]'
    execute=translate(zero.run,[(order,'order = [8]')],restore=previous,save_summary=summary)
    def original_rows(unused,request,root):
        return execute(child,plan,root)
    with patch.object(frame.original,'run',original_rows):
        frame.run(a,zero.inputs.document(a,p['row_replay']),tmp)
    path=a.out/'fields/i08/material_midpoint_responses.json'
    if path.is_file():
        value=json.loads(path.read_bytes())
        if value['source_stationarity']:
            actual=value['measured_sources']['G5']
            samples={str(i):dict(x_sha256=row['field']['x'],C_mm=row['C_mm'],G5=row['G5'])
                     for i,row in anchors.items()}
            samples['8']=dict(x_sha256=value['actual_field']['x_sha256'],C_mm=value['target_C_mm'],
                              G5={k:actual[k] for k in zero.METRICS})
            radial.save(a.out/'measured_zero_phase_membrane_energy_window.json',dict(
                actual_i8_sha256=radial.sha(path),samples=samples,
                i8_minus_i7_membrane_J=actual['membrane_J']-anchors[7]['G5']['membrane_J'],
                i8_minus_i24_membrane_J=actual['membrane_J']-anchors[24]['G5']['membrane_J'],
                scope='Measured fixed controls on the same H.1, zero-degree path.'))


if __name__=='__main__':
    bind(shared.held.joint.main,run=run)()
