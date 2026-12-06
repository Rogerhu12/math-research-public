"""Read the two original middle-space fields, their fixed-control comparisons and their source cursors."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

check=archive.require
raw=archive.digest


def doc(z,name):
    body,ref=archive.raw(z,name)
    return json.loads(body),ref


def read_case(z,case,previous,record,request_sha):
    body,idx=case['body'],case['index']
    prefix='fields/%s_a30_i%02d/'%(body,idx)
    embedded,bref=doc(z,prefix+'original_embedded_state.json')
    ptr,pref=doc(z,prefix+'correction/progress.json')
    old=previous['controls'][str(3000+idx)]
    check(previous['body']==body and old['qualified'] and (old['degree'],old['index'])==(30,idx) and
          record['body']==body and record['degree']==30 and record['index']==idx and
          embedded['higher_material_field']['x_sha256']==old['current']['x'] and
          embedded['higher_material_field']['g_sha256']==old['current']['g'] and
          embedded['natural_H0']==previous['natural_reference']['old']['old_matrix_sha256'],
          'Different original and fine fields, or natural matrix')
    for tag,total in [('G3',328),('G5',556)]:
        base=embedded['source'][tag]
        src=previous['sources'][tag];native=base['original']
        check(src['completed']==src['total']==total and native['gradient_3045_sha256']==src['rows'][str(3000+idx)]['full_3045_g'] and
              native['original_field']==old['original_x'] and native['shared_source_sha256']==src['sha256'] and
              native['completed_blocks']==total and base['embedded_3009_x']==embedded['source']['G3']['embedded_3009_x'],
              'Different original displacement or material source')
    contract=archive.signature([request_sha,case,embedded['natural_H0'],embedded['source']['G3']['embedded_3009_x']])
    f=ptr['field']
    check(contract==embedded['contract']==record['contract']==ptr['contract'] and ptr['source']==record['current_source']
          and record['current']==f,'Different actual correction pointer')
    artifact,aref=archive.arrays(z,prefix+f['member'],f['sha256'])
    with artifact:
        x,g=artifact['x'],artifact['g']
        check(x.shape==g.shape==(3009,) and np.isfinite(x).all() and np.isfinite(g).all() and
              str(artifact['contract'])==contract and int(artifact['iteration'])==f['iteration'] and
              raw(x)==f['x_sha256'] and raw(g)==f['g_sha256'],'Different 3009-coordinate state')
    result=dict(body=body,index=idx,degree=30,contract=contract,target_C_mm=record['target_C_mm'],
                current=f,current_member=aref,source=ptr['source'],progress=pref,stop=record['stop'],
                original_embedded_document=bref,original_observed=embedded['observed'],original_sources=embedded['source'],
                original_x=old['original_x'],previous_fine=old['current']['member'],fine_x=old['current']['x'],
                fine_G5=old['response']['G5'],natural_H0=embedded['natural_H0'],stationary=record['stationary'])
    name=prefix+'material_midpoint_responses.json'
    if name in z.namelist():
        response,rref=doc(z,name)
        check(response['contract']==contract and response['actual_field']==f and
              response['physical_coefficients']==3009 and response['measured_fixed_directions']==3001 and
              response['source_stationarity']==record['stationary'],'Different intermediate response')
        result['response_member']=rref
        result['measured_sources']=response['measured_sources']
        if record['stationary']:
            check(record['actual_field']==f and all(response['measured_sources'][tag]['qualified'] for tag in ('G3','G5')) and
                  record['G3_to_G5']==response['between_two_integrations'],'Different accepted dual-source comparison')
            for tag in ('G3','G5'):
                ob=response['measured_sources'][tag]
                own=ob['current_force_provenance']
                if 'member' in own:
                    table,ref=archive.arrays(z,prefix+own['member'],own['sha256'])
                    with table:
                        check(table['gradient'].shape==(3009,) and raw(table['gradient'])==own['gradient_sha256'] and
                              str(table['contract'])==own['coverage']['contract'] and
                              int(table['done'])==own['coverage']['blocks']==(328 if tag=='G3' else 556) and
                              Path(own['member']).name.endswith('-'+f['x_sha256']+'.npz'),'Different final same-field source')
                    result.setdefault('signed_current_source_members',{})[tag]=ref
                else:
                    check(f['x_sha256']==embedded['source'][tag]['embedded_3009_x'],
                          'Different embedded field for an original reused gradient')
            for key in ('G3_to_G5','original_2985_to_3009','actual_3009_to_actual_3045'):
                result[key]=record[key]
    else:
        check(not record['stationary'],'Missing accepted response')
    return result


def main(a):
    a.base=archive.original.BASE
    p=archive.original.registered([str(a.request),a.request_sha])
    physical=archive.original.registered(p['physical_plan'])
    check(archive.curve.radial.sha(a.base/p['worker'][0])==p['worker'][1] and
          [(c['body'],c['index']) for c in physical['cases']]==[('H040',3),('H080',0)],'Different producer')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'two_original_fields.zip'
        archive.original.archived.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            check(len(z.namelist())==len(set(z.namelist())),'Duplicate source member')
            identity,iref=doc(z,'intermediate_identity.json')
            summary,sref=doc(z,'two_30_degree_intermediate_material_responses.json')
            check(identity==dict(request=p['physical_plan'][1],cases=physical['cases'],degrees=[30],
                  dimensions=[2985,3009,3045],fixed_C_S=3001) and set(summary)=={'H040','H080'},'Different actual middle-space archive')
            receipt=dict(archive=p['archive'],identity=iref,summary=sref,controls={},new_equilibria=0,new_source_integrations=0)
            for case in physical['cases']:
                key=case['body'];previous=archive.curve.inputs.document(a,case['source_receipt'])
                result=read_case(z,case,previous,summary[key],p['physical_plan'][1])
                fname=key+'_3009_actual_response.json'
                archive.curve.save_summary(a.out/fname,result)
                receipt['controls'][key]=dict(index=case['index'],stationary=result['stationary'],stop=result['stop'],
                    iteration=result['current']['iteration'],x=result['current']['x_sha256'],g=result['current']['g_sha256'],
                    member=fname,bytes=(a.out/fname).stat().st_size,sha256=archive.curve.radial.sha(a.out/fname))
            archive.curve.save_summary(a.out/'two_actual_3009_fields_and_members.json',receipt)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('out','grid-dir','request'):parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    main(parser.parse_args())
