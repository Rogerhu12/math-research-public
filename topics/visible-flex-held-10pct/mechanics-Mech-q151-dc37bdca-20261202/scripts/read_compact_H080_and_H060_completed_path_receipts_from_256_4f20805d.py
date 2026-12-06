"""Publish a compact engineering record from the two already verified held-path readbacks."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_H080_actual_held_path_short_archive_and_H060_high_order_continuation_4f20805d as received

require,digest,signed=received.require,received.digest,received.signed


def compact(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,separators=(',',':'),allow_nan=False)+'\n',encoding='utf8')


def loads(r):
    ob=r['observed']
    return [*ob['finger_N'],ob['upper_drive_torque_Nm'],ob['lower_drive_torque_Nm'],ob['drive_torque_Nm']]


def response(r):
    a=r['source_quadrature_peaks']
    return loads(r)+[r['amplitude_ratio'],r['membrane_J'],r['bending_J'],r['total_potential_J']]+[
        max(abs(a[k+'_min']),abs(a[k+'_max'])) for k in ('middle','exterior','interior')]


def one(z,names,key,request,out):
    prefix=key+'/'
    h,head=received.recorded(z,prefix+'chronological_readback.json')
    expected=request[key]['archive']
    n=h['accepted_count']
    require(h['archive']==expected and h['new_equilibria']==h['new_source_integrations']==0 and
        0<n<=145 and h['previously_published_controls']<=h['received_input_controls']<=n,
        'Different verified chronological history')
    rows=[]
    source_parts=[]
    for part in h['accepted_parts']:
        ref=dict(part,member=prefix+part['member'])
        block=received.checked(z,ref)
        require(part['first']==len(rows) and part['stop']==len(rows)+len(block),'Different signed node interval')
        for r in block:
            i=len(rows)
            require(r['index']==i and abs(r['theta_deg']-received.both_legs(i))<1e-10 and
                    (i==0 or r['source_predecessor']==rows[-1]['endpoint']),'Different chronological source predecessor')
            rows.append(r)
        source_parts.append(ref)
    require(len(rows)==n and rows[-1]==h['last_accepted'] and h['first_return_reached']==(n==145) and
        received.extrema(rows)==h['interval_extrema'],'Different measured terminal, observed extrema or closure status')
    # Every existing endpoint hash identifies the signed original coefficient container.
    # Other numerical members remain in the source parts and verified upstream archives.
    first=h['previously_published_controls']
    columns=['index','theta_deg','endpoint_sha256','opening_0_N','opening_1_N','upper_Nm','lower_Nm','total_Nm',
             'amplitude_ratio','membrane_J','bending_J','total_potential_J','middle_abs','exterior_abs','interior_abs']
    projected=[]
    for r in rows[first:]:
        projected.append([r['index'],r['theta_deg'],Path(r['endpoint']).stem,*response(r)])
    paired=[]
    for r in rows[73:]:
        t=rows[144-r['index']]
        require(abs(t['theta_deg']-r['theta_deg'])<1e-9,'Different returning control schedule')
        paired.append([t['index'],r['index'],r['theta_deg'],*[x-y for x,y in zip(response(r),response(t))]])
    differences={}
    if paired:
        for j,name in enumerate(columns[3:]):
            edge=max(paired,key=lambda r:abs(r[j+3]))
            differences[name]=dict(out_index=edge[0],return_index=edge[1],theta_deg=edge[2],return_minus_out=edge[j+3])
    sampled={}
    for i in sorted(set([0,n-1]+[j for j in (36,72,108,144) if j<n])):
        r=rows[i]
        sampled[str(i)]={k:r[k] for k in ('index','theta_deg','endpoint','x','d','operator','material_gradient',
              'source_predecessor','source_step_sha256','projected_inf','spectrum_classification')}
        sampled[str(i)]['response']=response(r)
        if 'comparison_to_first_coefficients' in r:
            sampled[str(i)]['comparison_to_first_coefficients']=r['comparison_to_first_coefficients']
    selected={}
    for idx,ref in h.get('measured_physical_members',{}).items():
        material_name=prefix+'original_physical/'+Path(ref['member']).name
        d,local=received.recorded(z,material_name)
        i=int(idx)
        require(d['index']==i and d['endpoint']==rows[i]['endpoint'] and d['actual']['x_sha256']==rows[i]['x'] and
                d['actual']['d_sha256']==rows[i]['d'],'Different independent check or shape registration')
        env=d['face']['fine_envelope']
        selected[idx]=dict(source=local,original_json=ref,shape=d['shape'],face_grid=d['face']['grid'],
            absolute_strains={k:env[k+'_max_abs_strain'] for k in ('middle','exterior','interior')},
            sources={k:dict(stationary=v['stationary'],projected_inf=v['projected_inf']) for k,v in d['source_axes'].items()})
    stops={}
    for name,ref in h['observed_stops'].items():
        where=prefix+'original_stops/'+name
        if where in names:
            doc,local=received.recorded(z,where)
            stops[name]=dict(original=ref,current=local,reason={k:doc[k] for k in ('type','exception','message','reason','error') if k in doc}
                             if isinstance(doc,dict) else None)
    base=rows[first-1]
    plan=dict(upstream=expected,physical_archive=h.get('physical_archive',expected),summary=head,
              checked_original_parts=source_parts,old_published_last={k:base[k] for k in ('index','theta_deg','endpoint','x','d')},
              original_pointer=h.get('original_pointer',h.get('original_pointer_sha256')),received_input_controls=h['received_input_controls'],
              accepted_count=n,previously_published_controls=first,new_accepted_count=n-first,first_return_reached=h['first_return_reached'],
              interval_extrema=h['interval_extrema'],selected_controls=sampled,source_and_shape=selected,observed_stops=stops,
              last_accepted=rows[-1],next_actual_candidates=h['next_candidates'],existing_search=h.get('existing_search'),
              matched_out_and_return_angles=len(paired),largest_same_control_differences=differences,
              added_columns=columns,added_controls=projected,new_source_integrations=0,new_equilibria=0)
    compact(out/(key+'_signed_path.json'),plan)
    return dict(accepted=n,previously_published=first,first_return=plan['first_return_reached'],
                index=rows[-1]['index'],theta_deg=rows[-1]['theta_deg'],endpoint=rows[-1]['endpoint'],
                opening=loads(rows[-1])[:2],total_Nm=loads(rows[-1])[-1],
                stops={k:v['reason'] for k,v in stops.items()})


def main(a):
    p=signed([str(a.plan),a.plan_sha256])
    require(digest(Path(received.__file__).read_bytes())==p['producer'][1],'Changed original signed-path reader')
    job=signed(p['job']);request=signed(p['request'])
    require(job['script']==Path(p['producer'][0]).name and job['args'][job['args'].index('--plan-sha256')+1]==p['request'][1]
        and p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],'Different readback owner')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    summary={}
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'signed_held_readback.zip'
        received.held.archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate archived member')
            for key in ('H080_soft_sync','H060_fixed_free'):
                summary[key]=one(z,names,key,request,a.out)
                compact(a.out/'first_return_counts_and_endpoints.json',summary)
                print(key,json.dumps(summary[key],separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
