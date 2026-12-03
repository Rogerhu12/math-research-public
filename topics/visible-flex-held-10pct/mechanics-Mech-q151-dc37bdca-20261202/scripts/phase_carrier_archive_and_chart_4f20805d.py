"""Reproduce and persist a physical 48-column phase chart before interpreting any nonzero coefficients."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from types import FunctionType, SimpleNamespace

import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_spectrum_4f20805d as archives
import phase_density_extended_production_4f20805d as family
from phase_enrichment_4f20805d import phase_angles

legacy=family.legacy
require=family.require


def bound(original,**changed):
    return FunctionType(original.__code__,dict(original.__globals__,**changed),original.__name__,
                        original.__defaults__,original.__closure__)


def trial(a):
    official=json.loads(a.original.read_bytes())
    parent=official['representation']
    alpha,beta,weight,mask=legacy.interpolation()
    ms=legacy.complex_hash(mask)
    report=dict(mode=a.mode,frequency_mask_sha256_complex=ms,
                signed_frequency_mask_equal=ms==parent['frequency_mask_sha256_complex'])
    if not report['signed_frequency_mask_equal'] and a.mode!='current':
        radial.save(a.result,report)
        return
    old=radial.FreeShell(a.cache,48,128,41,5,.1,angles=phase_angles(3.75),grid_dir=a.grid_dir)
    grid=old.grid
    R=None
    for first in range(0,len(grid.q),8):
        sl=slice(first,first+8)
        spec=np.fft.fft(grid.samples[:,sl],axis=2)/256
        raw=np.stack(list(legacy.evaluate(spec,grid.y0[:,sl],grid.u,mask,weight[0])))
        weighted=raw*np.sqrt(old.weights[sl]/old.area)[None,None,:,:,None]
        rows=weighted.reshape(48,-1).T
        R=legacy.qr(rows if R is None else np.vstack((R,rows)),mode='economic',check_finite=True)[1]
    _,values,Vt=legacy.svd(R,full_matrices=False,check_finite=True)
    transform=Vt.T/values[None,:]
    inverse=values[:,None]*Vt
    require(values.shape==(48,) and values[-1]>1e-11*max(1.,values[0]),'Incomplete original shift family')
    original_group={}
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ids=np.flatnonzero((grid.side==side)&((grid.dq<0)==(chart=='shoulder')))
            original_group[f'{chart}/{side}']=radial.digest(grid.samples[:,ids])
    ring=grid.q[old.rings].tolist()
    transform_sha=radial.digest(transform)
    report.update(change_of_coordinates_sha256=transform_sha,signed_transform_equal=transform_sha==parent['change_of_coordinates_sha256'],
                  ring_q=ring,original_ring_equal=ring==official['native_ring_q'],native_four_chart_sha256=original_group,
                  original_four_chart_bytes_equal=all(v==official['rebuilt_native_source'][k]['original_sha256']
                                                       for k,v in original_group.items()),singular_range=[float(values[-1]),float(values[0])])
    if a.mode=='current' or (report['signed_frequency_mask_equal'] and report['signed_transform_equal'] and report['original_ring_equal']):
        np.savez_compressed(a.npz,alpha=alpha,beta=beta,weights=weight,raw_mask=mask,values=values,Vt=Vt,
                            transform=transform,inverse=inverse)
        report['payload_sha256']=radial.sha(a.npz)
    radial.save(a.result,report)


def modes():
    fp=Path('/proc/cpuinfo')
    flags=set()
    if fp.exists():
        rows=[s.split(':',1)[1].split() for s in fp.read_text().splitlines() if s.startswith('flags') and ':' in s]
        if rows:flags=set.intersection(*map(set,rows))
    choices=['current']
    if {'avx512f','avx512cd','avx512bw','avx512dq','avx512vl'}<=flags:choices.append('SKYLAKEX')
    if 'avx512_bf16' in flags and 'SKYLAKEX' in choices:choices.append('COOPERLAKE')
    if {'avx2','fma'}<=flags:choices.append('HASWELL')
    if 'avx' in flags:choices.append('SANDYBRIDGE')
    return choices


def select(a,p,official,tmp):
    out=a.out/'physical_phase_chart'
    out.mkdir(exist_ok=True)
    target=out/'normalization.npz';receipt=out/'selected.json'
    if a.resume and not receipt.is_file():
        names=['physical_phase_chart/normalization.npz','physical_phase_chart/selected.json']
        run,att,case,_,_=a.resume.split('/')
        f=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
        mf=json.loads(f.read_bytes())
        require(mf['script_sha256']==radial.sha(Path(sys.argv[0]).resolve()),'Wrong portable physical chart producer')
        if all(n in mf['outputs'] for n in names):
            src,_=archives.fetch_members(a,a.resume,names,tmp)
            for n in names:shutil.copy2(src/n,a.out/n)
    if receipt.is_file():
        rec=json.loads(receipt.read_bytes())
        require(rec['request_sha256']==a.plan_sha and radial.sha(target)==rec['selected']['payload_sha256'],
                'Different saved chart or continuation contract')
        return target,rec
    raw=a.base/p['phase_carrier']['path']
    require(radial.sha(raw)==p['phase_carrier']['sha256'],'Different historical basis witness')
    attempts=[]
    chosen=None
    base=None
    for mode in modes():
        folder=tmp/('kernel-'+mode);folder.mkdir()
        npz=folder/'chart.npz';r=folder/'witness.json'
        env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
        if mode!='current':env['OPENBLAS_CORETYPE']=mode
        cmd=[sys.executable,__file__,'--cache',str(a.cache),'--grid-dir',str(folder/'grid'),'--original',str(raw),
             '--result',str(r),'--npz',str(npz),'--mode',mode]
        v=subprocess.run(cmd,env=env,check=False)
        if v.returncode or not r.is_file():
            attempts.append(dict(mode=mode,subprocess_status=v.returncode))
            continue
        got=json.loads(r.read_bytes());attempts.append(got)
        if npz.is_file() and mode=='current':base=(npz,got)
        if got.get('signed_transform_equal') and got['signed_frequency_mask_equal'] and got['original_ring_equal']:
            chosen=(npz,got)
            break
    if chosen is None:chosen=base
    require(chosen is not None,'No full-rank physical phase coordinates were reproduced')
    npz,measured=chosen
    shutil.copy2(npz,target)
    require(radial.sha(target)==measured['payload_sha256'],'Physical coordinate data changed after selection')
    exact=bool(measured['signed_transform_equal'] and measured['signed_frequency_mask_equal'] and measured['original_ring_equal'])
    rec=dict(request_sha256=a.plan_sha,selected=measured,attempts=attempts,signed_K49_phase_chart_exact=exact,
             no_current_K49_state_solved=True,original_K49_nonzero_tail_can_be_read=exact)
    radial.save(receipt,rec)
    return target,rec


def apply(old,rules,scratch,payload,receipt):
    with np.load(payload,allow_pickle=False) as z:
        alpha,beta,weight,mask,s,Vt,T,inverse=(z[k].copy() for k in
             ('alpha','beta','weights','raw_mask','values','Vt','transform','inverse'))
    chosen=receipt['selected']
    require(np.array_equal(Vt.T/s[None,:],T) and np.array_equal(s[:,None]*Vt,inverse) and
            radial.digest(T)==chosen['change_of_coordinates_sha256'] and legacy.complex_hash(mask)==chosen['frequency_mask_sha256_complex'],
            'Damaged saved phase map')
    proof={}
    def recorded_svd(R,**kwargs):
        # Real physical QR on this runner must span the same 48 directions.
        W=R@T
        defect=float(np.linalg.norm(W.T@W-np.eye(48),ord=2))
        require(np.isfinite(defect) and defect<.02,'Historical chart does not span the same normalized physical directions')
        proof['observed_whitened_Gram_spectral_defect']=defect
        return None,s,Vt
    native=bound(legacy.build,interpolation=lambda:(alpha,beta,weight,mask),svd=recorded_svd)
    shim=SimpleNamespace(**dict(vars(legacy),build=native))
    new,rep=bound(family.build,legacy=shim)(old,rules,scratch)
    require(new is not None and rep['representation_rank']==48 and rep['change_of_coordinates_sha256']==chosen['change_of_coordinates_sha256']
            and rep['frequency_mask_sha256_complex']==chosen['frequency_mask_sha256_complex'],'Wrong physical carrier selected')
    rep['saved_chart_validation']=proof
    return new,rep


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('cache','grid-dir','original','result','npz'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--mode',required=True)
    trial(ap.parse_args())
