"""Reproduce the compliant L1/L2, matched-end and release-pose tables from signed small outputs."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation

from contact_compare_4f20805d import comparison, numeric_series, phase_key, quiet_floor, sweep_values

BASE = Path(__file__).resolve().parent.parent
SOURCES = {
    "contact-h060-compliant-free-L2": {
        "L1": {
            "run_id": "46921753317",
            "case": "contact-h060-compliant-free-L1",
            "source_commit": "2dbfd5ae0002e0ccff069ff78026f31084988ea0",
            "receipt_sha256": "fe008cf28e117a5441d3ad7a35757a8094106a7d556f744d15ca55b00067bdef"
        },
        "L2": {
            "run_id": "46926975423",
            "case": "contact-h060-compliant-free-L2",
            "source_commit": "8107bf2058b0a19ba98825ade2fe11a7da122696",
            "receipt_sha256": "d7d426229911f68315d7ee829b142cf5e5ee2db4d123f42ca3cc4f82b860f40b",
            "artifact": {
                "id": 15651655783,
                "advertised_zip_sha256": "2556a520cacb953b8046b02fb404ee32de8c2775700ea2e990dffcd72ca3ed82",
                "bytes": 1355394
            }
        }
    },
    "contact-h060-compliant-sync-L2": {
        "L1": {
            "run_id": "46921753317",
            "case": "contact-h060-compliant-sync-L1",
            "source_commit": "2dbfd5ae0002e0ccff069ff78026f31084988ea0",
            "receipt_sha256": "633502168187c28cc7f66b7403758048979c68991f76c0974fecbf07aa7c05a0"
        },
        "L2": {
            "run_id": "46926975423",
            "case": "contact-h060-compliant-sync-L2",
            "source_commit": "8107bf2058b0a19ba98825ade2fe11a7da122696",
            "receipt_sha256": "780ee237afa96dcb57c06ce375d2de45fe742f48f5e85491b0977ffb320182f0",
            "artifact": {
                "id": 15642571593,
                "advertised_zip_sha256": "8e2d8c4207ee09dce5acf5aa985cfbaeee9622460232e3a2d86048ddc31c6124",
                "bytes": 1373015
            }
        }
    }
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checked(path, expected):
    if digest(path) != expected:
        raise ValueError('Original SHA-256 differs for '+str(path))
    data = path.read_bytes()
    return json.loads(gzip.decompress(data) if path.suffix == '.gz' else data)


def source(base, spec, with_readback=False):
    root = base/'results'/'runs'/spec['run_id']/('extension-1-'+spec['case'])
    file = root/'run.json'
    run = checked(file,spec['receipt_sha256'])
    if (str(run['run_id']),run['case'],run['source_sha'],run['solver_step']) != (
            spec['run_id'],spec['case'],spec['source_commit'],'success'):
        raise ValueError('Source run identity differs')
    members = run['outputs']
    data = checked(root/'output/cycle.json',members['cycle.json']['sha256'])
    native, states = members['cycle.json']['sha256'], members['states.npz']['sha256']
    evidence = ['official receipt','committed cycle JSON verified against its receipt']
    metadata = dict(run_id=spec['run_id'],case=spec['case'],source_commit=spec['source_commit'],
        receipt=file.relative_to(base).as_posix(),receipt_sha256=spec['receipt_sha256'],
        cycle_sha256=native,states_npz_sha256=states,
        readback_gzip_sha256=members.get('readback.json.gz',{}).get('sha256'),checks_observed=evidence)
    review = None
    if with_readback:
        review = checked(root/'output/readback.json.gz',metadata['readback_gzip_sha256'])
        if (review['cycle_sha256'],review['state_archive_sha256'],review['all_requested_fields_read']) != (
                native,states,True):
            raise ValueError('Independent readback has a different source or incomplete coverage')
        evidence.extend(['committed readback JSON.GZ verified against its receipt',
                         'readback identifies the same cycle and states.npz'])
    if 'artifact' in spec:
        metadata['artifact'] = spec['artifact']
    return data, review, metadata


def plain(x):
    if isinstance(x,np.generic):
        return x.item()
    raise TypeError(type(x).__name__)


def emit_json(path, doc):
    path.write_text(json.dumps(doc,indent=2,allow_nan=False,default=plain)+'\n')


def emit_csv(path, rows):
    with path.open('w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:('true' if v else 'false') if isinstance(v,(bool,np.bool_)) else v
                             for k,v in row.items()})


def sweep_indices(rows, direction):
    idx=[i for i,r in enumerate(rows) if r['direction']==direction]
    if direction=='decreasing' and idx and idx[0]:
        idx.insert(0,idx[0]-1)
    return idx


def phase(row,i):
    return dict(sweep=row['direction'],theta_deg=row['theta_deg'],index=i)


def values(rows):
    result=numeric_series(rows)
    result['projected_C_mm']=np.array([r['projected_C_mm'] for r in rows])
    primary=('membrane_J','bending_J','total_potential_J','drive_torque_Nm','upper_drive_torque_Nm',
             'lower_drive_torque_Nm','surface_abs','exterior_min','exterior_max','interior_min','interior_max',
             'projected_amplitude_ratio','radius_R2_ratio','fitted_family_rms_mm','projected_C_mm')
    return {k:result[k] for k in dict.fromkeys((*primary,*result)) if k in result}


def curve_metric(name,av,bv,aa,bb,idx):
    delta=np.abs(av-bv[idx])
    floor=quiet_floor(name)
    norm=max(floor,np.max(np.abs(av)),np.max(np.abs(bv)))
    both=np.maximum(np.abs(av),np.abs(bv[idx]))
    resolved=both>floor
    gate=delta/np.where(resolved,.02*both,floor)
    k=int(np.argmax(delta))
    j=int(np.argmax(gate))
    def hit(i):
        return dict(**phase(aa[i],i),fine_index=int(idx[i]),L1=av[i],L2=bv[idx[i]])
    worst=None
    extrema_pass=True
    for sweep in ('increasing','decreasing'):
        x,y=sweep_values(av,aa,sweep),sweep_values(bv,bb,sweep)
        for label,reducer in [('min',np.min),('max',np.max)]:
            a,b=reducer(x),reducer(y)
            err,scale=abs(a-b),max(abs(a),abs(b))
            extrema_pass &= err <= (.02*scale if scale>floor else floor)
            if worst is None or err>worst[0]:
                worst=(err,dict(sweep=sweep,extremum=label,L1=a,L2=b))
    ed=worst[0]/norm
    return dict(norm=norm,floor=floor,common_peak_normalized=delta[k]/norm,common_max_abs=delta[k],
        common_worst=hit(k),sweep_extrema_peak_normalized=ed,sweep_extrema_worst=worst[1],
        local_max_resolved_relative=(delta[resolved]/both[resolved]).max(initial=0.),
        local_max_gate_ratio=gate[j],local_worst=hit(j),
        passes_common_and_extrema=bool(gate[j]<=1 and extrema_pass and (norm<=floor or max(ed,delta[k]/norm)<=.02)))


def midpoint(series,rows,scale,coarse_step):
    worst=None
    for sweep in ('increasing','decreasing'):
        idx=sweep_indices(rows,sweep)
        for a,b,c in zip(idx,idx[1:],idx[2:]):
            lo,mid,hi=(rows[j]['theta_deg'] for j in (a,b,c))
            if abs(mid/coarse_step-round(mid/coarse_step))<.1 or abs(lo+hi-2*mid)>1.e-6:
                continue
            interp=(series[a]+series[c])/2
            err=abs(series[b]-interp)
            if worst is None or err>worst[0]:
                worst=(err,dict(**phase(rows[b],b),value=series[b],interpolated=interp,neighbor_degrees=[lo,hi]))
    return dict(max_abs=worst[0],relative_to_curve_norm=worst[0]/scale,worst=worst[1])


def extrema(row):
    hit=row['fine']['extrema']
    e={k:v['strain'] for k,v in hit.items()}
    e['surface_abs']=max(-e['exterior_min'],-e['interior_min'],e['exterior_max'],e['interior_max'])
    return e


def fixed_readback(fine,r):
    global_metrics,regions,native,counts={},{},{},{}
    def add(table,key,passed,rel,ab,row):
        n=table.setdefault(key,dict(failed=0,max_absolute=0.,max_resolved_relative=None))
        n['failed']+=int(not passed)
        n['max_absolute']=max(ab,n['max_absolute'])
        if rel is not None and (n['max_resolved_relative'] is None or rel>n['max_resolved_relative']):
            n.update(max_resolved_relative=rel,worst={k:row[k] for k in ('index','group','theta_deg')})
    for row in r['records']:
        reg=any(not item['passes'] for band in row['regional_comparison'].values() for item in band.values())
        glob=not row['passes_global_discrete_2pct']
        counter=counts.setdefault(row['group'],dict(n=0,both_pass=0,global_only_failure=0,regional_only_failure=0,both_fail=0))
        counter['n']+=1
        counter['both_fail' if glob and reg else 'global_only_failure' if glob else 'regional_only_failure' if reg else 'both_pass']+=1
        if row['group']!='loaded':
            continue
        for key,x in row['comparison'].items():
            add(global_metrics,key,x['passes'],x['relative_difference'],x['absolute_difference'],row)
        for name,band in row['regional_comparison'].items():
            for key,x in band.items():
                add(regions,name+'/'+key,x['passes'],x['relative_difference'],x['absolute_difference'],row)
        e=extrema(row)
        ind={k:row['fine'][k] for k in ('membrane_J','bending_J')}
        ind.update(mid_min=e.pop('middle_min'),mid_max=e.pop('middle_max'),**e)
        for key,x in ind.items():
            y=fine['states'][row['index']][key]
            scale,err=max(abs(x),abs(y)),abs(x-y)
            fl=quiet_floor(key)
            add(native,key,err<=(.02*scale if scale>fl else fl),err/scale if scale>fl else None,err,row)
    return dict(all_requested_fields_read=r['all_requested_fields_read'],
        grids=[[g['nr'],g['nt'],g['gauss_order']] for g in r['levels']],counts=counts,loaded_global=global_metrics,
        failed_loaded_regions={k:v for k,v in regions.items() if v['failed']},loaded_native_vs_fine=native)


def level_result(case,coarse,fine,rb,sources):
    aa,bb=coarse['states'],fine['states']
    # The published comparator validates health, physical parameters, unique phases and sweep coverage.
    base=comparison(coarse,fine)
    av,bv=values(aa),values(bb)
    lookup={phase_key(r):i for i,r in enumerate(bb)}
    idx=np.array([lookup[phase_key(r)] for r in aa])
    metrics={k:curve_metric(k,a,bv[k],aa,bb,idx) for k,a in av.items() if k in bv}
    for k,v in base['metrics'].items():
        if abs(metrics[k]['common_peak_normalized']-v['common_phase_rel'])>1.e-12:
            raise ValueError('Common-phase reproduction differs for '+k)
    def health(d):
        st=d['states']
        sp=[r['stability_check'] for r in st if r.get('stability_check')]
        return dict(states=len(st),releases=len(d['releases']),stationary=sum(r['stationary'] for r in st),
                    native_spectra=len(sp),resolved_negative=sum(bool(r.get('negative_resolved')) for r in sp),
                    failed_native_spectra=sum(not r.get('converged') for r in sp))
    return dict(case=case,sources=sources,common_nodes=len(idx),boundary=dict(h_mm=fine['parameters']['h'],
        gap=fine['parameters']['gap'],end=fine['parameters']['end']),health=dict(L1=health(coarse),L2=health(fine)),
        discretization={k:[coarse['parameters'][k],fine['parameters'][k]] for k in
                        ('nr','nt','K','M','contact_radial','contact_angular','step','penalty')},metrics=metrics,
        midpoint_sampling={k:midpoint(bv[k],bb,metrics[k]['norm'],coarse['parameters']['step']) for k in
                          ('drive_torque_Nm','projected_C_mm','projected_amplitude_ratio')},
        independent=fixed_readback(fine,rb),releases=[dict(hand=r['release'],from_index=r['from_index'],
             theta_deg=r['theta_deg'],potential_J=r['total_potential_J'],stationary=r['stationary'],
             stability=r['stability_status']) for r in fine['releases']],accepted_full_cycle=False)


END_SERIES = ('projected_C_mm','projected_S_mm','projected_amplitude_ratio','drive_torque_Nm',
    'upper_drive_torque_Nm','lower_drive_torque_Nm','membrane_J','bending_J','total_J','total_potential_J',
    'mid_min','mid_max','surface_abs','exterior_min','exterior_max','interior_min','interior_max','lower_yaw_correlation')
END_CSV = ('projected_C_mm','drive_torque_Nm','upper_drive_torque_Nm','lower_drive_torque_Nm',
    'membrane_J','bending_J','total_J','total_potential_J','surface_abs','plus_outward_center_force_N',
    'minus_outward_center_force_N','lower_yaw_correlation')


def response(rows):
    vals={k:np.array([r[k] for r in rows]) for k in END_SERIES}
    for i,label in enumerate(('plus','minus')):
        for name in ('outward_center_force_N','center_travel_mm'):
            vals[label+'_'+name]=np.array([r['fingers'][i][name] for r in rows])
    return vals


def end_tables(out, by_end):
    free,_,fs=by_end['free']
    sync,_,ss=by_end['sync']
    a,b=free['states'],sync['states']
    if [phase_key(x) for x in a]!=[phase_key(x) for x in b]:
        raise ValueError('Unmatched phases on the two control cycles')
    params={k:[v,sync['parameters'][k]] for k,v in free['parameters'].items()
            if k not in ('cache','out','grid_dir') and v!=sync['parameters'][k]}
    if params!={'end':['free','sync']}:
        raise ValueError('Other physical or numerical settings differ')
    av,bv=response(a),response(b)
    half=next(i for i,r in enumerate(a) if r['direction']=='increasing' and abs(r['theta_deg']-90)<1.e-8)
    metrics={}
    for k,x in av.items():
        y=bv[k]
        delta=y-x
        i=int(np.argmax(abs(delta)))
        norm=max(abs(x).max(),abs(y).max())
        sweeps=[]
        for direction in ('increasing','decreasing'):
            u,v=sweep_values(x,a,direction),sweep_values(y,b,direction)
            sweeps.append(dict(sweep=direction,free_min=u.min(),free_max=u.max(),sync_min=v.min(),sync_max=v.max()))
        metrics[k]=dict(free_min=x.min(),free_max=x.max(),sync_min=y.min(),sync_max=y.max(),full_curve_scale=norm,
             max_abs=abs(delta[i]),peak_normalized=abs(delta[i])/norm if norm else 0.,
             worst=dict(index=i,direction=a[i]['direction'],theta_deg=a[i]['theta_deg'],free=x[i],sync=y[i],
                        sync_minus_free=delta[i]),at_90_out=dict(index=half,free=x[half],sync=y[half]),sweeps=sweeps)
    table=[]
    for i,r in enumerate(a):
        row=dict(run_id=int(fs['run_id']),free_cycle_sha256=fs['cycle_sha256'],sync_cycle_sha256=ss['cycle_sha256'],
                 index=i,sweep=r['direction'],theta_deg=r['theta_deg'])
        for k in END_CSV:
            row[k+'_free'],row[k+'_sync']=av[k][i],bv[k][i]
        table.append(row)
    csv_path=out/'contact_L2_end_control_4f20805d.csv'
    emit_csv(csv_path,table)
    result=dict(schema='q151-L2-matched-end-controls-v1',case='h0.6-compliant',source_run=int(fs['run_id']),
        sources=dict(lower_free=fs,lower_synchronous=ss),parameter_differences=params,nodes=len(a),
        definition='Matched L2 phase and sweep. Signed differences are synchronous minus free.',
        relative_lower_yaw=dict(available_in_cycle_trace=False,stored_observable='lower_yaw_correlation',
            reason='The signed sine moment needed to calculate the relative yaw is unavailable in the scalar trace.'),
        metrics=metrics,provisional=True,curve_csv=dict(file=csv_path.name,rows=len(table),sha256=digest(csv_path)))
    emit_json(out/'contact_L2_end_control_4f20805d.json',result)


def release_tables(out,by_end):
    records,table=[],[]
    for end in ('free','sync'):
        d,review,spec=by_end[end]
        fixed={r['index']:r for r in review['records'] if r['group']=='release'}
        if set(fixed)!=set(range(len(d['releases']))):
            raise ValueError('Incomplete release readback coverage')
        for j,r in enumerate(d['releases']):
            p=fixed[j]
            if any(r[k]!=p[k] for k in ('release','from_index','theta_deg')):
                raise ValueError('Mismatched native and fixed-field release')
            q=(Rotation.from_rotvec(r['pose_increment_rotvec_rad']).as_matrix() @
               Rotation.from_rotvec([0.,0.,np.deg2rad(r['theta_deg'])]).as_matrix())
            shift=r['pose_translation_mm']
            travel=p['finger_travel_mm']
            norm=float(np.linalg.norm(shift))
            fingers=[dict(sampled_active_nodes=f['active_nodes'],active_area_mm2=f['active_area_mm2'],
                 peak_overlap_mm=f['peak_overlap_mm'],center_force_N=f['outward_center_force_N'],
                 integrated_normal_force_N=f['pressure_normal_force_N']) for f in r['fingers']]
            active=sum(f['sampled_active_nodes'] for f in fingers)
            state=('waist spheres removed' if r['release']=='waist' else
                'zero active waist contact samples' if r['contact_J']==0 and active==0 else 'retained waist contact active')
            e=extrema(p)
            alpha=r['fitted_alpha_mod180_deg']
            direction=d['states'][r['from_index']]['direction']
            native={k:r[k] for k in ('total_potential_J','membrane_J','bending_J','contact_J','finger_J','surface_abs',
                                      'mid_min','mid_max','stationary')}
            native['stability']=r['stability_status']
            item=dict(end=end,release_index=j,from_index=r['from_index'],direction=direction,theta_deg=r['theta_deg'],
                released_hand=r['release'],coefficient_raw_sha256=p['coefficient_raw_sha256'],translation_mm=shift,
                translation_norm_mm=norm,pose_increment_rotvec_rad=r['pose_increment_rotvec_rad'],body_to_lab_Q=q.tolist(),
                waist_contact_state=state,finger_travel_mm=travel,pressure=fingers,native=native,
                shape=dict(C_mm=r['projected_C_mm'],S_mm=r['projected_S_mm'],C_amplitude_ratio=r['projected_amplitude_ratio'],
                    R2_ratio=r['radius_R2_ratio'],fitted_family_phase_mod180_deg=alpha,
                    phase_distance_to_A_mod180_deg=min(alpha,180-alpha),fitted_family_rms_mm=r['fitted_family_rms_mm'],
                    rms_distance_B_mm=r['rms_distance_B_mm']),
                independent=dict(global_2pct=p['passes_global_discrete_2pct'],global_and_regional_2pct=p['passes_discrete_2pct'],
                    membrane_J=p['fine']['membrane_J'],bending_J=p['fine']['bending_J'],
                    **{k:e[k] for k in ('surface_abs','exterior_min','exterior_max','interior_min','interior_max')}))
            records.append(item)
            row=dict(run_id=int(spec['run_id']),end=end,cycle_sha256=spec['cycle_sha256'],states_sha256=spec['states_npz_sha256'],
                readback_sha256=spec['readback_gzip_sha256'],coefficient_sha256=p['coefficient_raw_sha256'],release_index=j,
                from_index=r['from_index'],direction=direction,released_hand=r['release'],theta_deg=r['theta_deg'],
                translation_x_mm=shift[0],translation_y_mm=shift[1],translation_z_mm=shift[2],translation_norm_mm=norm)
            row.update({'Q%d%d'%(a+1,b+1):q[a,b] for a in range(3) for b in range(3)})
            pair=(fingers+[{},{}])[:2]
            row.update(waist_contact_state=state,plus_active_nodes=pair[0].get('sampled_active_nodes'),
                minus_active_nodes=pair[1].get('sampled_active_nodes'),plus_finger_mm=travel[0],minus_finger_mm=travel[1],
                plus_force_N=pair[0].get('center_force_N'),minus_force_N=pair[1].get('center_force_N'),
                shape_C_mm=item['shape']['C_mm'],shape_S_mm=item['shape']['S_mm'],fitted_phase_mod180_deg=alpha,
                fitted_family_rms_mm=r['fitted_family_rms_mm'],rms_distance_B_mm=r['rms_distance_B_mm'],
                native_total_potential_J=r['total_potential_J'],native_contact_J=r['contact_J'],native_finger_J=r['finger_J'],
                native_surface_abs=r['surface_abs'],fine_Um_J=p['fine']['membrane_J'],fine_Ub_J=p['fine']['bending_J'],
                fine_surface_abs=e['surface_abs'],global_2pct=p['passes_global_discrete_2pct'],
                global_and_regional_2pct=p['passes_discrete_2pct'])
            table.append(row)
    path=out/'contact_L2_release_poses_4f20805d.csv'
    emit_csv(path,table)
    fs,ss=(by_end[k][2] for k in ('free','sync'))
    result=dict(schema='q151-L2-release-pose-and-contact-v1',run_id=int(fs['run_id']),
        sources=dict(lower_free=fs,lower_synchronous=ss),records=records,
        control_scope='Polar release retains the unilateral waist spheres and frees six rigid pose coordinates.',
        pose_definition='The laboratory map is Q y_body + translation with Q = Rinc Rz(theta).',
        shape_definition='The fit is an area-weighted registered body-frame distance to the isometric family.',
        readback_scope='Independent gates and fine strain extrema are for the saved shell fields.',
        readback_grids=levels_grid(by_end['free'][1]),csv=dict(file=path.name,sha256=digest(path),rows=len(table)),
        accepted_full_hand_cycle=False)
    emit_json(out/'contact_L2_release_poses_4f20805d.json',result)


def levels_grid(rb):
    return [[g[k] for k in ('nr','nt','gauss_order')] for g in rb['levels']]


def equivalent(a,b,path):
    if isinstance(a,dict) and isinstance(b,dict):
        if set(a)!=set(b):
            raise ValueError(f'Fields differ at {path}')
        for k in a:
            equivalent(a[k],b[k],path+'/'+k)
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b):
            raise ValueError(f'Coverage differs at {path}')
        for i,(x,y) in enumerate(zip(a,b)):
            equivalent(x,y,path+'/'+str(i))
    elif isinstance(a,(int,float)) and isinstance(b,(int,float)):
        if not np.isclose(a,b,rtol=2.e-13,atol=2.e-13):
            raise ValueError(f'Numeric mismatch at {path}: {a} {b}')
    elif a!=b:
        raise ValueError(f'Value differs at {path}: {a} {b}')


def verify_tables(out,published,mode):
    selection={'levels':('contact_L2_observed_4f20805d',('cases',)),
               'ends':('contact_L2_end_control_4f20805d',('sources','nodes','parameter_differences','metrics')),
               'releases':('contact_L2_release_poses_4f20805d',('sources','readback_grids','records'))}
    for key,(name,fields) in selection.items():
        if mode not in ('all',key):
            continue
        regenerated=json.loads((out/(name+'.json')).read_bytes())
        reference=json.loads((published/(name+'.json')).read_bytes())
        for field in fields:
            # The level inventory can acquire new cases after a particular pair was reproduced.
            v,w=regenerated[field],reference[field]
            if field=='cases':
                observed={r['case']:r for r in w}
                w=[observed[r['case']] for r in v]
            equivalent(v,w,name+'/'+field)
        print('Matched original numerical table',name,flush=True)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=BASE)
    p.add_argument('--out',type=Path,required=True,help='output directory for six small reports')
    p.add_argument('--mode',choices=('all','levels','ends','releases'),default='all')
    p.add_argument('--sources',type=Path,help='optional original run/case/receipt/artifact identities in SOURCES format')
    p.add_argument('--verify-directory',type=Path,help='check regenerated numerical JSON tables against published results')
    a=p.parse_args()
    if a.verify_directory and a.verify_directory.resolve()==a.out.resolve():
        p.error('Use a separate output directory when verifying published results')
    a.out.mkdir(parents=True,exist_ok=True)
    cases=json.loads(a.sources.read_text()) if a.sources else SOURCES
    levels,table,by_end=[],[],{}
    for case,spec in sorted(cases.items(),reverse=True):
        fine,rb,fsource=source(a.base,spec['L2'],True)
        if a.mode!='levels' and fine['parameters']['end'] in by_end:
            raise ValueError('Choose one matched pair of end controls for end/release outputs')
        by_end[fine['parameters']['end']]=(fine,rb,fsource)
        if a.mode not in ('all','levels'):
            continue
        coarse,_,csource=source(a.base,spec['L1'])
        record=level_result(case,coarse,fine,rb,dict(L1=csource,L2=fsource))
        levels.append(record)
        for k,m in record['metrics'].items():
            w=m['common_worst']
            table.append(dict(case=case,L1_run=csource['run_id'],L2_run=fsource['run_id'],
                L1_cycle_sha256=csource['cycle_sha256'],L2_cycle_sha256=fsource['cycle_sha256'],metric=k,
                normalization=m['norm'],common_max_abs=m['common_max_abs'],common_peak_normalized=m['common_peak_normalized'],
                common_worst_sweep=w['sweep'],common_worst_theta_deg=w['theta_deg'],L1_value=w['L1'],L2_value=w['L2'],
                sweep_extrema_peak_normalized=m['sweep_extrema_peak_normalized'],
                local_max_resolved_relative=m['local_max_resolved_relative'],passes_common_and_extrema=m['passes_common_and_extrema']))
    if a.mode in ('all','levels'):
        emit_csv(a.out/'contact_L2_observed_4f20805d.csv',table)
        emit_json(a.out/'contact_L2_observed_4f20805d.json',
            dict(schema='q151-observed-L1-L2-contact-v1',scope='Saved L1/L2 outputs for the stated upper grip.',
                 methods=dict(comparison='Statewise, normalized peak and separately sampled outward/return extrema.',
                              independent='Global and regional readback criteria are recorded separately.'),cases=levels))
    if a.mode in ('all','ends'):
        end_tables(a.out,by_end)
    if a.mode in ('all','releases'):
        release_tables(a.out,by_end)
    if a.verify_directory:
        verify_tables(a.out,a.verify_directory,a.mode)


if __name__=='__main__':
    main()
