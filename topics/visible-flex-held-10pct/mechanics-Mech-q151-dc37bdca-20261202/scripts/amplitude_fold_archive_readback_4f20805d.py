"""Recover a signed radial-fold checkpoint and re-integrate the same field without an equilibrium solve."""
import argparse
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_fold_readback_4f20805d import readback
from amplitude_grid_correct_4f20805d import sha,save
from amplitude_paths_4f20805d import PathSolver,provenance
from free_shell_4f20805d import E,NU,FreeShell


def recover(args,tmp):
    run,case,number,checksum=args.source
    receipt_file=args.base/'results'/'runs'/str(run)/('extension-1-'+case)/'run.json'
    receipt=json.loads(receipt_file.read_bytes())
    if receipt['solver_step']!='success' or receipt['case']!=case or str(receipt['run_id'])!=str(run):
        raise ValueError('Original numerical receipt is incomplete or belongs to another case')
    archive=args.archive or tmp/(str(number)+'.zip')
    if not archive.exists():
        fetch=args.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(fetch),'--out',str(archive.parent),str(number)],check=True)
    if sha(archive)!=checksum:
        raise ValueError('Original signed ZIP hash differs')
    def member(z,name):
        data=z.read(name)
        if hashlib.sha256(data).hexdigest()!=receipt['outputs'][name]['sha256']:
            raise ValueError('Selected original output differs: '+name)
        return data
    with zipfile.ZipFile(archive) as z:
        fold=json.loads(member(z,'fold.json'))
        if fold['source_revision']!=receipt['source_sha'] or str(fold['run_id'])!=str(run):
            raise ValueError('Original model revision or run ID differs')
        center=fold['fold']
        key=[round(center['h_mm'],12),round(center['C_over_C0'],12),True]
        tag=hashlib.sha256(json.dumps(key).encode()).hexdigest()[:24]+'.npz'
        names=[n for n in z.namelist() if Path(n).name==tag]
        if len(names)!=1:
            raise ValueError('No unique final tangent checkpoint')
        with np.load(io.BytesIO(member(z,names[0])),allow_pickle=False) as npz:
            if json.loads(str(npz['key']))!=key or json.loads(str(npz['record']))!=center['state']:
                raise ValueError('Archived vector is not the exact final tangent-state record')
            x=npz['x']
    origin=dict(archive_sha256=checksum,artifact_id=int(number),run_id=str(run),case=case,
                source_revision=receipt['source_sha'],receipt_sha256=sha(receipt_file),
                fold_sha256=receipt['outputs']['fold.json']['sha256'],npz_member=names[0],
                npz_sha256=receipt['outputs'][names[0]]['sha256'],x_sha256=hashlib.sha256(x.tobytes()).hexdigest())
    return fold,x,origin


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--source',nargs=4,default=('46931697963','fold-a90-K17M7','15639794670',
        '1fb3c2b28cba0c61a855e7b377ff7a9543057a13bbd9f7240e062e0fed4587c1'))
    p.add_argument('--archive',type=Path)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--out',type=Path,required=True,help='output JSON file')
    p.add_argument('--audit-grids',default='96,256;192,512')
    p.add_argument('--native-order',type=int,default=0)
    a=p.parse_args()
    meshes=[tuple(map(int,val.split(','))) for val in a.audit_grids.split(';')]
    if not meshes or min(min(pair) for pair in meshes)<2 or any(len(pair)!=2 for pair in meshes):
        p.error('invalid integration grid')
    with tempfile.TemporaryDirectory(prefix='q151-read-fold-') as name:
        fold,x,origin=recover(a,Path(name))
    src=provenance(a.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','amplitude_fold_readback_4f20805d.py',
                            'amplitude_grid_correct_4f20805d.py'))
    if src['input_sha256']!=fold['input_sha256'] or any(src['script_sha256'][f]!=fold['script_sha256'][f]
            for f in ('q151_geometry.py','q151_ritz.py','ritz_tangent.py','free_shell_4f20805d.py')):
        raise ValueError('Original embedding, basis or natural metric changed')
    h=fold['fold']['h_mm']
    degree=fold['angle_deg']
    stationarity=2e-5
    seed_h=fold['parameters']['seed_h']
    s=FreeShell(a.cache,*fold['grid'],seed_h,angles=fold.get('raw_angles_deg'),grid_dir=a.grid_dir)
    sol=PathSolver(s,SimpleNamespace(maxiter=0,stationarity=stationarity))
    offset,rows,_,_,A,_,D,_=sol.control(degree,True)
    s.h=h
    s.Cm=s.s.Cm=E*h/(2*(1-NU**2))
    s.Cb=s.s.Cb=E*h**3/(24*(1-NU**2))
    if x.shape!=(s.size,) or not np.isfinite(x).all():
        raise ValueError('Original vector and reconstructed basis differ')
    def projection(g):
        projected=D.T@g
        reaction=np.linalg.solve(A@A.T,A@(sol.W.T@g))[0]
        return dict(projected_gradient_inf=float(np.max(abs(projected))),projected_gradient_l2=float(np.linalg.norm(projected)),
                    radial_reaction_N=float(reaction))
    native=s.strains(x)
    native.update(projection(s.energy_gradient(x)[1]))
    native['exterior_abs']=max(abs(native['exterior_min']),abs(native['exterior_max']))
    native['interior_abs']=max(abs(native['interior_min']),abs(native['interior_max']))
    native['C_S_mm']=(offset+rows@x).tolist()
    saved=fold['fold']['state']
    keys=('membrane_J','bending_J','total_J','mid_abs','exterior_abs','interior_abs','surface_abs')
    if max(abs(native[k]-saved[k])/max(abs(saved[k]),1e-20) for k in keys if k in saved)>1e-7:
        raise ValueError('Native physical measures do not reproduce the original record')
    if max(abs(np.array(native['C_S_mm'])-[saved['C_mm'],saved['S_mm']]))>1e-8:
        raise ValueError('Native material controls differ')
    margin=min(abs(side['min_reaction_N']) for side in fold['side_checks'])
    result=dict(schema='q151-signed-frozen-fold-archive-4f20805d-v1',origin=origin,reader=src,grid=fold['grid'],
                seed_h_mm=seed_h,h_mm=h,C_over_C0=fold['fold']['C_over_C0'],C0_mm=fold['C0_mm'],degree=degree,
                original_state=saved,native=native,independent=[],side_force_margin_N=margin,
                stationarity_threshold=stationarity,radial_force_fraction_threshold=.1,complete=False)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    save(a.out,result)
    ray=np.array([np.cos(np.deg2rad(2*degree)),np.sin(np.deg2rad(2*degree))])
    for nr,nt in meshes:
        g,f=readback(s,x,nr,nt,a.native_order)
        f.update(projection(g))
        f['q0_C_mm']=float(ray@f['exact_equator_deformed_mm'])
        f['section_stationary']=f['projected_gradient_inf']<=stationarity
        f['radial_force_fraction_of_native_side_margin']=abs(f['radial_reaction_N'])/margin
        f['force_distinguished_at_tenth_margin']=f['radial_force_fraction_of_native_side_margin']<.1
        prev=result['independent'][-1] if result['independent'] else native
        f['relative_to_previous']={k:float(abs(f[k]-prev[k])/max(abs(f[k]),abs(prev[k]),1e-30)) for k in keys}
        result['independent'].append(f)
        save(a.out,result)
    result['complete']=True
    result['scope']='Frozen-field quadrature, strain extrema and projected forces only. An independent fold location requires corrected sections, radial stiffness and bracket checks.'
    save(a.out,result)


if __name__=='__main__':
    main()
