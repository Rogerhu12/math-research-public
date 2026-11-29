"""Completed R792 -> one new fixed-material full spatial solve; all scientific units in public Actions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import numpy as np
from r726_closed_spinor_fourier import public
from r785_actual_nonlinear_cap_continuation_20261128 import Journal,Pause,pack,authenticated
from r785_actual_matched_pose_search import arrays,finite_json
from r792_fourier_body_and_anchored_pose import Design as OldDesign,Grid as OldGrid,restricted_master
from r792_same_material_full_observer import make_phase,subgrid
from r792_true_registered_deep_cap import worldwide
from r792_actual_full_shape_solve_20261128 import hard,qualified
from r799_actual_lift_transfer import project_master,Master
from r799_actual_positive_attachment import cap
from r799_complete_shape_and_pose import Design,Grid
from r799_complete_material_observer import observe
from r799_full_real_operator import model,check
from r799_same_label_transfer import old_rate,debit


class Book(Journal):
    def __init__(self,req,cfg,limit):
        self.root=Path(os.environ['RUNNER_TEMP'])/'r799-paid';self.root.mkdir(exist_ok=True)
        self.identity=hashlib.sha256(pack(dict(sources=req['source_sha256'],originals=req['completed_sources'],config=cfg))).hexdigest()
        self.start=time.monotonic();self.limit=limit;self.data={};self.costs={};self.next=None
        self.path=self.root/'units.jsonl'
        if self.path.exists():
            for line in self.path.open('rb'):
                v=json.loads(line)
                if v['fingerprint']!=self.identity or v['key'] in self.data:raise ValueError('Incompatible R799 paid continuation.')
                self.data[v['key']]=v['data'];self.costs[v['key']]=v['seconds']
        self.opening=len(self.data);self.file=self.path.open('a',buffering=1)


def receipt(root,metadata):
    def literal(key):
        q=metadata['members'][key]
        return authenticated(root/q['name'],q['bytes'],q['sha256'])
    final=json.loads(literal('final'));cfg=json.loads(literal('config'))
    if final['fingerprint']!=metadata['fingerprint']:raise ValueError('Wrong completed scientific fingerprint.')
    units={}
    for line in literal('units').splitlines():
        z=json.loads(line);key=z['key']
        if key in units or z['fingerprint']!=final['fingerprint']:raise ValueError('Wrong or duplicated original scientific unit.')
        units[key]=z['data']
    if len(units)!=final['retained_units']:raise ValueError('Previous natural journal is incomplete.')
    key='r792_one_finest_physical_C2_seed_and_metric';ref=units[key];orig=metadata['members']['master']
    if (orig['name'],orig['bytes'],orig['sha256'])!=(ref['name'],ref['bytes'],ref['sha256']):raise ValueError('Wrong collar and full-material master.')
    literal('master')
    with np.load(root/orig['name'],allow_pickle=False) as raw:data={key:raw[key] for key in raw.files}
    term=final.get('actual') or {};accepted=final.get('last_accepted') or {}
    if 'actual_x' in term and term.get('theta') is not None:x,theta,which=term['actual_x'],term['theta'],'terminal actual'
    elif 'x' in accepted:x,theta,which=accepted['x'],accepted['theta'],'latest actual accepted'
    elif units.get('r792_st0_start',{}).get('regular'):
        # An unfinished first J may have no accepted successor, but only the original
        # evaluated complete initial pose and its exact selection rule may enter here.
        candidates=[]
        for j,sine in enumerate(cfg['initial_sines']):
            obs=units.get(f'r792_st0_full_initial_pose_{j}')
            if obs is None:raise ValueError('Incomplete previously paid initial pose selection.')
            if obs['regular']:candidates.append((obs['independent']['rms_plus_shape'],float(np.arcsin(sine))))
        if not candidates:raise ValueError('The original donor measured no regular tilted pose.')
        theta=min(candidates)[1];x=[0.]*OldDesign(cfg['stages'][0]).size;which='already evaluated complete stage-zero start'
    else:raise ValueError('No previously evaluated completed shape and physical tilted pose exists in this source.')
    stage=[i for i,s in enumerate(cfg['stages']) if OldDesign(s).size==len(x)]
    if len(stage)!=1:raise ValueError('The original full parameter space is ambiguous.')
    expected=metadata['terminal_parameters']
    if (list(np.shape(x))!=expected['shape'] or hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest()!=expected['sha256']
            or float(theta)!=metadata['completed_work']['actual_theta']):raise ValueError('Wrong completed R792 parameter and tilt bytes.')
    paid={k:final[k] for k in ('fingerprint','kind','next','retained_units','exclusive_science_seconds','allocation_wall','real_accepted',
                              'complete_saved_columns','complete_saved_svd','original_R773_J_replayed','prior_R771_signed_work_replayed')}
    paid.update(selected=which,old_stage=stage[0],theta=theta,original_x=x,
                inherited_R773=(final.get('source') or {}).get('original_501'),original_endpoint=metadata)
    return data,np.asarray(x,float),float(theta),stage[0],cfg,units,paid


def get_inputs(book,root,request,cfg):
    base,x,theta,idx,prior,units,paid=receipt(root,request['completed_sources']['r792'])
    # Administrative ledger copy precedes the first new projection or chart gate.
    (book.root/'completed_R792_original_fees.json').write_bytes(pack(paid))
    mats=[restricted_master(base,i) for i in range(3)];od=OldDesign(prior['stages'][idx]);og=[OldGrid(m,od,i) for i,m in enumerate(mats)]
    ref=Design(cfg['stages'][0]);fn=lambda n:project_master(og[2],x,theta,ref.nu,n)
    lower=arrays(book,'new_transfer_first_angle_projection',lambda:fn(cfg['projection_angles'][0]))
    data=arrays(book,'new_transfer_full_angle_projection',lambda:fn(cfg['projection_angles'][1]))
    if not np.array_equal(data['r'],lower['r']):raise ValueError('Independent lift read changed the material radii.')
    book.once('true_lower_vs_finer_spinor_projection',lambda:dict(two_radial_jet_peaks=np.max(abs(data['z']-lower['z']),axis=(1,2,3)).tolist(),
          centroids=np.max(abs(data['body_centroid']-lower['body_centroid']),axis=(1,2)).tolist(),minimum_chart=float(data['chart_minimum']),
          same_fixed_material_and_all_columns=True))
    # Only the archived strict possible surface on the two native tails is admissible.
    # The single extra directed splice is new science; no earlier dyadic units are run.
    sectors={}
    for side in (-1,1):
        prior_sec=units[f'r792_real_normalized_sector_{side}']
        keys=[k for k in units if k.startswith(f'r785_real_inner_and_middle_sectors_{side}_')]
        if len(keys)!=1:raise ValueError('Wrong original inner and positive-collar ranges.')
        sectors[side]=book.once(f'new_actual_positive_attachment_{side}',lambda:cap(data,base,prior_sec,units[keys[0]],side))
    world=lambda th,c:[worldwide(s,th,c,sectors[s]) for s in (-1,1)]
    master=Master(data);new=Grid(mats[2],od,x,theta,master,ref,cfg['stages'][0]['comparison_extra'])
    working=arrays(book,'original_actual_work_gauge_needed_for_new_material_transfer',
                   lambda:old_rate(og[0 if idx==0 else 1],x,theta))
    from types import SimpleNamespace
    p=make_phase(SimpleNamespace(r=working['r']),working['rate'],working['rate_r'])
    zero=np.zeros(ref.size)
    first_work=Grid(mats[0],od,x,theta,master,ref,cfg['stages'][0]['work_extra'])
    z=arrays(book,'r799_s0_initial_actual_geometry_0',
             lambda:one_observation(first_work,zero,world,None,True))
    if not bool(z['regular']):
        raise ArithmeticError('Unclosed actual first work field for material transfer: '+bytes(z['reason']).decode())
    ps=make_phase(first_work,z['all_rate'],z['all_rate_r']);peaks=[]
    for start in range(0,len(new.r),12):
        ids=np.arange(start,min(start+12,len(new.r)))
        d=arrays(book,f'same_material_six_{start}',lambda:debit(subgrid(og[2],ids),x,theta,p,new.subset(ids),zero,cfg['transfer_material_labels'],ps))
        peaks.append(d['all_six_peak'])
    paid.update(two_attachments=sectors,initial_transfer_six=np.max(peaks,axis=0).tolist(),
                original_J_rerun=0,original_dyadic_transfers_rerun=0)
    return mats,od,x,theta,master,world,paid


def one_observation(grid,x,world,phase,save):
    try:
        value,_,extra=observe(grid,x,world,external=phase)
        keep=extra if save else {n:extra[n] for n in ('all_rate','all_rate_r')}
        return dict(**keep,summary=np.frombuffer(pack(finite_json(value)),np.uint8),regular=np.array(True))
    except (FloatingPointError,ArithmeticError,np.linalg.LinAlgError) as e:
        return dict(regular=np.array(False),reason=np.frombuffer(str(e).encode(),np.uint8))


def pair(b,key,g,x,world,save=False):
    def one(i,phase):
        return arrays(b,key+f'_actual_geometry_{i}',lambda:one_observation(g[i],x,world,phase,save))
    work=one(0,None)
    if not bool(work['regular']):return dict(regular=False,reason=bytes(work['reason']).decode())
    phase=make_phase(g[0],work['all_rate'],work['all_rate_r']);fine=one(1,phase)
    if not bool(fine['regular']):return dict(regular=False,reason=bytes(fine['reason']).decode())
    return dict(regular=True,work=json.loads(bytes(work['summary'])),independent=json.loads(bytes(fine['summary'])))


def solve(b,inputs,cfg):
    mats,od,ox,theta,master,world,paid=inputs
    history=[];prev=None;x=None
    for st,s in enumerate(cfg['stages']):
        d=Design(s);x=np.zeros(d.size) if prev is None else d.expand(prev,x);prev=d
        a,c=((0,1) if st==0 else (1,2))
        grids=(Grid(mats[a],od,ox,theta,master,d,s['work_extra']),Grid(mats[c],od,ox,theta,master,d,s['comparison_extra']))
        tag=f'r799_s{st}';current=pair(b,tag+'_initial',grids,x,world,True);station=dict(dimension=d.size,initial=current,accepted=[]);history.append(station)
        if not current['regular']:station['status']='new_ordinary_chart_unclosed';continue
        trust=cfg['initial_trust']
        for it in range(s['iterations']):
            key=tag+f'_i{it}';w=current['work'];f=current['independent']
            if qualified(current,cfg,cfg['solver_tolerance']):station['status']='actual_same_metric_solver_tolerance';break
            sv,cols=model(b,key,grids[0],x,cfg)
            if it==0 and not check(b,key,grids[0],x,sv,cols):
                del cols
                sv,cols=model(b,key+'_refined_actual_FD',grids[0],x,cfg,(7e-7,1.5e-7,4e-8))
                if not check(b,key+'_refined_actual_FD',grids[0],x,sv,cols):
                    station['status']='independent_full_direction_unclosed';break
            del cols;pool=[]
            for group,steps in enumerate((cfg['fractions'],cfg['recovery_fractions'])):
                for j,direction in enumerate(sv['directions']):
                    delta=direction*min(1.,trust/max(np.linalg.norm(direction),1e-300))
                    for k,h in enumerate(steps):
                        y=x+h*sv['all_scalings']*delta
                        tr=pair(b,key+f'_trial_{group}_{j}_{k}',grids,y,world)
                        if not tr['regular']:continue
                        nw,nf=tr['work'],tr['independent']
                        if nw['rms_plus_shape']>=w['rms_plus_shape'] or nf['rms_plus_shape']>=f['rms_plus_shape']:continue
                        if any(hard(v,cfg) and not hard(z,cfg) for v,z in ((w,nw),(f,nf))):continue
                        pool.append((nf['rms_plus_shape'],y,tr,group,j,k))
                if pool:break
            if not pool:station['status']='all_actual_steps_exhausted';break
            _,x,current,group,j,k=min(pool,key=lambda z:z[0]);trust=min(5.,1.18*trust)
            receipt=b.once(key+'_accepted',lambda:dict(x=x.tolist(),stage=st,iteration=it,trust=trust,group=group,ridge=j,scale=k,observation=current))
            station['accepted'].append(dict(iteration=it,eta=current['independent']['eta'],curvature=current['independent']['curvature'],trust=trust))
            print('R799_ACCEPT',st,it,current['independent']['eta'],current['independent']['curvature'],flush=True)
        station.setdefault('status','iteration_limit')
        last=pair(b,tag+'_last',grids,x,world,True)
        station.update(last=last,metric_goal=qualified(last,cfg,cfg['metric_goal']),solver_goal=qualified(last,cfg,cfg['solver_tolerance']))
    return dict(history=history,actual_x=x.tolist(),theta=theta,exact_continuous_isometry=None,continuous_global_reach=None)


def main():
    public();a=argparse.ArgumentParser();a.add_argument('--configuration',required=True,type=Path)
    a.add_argument('--source-dir',required=True,type=Path);a.add_argument('--max-seconds',required=True,type=float);args=a.parse_args()
    cfg=json.loads(args.configuration.read_bytes());req=json.loads(Path(os.environ['R799_REQUEST']).read_bytes());b=Book(req,cfg,args.max_seconds)
    kind='terminal';error=None;paid=None;actual=None
    try:
        inputs=get_inputs(b,args.source_dir,req,cfg);paid=inputs[-1];actual=solve(b,inputs,cfg)
    except Pause:kind='paid_partial'
    except Exception as e:kind='scientific_error';error=type(e).__name__+': '+str(e);raise
    finally:
        b.file.close()
        previous=b.root/'completed_R792_original_fees.json'
        if paid is None and previous.is_file():paid=json.loads(previous.read_bytes())
        accepted=[k for k in b.data if k.endswith('_accepted')]
        final=dict(kind=kind,error=error,fingerprint=b.identity,next=b.next,prior=paid,actual=actual,retained_units=len(b.data),
             new_units=len(b.data)-b.opening,last_accepted=b.data[accepted[-1]] if accepted else None,
             real_accepts=len(accepted),complete_columns=sum('_complete_column_' in k for k in b.data),
             complete_svd=sum(k.endswith('_actual_svd_and_directions') for k in b.data),
             exclusive_science_seconds=sum(b.costs.values()),allocation_wall=time.monotonic()-b.start,
             certified_interior_isometry=None,continuous_all_time_shell=None)
        (b.root/'final.json').write_bytes(pack(final));print('R799_FINAL',pack(final).decode(),flush=True)


if __name__=='__main__':main()
