"""Run152: one independent fixed R1193 metric with a free actual initial surface.

All sources, the independent target, seeds, complete nonlinear and Krylov budgets,
and native/doubled/refit/terminal evaluations are declared in the parameters.
Every new direction is tested by the original real signed-geometry filter.
"""
import argparse,hashlib,json,traceback
from pathlib import Path
import numpy as np
from r1193_sparse_cartesian_world import World,FAMILIES,Mesh,Tiled,base,target as prescribed_target,digest,BASELINE,GRIP_TRANSITION,CLOCK,FEATURE
from r1193_geometry_bundle_inverse import train
from r1193_cartesian_measurements import measure,terminal,prev,current_probes,direct_jets


def identity(path):
    data=path.read_bytes()
    return dict(path=path.name,bytes=len(data),sha256=digest(data))


def clean(x):
    problems=[];value=prev.json_ready(x,problems)
    if problems and isinstance(value,dict):value['nonfinite_fields']=problems
    return value


def write(path,value):
    data=(json.dumps(clean(value),sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    temp=path.with_suffix('.partial');temp.write_bytes(data);temp.replace(path)
    return identity(path)


def point(folder,name,world):
    path=folder/(name+"-field.npz")
    np.savez(path,family=world.family,order=world.order,time_degree=world.degree,
        ambient_keys=np.asarray(world.keys,dtype="<i4"),
        x_knots=world.kx.astype("<f8"),y_knots=world.ky.astype("<f8"),
        coefficients=world.z.astype("<f8"),
        basis="whole ambient Cartesian Fourier and local C2 tensor B-splines; full Chebyshev including t=0",
        baseline=json.dumps(BASELINE,sort_keys=True,separators=(",",":")),
        grip_transition=json.dumps(GRIP_TRANSITION,sort_keys=True,separators=(",",":")),
        clock=json.dumps(CLOCK,sort_keys=True,separators=(",",":")),
        feature=json.dumps(FEATURE,sort_keys=True,separators=(",",":")))
    return dict(field_identity=world.identity(),archive=identity(path))

def fixed_target(params):
    mesh=Mesh(29,40);h=hashlib.sha256()
    h.update(json.dumps(params["fixed_geometry"],sort_keys=True,separators=(",",":")).encode())
    g=prescribed_target(mesh.labels,mesh.a,mesh.u)
    for chart in np.unique(mesh.labels):
        ids=mesh.labels==chart
        h.update(str(chart).encode());h.update(g[ids].astype("<f8").tobytes())
        h.update(mesh.a[ids].astype("<f8").tobytes());h.update(mesh.u[ids].astype("<f8").tobytes())
    return dict(sha256=h.hexdigest(),source=params["fixed_geometry"],witness_grid=mesh.facts,
        definition="Independent prescribed R1193 positive metric on every chart; all fitted initial positions remain variables and never replace this target")

def compare(first,last,cfg):
    mesh=Mesh(cfg['validation_radial'],cfg['validation_angular'])
    left,right=Tiled(first,mesh),Tiled(last,mesh);maxima=np.zeros(6)
    times=np.linspace(0,1,cfg['validation_phases'])
    for t in times:
        dj=left.field(float(t))-right.field(float(t))
        maxima=np.maximum(maxima,np.linalg.norm(dj,axis=-1).max(axis=0))
        for probe in current_probes(mesh,float(t),cfg['validation_angular']):
            delta=direct_jets(first,probe,float(t))-direct_jets(last,probe,float(t))
            maxima=np.maximum(maxima,np.linalg.norm(delta,axis=-1).max(axis=0))
    return dict(phases=len(times),six_jet_max=maxima.tolist(),current=first.identity(),other=last.identity(),
        scope='same current material six-jet on the entire fixed validation mesh plus actual physical pulse/taper probes at every original comparison phase')


def run(family,params,folder):
    folder.mkdir(parents=True,exist_ok=True);settings=params['settings'];target=fixed_target(params)
    conf=params['family_settings'][family]
    def push(event):
        print(json.dumps(clean(dict(family=family,**event)),allow_nan=False,separators=(',',':')),flush=True)
    def attempt(errors,where,fn):
        try:return fn()
        except Exception as e:
            row=dict(where=where,type=type(e).__name__,message=str(e),trace=traceback.format_exc(limit=6))
            errors.append(row);push(row);return None
    def check(w,cfg,tag,errors):
        phases=np.linspace(0,1,cfg['validation_phases'])
        def progress(mode,row):
            if row['phase']==1 or row['phase']==0 or int(round(row['phase']*(len(phases)-1)))%8==0:
                push(dict(evaluation=tag,mode=mode,**row))
        return attempt(errors,'independent_whole_measurements',lambda:measure(w,cfg,phases,progress))
    def fitted(cfg0,seed,old,tag,errors,jitter=False):
        cfg=dict(cfg0,**conf);w=World(family,cfg['order'],cfg['time_degree'])
        if old is not None:w.lift(old)
        push(dict(optimization=tag,started=True,parameters=int(w.z.size)))
        result=attempt(errors,'full_physical_inverse',lambda:train(w,cfg,seed,jitter,
                       lambda packet:push(dict(optimization=tag,**packet['optimization']))))
        hist=[]
        if result is not None:w.z,hist=result
        return w,hist,result is not None
    def complete(obs,cfg):
        return isinstance(obs,dict) and all(obs.get(k,{}).get('completed',0)==cfg['validation_phases']
                                            for k in ('native','doubled'))
    def rank(obs):
        if obs is None:return None
        e=obs['doubled']['extrema']
        end=obs['doubled']['phases'][-1]
        return (e['fixed_gram']['maximum']+.07*max(0.,e['principal_absmax']['maximum']-conf['inverse_radius'])+
                .05*max(0.,e['ordered_inverse']['maximum']-conf['inverse_radius'])+3.*max(0.,.2-end['held_ratio'])+
                max(0.,.2-end['grip_ratio'])+.01*end['face_orientation_errors'])
    stages=[];frozen=[];refits=[];allwords=[]
    def stage(i,lev,seed,parent):
        cfg=settings['levels'][lev];tag='stage-%02d'%i;err=[]
        w,hist,opt=fitted(cfg,seed,None if parent is None else parent['word'],tag,err,parent is None and i!=0)
        archive=attempt(err,'field_archive',lambda:point(folder,tag,w));obs=check(w,cfg,tag,err)
        ok=opt and complete(obs,cfg);score=attempt(err,'selection_score',lambda:rank(obs))
        item=dict(family=family,stage=i,level=lev,seed=seed,parent=None if parent is None else parent['id'],
            status='complete' if ok else 'numerical_failure',optimization_returned=opt,original_target=target['sha256'],
            requested_phases=cfg['validation_phases'],measurements=obs,field=archive,history=hist,score=score,errors=err)
        rec=write(folder/(tag+'-return.json'),item)
        stages.append(dict(index=i,**rec));push(dict(stage=i,status=item['status'],score=score,return_file=rec))
        return dict(word=w,ok=ok,score=score,id=i,seed=seed)
    for i,seed in enumerate(settings['coarse_seeds']):
        allwords.append(stage(i,0,seed,None))
    chosen=min(allwords,key=lambda q:(not q['ok'],q['score'] is None,np.inf if q['score'] is None else q['score'],q['id']))
    for lev in (1,2,3):
        chosen=stage(lev+2,lev,chosen['seed'],chosen)
    src=chosen['word']
    fixed=World(family,src.order,src.degree,src.z.copy());fixed.z.flags.writeable=False
    archive=point(folder,'immutable-original',fixed)
    write(folder/'original-metric.json',dict(family=family,target=target,immutable_word=archive,
          source_stage=chosen['id'],status='complete' if chosen['ok'] else 'numerical_failure'))
    prior=last=fixed;last_tag='immutable-original'
    for i,cfg in enumerate(settings['fixed']):
        err=[];tag='frozen-level-%02d'%i;obs=check(fixed,cfg,tag,err)
        ok=complete(obs,cfg)
        rec=write(folder/(tag+'-return.json'),dict(family=family,id=i,status='complete' if ok else 'numerical_failure',
            target=target['sha256'],field=fixed.identity(),requested_phases=cfg['validation_phases'],measurements=obs,errors=err))
        frozen.append(dict(index=i,**rec));push(dict(frozen=i,return_file=rec,status='complete' if ok else 'numerical_failure'))
        err=[];tag='fixed-metric-refit-%02d'%i;w,hist,opt=fitted(cfg,chosen['seed'],prior,tag,err)
        archive=attempt(err,'field_archive',lambda:point(folder,tag,w));obs=check(w,cfg,tag,err)
        cmp0=attempt(err,'fixed_word_comparison',lambda:compare(w,fixed,cfg))
        cmp1=attempt(err,'previous_refit_comparison',lambda:compare(w,prior,cfg));ok=opt and complete(obs,cfg)
        rec=write(folder/(tag+'-return.json'),dict(family=family,id=i,status='complete' if ok else 'numerical_failure',
            original_target=target['sha256'],requested_phases=cfg['validation_phases'],field=archive,history=hist,
            optimization_returned=opt,measurements=obs,vs_original=cmp0,vs_preceding_refit=cmp1,errors=err))
        refits.append(dict(index=i,**rec));push(dict(refit=i,return_file=rec,status='complete' if ok else 'numerical_failure'))
        prior=w
        if opt or obs is not None:last=w;last_tag=tag
    err=[];idx=attempt(err,'whole_terminal',lambda:terminal(last,folder/'terminal'/'closed-body-mesh',settings['terminal'],push))
    archive=attempt(err,'terminal_field_archive',lambda:point(folder,'terminal',last))
    keys=('completed_phases','initial_mesh_D','extrema','index_file','detail_files','meshes','errors','topologies')
    report=dict(schema='run152-r1193-whole-fixed-metric-family-v1',family=family,original_target=target,
        current_carrier=dict(BASELINE),grip_transition=dict(GRIP_TRANSITION),clock=dict(CLOCK),feature=dict(FEATURE),
        geometry_scope='The .140 radius uses a 1.40 design D upper. Each current corrected F0 is measured independently. The nodal .002 position envelope and finite normal queries are not continuum bounds.',
        volume_objective='No imposed volume change; noncongruence is independently measured modulo the full E(3).',
        actual_linear_solver=params['sparse_physical_solver'],
        finite_geometry_method={k:conf[k] for k in ('inverse_radius','geometry_buffer_radius',
            'geometry_weight_multiplier','geometry_relative_tolerance','held_D_upper','volume_weight',
            'position_envelope','position_buffer','position_weight')},terminal_choice=last_tag,
        terminal_field=archive,stage_returns=stages,frozen_returns=frozen,refit_returns=refits,requested_phases=69,
        requested_meshes=7,terminal=None if idx is None else {k:idx[k] for k in keys if k in idx},terminal_errors=err)
    rec=write(folder/'family-return.json',report);push(dict(family_finished=True,return_file=rec))


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--family',required=True,choices=FAMILIES);ap.add_argument('--parameters',required=True,type=Path)
    ap.add_argument('--out',required=True,type=Path)
    args=ap.parse_args()
    run(args.family,json.loads(args.parameters.read_text()),args.out)
