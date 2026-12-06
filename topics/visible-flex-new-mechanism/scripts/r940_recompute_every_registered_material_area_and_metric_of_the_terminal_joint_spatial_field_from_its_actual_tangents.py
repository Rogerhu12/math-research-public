"""Audit all archived material geometry fields from the actual tangents and reference metric."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import r940_restore_the_terminal_tangent_stretches_and_normal_bending_fields_after_the_complete_spindle_graph_movie as movie

terminal=movie.terminal
combined=terminal.combined
fit,core,legacy=combined.fit,combined.core,combined.legacy
read=combined.read_np


def complete_geometry(d):
    W=d['W'];G0=d['reference_G']
    form,_,_,error,density=core.physical(W,d['N'],G0)
    density0=np.sqrt(np.linalg.det(G0))
    weights=legacy.area.weights(d['x'],d['u'])
    normalization=weights@density0+core.HARD
    return dict(d,G=form['G'],II=form['II'],N=form['N'],K=form['K'],gmax=float(abs(error).max()),
                area=weights@(density-density0)/normalization)


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(tag,**kw):
        record=dict(event=tag,seconds=time.perf_counter()-tic,**kw);events.append(record)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_CURRENT_TERMINAL_MATERIAL_AREAS',json.dumps(record),flush=True)
    actual=read(src/'accepted-spatial-metric-and-curvature-fields-8.npz')
    fields=[terminal.Field(*q) for q in zip(*(actual[k] for k in ('center','axis','direction','radius','degree')),strict=True)]
    c=actual['co']
    D=[read(src/f'accepted-combined-registered-world-8-{i}.npz') for i in range(8)]
    previous=[complete_geometry(d) for d in D]
    for a,b in zip(D,previous,strict=True):
        if np.max(abs(a['area']-b['area']))>1e-12:raise ArithmeticError('The original area convention differs from its archived weights')
    original_area=np.array([d['area'] for d in previous]);original_gram=np.array([d['gmax'] for d in previous])
    original_mesh=[read(src/f'accepted-combined-closed-mesh-8-{i}.npz') for i in range(8)]
    original_bare=read(src/'accepted-combined-shell-and-area-8.npz')
    ref=[]
    for i in range(8):
        r=read(src/cfg['reference'][i%2]);ref.append(dict(lower=r['CR'],upper=r['P1'],pl=legacy.area.pl(r['X'],r['F'])))
    baseline_roll=json.loads((src/'combined-full-oriented-rolling-8-1.0.json').read_text())
    acoords,_,_,_,_,area=combined.measured.input_mesh(src,8)
    index={tuple(q):i for i,q in enumerate(original_bare['coordinate'])}
    ai=np.array([index[tuple(q)] for q in acoords])
    baseline_bare=area(original_bare['W'][:,ai])
    emit('parent',registered_area=original_area.tolist(),grams=original_gram.tolist())
    for alpha in (1.,.62,.36,.18,.08,.035,.015,.006):
        marked=[];reasons=[]
        for i,d in enumerate(previous):
            if alpha==1:
                fresh=read(src/f'accepted-spatial-metric-and-curvature-terminal-8-{i}.npz')
            else:
                w,n=terminal.apply(d['W'],d['N'],fields,c*alpha);fresh=dict(d,W=w,N=n)
            marked.append(complete_geometry(fresh))
        K=np.array([np.max(abs(d['K'])) for d in marked])
        g=np.array([d['gmax'] for d in marked]);reg_area=np.array([d['area'] for d in marked])
        if np.any(abs(reg_area)>abs(original_area)+6e-6):reasons.append('registered_area')
        if np.any(g>original_gram+.0002) or np.any(g[-2:]>=original_gram[-2:]-1e-6):reasons.append('registered_metric')
        if np.any(K>np.array([abs(d['K']).max() for d in previous])+.00025):reasons.append('registered_curvature')
        extra={}
        if not reasons and alpha!=1.:
            pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
            M=combined.Movie(pc,src);H=M.hard(M.ts[-1])
            w,n=terminal.apply(original_bare['W'],original_bare['N'],fields,c*alpha)
            sh=fit.replace_data(dict(original_bare,N=n),w);bare_area=area(w[:,ai])
            pp,nn=fit.oriented_data(marked,sh,H[:2]);sg=np.array([1.,1.,-1.])
            roll=combined.measured.rolling.RollingPairs().read(np.vstack((pp,pp*sg)),np.vstack((nn,nn*sg)),cfg['radius'])
            if abs(sh['K']).max()>abs(original_bare['K']).max()+.00025 or np.any(abs(bare_area)>abs(baseline_bare)+1.5e-6):reasons.append('bare_surface')
            for name,eps in [('maximum_inverse_radius',.00065),('maximum_penetration',1.6e-6)]:
                if any(u[name]>b[name]+eps for u,b in zip(roll['signs'],baseline_roll['signs'],strict=True)):reasons.append(name)
            nodes=[]
            for m in original_mesh:
                x,n=terminal.geometries(m['X'],m['N'],fields,c*alpha);nodes.append((x,n,m['F']))
            def pl(z,r):return legacy.area.pl(z[0],z[2])/r['pl']-1
            pl0=[pl((m['X'],m['N'],m['F']),r) for m,r in zip(original_mesh,ref,strict=True)]
            pl1=[pl(m,r) for m,r in zip(nodes,ref,strict=True)]
            if np.any(abs(np.array(pl1))>abs(np.array(pl0))+5e-6):reasons.append('mesh_area')
            if not reasons:
                systems=core.old.middle.systems(nodes,ref,cfg['loads'])
                spectrum=[float(max(m['ratios'])) for m in systems]
                if np.any(np.array(spectrum)>np.array([max(m['ratios']) for m in original_mesh])+.00012):reasons.append('closed_spectrum')
                extra['closed_spectra']=spectrum
            extra.update(bare_curvature=float(abs(sh['K']).max()),bare_area=bare_area.tolist(),pl=pl1,
                         inverse=[x['maximum_inverse_radius'] for x in roll['signs']],penetration=[x['maximum_penetration'] for x in roll['signs']])
        emit('candidate',alpha=alpha,rejected=reasons,areas=reg_area.tolist(),grams=g.tolist(),curvature=K.tolist(),**extra)
        if reasons:continue
        if alpha!=1:
            np.savez_compressed(out/'audited-terminal-bare-shell-and-area-8.npz',**sh)
            for i,m in enumerate(systems):np.savez_compressed(out/f'audited-terminal-closed-mesh-8-{i}.npz',**m)
            (out/'audited-terminal-rolling-8.json').write_text(json.dumps(roll,allow_nan=False))
        for i,d in enumerate(marked):np.savez_compressed(out/f'audited-terminal-actual-material-layout-8-{i}.npz',**d)
        np.savez_compressed(out/'audited-terminal-ambient-metric-fields-8.npz',**dict(actual,co=alpha*c))
        emit('complete',amplitude=alpha,reused_full_bare_rolling_closed_certificate=(alpha==1.))
        return
    emit('complete',amplitude=0.)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
