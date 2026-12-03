"""Extend an authenticated two-field quadrature receipt without repeating recorded integrals."""
import argparse
from contextlib import nullcontext
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import resource
import sys
import tempfile
import time
from types import SimpleNamespace

import numpy as np
from amplitude_fold_resume_4f20805d import original_source, file_sha, REV, INPUTS

PAIR_SHA = 'ad04049b5e3bbbde5954bbcfe5658a18e5af4bab73734a6bad3c6528c2fc7b61'
MANIFEST_SHA = 'b87c10d1cf1057756684a83b6bf017837b03c144d584b6f0f63fcd3f69e2a653'
SOURCES = {
    'amplitude_folds_4f20805d.py':'1f6af1f39673f49261adcd54fc67363782c1263adecea8f964bae42993fe30a2',
    'amplitude_paths_4f20805d.py':'3ab419cf85328fa552002e8fb0aeb0ccbb15071d04de297b036dbd0548875eef',
    'free_shell_4f20805d.py':'fd283fd75c3074ea49d5b8e2f29943662d89eab08002035a1597c6d6b724b8bd',
    'q151_ritz.py':'9d46ca7605d3bedaad7f45886dca3c4fa9500a250f7b30827ad0a7c8099ccf5e',
    'q151_geometry.py':'56834750742c1fe53230b4da86162ad7bf211415b5c2559d70cb60107de3b38d',
    'ritz_tangent.py':'d80ad3365395132d09642b981209a03c9f2a77c749b632358c6f3b2d8ab2422f'}
MATERIAL = dict(zip(INPUTS, (
    '8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07',
    '0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77',
    '96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e')))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def signed(path, expected):
    if file_sha(path) != expected:
        raise ValueError('Changed signed source: '+str(path))
    return json.loads(path.read_bytes())


def save(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix('.writing')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def run(a,pinned):
    begun=time.monotonic()
    if {n:file_sha(pinned/'scripts'/n) for n in SOURCES} != SOURCES:
        raise ValueError('Original native source differs')
    if {n:file_sha(a.cache/n) for n in MATERIAL} != MATERIAL:
        raise ValueError('Natural material field differs')
    packages={n:version(n) for n in ('numpy','scipy','mpmath','matplotlib')}
    if packages != dict(numpy='2.3.5',scipy='1.17.0',mpmath='1.3.0',matplotlib='3.10.8'):
        raise ValueError('Changed original numerical environment')
    pair=signed(a.pair,PAIR_SHA)
    manifest=signed(a.manifest,MANIFEST_SHA)
    if (pair['original_source_sha']!=REV or manifest['cache_directory_signature']!=pair['checkpoint_signature']
            or list(pair['grid'])!=[64,128,25,5]):
        raise ValueError('Different native fold or continuation prefix')
    roots=pair['true_hessian_lower_side_roots']
    if (len(roots)!=2 or [v['order'] for v in roots]!=[1302,1314] or
            not roots[0]['state']['radial_stiffness_N_per_mm']<0<roots[1]['state']['radial_stiffness_N_per_mm']):
        raise ValueError('Expected a signed radial saddle then a higher-amplitude minimum')
    vectors=[]
    identities=[]
    records=[]
    for root in roots:
        name='states/'+pair['checkpoint_signature']+'/'+root['file']
        entry=manifest['signed_local_delta'][name]
        path=a.states/root['file']
        if file_sha(path)!=entry['npz_sha256'] or file_sha(path)!=root['sha256']:
            raise ValueError('Changed lower-root NPZ')
        with np.load(path,allow_pickle=False) as z:
            hashes={k+'.npy':sha(z[k].tobytes()) for k in z.files}
            rec=json.loads(str(z['record']))
            if (set(z.files)!={'x','key','record','order'} or hashes!=entry['raw_npy_payload_sha256'] or
                    int(z['order'])!=root['order'] or json.loads(str(z['key']))!=root['key'] or
                    any(rec[k]!=v for k,v in root['state'].items())):
                raise ValueError('Changed physical coefficient vector or native scalar record')
            vectors.append(z['x'].copy())
            records.append(rec)
        identities.append(dict(order=root['order'],key=root['key'],npz_sha256=root['sha256'],raw_npy_sha256=hashes))
    h=roots[0]['key'][0]
    if roots[1]['key'][0]!=h:
        raise ValueError('The pair is at different thicknesses')
    sys.path.insert(0,str(pinned/'scripts'))
    import amplitude_paths_4f20805d as native
    import free_shell_4f20805d as mechanics
    from amplitude_fold_readback_4f20805d import readback
    import amplitude_fold_readback_4f20805d as reader
    if any(Path(m.__file__).resolve().parent!=(pinned/'scripts').resolve() for m in (native,mechanics)):
        raise ValueError('A different native operator was imported')
    model=mechanics.FreeShell(a.cache,64,128,25,5,.024,grid_dir=a.grid_dir)
    control=native.PathSolver(model,SimpleNamespace(maxiter=0,stationarity=2e-5))
    offset,rows,_,_,A,_,D,_=control.control(90.,True)
    model.h=h
    model.Cm=model.s.Cm=mechanics.E*h/(2*(1-mechanics.NU**2))
    model.Cb=model.s.Cb=mechanics.E*h**3/(24*(1-mechanics.NU**2))
    def projection(g):
        pg=D.T@g
        return dict(projected_inf=float(abs(pg).max()),projected_l2=float(np.linalg.norm(pg)),
                    radial_N=float(np.linalg.solve(A@A.T,A@(control.W.T@g))[0]))
    def difference(values):
        return {k:float(values[0][k]-values[1][k]) for k in ('total_J','membrane_J','bending_J')}
    report=dict(schema='q151-signed-K25-lower-pair-fixed-field-readback-v1',source_revision=REV,
                original_run=pair['original_run'],original_case=pair['original_case'],cache_signature=pair['checkpoint_signature'],
                source_pair_sha256=PAIR_SHA,source_delta_manifest_sha256=MANIFEST_SHA,reader_sha256=file_sha(Path(__file__)),
                quadrature_reader_sha256=file_sha(Path(reader.__file__)),native_sources=SOURCES,material_inputs=MATERIAL,
                python=sys.version,packages=packages,native_grid=[64,128,25,5],h_mm=h,seed_h_mm=.024,degree=90.,
                signed_roots=identities,native=[],independent=[],complete=False,
                force_margin_N=1.0835282698739186e-5,
                scope='The same two already solved fields are integrated independently. No equilibria are recomputed. Native root signs, fixed-field barrier difference, force residuals and adjacent-space fold convergence remain separate gates.')
    previous=None
    if a.resume:
        previous=signed(a.resume,a.resume_sha256)
        if (not previous.get('complete') or previous['source_pair_sha256']!=PAIR_SHA or
                previous['source_delta_manifest_sha256']!=MANIFEST_SHA or previous['signed_roots']!=identities or
                previous['native_sources']!=SOURCES or previous['material_inputs']!=MATERIAL or
                previous['packages']!=packages or previous['h_mm']!=h or
                previous['quadrature_reader_sha256']!=report['quadrature_reader_sha256'] or
                previous['cache_signature']!=report['cache_signature']):
            raise ValueError('Changed field, operator, quadrature reader or prior receipt')
        report['schema']='q151-signed-K25-lower-pair-fixed-field-readback-v2'
        report['previous_complete_receipt_sha256']=a.resume_sha256
        report['previous_reader_sha256']=previous['reader_sha256']
        report['previous_runtime_seconds']=previous['runtime_seconds']
        for name in ('native','native_difference','native_cancellation_factor','independent'):
            report[name]=previous[name]
        prev=report['independent'][-1]['direct_difference']
    else:
        for root,x,rec in zip(roots,vectors,records):
            obs=model.strains(x)
            obs.update(projection(model.energy_gradient(x)[1]))
            sampled=offset+rows@x
            energy_error=max(abs(obs[k]-rec[k])/max(abs(rec[k]),1e-30) for k in ('total_J','membrane_J','bending_J','mid_abs','surface_abs'))
            obs['native_measure_relative_replay_error']=float(energy_error)
            obs['material_C_S_mm']=sampled.tolist()
            if (energy_error>1e-7 or max(abs(sampled-[rec['C_mm'],rec['S_mm']]))>1e-8 or
                    abs(obs['radial_N']-rec['amplitude_reaction_N'])>1e-8 or abs(obs['projected_inf']-rec['projected_gradient'])>1e-8):
                raise ValueError('The original field, fixed material ring, or fixed preconditioner does not replay')
            report['native'].append(obs)
        prev=difference(report['native'])
        report['native_difference']=prev
        report['native_cancellation_factor']=(abs(prev['membrane_J'])+abs(prev['bending_J']))/abs(prev['total_J'])
    save(a.out,report)
    for nr,nt in [tuple(map(int,s.split(','))) for s in a.audit_grids.split(';')]:
        if any(v['grid']==[nr,nt] for v in report['independent']):
            raise ValueError('Requested quadrature was already integrated')
        values=[]
        for x in vectors:
            g,obs=readback(model,x,nr,nt,0)
            obs.update(projection(g))
            obs['stationarity_gate']=obs['projected_inf']<=2e-5
            obs['radial_force_over_margin']=abs(obs['radial_N'])/report['force_margin_N']
            obs['radial_force_gate']=obs['radial_force_over_margin']<.1
            values.append(obs)
        direct=difference(values)
        change={k:abs(direct[k]-prev[k])/max(abs(direct[k]),abs(prev[k]),1e-30) for k in direct}
        section=dict(grid=[nr,nt],values=values,direct_difference=direct,relative_difference_change=change,
                     barrier_positive=direct['total_J']>0,direct_barrier_2pct_gate=change['total_J']<=.02,
                     direct_components_2pct_gate=all(v<=.02 for v in change.values()),
                     both_force_and_stationarity_gates=all(v['stationarity_gate'] and v['radial_force_gate'] for v in values))
        report['independent'].append(section)
        save(a.out,report)
        print(json.dumps(dict(grid=[nr,nt],difference=direct,change=change,force_gate=section['both_force_and_stationarity_gates'])),flush=True)
        prev=direct
    report['complete']=True
    report['runtime_seconds']=time.monotonic()-begun
    report['peak_RSS_KiB']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    save(a.out,report)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    for name in ('cache','grid-dir','states','pair','manifest','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--pinned-base',type=Path,help='Optional previously materialized original source, checked against all six SHA-256 pins')
    p.add_argument('--audit-grids',default='384,512')
    p.add_argument('--resume',type=Path)
    p.add_argument('--resume-sha256')
    a=p.parse_args()
    grids=[tuple(map(int,s.split(','))) for s in a.audit_grids.split(';')]
    if len(grids)<(1 if a.resume else 2) or any(len(v)!=2 or min(v)<2 for v in grids):p.error('At least two total integration levels are required')
    if bool(a.resume)!=bool(a.resume_sha256):p.error('--resume and --resume-sha256 must be paired')
    with tempfile.TemporaryDirectory(prefix='q151-K25-pair-') as scratch:
        context=nullcontext(a.pinned_base) if a.pinned_base else original_source(a.base,Path(scratch))
        with context as original:run(a,original)


if __name__=='__main__':main()
