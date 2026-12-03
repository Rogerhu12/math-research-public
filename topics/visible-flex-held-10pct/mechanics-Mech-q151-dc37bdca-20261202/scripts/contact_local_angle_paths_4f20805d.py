"""Bidirectional loading-step refinement on the frozen mean-held L2 contact branch."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np


def sha(path):
    with Path(path).open('rb') as file:
        return hashlib.file_digest(file,'sha256').hexdigest()


def raw_hash(v):
    return hashlib.sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def save(path,doc):
    tmp=path.with_suffix('.writing')
    tmp.write_text(json.dumps(doc,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def require(ok,reason):
    if not ok:
        raise ValueError(reason)


def verify_archive(args,source,origin,parameters):
    with ZipFile(args.archive) as archive:
        require(sha(args.archive)==source['child_zip_sha256'],'The source ZIP hash differs')
        for name in ('cycle.json','states.npz'):
            path=origin/name
            path.write_bytes(archive.read(name))
            require(sha(path)==source['child_outputs_sha256'][name],f'{name} hash differs')
    data=json.loads((origin/'cycle.json').read_bytes())
    with np.load(origin/'states.npz',allow_pickle=False) as z:
        require(json.loads(z['metadata'].item())==data,'Restart metadata differs')
        x,d=z['x'],z['d']
        require((x.shape,d.shape)==((145,627),(145,2)),'Unexpected restart dimensions')
        require(np.array_equal(z['theta_deg'],[s['theta_deg'] for s in data['states']]),'Restart angles differ')
    for key,h in parameters['source_fields_sha256'].items():
        require(sha(args.cache/key)==h,'Source field hash differs: '+key)
    require(all(parameters['source_files_sha256']['scripts/'+k]==v for k,v in data['model_source_sha256'].items()),
            'The checkpoint coefficient producer differs')
    require(data['parameters']['gtol']==2.e-5 and data['parameters']['stability']=='all','Check original stationarity settings')
    anchors=[]
    for i,angle,direction in ((5,25.,'increasing'),(137,35.,'decreasing')):
        row=data['states'][i]
        require(row['index']==i and row['direction']==direction and np.isclose(row['theta_deg'],angle)
                and row['stationary'] and row['proper_pose'],'Anchor identity or stationarity differs')
        anchors.append(dict(source_index=i,angle_deg=angle,direction=direction,x_sha256=raw_hash(x[i]),
                            d_sha256=raw_hash(d[i]),stored_torque_Nm=row['drive_torque_Nm'],
                            stored_potential_J=row['total_potential_J']))
    return dict(archive_id=source['child_artifact_id'],archive_sha256=sha(args.archive),
                cycle_sha256=sha(origin/'cycle.json'),states_sha256=sha(origin/'states.npz'),
                source_run=source['child_run'],source_commit=source['child_source'],producer_run=source['parent_run'],
                producer_commit=parameters['source_commit'],producer_files=parameters['source_files_sha256'],
                geometry_inputs=parameters['source_fields_sha256'],physical_parameters=data['parameters'],
                anchor_records=anchors,script_sha256=sha(__file__),physical_points_solved=0)


def worker(args):
    sys.path.insert(0,str(args.frozen.resolve()))
    from contact_cycle_4f20805d import Contact,Experiment,FreeShell,save_cycle
    data=json.loads((args.origin/'cycle.json').read_text())
    for name,v in data['model_source_sha256'].items():
        require(sha(args.frozen/name)==v,'Wrong original solver: '+name)
    p=argparse.Namespace(**data['parameters'])
    shell=FreeShell(args.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=args.grid_dir)
    require(shell.size==data['n_shell_dofs'],'Native coefficient basis differs')
    ex=Experiment(shell,Contact(shell,p.contact_radial,p.contact_angular,p.radius),p)
    with np.load(args.origin/'states.npz',allow_pickle=False) as z:
        source_x,source_d=z['x'],z['d']
    for step in (2.5,1.25):
        for direction,idx,end in (('increasing',5,35.),('decreasing',137,25.)):
            path=args.out/f'{direction}-{step:g}'
            path.mkdir(exist_ok=True)
            anchor=data['states'][idx]
            start=anchor['theta_deg']
            x,d=source_x[idx].copy(),source_d[idx].copy()
            torque=ex.contact.value(x,np.deg2rad(start),d,p.penalty)
            energy,gradient=shell.energy_gradient(x)
            force_gradient=float(abs(ex.W.T@(gradient+torque[1])).max())
            require(np.isclose((energy+torque[0])/1000,anchor['total_potential_J'],rtol=2.e-7,atol=2.e-10)
                    and np.isclose(torque[3]/1000,anchor['drive_torque_Nm'],rtol=2.e-7,atol=2.e-10)
                    and force_gradient<=p.gtol,'Native source anchor replay failed')
            anchor=dict(anchor,index=0,source_index=idx,continued_from_saved=True,x_sha256=raw_hash(x),d_sha256=raw_hash(d))
            dataset=dict(parameters=data['parameters'],model_source_sha256=data['model_source_sha256'],
                         n_shell_dofs=shell.size,natural_projected_C_mm=data['natural_projected_C_mm'],states=[anchor],releases=[],angular_step_deg=step,
                         source_states_sha256=sha(args.origin/'states.npz'),
                         anchor_replay=dict(grad_inf_scaled=force_gradient,torque_Nm=torque[3]/1000,
                                            potential_J=(energy+torque[0])/1000),
                         source_direction=direction)
            points=[(x.copy(),d.copy())]
            path_angles=list(np.linspace(start,end,round(abs(end-start)/step)+1))
            if (path/'states.npz').exists():
                with np.load(path/'states.npz',allow_pickle=False) as z:
                    prior=json.loads(z['metadata'].item())
                    for key in ('parameters','model_source_sha256','source_states_sha256','angular_step_deg','source_direction'):
                        require(prior[key]==dataset[key],'Existing restart is from another experiment')
                    n=len(prior['states'])
                    require(1<=n<=len(path_angles) and np.allclose(z['theta_deg'],path_angles[:n],atol=1.e-9,rtol=0)
                            and len(z['x'])==len(z['d'])==n and raw_hash(z['x'][0])==anchor['x_sha256'],
                            'Existing angle-step prefix differs')
                    points=list(zip(z['x'],z['d']))
                    require(all(raw_hash(v)==row['x_sha256'] and raw_hash(e)==row['d_sha256']
                                for (v,e),row in zip(points,prior['states'])),'Restart coefficient digest differs')
                    dataset=prior
                    x,d=points[-1]
            for angle in path_angles[len(points):]:
                start_hash=raw_hash(x)
                row,x,d=ex.solve(x,d,np.deg2rad(angle))
                row.update(index=len(points),direction=direction,source_index=idx,
                           previous_x_sha256=start_hash,x_sha256=raw_hash(x),d_sha256=raw_hash(d))
                points.append((x.copy(),d.copy()))
                dataset['states'].append(row)
                save_cycle(path,dataset,points,[])
                print(direction,step,angle,row['drive_torque_Nm'],row['stability_status'],flush=True)
                require(row['stationary'] and row['proper_pose'] and row['stability_status']!='resolved_negative',
                        'Branch lost stationarity or has resolved negative curvature. Remaining steps require branch inspection.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--verify-only',action='store_true')
    parser.add_argument('--frozen',type=Path)
    parser.add_argument('--origin',type=Path)
    args=parser.parse_args()
    if args.frozen:
        return worker(args)
    args.out.mkdir(parents=True,exist_ok=True)
    base=args.base.resolve()
    sys.path.insert(0,str(base/'scripts'))
    from contact_resume_4f20805d import freeze
    report=base/'results'/'contact_fixed_free_resume_curve_4f20805d.json'
    recipe=base/'parameters'/'contact_resume_parents_4f20805d.json'
    source=json.loads(report.read_text())
    manifest=json.loads(recipe.read_text())
    with tempfile.TemporaryDirectory(prefix='q151-angle-path-') as td:
        origin=Path(td)
        if args.archive is None:
            downloader=base.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'
            subprocess.run([sys.executable,str(downloader),'--out',td,str(source['child_artifact_id'])],check=True)
            args.archive=origin/(str(source['child_artifact_id'])+'.zip')
        doc=verify_archive(args,source,origin,manifest)
        doc.update(report_sha256=sha(report),recipe_sha256=sha(recipe),stage='verified-source')
        save(args.out/'angle_path_run.json',doc)
        if args.verify_only:
            return
        frozen,upstream=freeze(origin,manifest)
        plan=json.loads((base/'parameters'/'contact_phase_halfstep_plan_4f20805d.json').read_text())
        require(upstream==plan['upstream_geometry_imports_sha256'],'Frozen upstream geometry dependency differs')
        doc.update(upstream_sha256=upstream,stage='starting-continuation',run_id=os.getenv('GITHUB_RUN_ID'),
                   actions_source=os.getenv('GITHUB_SHA'))
        save(args.out/'angle_path_run.json',doc)
        subprocess.run([sys.executable,__file__,'--frozen',str(frozen),'--origin',td,'--cache',str(args.cache),
                        '--grid-dir',str(args.grid_dir),'--out',str(args.out)],check=True)
        summary=[]
        for step in (2.5,1.25):
            for direction in ('increasing','decreasing'):
                path=args.out/f'{direction}-{step:g}'
                # Same frozen independent reader and both levels as the archived parent.
                subprocess.run([sys.executable,str(frozen/'contact_readback_4f20805d.py'),'--cycle',str(path/'cycle.json'),
                                '--states',str(path/'states.npz'),'--out',str(path/'readback.json.gz'),
                                '--cache',str(args.cache),'--grid-dir',str(args.grid_dir),'--nr','24','--nt','128',
                                '--order','4','--hotspot-rounds','2','--indices',','.join(map(str,range(1,round(10/step)+1))),
                                '--release-indices','none'],check=True)
                cycle=json.loads((path/'cycle.json').read_text())
                with gzip.open(path/'readback.json.gz','rt') as f: read=json.load(f)
                require(read['state_archive_sha256']==sha(path/'states.npz') and
                        len(read['records'])==len(cycle['states'])-1,'Independent readback source mismatch')
                for rec,row in zip(read['records'],cycle['states'][1:]):
                    require(rec['index']==row['index'] and rec['coefficient_raw_sha256']==row['x_sha256'],
                            'Readback marked for another field')
                    summary.append(dict(step_deg=step,direction=direction,theta_deg=row['theta_deg'],torque_Nm=row['drive_torque_Nm'],
                        potential_J=row['total_potential_J'],C_over_C0=row['projected_C_mm']/cycle['natural_projected_C_mm'],
                        projected_amplitude_ratio=row['projected_amplitude_ratio'],membrane_J=row['membrane_J'],bending_J=row['bending_J'],
                        surface_abs=row['surface_abs'],plus_finger_N=row['fingers'][0]['outward_center_force_N'],
                        minus_finger_N=row['fingers'][1]['outward_center_force_N'],
                        minimum_ritz=row['stability_check'].get('least_ritz_curvature'),stability=row['stability_status'],
                        grad_inf_scaled=row['grad_inf_scaled'],stationary=row['stationary'],x_sha256=row['x_sha256'],
                        independent_field_gate=rec['passes_discrete_2pct']))
                doc.update(stage='in-independent-readback',physical_points_solved=24,states=summary)
                save(args.out/'angle_path_run.json',doc)
        pairs=[]
        for row in summary:
            if row['step_deg']!=2.5: continue
            right=next(r for r in summary if r['step_deg']==1.25 and r['direction']==row['direction']
                       and np.isclose(r['theta_deg'],row['theta_deg'],rtol=0,atol=1.e-8))
            changes={}
            for k in ('torque_Nm','potential_J','C_over_C0','projected_amplitude_ratio','membrane_J',
                      'bending_J','surface_abs','plus_finger_N','minus_finger_N'):
                absolute=abs(right[k]-row[k])
                fine=abs(right[k])
                changes[k]=dict(coarse=row[k],fine=right[k],absolute_difference=absolute,
                                relative_to_fine=absolute/fine if fine else None,
                                fine_zero=(fine==0.))
            pairs.append(dict(direction=row['direction'],theta_deg=row['theta_deg'],step_changes=changes,
                              both_independent_field_gates=row['independent_field_gate'] and right['independent_field_gate']))
        doc.update(stage='complete',adjacent_step_pairs=pairs)
        save(args.out/'angle_path_run.json',doc)


if __name__=='__main__':
    main()
