"""Continue the genuinely improved seven-step R937 shape in a full two-dimensional Cartesian space."""
from pathlib import Path
import argparse,hashlib,io,json,zipfile
import numpy as np
from r937_release_the_two_cartesian_sides_in_material_arclength import (
    PositiveMeridian,PhysicalArclength,recover_swept,EndCap,TerminalObserver,LEFT,HIGH,T)
from r937_continue_real_contact_and_fold_with_time_eliminated import recover,measure,strict,checks
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_repair_the_actual_bvp_contact_and_curvature import read_current,put,costs
from r937_global_compatible_projection_of_material_tangent_frames import (
    Surface,Geometry,collocation,operator,step,physical_halfspaces,project_to_halfspaces)


def initial_shape(path,inputs,cap,params):
    st,_=read_current(inputs[0]);_,knots,modes,_,_=recover(inputs[1])
    live,_=recover_swept(inputs[2],st,cap,knots,modes)
    raw=path.read_bytes()
    if len(raw)!=70395 or hashlib.sha256(raw).hexdigest()!='18cff53b10b50c41ce2829b90f0069c8f4c2133b8411b617f7b723bae4bcbb64':
        raise ValueError('different actual global arclength job')
    key='original_six_accepts_with_free_global_arclength'
    with zipfile.ZipFile(io.BytesIO(raw)) as f:
        files=f.namelist();z=[n for n in files if n.rsplit('/',1)[-1]=='summary.json']
        dep=min(n.count('/') for n in z);sp,=[n for n in z if n.count('/')==dep]
        sr=f.read(sp)
        if hashlib.sha256(sr).hexdigest()!='ddac580716319b61c345571a98b58cded9efe70985e31e086e4de02d343320e9':raise ValueError('different actual three branch endpoint')
        b=json.loads(sr);chosen=[a['chosen'] for a in b['stages'][key]['steps'] if a['chosen'] is not None]
        if (not b['complete'] or b['error'] is not None or chosen!=[[5,.03125]] or
            not b['stages'][key]['passes_against_original_six_accepts']):raise ValueError('missing actual improvement on both grids')
        nm,=[n for n in files if n.endswith(key+'/final-swept-physical.npz')]
        current=f.read(nm)
        with np.load(io.BytesIO(current),allow_pickle=False) as v:
            q=v['q'];ks=v['radial_knots'];ms=v['angular_modes']
        path_clocks,=[n for n in files if n.rsplit('/',1)[-1]=='physical-clocks.npz']
        state=f.read(path_clocks)
    g=TerminalObserver(9,43,True,cap)
    ref=[PositiveMeridian(LEFT,HIGH,params['global_cells'],g.t),PositiveMeridian(T,HIGH,params['return_cells'],g.t),
         PositiveMeridian(*params['cross_seam'],params['cross_seam_cells'],np.r_[g.t,T])]
    with np.load(io.BytesIO(state),allow_pickle=False) as old:
        for i,c in zip((3,1,2),ref,strict=True):
            if not (np.array_equal(c.nodes,old['nodes_'+str(i)]) and
                    np.array_equal(c.speed.c,old['positive_speed_poly_'+str(i)]) and
                    np.array_equal(c.columns.t,old['knots_'+str(i)])):raise ValueError('original positive clock differs')
        if not np.array_equal(live.q,old['actual_six_accepted_swept_q']):raise ValueError('different preceding real six-step state')
    shape=PhysicalArclength(live,ref,params['angular_order'],q)
    if not np.array_equal(shape.modes,ms) or not np.array_equal(shape.rad.t,ks):raise ValueError('altered shape field')
    shape.w=cap.w
    return shape,dict(archive='15338533848',run='46332634611',chosen=chosen,stored_q_sha256=hashlib.sha256(current).hexdigest(),
                      previous_true_accepted=6,validation=b['stages'][key]['final'])


def dense(F,rows,base):
    return [Geometry(z+F.apply(t,p),t,w) for (t,p,w),z in zip(rows,base,strict=True)]


def improves_samples(new,old,r):
    return all(n.eta<o.eta and n.rms<o.rms and n.polar_energy<o.polar_energy and
        max(0.,n.stats(r)['curvature_times_r']-1)<=max(1e-10,max(0.,o.stats(r)['curvature_times_r']-1)*(1+1e-4))
        for n,o in zip(new,old,strict=True))


def main():
    ap=argparse.ArgumentParser()
    for k in ('params','previous_params','original','accepted_contact','six','arclength','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();cfg=json.loads(a.params.read_bytes());params=json.loads(a.previous_params.read_bytes());root=a.out
    root.mkdir(parents=True,exist_ok=True);cap=EndCap(24)
    live,prior=initial_shape(a.arclength,(a.original,a.accepted_contact,a.six),cap,params)
    grids=[TerminalObserver(*z,bool(i),cap) for i,z in enumerate(cfg['whole_grids'])]
    phase=np.linspace(0.,np.pi,7)
    trials=dict(source=prior,fixed_tensor='original R937 eight positive angular samples and its original two regular hard collars',
                complete=False,whole_metric_verified=False,continuous_rolling_verified=False,levels=[])
    try:
        for level in cfg['levels']:
            nr,na,nit=level;clock=PositiveMeridian(LEFT,HIGH,nr,np.unique(np.r_[grids[0].t,grids[1].t]))
            F=Surface(live,clock,na)
            rows=[collocation(clock,g.t,na*2+(7 if i else 0),.59 if i else .31) for i,g in enumerate(grids)]
            base=[live.field(t,p) for t,p,_ in rows]
            S=F.sparse_basis(*rows[0][:2]);data=dict(level=level,steps=[]);trials['levels'].append(data)
            for it in range(nit):
                d=dense(F,rows,base);before,sw=measure(F,grids,phase)
                r=max(np.sqrt(29097./4000000.),max(v['tau'] for v in sw))
                rec=dict(iteration=it,before=[v.stats(r) for v in d],whole_before=costs(before),candidates=[],selected=None)
                data['steps'].append(rec);put(root/'summary.json',trials)
                C=Cloud(grids[-1],F,np.pi/2);local=C.rows(8)
                rec['actual_direction_probe']=[checks(grids[-1],F,np.pi/2,C,local,seed) for seed in (4509,92101)]
                if not all(z['passed'] for z in rec['actual_direction_probe']):raise ArithmeticError('actual global field directions did not close')
                A,margin=physical_halfspaces(F,grids)
                best=None;winner=None
                for name,joint,peak in [('polar',False,0.),('peak_and_curvature',True,48.)]:
                    H,b,old_energy=operator(d[0],S,r,joint,peak)
                    dq,meta=step(H,b)
                    rec['candidates'].append(dict(method=name,model=meta,updates=[]))
                    candidate=rec['candidates'][-1]
                    for constrained in (False,True):
                        if constrained:
                            inc,desc=project_to_halfspaces(dq,H,A,margin)
                        else:inc,desc=dq,dict(projected=False)
                        if not np.isfinite(inc).all():raise ArithmeticError('nonfinite actual global step')
                        trial=dict(physical_halfspaces=desc,line=[]);candidate['updates'].append(trial)
                        pre=min(1.,cfg['maximum_control']/max(float(abs(inc).max()),1e-15))
                        for mult in cfg['scales']:
                            alpha=mult*pre;probe=F.with_q(F.q+alpha*inc)
                            row=dict(alpha=alpha,accepted=False);trial['line'].append(row)
                            try:nd=dense(probe,rows,base)
                            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                                row['error']=str(e);continue
                            row['dense']=[z.stats(r) for z in nd]
                            if not improves_samples(nd,d,r):continue
                            whole,sweep=measure(probe,grids,phase);row['whole']=costs(whole)
                            row['swept']=[{k:v[k] for k in ('D','k','ball')} for v in sweep]
                            passed=strict(whole,before,sweep,sw);row['passes_actual_geometry']=bool(passed)
                            score=max(z.eta for z in nd)
                            if passed and (best is None or score<best):
                                best=score;winner=probe;rec['selected']=[name,constrained,float(alpha)]
                                row['accepted']=True
                    put(root/'summary.json',trials)
                if winner is None:break
                F=winner
                np.savez(root/('current-'+str(nr)+'-'+str(na)+'.npz'),q=F.q,nodes=clock.nodes,
                         speed_hermite=clock.speed.c,knots=clock.columns.t,angular_count=na)
            # Apply the actual accepted spatial update at this level before building another basis.
            live=F
            full,sweep=measure(live,grids,np.linspace(0.,np.pi,11))
            data.update(final=costs(full),swept=[{k:v[k] for k in ('D','k','ball')} for v in sweep])
            put(root/'summary.json',trials)
        trials['complete']=True
    except Exception as e:
        trials['error']=type(e).__name__+': '+str(e);raise
    finally:
        put(root/'summary.json',trials)
        print(json.dumps(dict(complete=trials['complete'],error=trials.get('error'),
            levels=[dict(chosen=[x['selected'] for x in r['steps']],final=r.get('final')) for r in trials['levels']],
            sha256=hashlib.sha256((root/'summary.json').read_bytes()).hexdigest()),separators=(',',':')),flush=True)


if __name__=='__main__':main()
