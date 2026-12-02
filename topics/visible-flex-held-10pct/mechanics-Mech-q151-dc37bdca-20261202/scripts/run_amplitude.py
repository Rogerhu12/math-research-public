"""Checkpointed free-shell amplitude/phase continuation. Arrays stay outside git."""
import argparse
from datetime import datetime, timezone
import hashlib,json,os,platform,subprocess,time
from pathlib import Path
import numpy as np
from amplitude_free_spline import FreeShell

def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)

def provenance(parameters,cache):
    root=Path(__file__).resolve().parent
    names=['run_amplitude.py','amplitude_free_spline.py','amplitude_orientation.py',
           'amplitude_stability.py','amplitude_readback.py','amplitude_native_polish.py',
           'amplitude_native_tangent.py','amplitude_native_quadrature.py','q151_geometry.py','koiter.py']
    return dict(run_id=os.environ.get('GITHUB_RUN_ID','local-c813950b-'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')),
        source_commit=os.environ.get('GITHUB_SHA') or subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip(),
        script_sha256={'scripts/'+n:sha(root/n) for n in names if (root/n).is_file()},
        parameter_sha256={parameters.name:sha(parameters)},
        input_sha256={p:sha(cache/p) for p in ['15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz']},
        python=platform.python_version(),numpy=np.__version__,
        units={'length':'mm','energy':'J','torque':'N mm','strain':'percent'},
        natural='A',support='six global rigid gauges; no pointwise displacement constraints')

def save(states,name,x):
    states.mkdir(parents=True,exist_ok=True)
    path=states/(name+'.npy')
    with path.open('wb') as f:np.save(f,x,allow_pickle=False)
    return dict(file=path.name,sha256=sha(path),coefficients=len(x))

def finalize(model,shapes,controls,paths,case,level,cfg,out,states,cache,stage):
    """Associate final native values, stability, and hashes with the same field."""
    if not cfg.get('native_readback',True):
        return
    original=shapes
    matrices=None;audits=None
    if cfg.get('native_polish',False):
        from amplitude_native_polish import polish_many
        shapes,native,audits,matrices=polish_many(model,shapes,controls,cache=cache,
            order=cfg.get('readback_gauss',4),n_angle=cfg.get('readback_n_angle',256),
            tolerance=cfg.get('stationarity_tolerance',2e-5),
            max_steps=cfg.get('native_polish_max_steps',8),
            native_newton_after=cfg.get('native_newton_after'),
            stability=cfg.get('check_stability',True),return_tangents=True,
            quadrature_config=cfg.get('native_quadrature'),
            checkpoint=out/(case['id']+'_'+level['name']+'_'+stage+'_native_polish.json'))
    else:
        from amplitude_readback import readback_many
        native=readback_many(model,shapes,cache=cache,order=cfg.get('readback_gauss',4),
            n_angle=cfg.get('readback_n_angle',256),controls=controls,
            tolerance=cfg.get('stationarity_tolerance',2e-5),
            quadrature_config=cfg.get('native_quadrature'),
            checkpoint=out/(case['id']+'_'+level['name']+'_'+stage+'_readback_checkpoint.json'))
    for path,indices in paths:
        receipt=json.loads(path.read_text())
        for rec,i in zip(receipt['records'],indices):
            if audits is not None:
                previous=rec['state'];stem=Path(previous['file']).stem
                backup=save(states,stem+'_solver',original[i])
                if backup['sha256']!=previous['sha256']:
                    raise ValueError('Original solver checkpoint changed before native correction')
                ctrl=audits[i]['controls'];alpha=ctrl['alpha_deg']
                theta=np.deg2rad(2*alpha)
                amplitude=float(np.array([np.cos(theta),np.sin(theta)])@(model.q0+model.A@shapes[i]))
                fraction=rec['fraction'] if ctrl['kind']=='fixed' else amplitude/model.C0
                rec.update(model.record(shapes[i],alpha,fraction))
                for key in ('U_J','Um_J','Ub_J','projected_gradient_dual_norm','torque_Nmm','dU_dC_N'):
                    rec['solver_'+key]=rec[key]
                for key,value in native[i].items():
                    if key in rec and (key.endswith('_pct') or key.endswith('_MPa') or
                                       key in ('U_J','Um_J','Ub_J','min_area_ratio','torque_Nmm')):
                        rec[key]=value
                rec.update(projected_gradient_dual_norm=native[i]['projected_gradient_dual_norm'],
                    dU_dC_N=native[i]['radial_force_N'],
                    state=save(states,stem,shapes[i]),solver_state_before_native_polish=backup,
                    native_polish=audits[i],
                    converged=bool(audits[i]['native_stationarity_pass'] and
                                   audits[i].get('stable_computed_tangent',False)),
                    convergence_status='native_stationarity_and_tangent_checked; spatial_and_step_gates_pending')
                rec['native_polish']['state_sha256']=rec['state']['sha256']
                if ctrl['kind']=='fixed':
                    rec.update(stable_fixed_C=audits[i].get('stable_computed_tangent',False),
                        section_inertia=audits[i].get('critical_tangent_inertia'),
                        stability_reason='original-span Hessian; inspect stationarity and spatial gates')
                else:
                    rec.update(active_zero=ctrl['active_zero'],
                        orientation_dual_residual=native[i]['orientation_dual_residual'],
                        orientation_kkt_dual_residual=native[i]['orientation_kkt_dual_residual'],
                        orientation_stable=audits[i].get('stable_computed_tangent',False),
                        critical_tangent_inertia=audits[i].get('critical_tangent_inertia'),
                        orientation_termination='original-span stationarity and critical tangent audit')
            native[i]['state_sha256']=rec['state']['sha256']
            rec['native_readback']=native[i]
            if abs(rec['C_mm'])<=1e-8*model.C0:
                if native[i]['gauge_only_stationary_at_tolerance']:
                    from amplitude_stability import stable_tangent
                    if matrices is not None and matrices[i] is not None:
                        full=stable_tangent(matrices[i],model.G,model.reference_hessian)
                        rec['gauge_only_tangent_inertia']=full
                        rec['gauge_only_classification']=('saddle_in_this_discretization' if full['negative']
                            else 'unresolved_null_tangent' if full['near_zero']
                            else 'local_minimum_in_this_discretization')
                    else:
                        rec['gauge_only_classification']='stationary_but_native_tangent_not_evaluated'
                else:
                    rec['gauge_only_classification']='not_a_stationary_point_when_both_harmonic_components_are_free'
        receipt['status']=('complete_original_span_correction_and_inertia' if audits is not None
                           else 'complete_with_native_readback')
        receipt['native_polish_applied_after_compact_continuation']=audits is not None
        write(path,receipt)


def fixed(model,case,level,cfg,out,states,prov,cache):
    from amplitude_orientation import check_fixed_minimum
    fractions=sorted(set(map(float,cfg['fractions'])),reverse=True)
    shapes=[]
    controls=[]
    paths=[]
    for alpha in cfg['alpha_deg']:
        for direction,values in [('from_A',fractions),('from_B',fractions[::-1])]:
            stem=f'{case["id"]}_{level["name"]}_a{alpha:g}_{direction}'
            path=out/(stem+'.json')
            receipt=dict(prov,case_id=case['id'],size=case['size'],h_mm=case['h_mm'],
                level=level['name'],level_order=level['order'],branch='fixed',
                continuation_direction=direction,mesh=level,parameters=cfg,records=[],status='running')
            old=json.loads(path.read_text()) if path.exists() else {}
            if old and old['script_sha256']!=prov['script_sha256']:
                raise ValueError('Checkpoint source differs: use a new output directory')
            completed={round(r['fraction'],12):r for r in old.get('records',[])}
            x=None
            indices=[]
            for fraction in values:
                label=stem+f'_f{fraction:.8f}'
                statepath=states/(label+'.npy')
                previous=completed.get(round(fraction,12))
                if previous and previous.get('converged') and previous.get('stable_fixed_C') and statepath.is_file() and sha(statepath)==previous['state']['sha256']:
                    x=np.load(statepath);record=previous
                else:
                    begin=time.time()
                    x,record=model.solve(alpha,fraction,initial=x,maxiter=cfg.get('maxiter',90),
                        tolerance=cfg.get('stationarity_tolerance',2e-5))
                    # Preserve the solved field before a potentially inconclusive spectral audit.
                    record.update(state=save(states,label,x),stable_fixed_C=False,
                        convergence_status='solver_stationarity_only_pending_stability',mesh_converged=False)
                    provisional=dict(receipt,records=receipt['records']+[dict(record)])
                    write(path,provisional)
                    if cfg.get('check_stability',True):
                        x,extra=check_fixed_minimum(model,x,alpha,fraction,
                            tolerance=cfg.get('stationarity_tolerance',2e-5),max_escapes=cfg.get('max_negative_escapes',4))
                        record.update(extra)
                    if record.get('converged') and record.get('stable_fixed_C'):
                        model.remember_fixed_minimum(x)
                    record.update(state=save(states,label,x),elapsed_s=time.time()-begin,
                        continuation_direction=direction,solver_U_J=record['U_J'],
                        solver_Um_J=record['Um_J'],solver_Ub_J=record['Ub_J'],
                        mesh_converged=False,convergence_status='awaiting_native_and_adjacent_mesh')
                receipt['records'].append(record)
                indices.append(len(shapes));shapes.append(x.copy())
                controls.append(dict(kind='fixed',alpha_deg=float(alpha),fraction=float(fraction)))
                write(path,receipt)
                print(json.dumps(dict(case=case['id'],level=level['name'],alpha=alpha,fraction=fraction,
                    direction=direction,U_J=record['U_J'],residual=record.get('projected_gradient_dual_norm'),
                    converged=record.get('converged'))),flush=True)
            receipt['status']='complete_solver_grid'
            write(path,receipt)
            paths.append((path,indices))
    finalize(model,shapes,controls,paths,case,level,cfg,out,states,cache,'fixed')

def cycle(model,case,level,cfg,out,states,prov,cache):
    from amplitude_orientation import OrientationShell
    control=OrientationShell(model)
    step=float(cfg['angle_step_deg'])
    angles=np.arange(0,180+step/2,step)
    x=None
    shapes=[];paths=[];controls=[]
    for branch,values in [('forward',angles),('reverse',angles[::-1])]:
        stem=f'{case["id"]}_{level["name"]}_{branch}'
        path=out/(stem+'.json')
        receipt=dict(prov,case_id=case['id'],size=case['size'],h_mm=case['h_mm'],
            level=level['name'],level_order=level['order'],branch=branch,
            angle_step_deg=step,mesh=level,parameters=cfg,records=[],status='running')
        indices=[]
        for alpha in values:
            begin=time.time()
            x,rec=control.solve(float(alpha),initial=x,maxiter=cfg.get('maxiter',90),
                tolerance=cfg.get('stationarity_tolerance',2e-5),stability=cfg.get('check_stability',True))
            rec.update(state=save(states,stem+f'_a{alpha:.8f}',x),elapsed_s=time.time()-begin,
                solver_U_J=rec['U_J'],solver_Um_J=rec['Um_J'],solver_Ub_J=rec['Ub_J'],
                mesh_converged=False,convergence_status='awaiting_native_mesh_and_angle_step')
            receipt['records'].append(rec);indices.append(len(shapes));shapes.append(x.copy())
            controls.append(dict(kind='orientation',alpha_deg=float(alpha),active_zero=bool(rec['active_zero'])))
            write(path,receipt)
            print(json.dumps(dict(case=case['id'],level=level['name'],branch=branch,alpha=float(alpha),
                C_mm=rec['C_mm'],U_J=rec['U_J'],converged=rec.get('converged'))),flush=True)
        receipt['status']='complete_solver_grid';write(path,receipt);paths.append((path,indices))
    finalize(model,shapes,controls,paths,case,level,cfg,out,states,cache,'cycle')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['cache','parameters','out','states']:p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--case',required=True);p.add_argument('--mode',choices=['fixed','cycle','all'],default='all')
    p.add_argument('--level');p.add_argument('--alpha',type=float)
    p.add_argument('--angle-step',type=float);a=p.parse_args()
    cfg=json.loads(a.parameters.read_text());case=next(c for c in cfg['cases'] if c['id']==a.case)
    if a.alpha is not None:cfg['alpha_deg']=[a.alpha]
    if a.angle_step is not None:cfg['angle_step_deg']=a.angle_step
    prov=provenance(a.parameters,a.cache)
    for level in cfg['levels']:
        if a.level and a.level!=level['name']:continue
        begin=time.time()
        model=FreeShell(a.cache,case['size'],case['h_mm'],level['n_meridian'],level['n_angular'],
            quad=level['quad'],split_source=level.get('split_source',False),
            radial_refine=level.get('radial_refine',1),source_stride=level.get('source_stride',0),
            family_order=level.get('family_order',0),frame=level.get('frame','area_eckart'),
            gauge_n_angle=level.get('gauge_n_angle'),control_n_angle=level.get('control_n_angle'))
        model.use_tangent_predictor=bool(cfg.get('use_tangent_predictor',False))
        print(json.dumps(dict(event='model',case=case['id'],level=level['name'],unknowns=model.n,
            quadrature_points=model.n_points,elapsed_s=time.time()-begin)),flush=True)
        audit=model.quadrature_audit()
        write(a.out/(case['id']+'_'+level['name']+'_quadrature.json'),dict(prov,mesh=level,quadrature_audit=audit))
        if a.mode in ('fixed','all'):fixed(model,case,level,cfg,a.out,a.states,prov,a.cache)
        if a.mode in ('cycle','all'):cycle(model,case,level,cfg,a.out,a.states,prov,a.cache)
if __name__=='__main__':main()
