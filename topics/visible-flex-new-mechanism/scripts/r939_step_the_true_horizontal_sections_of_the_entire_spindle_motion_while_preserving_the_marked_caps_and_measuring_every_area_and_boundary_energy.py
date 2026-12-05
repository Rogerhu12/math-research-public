"""Fit common whole-time physical controls to retained nonzero spindle worlds and read the other fourteen times."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as lean
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as motion
import r939_vary_the_actual_horizontal_sections_of_a_single_entire_marked_spindle_under_both_dirichlet_energy_orders_the_area_and_every_sampled_principal_bend as fitting

energy=fitting.energy


def archive(path):
    with np.load(path) as data:
        return {k:data[k] for k in data.files}


def sampled_contacts(stage,Y,hard,count,seed):
    X,N=Y['X'],Y['N']
    rng=np.random.default_rng(seed)
    idx=rng.choice(len(X),min(len(X),count),replace=False)
    near=np.unique(np.r_[idx,np.argsort(np.max(abs(Y['K']),axis=1))[-110:]])
    cloud=motion.coupled.previous.prior.phys.cloud(X[near],N[near],hard,stage.r)
    return [float(c['depth']) for c in cloud['ordered']]


def checks(stage,C):
    rng=np.random.default_rng(73481);v=rng.normal(size=C.shape);v/=np.linalg.norm(v)
    # Check the same nonzero finite map on either side; its speed and normal transformation are both active.
    center=.0017*v;eps=2e-6
    Y=stage.field.apply(stage.F,stage.s*center)
    W=[stage.field.apply(stage.F,stage.s*(center+sign*eps*v)) for sign in (1,-1)]
    idx=np.flatnonzero(np.abs(stage.field.table[2]).max(axis=1)>.01)[::29]
    # A simple, sign-preserving branch is enough for this check.
    idx=idx[np.abs(Y['K'][idx,0]-Y['K'][idx,1])>1e-3][:250]
    if not len(idx):raise ValueError('No supported regular curvature to check')
    errs=[]
    for j in idx:
        for k in range(2):
            value=stage.s*np.sum(stage.field.bend(stage.F,Y,j,k)*v)
            measured=(W[0]['K'][j,k]-W[1]['K'][j,k])/(2*eps)
            errs.append(abs(value-measured)/max(1,abs(value),abs(measured)))
    # Area and both boundary stresses have a separate variational check at the same nonzero shape.
    rec,rows,_,_=stage.read(center,True)
    recs=[stage.read(center+sign*eps*v)[0] for sign in (1,-1)]
    area=np.sum(next(r[2] for r in rows if r[0]==0 and abs(r[1]-(rec['area_ratio']-1))<1e-10)*v)
    ae=abs(area-(recs[0]['area_ratio']-recs[1]['area_ratio'])/(2*eps))
    energy_rows=[r for r in rows if r[0]==1]
    de=[]
    for i in (0,1):
        g=np.sum(energy_rows[3*i+2][2]*v)
        de.append(abs(g-(recs[0]['dirichlet'][i]-recs[1]['dirichlet'][i])/(2*eps)))
    err=dict(curvature=max(errs),area=ae,both_dirichlet=de)
    if max([err['curvature'],ae]+de)>6e-5:raise ArithmeticError(f'Actual independent finite differences disagree: {err}')
    return err


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['boundary_shape']
    folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    start=time.perf_counter();rows=[]
    def emit(kind,data):
        rows.append(dict(kind=kind,**data))
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(dict(rows=rows),default=energy.scalar,allow_nan=False));tmp.replace(out/'summary.json')
        print('BOUNDARY_AREA_SHAPE',kind,json.dumps(data,default=energy.scalar,allow_nan=False),flush=True)
    pars=archive(folder/'whole-interval-tangent-screened-polar-definition.npz')
    p={k:float(pars[k]) for k in ('h','lift','yaw','phase')}
    endpoint=np.array([p['h'],p['lift']]);r=op['r']
    init=lean.restore_initial(cfg,folder)
    M=motion.Motion(init,cfg['single_movie'])
    grid=op['knots']
    if not cfg['single_movie']['lower_hard_ceiling']<grid[0]<grid[-1]<M.open_floor+min(0.,p['lift']):
        raise ValueError('Horizontal correction reaches a true hard open collar')
    hard={j:M.hard(brentq(lambda t:energy.ease(t)-j/16,0,1),p) for j in range(1,17)}
    meshes={};stages={}
    for lev in ('coarse','fine'):
        m=energy.Mesh(archive(folder/f'bounded-reference-{lev}-mesh-0.npz'),cfg['single_movie'])
        meshes[lev]=m
        for j in (12,16):
            src=archive(folder/f'optimized-{lev}-{j}.npz')
            stage=fitting.Stage(m,src,j,grid,r);stages[lev,j]=stage
            emit('boundary_subspaces',dict(level=lev,step=j,**fitting.invariants(m,src,src['upper'],src['lower'],j)))
        emit('restored',dict(level=lev,initial_area=m.area0,points=len(m.w)))
    coarse=[stages['coarse',j] for j in (12,16)]
    shape=(coarse[0].field.nc,2,2);C=np.zeros(shape)
    emit('fd',checks(coarse[-1],C))
    weights=np.array(op['weights'])
    def score(rr):
        u=np.array([fitting.components(v,r) for v in rr]);return float(weights@(u.mean(axis=0)+u.max(axis=0)))
    def bounds(rr):
        return np.array([fitting.components(v,r) for v in rr]).max(axis=0)
    before=[f.read(C,True,True) for f in coarse]
    current=[d[0] for d in before]
    base=initialscore=score(current)
    ball=np.array([sampled_contacts(f,d[2],hard[f.j],4200,385+f.j) for f,d in zip(coarse,before)])
    emit('zero',dict(frames=current,score=base,ordered_balls=ball))
    stalls=0;accepted=0
    for it in range(op['steps']):
        D,pr=fitting.propose(before,C,op['trust'][stalls],weights)
        allowance=np.array(op['leeway']);trials=[];ok=False
        for rate in op['rates']:
            new=C+rate*D
            clip=float(np.linalg.svd(new,compute_uv=False)[:,0].max())
            if clip>=op['map_limit']:
                trials.append(dict(rate=rate,reason=['finite_horizontal_map']));continue
            data=[f.read(new) for f in coarse];rr=[d[0] for d in data]
            obj=score(rr);values=bounds(rr);last=bounds(current)
            reason=[key for key,u,v,b in zip(('area','energy','curvature','metric'),values,last,allowance) if u>v+b]
            if obj>=base-op['min_gain']:reason.append('objective')
            contacts=None
            if not reason:
                contacts=np.array([sampled_contacts(f,d[2],hard[f.j],4200,385+f.j) for f,d in zip(coarse,data)])
                if np.any(contacts>np.maximum(0,ball)+op['ball_leeway']):reason.append('ordered_balls')
            trials.append(dict(rate=rate,reason=reason,frames=rr,objective=obj,ordered_balls=contacts))
            if not reason:
                C=new;base=obj;current=rr;ball=contacts;ok=True;accepted+=1;break
        np.savez_compressed(out/f'finite-horizontal-step-{it}.npz',controls=C,direction=D,rate=rate if ok else 0,knots=grid)
        emit('step',dict(iteration=it,accepted=rate if ok else 0,prediction=pr,trials=trials))
        stalls=0 if ok else stalls+1
        if stalls>=len(op['trust']):break
        if ok:before=[f.read(C,True) for f in coarse]
    np.savez_compressed(out/'whole-time-horizontal-shape.npz',C=C,knots=grid,ease_parameters=endpoint,initial_time_factor=0,terminal_time_factor=1)
    for lev,m in meshes.items():
        for j in range(1,17):
            stage=stages.get((lev,j))
            if stage is None:
                # Only the fixed nine-field trial forms were retained for these fourteen times.
                Y=m.geometry(j/16,endpoint)
                P=m.rotate(j)[0]
                F={k:Y[k] for k in ('X','T','N','II')}
                F['hard_trace']=P
                stage=fitting.Stage(m,F,j,grid,r)
            original=not np.any(C) and (lev,j) in stages
            rr,_,Y,fields=stage.read(C,original=original)
            contact=sampled_contacts(stage,Y,hard[j],op['held_ball_count'],117+j)
            extra=fitting.invariants(m,stage.F,fields[0],fields[1],j)
            emit('actual',dict(level=lev,ordered_balls=contact,**rr,**extra))
            U,L,pot,stream,flux=fields
            if j in (8,12,16):
                np.savez_compressed(out/f'corrected-{lev}-{j}.npz',X=Y['X'],T=Y['T'],G=Y['G'],N=Y['N'],II=Y['II'],K=Y['K'],
                    upper=U,lower=L,primal=pot,stream=stream,flux=flux,hard_trace=stage.F['hard_trace'],
                    **{k:m.d[k] for k in ('x','u','weights','area','triangle','gradient','radial_grid','barycentric')})
            else:
                np.savez_compressed(out/f'corrected-forms-{lev}-{j}.npz',upper=U,lower=L)
    emit('complete',dict(accepted=accepted,initial_objective=initialscore,final_objective=base,
        largest_matrix_norm=float(np.linalg.svd(C,compute_uv=False)[:,0].max()),seconds=time.perf_counter()-start,
        files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))


if __name__=='__main__':
    main()
