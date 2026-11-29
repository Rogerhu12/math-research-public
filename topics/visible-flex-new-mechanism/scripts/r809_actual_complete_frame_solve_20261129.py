"""R809. Finite-angle full material solve from the completed R799 spatial surface."""
import argparse
from decimal import Decimal, InvalidOperation
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
from r726_closed_spinor_fourier import public
from r785_actual_nonlinear_cap_continuation_20261128 import Journal,Pause,pack
from r785_actual_matched_pose_search import arrays,finite_json
from r792_actual_full_shape_solve_20261128 import hard,qualified
from r809_completed_parent_ordinary_transfer import PositiveSeed,receive,member
from r809_frame_complete_physical_operator import identifier,full_model
from r809_same_surface_full_position_observer import Reading,indexed
from r809_true_parent_frame_fields import Design,Field


class Book(Journal):
    def __init__(self,req,cfg,limit):
        self.root=Path(os.environ['RUNNER_TEMP'])/'r809-paid';self.root.mkdir(exist_ok=True)
        self.identity=hashlib.sha256(pack(dict(sources=req['source_sha256'],originals=req['completed_sources'],cfg=cfg))).hexdigest()
        self.start=time.monotonic();self.limit=limit;self.data={};self.costs={};self.next=None
        self.path=self.root/'units.jsonl'
        if self.path.exists():
            with self.path.open('rb') as f:
                for ln in f:
                    z=json.loads(ln);k=z['key']
                    if z['fingerprint']!=self.identity or k in self.data:
                        raise ValueError('Invalid R809 journal or duplicated scientific key.')
                    self.data[k]=z['data'];self.costs[k]=z['seconds']
        self.opening=len(self.data);self.file=self.path.open('a',buffering=1)


class PaidBase:
    def __init__(self,book,key,base):
        self.book,self.key,self.base=book,key,base

    def frame(self,r,psi):
        def calc():
            try:
                z=self.base.frame(r,psi)
                return dict(regular=np.array(True),values=np.asarray(z),r=r,psi=psi)
            except (FloatingPointError,ArithmeticError,np.linalg.LinAlgError) as e:
                return dict(regular=np.array(False),reason=astext(e),r=r,psi=psi)
        z=arrays(self.book,self.key+'_native_full_rotation_grid',calc)
        if not bool(z['regular']):raise FloatingPointError(bytes(z['reason']).decode())
        if not np.array_equal(z['r'],r) or not np.array_equal(z['psi'],psi):
            raise ValueError('The archived working frame has different material coordinates.')
        return tuple(z['values'])


def astext(x):
    return np.frombuffer(str(x).encode(),dtype=np.uint8)


def visible(d):
    if not bool(d['regular']):return dict(regular=False,reason=bytes(d['reason']).decode())
    return dict(regular=True,work=json.loads(bytes(d['work_summary'])),independent=json.loads(bytes(d['independent_summary'])))


class Evaluate:
    def __init__(self,book,tag,field,reading):
        self.b,self.tag,self.field,self.reading=book,tag,field,reading
        self.cache_id=None;self.cache=None

    def state(self,x):
        name=identifier(x)
        if self.cache_id!=name:
            self.cache=self.field.at(x);self.cache_id=name
        return self.cache

    def __call__(self,x,mode):
        key=self.tag+'_q_'+identifier(x)
        if mode=='pair' and key+'_pair' not in self.b.data:
            # Pay only a genuinely changed inner world placement before this
            # trial's own atomic development; the two observations then reuse it.
            self.reading.source['caps'](self.reading.source['theta'],self.field.center+x[1:4])
        if mode=='work' and key+'_pair' in self.b.data:
            z=arrays(self.b,key+'_pair',lambda:None)
            return z
        def calc():
            state=None
            try:
                state=self.state(x)
                rows,summary=self.reading.rows(state,0,mode=='pair')
                z=dict(regular=np.array(True),rows=rows,original_x=x)
                if mode=='pair':
                    for name in ('r','m','mr','R','ar','ap','br','bp','cr','cp','z','curl'):
                        z['analytic_base_'+name]=state['st'][name]
                    for name in ('actual_coordinate','actual_coordinate_r','actual_coordinate_psi'):
                        z[name]=state[name]
                    other,ind=self.reading.rows(state,1,True)
                    z.update(independent_rows=other,work_summary=np.frombuffer(pack(finite_json(summary)),np.uint8),
                             independent_summary=np.frombuffer(pack(finite_json(ind)),np.uint8))
                if mode=='structure':
                    z['G_H_J_z']=np.stack([state['st'][k] for k in ('G','H','J','z')])
                return z
            except (FloatingPointError,ArithmeticError,np.linalg.LinAlgError) as e:
                z=dict(regular=np.array(False),reason=astext(e),original_x=x)
                if state is not None:
                    j=state['st']['J'];iu=np.unravel_index(j.argmin(),j.shape)
                    z['auxiliary_failed_minimum_J_r_psi']=np.asarray([j[iu],self.field.r[iu[0]],self.field.psi[iu[1]]])
                return z
        return arrays(self.b,key+'_'+mode,calc)


def proper(z,cfg):
    return bool(hard(z,cfg) and min(z['auxiliary_frame_J_min'],z['literal_material_J_min_estimate'])>0.)


def full_goal(v,cfg,tol):
    if not qualified(v,cfg,tol):return False
    limit=Decimal(str(tol))
    def cap_goal(z):
        caps=z.get('true_cap_normalized_metric_upper',[])
        if [row.get('side') for row in caps]!=[-1,1]:return False
        for row in caps:
            raw=row.get('bound')
            if not isinstance(raw,str):return False
            try:
                value=Decimal(raw)
            except InvalidOperation:
                return False
            if not value.is_finite() or not (0<=value<=limit):return False
        return True
    return all(cap_goal(z) and proper(z,cfg) and max(*z['G_H_peaks'],*z['actual_whole_angle_raw_pose_difference'])<=tol
               for z in (v['work'],v['independent']))


def get_grids(src,stage):
    r=src['ordinary_r'];peak=src['report']['full_material_peak'][0];i=int(abs(r-peak).argmin())
    return [np.union1d(indexed(len(r),n),[i]) for n in (stage['mother_r'],stage['work_r'],stage['fine_r'])]


def transferred_difference(book,tag,src,state):
    r=src['ordinary_r'];phi=src['transfer_phi'];peaks=[]
    for lo in range(0,len(r),12):
        hi=min(lo+12,len(r))
        def compare():
            new=np.stack(state['sewn'].read(r[lo:hi],phi)['six'])
            previous=src['original_six'][:,lo:hi]
            d=new-previous
            return dict(original_six=previous,new_six=new,actual_difference=d,material_r=r[lo:hi],material_phi=phi,
                        all_six_peaks=np.max(np.linalg.norm(d,axis=-1),axis=(1,2)))
        z=arrays(book,tag+f'_same_label_six_{lo}_{hi}',compare);peaks.append(z['all_six_peaks'])
    return np.max(peaks,axis=0).tolist()


def makefield(b,src,design,s,cfg,st,fraction):
    ri,wi,fi=get_grids(src,s);tag=f'r809_s{st}_mixture_{float(fraction).hex()}'
    base=PaidBase(b,tag,PositiveSeed(src,fraction))
    field=Field(base,design,src['ordinary_r'][ri],src['ordinary_E'][ri],src['ordinary_Ep'][ri],
                s['mother_phi'],src['edges'],cfg['seam_widths'],src['center'],src['spin'])
    reading=Reading(src,field,wi,fi,(s['work_phi'],s['fine_phi']),cfg)
    return field,Evaluate(b,tag,field,reading),tag


def solve(b,src,cfg):
    prior=None;x=None;fraction=None;history=[]
    for st,s in enumerate(cfg['stages']):
        a,bound=src['ordinary_r'][[0,-1]]
        d=Design(a,bound,s['spans'],s['order'])
        x=np.zeros(d.size) if prior is None else d.expand(prior,x);prior=d
        station=dict(stage=st,dimension=d.size,accepted=[],initial_options=[]);history.append(station)
        regular=False
        for candidate in (cfg['base_fractions'] if fraction is None else [fraction]):
            try:
                field,evaluate,tag=makefield(b,src,d,s,cfg,st,candidate)
                v=visible(evaluate(x,'pair'))
            except (FloatingPointError,ArithmeticError,np.linalg.LinAlgError) as failure:
                v=dict(regular=False,reason=str(failure))
            station['initial_options'].append(dict(base_fraction=candidate,observation=v))
            if v['regular'] and all(z['auxiliary_frame_J_min']>0. for z in (v['work'],v['independent'])):
                regular=True;fraction=candidate;break
        if not regular:
            station['status']='positive_surface_chart_unclosed';continue
        station['initial']=v;station['base_fraction']=fraction
        if st==0 or not any('initial_same_label_debit' in z for z in history[:-1]):
            station['initial_same_label_debit']=transferred_difference(b,tag+'_first_regular',src,evaluate.state(x))
        trust=cfg['initial_trust'];last_model=None
        for it in range(s['iterations']):
            if full_goal(v,cfg,cfg['solver_tolerance']):
                station['status']='same_fixed_metric_solver_tolerance';break
            key=tag+f'_i{it}_'+identifier(x)[:16]
            accepted=b.data.get(key+'_accepted')
            if accepted is not None:
                x=np.asarray(accepted['x']);v=accepted['observation'];trust=accepted['trust']
                station['accepted'].append(accepted['brief']);continue
            failures=[];model=None
            for j,steps in enumerate(cfg['difference_scales']):
                model,err=full_model(b,key+f'_d{j}',v,x,evaluate,field,cfg,steps)
                if model is not None:break
                failures.append(err)
            if model is None:
                station['status']='complete_direction_verification_unclosed';station['reasons']=failures;break
            last_model=key;pool=[]
            for group,steps in enumerate((cfg['fractions'],cfg['recovery_fractions'])):
                for j,dy in enumerate(model['directions']):
                    step=model['scale']*dy*min(1.,trust/max(np.linalg.norm(dy),1.e-300))
                    for k,h in enumerate(steps):
                        y=x+h*step;tr=visible(evaluate(y,'pair'))
                        if not tr['regular']:continue
                        if not all(new['rms_plus_shape']<old['rms_plus_shape'] and
                                   min(new['auxiliary_frame_J_min'],new['literal_material_J_min_estimate'])>0. and
                                   (not proper(old,cfg) or proper(new,cfg))
                                   for old,new in zip((v['work'],v['independent']),(tr['work'],tr['independent']),strict=True)):
                            continue
                        pool.append((tr['independent']['rms_plus_shape'],y,tr,group,j,k))
                if pool:break
            if not pool:
                station['status']='all_regular_actual_steps_exhausted';break
            _,x,v,group,j,k=min(pool,key=lambda t:t[0]);trust=min(cfg['max_trust'],trust*1.22)
            brief=dict(iteration=it,eta=v['independent']['eta'],curvature=v['independent']['curvature'],
                       G_H=v['independent']['G_H_peaks'],trust=trust,group=group,ridge=j,scale=k)
            b.once(key+'_accepted',lambda:dict(x=x.tolist(),observation=v,trust=trust,brief=brief))
            station['accepted'].append(brief)
            print('R809_ACCEPT',st,it,*brief['G_H'],brief['eta'],brief['curvature'],flush=True)
        station.setdefault('status','iteration_limit')
        station.update(last=v,last_model=last_model,goal=full_goal(v,cfg,cfg['metric_goal']),
                       solver_goal=full_goal(v,cfg,cfg['solver_tolerance']))
    return dict(actual_x=x.tolist(),theta=src['theta'],base_fraction=fraction,history=history,
                continuous_interior_isometry=None,continuous_entire_surface_and_time_reach=None)


def main():
    public();p=argparse.ArgumentParser();p.add_argument('--source-dir',required=True,type=Path)
    p.add_argument('--configuration',required=True,type=Path);p.add_argument('--max-seconds',required=True,type=float)
    a=p.parse_args();cfg=json.loads(a.configuration.read_bytes());req=json.loads(Path(os.environ['R809_REQUEST']).read_bytes())
    b=Book(req,cfg,a.max_seconds);kind='terminal';err=None;actual=None;prior=None
    try:
        raw=member(a.source_dir,req['completed_sources']['r799']['members']['final'])
        (b.root/'r799-original-final.json').write_bytes(raw)
        prior=json.loads(raw)
        src=receive(b,a.source_dir,req['completed_sources'],cfg['transfer_angles'])
        prior=src['prior'];actual=solve(b,src,cfg)
    except Pause:kind='paid_partial'
    except Exception as e:kind='scientific_error';err=type(e).__name__+': '+str(e);raise
    finally:
        b.file.close()
        accepted=[k for k in b.data if k.endswith('_accepted')]
        z=dict(kind=kind,error=err,fingerprint=b.identity,next=b.next,prior=prior,actual=actual,
               retained_units=len(b.data),new_units=len(b.data)-b.opening,accepted=len(accepted),
               complete_columns=sum('_complete_column_' in k for k in b.data),
               complete_svd=sum(k.endswith('_all_singular_directions') for k in b.data),
               all_trial_pairs=sum(k.endswith('_pair') for k in b.data),last_accepted=b.data[accepted[-1]] if accepted else None,
               exclusive_science_seconds=sum(b.costs.values()),allocation_wall=time.monotonic()-b.start,
               continuous_global_qualification=None)
        (b.root/'final.json').write_bytes(pack(z));print('R809_FINAL',pack(z).decode(),flush=True)


if __name__=='__main__':main()
