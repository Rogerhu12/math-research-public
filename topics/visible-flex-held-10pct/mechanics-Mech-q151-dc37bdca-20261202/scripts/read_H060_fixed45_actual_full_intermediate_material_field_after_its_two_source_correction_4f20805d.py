"""Read the actual 45-degree full-amplitude intermediate field of the 0.6 mm shell."""
import argparse
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H040_H080_actual_3009_intermediate_responses_on_30_degree_peak_fields_4f20805d as core

archive=core.archive
check=core.check
PRIMARY=('total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs')
AUX=('C_mm','S_mm','C_reaction_N','S_constraint_reaction_N','torque_Nm','projected_inf','projected_l2','qualified')


def original_reader(natural):
    text=inspect.getsource(core.read_case)
    # The H060 source bank keys the three actual full-amplitude fields by their rotation.
    edits=[("'fields/%s_a30_i%02d/'","'fields/%s_a45_i%02d/'",1),("str(3000+idx)","'45'",2),
           ("==(30,idx)","==(45,idx)",1),("record['degree']==30","record['degree']==45",1),
           ("dict(body=body,index=idx,degree=30","dict(body=body,index=idx,degree=45",1),
           ("previous['natural_reference']['old']['old_matrix_sha256']","natural",1)]
    for before,after,count in edits:
        check(text.count(before)==count,'Different original intermediate field reader')
        text=text.replace(before,after)
    env=dict(core.read_case.__globals__,natural=natural)
    exec(compile(text,__file__+'::single_H060_45','exec'),env)
    return env['read_case']


def read(a,p):
    a.base=archive.original.BASE
    physical=archive.original.registered(p['physical_plan'])
    job=archive.original.registered(p['job'])
    case=physical['control']
    previous=archive.curve.inputs.document(a,case['source_receipt'])
    owner=archive.curve.inputs.document(a,previous['original_producer_plan'])
    accepted=archive.curve.inputs.document(a,p['fine'])
    old=previous['controls']['45']
    report=p['archive']
    check(archive.curve.radial.sha(a.base/p['worker'][0])==p['worker'][1] and
          archive.curve.radial.sha(Path(core.__file__))==p['reader'] and
          job['script']==Path(p['worker'][0]).name and p['physical_plan'][1] in job['args'] and
          report['archive_name']=='q151-extension-'+str(report['run_id'])+'-1-'+job['name'],
          'Different physical request')
    check((case['body'],case['index'],previous['h_mm'])==('H060',0,.6) and
          previous['selected_controls']==[[45,0],[60,0],[90,0]] and 45 in previous['recovered_stationary_controls']
          and old['qualified'] and p['fine']['sha256']==old['original_response']['sha256'] and
          accepted['source_stationarity'] and accepted['actual_field']['iteration']==61 and
          (accepted['h_mm'],accepted['degree'],accepted['physical_coefficients'],accepted['measured_fixed_directions'])==(.6,45,3045,3037) and
          accepted['target_C_mm']==owner['C0_mm'] and accepted['actual_field']['x_sha256']==old['current']['x'] and
          accepted['actual_field']['g_sha256']==old['current']['g'],'Different accepted finer field or source bank')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as temp:
        path=Path(temp)/'completed.zip'
        archive.original.archived.archive_download(report,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            check(len(names)==len(z.infolist()),'Duplicate numerical member')
            ident,iref=core.doc(z,'intermediate_identity.json')
            check(ident==dict(request=p['physical_plan'][1],cases=[case],degrees=[45],dimensions=[2985,3009,3045],fixed_C_S=3001),
                  'Different actual intermediate control')
            raw,sref=core.doc(z,'H060_45_full_endpoint_intermediate_material_response.json')
            result=original_reader(owner['joint_matrix'])(z,case,previous,raw,p['physical_plan'][1])
            f=result['current']
            cursors={}
            for tag,count in (('G3',328),('G5',556)):
                name='fields/H060_a45_i00/sources/'+tag+'-128-'+f['x_sha256']+'.npz'
                if name not in names:
                    cursors[tag]=dict(present=False)
                    continue
                bank,ref=archive.arrays(z,name)
                with bank:
                    g=bank['gradient'];done=int(bank['done']);energy=bank['energy'].tolist()
                    check(g.shape==(3009,) and np.isfinite(g).all() and 0<=done<=count and
                          np.isfinite(energy).all(),'Different material source at the current intermediate field')
                    cursors[tag]=dict(present=True,member=ref,current_x=f['x_sha256'],gradient_sha256=core.raw(g),
                                      completed=done,total=count,source_contract=str(bank['contract']),
                                      complete=done==count,energy_J=energy)
            out={k:result[k] for k in ('body','degree','index','contract','target_C_mm','current','current_member','source',
                    'progress','stop','original_embedded_document','original_x','fine_x','natural_H0','stationary')}
            out.update(archive=report,identity_member=iref,summary_member=sref,previously_accepted_3045_field=accepted['actual_field'],
                       fine_source=p['fine'],saved_source_cursors=cursors,new_source_integrations=0,new_equilibria=0)
            if result['stationary']:
                out['response_member']=result['response_member']
                out['measured_sources']={}
                for tag in ('G3','G5'):
                    ob=result['measured_sources'][tag]
                    own=ob['current_force_provenance']
                    if 'member' in own:
                        check(cursors[tag]['complete'] and cursors[tag]['member']==result['signed_current_source_members'][tag]
                              and cursors[tag]['gradient_sha256']==own['gradient_sha256'],'Different qualified material force')
                    for key in PRIMARY:
                        check(result['actual_3009_to_actual_3045'][tag][key]['second']==accepted['measured_sources'][tag][key],
                              'Different finer-field observable '+tag+'/'+key)
                    out['measured_sources'][tag]={k:ob[k] for k in PRIMARY+AUX}
                for key in ('G3_to_G5','original_2985_to_3009','actual_3009_to_actual_3045'):
                    out[key]=result[key]
            dest=a.out/'H060_45_actual_full_intermediate_field_and_comparisons.json'
            dest.write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('request','out','grid-dir'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha',required=True)
    a=cli.parse_args()
    read(a,archive.original.registered([str(a.request),a.request_sha]))
