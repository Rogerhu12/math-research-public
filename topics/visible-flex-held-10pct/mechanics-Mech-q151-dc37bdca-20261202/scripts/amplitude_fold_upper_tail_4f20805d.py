"""Finish the 15 unsolved K25 upper probes with the original shell and new archived warm starts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from importlib.metadata import version
from types import SimpleNamespace

import numpy as np
from amplitude_fold_resume_4f20805d import INPUTS, REV, SCRIPTS, file_sha, original_source, recover, solver_args


def digest(x):
    return hashlib.sha256(x).hexdigest()


def checked(path, expected):
    if file_sha(path) != expected:
        raise ValueError('Changed numerical input: '+str(path))
    return json.loads(path.read_bytes())


def save(path, doc):
    tmp=path.with_suffix('.writing')
    tmp.write_text(json.dumps(doc,indent=2,allow_nan=False)+'\n')
    os.replace(tmp,path)


def inputs(a,tmp):
    cfg=checked(a.anchor,a.anchor_sha256)
    receipt=a.base/'results/runs'/cfg['original_run']/('extension-1-'+cfg['original_case'])/'run.json'
    run=checked(receipt,cfg['run_receipt_sha256'])
    lo=checked(a.base/cfg['lower_pair']['path'],cfg['lower_pair']['sha256'])
    verify=checked(a.base/cfg['verified_prefix']['path'],cfg['verified_prefix']['sha256'])
    sig=cfg['cache_signature']
    packages={'numpy':'2.3.5','scipy':'1.17.0','matplotlib':'3.10.8','mpmath':'1.3.0'}
    if any(version(k)!=v for k,v in packages.items()):raise ValueError('Changed original numerical environment')
    if (cfg['original_physical_revision']!=REV or run['source_sha']!=REV or run['case']!=cfg['original_case'] or
        list(cfg['grid'])!=[64,128,25,5] or lo['original_source_sha']!=REV or lo['checkpoint_signature']!=sig or
        verify['cache_identity']!=sig or verify['verified'] is not True or verify['total']!=1333 or
        verify['last_delta_sha256']!=cfg['local_manifest_sha256'][-1] or verify['original']!=1261):
        raise ValueError('The interrupted solve, lower pair, and verified append prefix differ')
    lower=lo['true_hessian_lower_side_roots']
    if (len(lower)!=2 or [r['order'] for r in lower]!=[1302,1314] or
        not lower[0]['state']['radial_stiffness_N_per_mm']<0<lower[1]['state']['radial_stiffness_N_per_mm']):
        raise ValueError('Missing native radial saddle and minimum')
    a.archive_sha256=cfg['archive_sha256']
    a.artifact_id=cfg['artifact_id']
    if a.archive is None:
        a.archive=tmp/(str(a.artifact_id)+'.zip')
        fetch=a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(fetch),'--out',str(tmp),str(a.artifact_id)],check=True)
    replay=recover(a,sig,run,tmp/'official')
    if replay['verified_sections']!=1261:
        raise ValueError('The official original seed bank is incomplete')
    records=[]
    for path in (tmp/'official/states'/sig).glob('*.npz'):
        with np.load(path,allow_pickle=False) as z:
            i=int(z['order']); key=json.loads(str(z['key'])); x=z['x']
            rec=json.loads(str(z['record'])) if i==cfg['center']['order'] else None
            records.append((i,key,run['outputs']['states/'+sig+'/'+path.name]['npy_raw_payload_sha256']['x.npy'],x,rec))
    records.sort(key=lambda item:item[0])
    if [p[0] for p in records]!=list(range(1,1262)):
        raise ValueError('The original seed order changed')
    center=records[cfg['center']['order']-1]
    if center[1]!=cfg['center']['key'] or center[4]['target_mm']!=cfg['center']['target_mm']:
        raise ValueError('The archived center differs from the local continuation anchor')
    return cfg,run,lower,replay,records


def numerical(a,pinned,cfg,run,lower,archive_replay,records):
    # The loader has only imported NumPy and the archive verifier. First on sys.path here
    # is the original mechanical implementation including its geometry and tangent actions.
    sys.path.insert(0,str(pinned/'scripts'))
    import amplitude_paths_4f20805d as paths
    import free_shell_4f20805d as shell
    if any(Path(v.__file__).resolve().parent!=(pinned/'scripts').resolve() for v in (paths,shell)):
        raise ValueError('A different native model was imported')
    settings=solver_args(run['job']['args'])
    code={k:file_sha(pinned/'scripts'/k) for k in SCRIPTS}
    data={k:file_sha(a.cache/k) for k in INPUTS}
    sig=digest(json.dumps([settings,code,data],sort_keys=True).encode())[:20]
    if sig!=cfg['cache_signature'] or float(settings['angle'])!=cfg['angle_deg'] or settings['maxiter']!=cfg['maxiter']:
        raise ValueError('The original trial map, ring, source settings, natural material, or fixed preconditioner changed')
    margin=min(abs(cfg[k]['radial_N']) for k in ('lower_minimum','upper_minimum'))
    center=records[cfg['center']['order']-1]
    physical=[center[4],lower[0]['state'],lower[1]['state']]
    if (not cfg['lower_minimum']['radial_N']<0<cfg['upper_minimum']['radial_N'] or
        any(not p['stationary'] or p['projected_gradient']>2e-5 or p['hessian_min']<=1e-7 or
            p['negative_modes'] or abs(p['amplitude_reaction_N'])>=.1*margin for p in physical) or
        abs(center[4]['radial_stiffness_N_per_mm'])>2e-5):
        raise ValueError('Previously measured center and lower-side root gates did not pass')
    C0=cfg['scalar_C0_mm']
    cm=cfg['upper_minimum']['target_mm']/C0
    h=cfg['upper_minimum']['h_mm']
    ends=list(map(float,settings['c_bounds'].split(',')))
    targets=np.r_[np.linspace(cm,ends[0],9)[1:],np.linspace(cm,ends[1],9)[1:]]
    if (abs(cm-cfg['upper_minimum']['stored_fraction'])>1e-11 or
        abs(targets[0]*C0-cfg['first_upper_probe']['target_mm'])>1e-8 or cfg['first_upper_probe']['radial_N']<=0):
        raise ValueError('The recorded first point is not the first original outward probe')
    identity=dict(source_revision=REV,source_hashes=code,material_hashes=data,anchor_sha256=a.anchor_sha256,
                  reader_sha256=file_sha(Path(__file__)),archive_verification=archive_replay,cache_signature=sig,
                  native_grid=cfg['grid'],target_fraction=targets.tolist(),upper_h_mm=h,
                  native_C0_mm=C0,upper_h_precision_mm=1e-12,previous_lower_pair_sha256=cfg['lower_pair']['sha256'],
                  prefix_verification_sha256=cfg['verified_prefix']['sha256'])
    tag=digest(json.dumps(identity,sort_keys=True).encode())
    if a.verify_only:
        print(json.dumps(dict(identity=identity,authenticated_original_vectors=len(records),remaining_probe_count=15)),flush=True)
        return
    model=shell.FreeShell(a.cache,*cfg['grid'],cfg['seed_h_mm'],grid_dir=a.grid_dir)
    solver=paths.PathSolver(model,SimpleNamespace(maxiter=cfg['maxiter'],stationarity=cfg['stationarity']))
    deg=cfg['angle_deg']
    if abs(model.natural_C-C0)>1e-9 or model.size!=len(center[3]):
        raise ValueError('Incompatible geometry or material control')
    def material(thickness):
        model.h=thickness
        model.Cm=model.s.Cm=shell.E*thickness/(2*(1-shell.NU**2))
        model.Cb=model.s.Cb=shell.E*thickness**3/(24*(1-shell.NU**2))
    off,rows,_,_,A,_,D,_=solver.control(deg,True)
    material(center[1][0])
    orig=center[4]; x=center[3]; obs=model.strains(x); g=model.energy_gradient(x)[1]
    r=float(np.linalg.solve(A@A.T,A@(solver.W.T@g))[0])
    proj=float(np.max(abs(D.T@g)))
    if (max(abs(obs[k]-orig[k])/max(abs(orig[k]),1e-25) for k in ('total_J','membrane_J','bending_J','surface_abs','mid_abs'))>1e-7 or
        max(abs(off+rows@x-[orig['C_mm'],orig['S_mm']]))>1e-8 or abs(proj-orig['projected_gradient'])>1e-8 or
        abs(r-orig['amplitude_reaction_N'])>1e-8):
        raise ValueError('The official center fails its original ring, physical measures or projected force replay')
    material(h)
    a.out.mkdir(parents=True,exist_ok=True)
    state_dir=a.out/'states';state_dir.mkdir(exist_ok=True)
    out=a.out/'upper_tail.json'
    report=dict(schema='q151-signed-upper-tail-v2',identity=identity,signature=tag,archived_center_replay=dict(total_J=obs['total_J'],radial_N=r,projected_inf=proj),
                source_lower_pair=cfg['lower_pair'],native_center=cfg['center'],native_upper_minimum=cfg['upper_minimum'],
                previously_completed_first_probe=cfg['first_upper_probe'],new_probes=[],complete=False,
                scope='Previously completed sections are taken from authenticated scalar records or the reported continuation prefix. Each new outward target uses two actual displacement seeds. Only these 15 new targets are solved. The original scalar upper minimum and first probe are retained to the precision of the original serial record. The local optimizer trajectory and independently integrated continuum fold are separate questions.')
    if out.exists():
        old=json.loads(out.read_bytes())
        if old['signature']!=tag or old['identity']!=identity:raise ValueError('Changed tail checkpoint identity')
        report=old
    elif not a.verify_only:
        save(out,report)
    bank=[(i,k[0],k[1],xh,v) for i,k,xh,v,_ in records]
    current=[]
    for i in range(1,16):
        c=float(targets[i]);file=state_dir/f'probe-{i:02d}.npz'
        if i<=len(report['new_probes']):
            row=report['new_probes'][i-1]
            if file_sha(file)!=row['npz_sha256'] or row['index']!=i or row['C_over_C0']!=c:raise ValueError('Changed saved tail section')
            with np.load(file,allow_pickle=False) as z:
                xp=z['x'];xa=z['alternate']
                if str(z['signature'])!=tag or [digest(z0.tobytes()) for z0 in (xp,xa)]!=row['new_x_sha256']:
                    raise ValueError('Changed tail displacement payload')
            current.append((1333+i,h,c,row['new_x_sha256'][0],xp))
            continue
        score=lambda u:(abs(np.log(u[1]/h))+.8*abs(u[2]-c),u[0])
        first=min([*bank,*current],key=score)
        alt=min((k for k in bank if k[0]!=first[0] and abs(k[2]-first[2])>=.015),key=score)
        xpair=[];rp=[]
        for seed in (first,alt):
            xx,row=solver.solve(seed[4],deg,c*C0,False)
            if (not row['stationary'] or row['projected_gradient']>cfg['stationarity'] or row['constraint_residual_mm']>1e-8 or
                row['frame_residual']>1e-8 or row['registration_min_eigen_mm2']<=0 or row['min_area_ratio']<=0):
                raise RuntimeError(f'Physical section {i} did not satisfy the original stationarity and constraint gates')
            xpair.append(xx);rp.append(row)
        gap={}
        for key in ('total_J','membrane_J','bending_J','amplitude_reaction_N','mid_abs','surface_abs'):
            u,v=(p[key] for p in rp);gap[key]=abs(u-v)/max(abs(u),abs(v),1e-30)
        dy=model.basis.apply(xpair[0]-xpair[1])[0];rms=float(np.sqrt(np.sum(model.weights*np.sum(dy*dy,axis=-1))/model.area))
        temp=file.with_suffix('.writing')
        with temp.open('wb') as f:np.savez_compressed(f,x=xpair[0],alternate=xpair[1],signature=tag,fraction=c)
        os.replace(temp,file)
        row=dict(index=i,C_over_C0=c,requested_mm=c*C0,original_or_tail_seeds=[dict(ordinal=q[0],h=q[1],fraction=q[2],x_sha256=q[3]) for q in (first,alt)],
                 state=rp[0],alternate_state=rp[1],new_x_sha256=[digest(xx.tobytes()) for xx in xpair],npz_sha256=file_sha(file),
                 relative_two_seed_difference=gap,position_RMS_mm=rms,position_RMS_over_C0=rms/C0,
                 two_seed_pass=bool(max(gap.values())<=.02 and rms/C0<=.02),both_positive=all(q['amplitude_reaction_N']>0 for q in rp))
        report['new_probes'].append(row);save(out,report)
        current.append((1333+i,h,c,row['new_x_sha256'][0],xpair[0]))
        print(json.dumps(dict(index=i,C_over_C0=c,radial_N=rp[0]['amplitude_reaction_N'],two_seed_pass=row['two_seed_pass'])),flush=True)
        if i>=a.limit and i<15:return
    report['complete']=len(report['new_probes'])==15
    report['native_two_sided_candidate']=report['complete'] and all(q['both_positive'] and q['two_seed_pass'] for q in report['new_probes'])
    save(out,report)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for key in ('cache','grid-dir','out','anchor'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--anchor-sha256',required=True)
    p.add_argument('--archive',type=Path)
    p.add_argument('--limit',type=int,default=15)
    p.add_argument('--verify-only',action='store_true')
    a=p.parse_args()
    if not 1<=a.limit<=15:p.error('Expected 1..15 target probes')
    with tempfile.TemporaryDirectory(prefix='q151-original-upper-tail-') as scratch:
        tmp=Path(scratch);cfg,run,lower,replayed,bank=inputs(a,tmp)
        with original_source(a.base,tmp) as pinned:numerical(a,pinned,cfg,run,lower,replayed,bank)


if __name__=='__main__':
    main()
