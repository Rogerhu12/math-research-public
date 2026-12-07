"""Receive the single 125-degree run, its measured material sources and the signed incoming window."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import read_H060_fixed_free_4131_measured_controls_toward_120_after_its_105_degree_field_4f20805d as prior

history, high, compact, require = prior.history, prior.high, prior.compact, prior.require
COMPARISONS = 'H060_110_115_120_original_material_and_surface_differences.json'
PARENT_MARKER = 'actual_120_parent_for_single_125_control.json'


def source_axes(doc):
    return {label:{**{k:v[k] for k in ('rule','projected_inf','stationary','projected_gradient_sha256','shell_gradient_sha256')},
           'comparison':v['quantities']} for label,v in doc['separate_source_axes'].items()}


def copy_incoming(z, names, folder, req, old):
    if COMPARISONS not in names:
        return None
    data=z.read(COMPARISONS)
    require(len(data)<100000, 'Oversized original three-control comparison')
    table=json.loads(data)
    require(table['archive']==old['archive'] and table['measured_120']==req['measured_120'] and
            table['new_integrations']==0 and [r['index'] for r in table['controls']]==[22,23,24],
            'Different original 110, 115 and 120 degree comparison')
    checked_members=[]
    for r,v in zip(old['added_controls'],table['controls']):
        axes=r['additional_field_readbacks']
        require(v['degree']==r['theta_deg'] and v['endpoint']==r['endpoint'] and v['member']==axes['complete'] and
                v['primary_gradient']==r['material_gradient'] and v['primary_rule']==r['source_rule'] and
                v['primary_projected_inf']==r['projected_inf'] and
                all(all(v['material_axes'][tag][k]==value for k,value in measured.items())
                    for tag,measured in axes['sources'].items()), 'Different incoming source field')
        ref=v['member']
        if ref['member'] not in names:
            continue
        raw=z.read(ref['member'])
        require((len(raw),history.digest(raw))==(ref['bytes'],ref['sha256']), 'Changed original 314 readback')
        item=json.loads(raw)
        def comparison(axis):
            pieces={}
            for key,vv in axis['items'].items():
                delta=vv.get('absolute_difference',vv.get('abs_difference'))
                pieces[key]=[vv['coarse'],vv['fine'],delta,vv['relative_to_fine']]
            return dict({k:x for k,x in axis.items() if k!='items'},items=pieces)
        require(v['face_axes']=={k:comparison(x) for k,x in item['face_sampling'].items()} and
                v['fine_envelope']==item['fine_envelope'] and v['grid']==item['grid'] and
                all(v['material_axes'][k]['comparison']==comparison(x['quantities'])
                    for k,x in item['separate_source_axes'].items()),'Changed original material or face differences')
        checked_members.append(ref['member'])
    (folder/COMPARISONS).write_bytes(data)
    return dict(member=COMPARISONS,bytes=len(data),sha256=history.digest(data),
                matching_source_members_in_this_archive=checked_members)


def receive_history(z,p,req,old,tmp,out):
    marker,identity=high.recorded(z,PARENT_MARKER)
    end=old['added_controls'][-1]
    actual=marker['parent']
    require(marker['archive']==req['source_archive']==old['archive'] and marker['through_index']==25 and
            marker['measured']==req['measured_120'] and marker['pointer']==old['raw_pointer'] and
            actual['endpoint']==old['last_accepted_endpoint']==end['endpoint'] and
            (actual['x_sha256'],actual['d_sha256'],actual['raw_material_g'])==(end['x'],end['d'],end['material_gradient']),
            'Different received 120-degree field or G5 gradient')
    reader=FunctionType(high.h6.__code__,dict(high.h6.__globals__,validate_worker=lambda config:req),
                        high.h6.__name__,high.h6.__defaults__,high.h6.__closure__)
    reader(z,dict(p,registration=p['request']),tmp)
    doc=json.loads((tmp/'chronological_readback.json').read_bytes())
    rows=[]
    for piece in doc['accepted_parts']:
        raw=(tmp/piece['member']).read_bytes()
        require((len(raw),history.digest(raw))==(piece['bytes'],piece['sha256']) and piece['first']==len(rows),
                'Changed verified chronological segment')
        rows.extend(json.loads(raw))
    n=len(rows)
    require(n in (25,26) and n==doc['accepted_count'] and doc['received_input_controls']==25 and
            old['accepted_count']==25 and doc['physical_model']==req['physical_model'] and
            doc['coordinates']==old['coordinates'] and all(rows[v['index']][k]==v[k] for v in old['added_controls']
                for k in ('endpoint','x','d','operator','source_step_sha256','material_gradient','observed')),
            'Different incoming fixed-gap window')
    pointer,ref=high.recorded(z,'source_path_progress.json')
    require(ref==doc['original_pointer'],'Changed current pointer')
    out.update(stage='accepted 125-degree control' if n==26 else 'measured through 120 degrees',
               accepted_count=n,added_count=n-25,actual_125=None,verified_parent=identity,original_pointer=ref,
               pending=doc['next_candidates'],axis_work=prior.axis_work(z,req['physical_model']),original_search=doc['existing_search'],
               coordinates=doc['coordinates'],physical_model=doc['physical_model'])
    if n==26:
        row=rows[25]
        require(row['source_predecessor']==end['endpoint'] and abs(row['theta_deg']-125)<1e-10,
                'Changed 125-degree predecessor or control')
        obs=json.loads(z.read('source_step_025.json'))['actual']
        row.update(proper_pose=obs['proper_pose'],constraint_residual=obs['constraint_residual'],source_rule=obs['source_rule'])
        measured=prior.measured_reads(z,pointer,row)
        if 'complete' in measured:
            k=measured['complete']['member']
            full=json.loads(z.read(k))
            row.update(source_axes=source_axes(full),face_axes=full['face_sampling'],fine_envelope=full['fine_envelope'],
                       face_grid=full['grid'],source_member=measured['complete'])
        else:
            row['partial_sources_and_face']={}
            for role,f in measured['partial'].items():
                part=json.loads(z.read(f['member']))
                row['partial_sources_and_face'][role]=dict(member=f,
                    values={k:part[k] for k in ('rule','projected_inf','stationary','projected_gradient_sha256',
                        'shell_gradient_sha256','quantities','face_sampling','fine_envelope','grid') if k in part})
        out['actual_125']=row
    angular=rows[23:26]
    out['torque_window']={}
    for key in ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
        torque=[r['observed'][key] for r in angular]
        out['torque_window'][key]=dict(degrees=[r['theta_deg'] for r in angular],signed_Nm=torque,
            change_abs_115_to_120_Nm=abs(torque[1])-abs(torque[0]),
            change_abs_120_to_125_Nm=abs(torque[2])-abs(torque[1]) if n==26 else None,
            falls_after_120=abs(torque[2])<abs(torque[1]) if n==26 else None)


def main(a):
    p=compact.signed([str(a.plan),a.plan_sha256])
    require(isinstance(p.get('archive'),dict),'Bind the completed physical archive before executing this reader')
    req,args=history.verify_request(p)
    old=compact.signed(req['measured_120'])
    require(req['through_index']==25 and args[args.index('--through-index')+1]=='25' and
            args[args.index('--plan-sha256')+1]==req['physical_plan_sha256'] and args[args.index('--release-action')+1]=='register' and
            req['successor_implementations'][Path(p['worker'][0]).name]==p['worker'][1] and
            old['archive']==req['source_archive'] and req['measured_120']==p['measured_120'] and
            all(history.digest((compact.BASE/k).read_bytes())==digest for k,digest in p['readers']),
            'Different original one-control solver or signed history')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    dst=a.out/'actual_H060_fixed_free_125_after_the_measured_120.json'
    out=dict(archive=p['archive'],producer=p['worker'],registration=p['request'],measured_120=p['measured_120'],
             previously_accepted=25,accepted_count=None,added_count=None,actual_125=None,torque_window=None,
             new_integrations=0,new_equilibria=0)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp=Path(folder);path=tmp/'original.zip'
        compact.held.archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate numerical archive member')
            out['actual_stops']={}
            for name in sorted(names):
                b=Path(name).name
                if name.endswith('.json') and (b.startswith('failure') or b in ('incomplete.json','unresolved.json','selection.json','prefix_complete.json')):
                    value,ref=high.recorded(z,name)
                    out['actual_stops'][name]=dict(ref,record={k:value[k] for k in ('stage','type','message','error','reason','index','through') if isinstance(value,dict) and k in value})
            out['incoming_material_and_face_comparisons']=copy_incoming(z,names,a.out,req,old)
            out['direction_events']=prior.direction_events(z,names)
            needed={PARENT_MARKER,'source_path_progress.json','received_4131_archive_count.json','original_4131_archive_prefix_and_search.json'}
            if needed<=names:
                try:
                    receive_history(z,p,req,old,tmp,out)
                except Exception as exc:
                    out.update(stage='verification of the measured archive stopped',accepted_count=None,
                               added_count=None,actual_125=None,torque_window=None,archive_read_error=str(exc))
                    compact.save(dst,out)
                    raise
            else:
                out.update(stage='bounded 125-degree restart not fully restored',missing_restart_records=sorted(needed-names))
    compact.save(dst,out)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for flag in ('plan','out','grid-dir'):cli.add_argument('--'+flag,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    main(cli.parse_args())
