"""Recover one actual registered spindle family and its paired initial two-jets on nine times."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import r939_apply_the_two_qualified_new_reference_material_layers_to_only_new_true_points_of_the_frozen_complete_spindle as material
import r940_restore_the_terminal_tangent_stretches_and_normal_bending_fields_after_the_complete_spindle_graph_movie as physical

core=physical.core
read=physical.read


def study(cfg,src):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    original=physical.Movie(pc,src)
    parent=material.MaterialMovie(original,src/'accepted-four-stage-parent.npz')
    return original,material.MaterialMovie(parent,src/'accepted-independent-fifth-material-family.npz')


def layout(nr,na,phase):
    gp,gw=leggauss(nr)
    rows=np.arange(nr)[:,None]
    x=np.repeat((1.+gp)/2,na)
    u=2*np.pi*((np.arange(na)[None,:]+phase+.183*(rows+.27)/(nr+.5))/na)
    return x,u.ravel(),np.repeat(gw/2,na)*(2*np.pi/na)


def evaluated(M,t,x,u,orientation):
    chunks=[]
    for i in range(0,len(x),384):
        F=M.eval(t,x[i:i+384],u[i:i+384],True)
        chunks.append(core.pack(F))
    W=np.concatenate(chunks,axis=1)
    cr=np.cross(W[1],W[2]);N=orientation*cr/np.linalg.norm(cr,axis=1)[:,None]
    form,_,_=core.area.forms(W,N)
    return dict(x=x,u=u,W=W,N=N,G=form['G'],II=form['II'],K=form['K'])


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(event,**kw):
        row=dict(event=event,elapsed=time.perf_counter()-tic,**kw);events.append(row)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False))
        print('REGISTERED_VARIABLE_INITIAL_PAIRED_WORLD',json.dumps(row,allow_nan=False),flush=True)
    bare,M=study(cfg,src)
    ref=[read(src/f'new-initial-certified-size-reference-{i}.npz') for i in range(2)]
    a=ref[0];cr=np.cross(a['W'][1],a['W'][2]);signs=np.sign((cr*a['N']).sum(axis=1))
    if not np.all(signs==signs[0]) or signs[0]==0:raise ArithmeticError('Inconsistent initial orientation')
    sign=float(signs[0])
    for j,key,offset in ((3,'real-upstream-revised-world-3-',4),(8,'audited-terminal-actual-material-layout-8-',6)):
        for k,R in enumerate(ref):
            d=read(src/f'{key}{k+offset}.npz')
            if not np.array_equal(d['x'],R['x']) or not np.array_equal(d['u'],R['u']):
                raise ArithmeticError('The alleged paired initial mesh has different labels')
            gerr=float(np.max(abs(d['reference_G']-R['G'])/(1+abs(R['G']))))
            if gerr>2.e-11:raise ArithmeticError(('Initial metric differs',gerr))
            ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,15,dtype=int),np.argmax(abs(d['K']).max(axis=1))])
            new=evaluated(M,bare.ts[j],d['x'][ids],d['u'][ids],sign)
            err=np.max(abs(new['W']-d['W'][:,ids])/(1+abs(d['W'][:,ids])),axis=(1,2))
            emit('retained_registration',time_index=j,layout=k,points=len(d['x']),initial_gram_error=gerr,
                 audit_points=len(ids),actual_jet_error=err.tolist(),use_full_pair=bool(err.max()<2.e-7))
    for k,profile in enumerate(cfg['new_layouts']):
        x,u,w=layout(*profile);ref0=None
        for j,t in enumerate(bare.ts):
            d=evaluated(M,t,x,u,sign)
            if j==0:ref0=d['G'].copy()
            inv=np.linalg.inv(np.linalg.cholesky(ref0));ev=np.linalg.eigvalsh(inv@d['G']@inv.transpose(0,2,1))
            area=w@np.sqrt(np.linalg.det(d['G']))
            np.savez_compressed(out/f'paired-nine-time-world-{j}-{k}.npz',**d,
                weights=w,time=t,index=j,reference_G=ref0)
            emit('actual_registered_world',index=j,layout=k,points=len(x),peak=float(abs(ev-1).max()),
                 shell_area=float(area),signed_curvature=[float(d['K'].min()),float(d['K'].max())])
    for j in (0,8):
        H=bare.hard(bare.ts[j]);P,rem=bare.clearance(H[:2],1.49,.723,192,29)
        np.savez_compressed(out/f'paired-physical-hard-points-{j}.npz',X=H[0],N=H[1],
                          cover=P,fill=rem)
    emit('complete',material_orientation=sign,initial_geometry='47568014074',fixed_parent='94d67052',
         additional_six_jets=9*sum(n*m for n,m,p in cfg['new_layouts']),
         existing_reference_points=[len(r['x']) for r in ref],
         complete_domain_and_continuous_time_certified=False)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
