"""Complete finite-angle shape and pose at the original R773 terminal's fixed R745 material."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import numpy as np
from r726_closed_spinor_fourier import public
from r734_true_dyadic_tail import I,ZERO,monotone_trans
from r745_completed_source_and_paid_units import Donor
from r785_actual_nonlinear_cap_continuation_20261128 import Journal,Pause,pack,amplitudes,originals
from r785_paid_nonlinear_deep_ports import deep_port
from r785_true_cap_surface_and_six_jet import develop
from r785_actual_matched_pose_search import get_shell,arrays,finite_json
from r785_continuous_cap_and_bridge_bounds import all_inner_sectors
from r792_true_registered_deep_cap import register_sector,worldwide,seam_discrepancy
from r792_fourier_body_and_anchored_pose import Design,Grid,grid_input,restricted_master
from r792_same_material_full_observer import full
from r792_paid_shape_operator import model,check


class Book(Journal):
    def __init__(self,req,cfg,limit):
        self.root=Path(os.environ['RUNNER_TEMP'])/'r792-paid';self.root.mkdir(exist_ok=True)
        self.identity=hashlib.sha256(pack(dict(sources=req['source_sha256'],originals=req['completed_sources'],config=cfg))).hexdigest()
        self.start=time.monotonic();self.limit=limit;self.data={};self.costs={};self.next=None
        self.path=self.root/'units.jsonl'
        if self.path.exists():
            with self.path.open('rb') as old:
                for line in old:
                    v=json.loads(line)
                    if v['fingerprint']!=self.identity or v['key'] in self.data:raise ValueError('Wrong paid state or duplicated scientific unit.')
                    self.data[v['key']]=v['data'];self.costs[v['key']]=v['seconds']
        self.opening=len(self.data);self.file=self.path.open('a',buffering=1)


def source(path,b,cfg):
    obs=b.once('original_R773_501_to_true_signed_cap_weights',lambda:amplitudes(path));original,paid=originals(path)
    root=path/'r773';x=np.asarray(json.loads((root/'final.json').read_bytes())['x']);ledger=json.loads((root/'ledger.json').read_bytes())
    donor=Donor(root,ledger);old=get_shell(b,donor,x,obs['amplitudes'],0)
    master=arrays(b,'r792_one_finest_physical_C2_seed_and_metric',lambda:grid_input(donor,old,2,obs['amplitudes'],cfg['stages'][0]['seed_degree']))
    data=[restricted_master(master,i) for i in range(3)]
    sectors={};brief={}
    for side in (-1,1):
        weights={j:(I(*obs['amplitudes'][str((side,j))]),ZERO) for j in (2,3)}
        high={int(j):tuple(I(a) for a in row) for j,row in cfg['initial_high_stable_scaled'][str(side)].items()}
        result=deep_port(side,cfg['deep_degree'],original,paid,b.once,weights,high,cfg['maximum_extra'])
        p=result['accepted']
        if not p:return None,dict(reason='True nonlinear cap remains unclosed.',side=side,attempts=result)
        d=b.once(f'r785_true_surface_{side}_{p["n"]}',lambda:develop(p))
        if not d.get('available'):return None,dict(reason='Actual continuous developed cap not available.',side=side,port=p,development=d)
        broad=b.once(f'r785_real_inner_and_middle_sectors_{side}_{p["n"]}',lambda:all_inner_sectors(p,d,obs['amplitudes'],paid))
        trace=b.once(f'r792_true_positive_to_literal_endpoint_{side}',lambda:seam_discrepancy(donor,old,side,obs['amplitudes'],master))
        def normalized():
            norm=monotone_trans(sum((I(float(z))**2 for z in old.center),ZERO),'sqrt')
            return register_sector(p,d,broad,norm,trace)
        sectors[side]=b.once(f'r792_real_normalized_sector_{side}',normalized)
        brief[str(side)]=dict(accepted=p,registered=sectors[side],raw_middle=broad)
    def bounds(theta,C):return [worldwide(s,theta,C,sectors[s]) for s in (-1,1)]
    return (data,bounds),dict(original_501=obs,original_join=old.base_info,real_ports=brief)


def observe(b,key,grids,x,theta,sectors,spectra=False):
    def measure():
        try:
            w,phase,a=full(grids[0],x,theta,sectors,velocity_data=spectra)
            f,_,c=full(grids[1],x,theta,sectors,external=phase,velocity_data=spectra)
            if spectra:
                for i,z in enumerate([a,c]):
                    arrays(b,key+f'_all7_twist_singular_{i}',lambda z=z:{k:np.array([r[k] for r in z]) for k in z[0]})
            return dict(regular=True,work=finite_json(w),independent=finite_json(f))
        except (FloatingPointError,ArithmeticError,np.linalg.LinAlgError) as ex:return dict(regular=False,reason=str(ex))
    return b.once(key,measure)


def hard(o,cfg):
    return bool(o['shell_pass'] and o['depth_pass'] and o['registered_entire_deep_physical_pass'] and
      o['curvature']<100/3 and o['true_pose_length_margin_estimate']>=0 and
      min(o['both_true_outer_cap_support_margin_estimate'],o['macro_margin'])>0 and o['diameter']<1. and
      o['full_material_hold_diameter_lower']>=.2*o['diameter'] and max(max(q) for q in o['actual_rim_six'])<=cfg['rim_tolerance'] and
      abs(o['actual_primary_cap_twist'])<=cfg['cap_frame_tolerance'])


def qualified(obs,cfg,tol):
    return bool(obs['regular'] and all(hard(o,cfg) and max(o['eta'],o['angular_norm_bound_max'])<=tol
                                      for o in (obs['work'],obs['independent'])))


def optimize(b,data,sectors,cfg):
    old=None;x=None;theta=None;history=[]
    for st,opt in enumerate(cfg['stages']):
        d=Design(opt);grids=[Grid(data[i],d,i) for i in ((0,1) if st==0 else (1,2))]
        x=np.zeros(d.size) if old is None else d.expand(old,x);old=d;tag=f'r792_st{st}'
        if theta is None:
            choices=[]
            for j,s in enumerate(cfg['initial_sines']):
                target=float(np.arcsin(s));o=observe(b,tag+f'_full_initial_pose_{j}',grids,x,target,sectors,True)
                if o['regular']:choices.append((o['independent']['rms_plus_shape'],target))
            if not choices:return dict(status='both_actual_pose_charts_unclosed',actual_x=x.tolist(),history=history)
            theta=min(choices)[1]
        current=observe(b,tag+'_start',grids,x,theta,sectors,True)
        station=dict(dimension=d.size,theta=theta,sine=float(np.sin(theta)),initial=current,accepted=[]);history.append(station)
        if not current['regular']:station['status']='true_refinement_domain_unclosed';continue
        trust=cfg['starting_trust']
        for it in range(opt['iterations']):
            key=tag+f'_it{it}';w=current['work'];f=current['independent']
            if qualified(current,cfg,cfg['solver_tolerance']):station['status']='same_material_solver_tolerance';break
            svd,cols=model(b,key,grids[0],x,theta,cfg)
            if it==0 and not check(b,key,grids[0],x,theta,svd,cols):
                # The independently evaluated full real model is a recoverable successor, not a replay.
                del cols
                fd=key+'_new_trueFD';svd,cols=model(b,fd,grids[0],x,theta,cfg,method='physical_two_sided')
                if not check(b,fd,grids[0],x,theta,svd,cols):
                    station['status']='both_real_full_direction_checks_unclosed'
                    return dict(status=station['status'],actual_x=x.tolist(),theta=theta,history=history)
            del cols;pool=[]
            for group,steps in (('a',cfg['fractions']),('recovery',cfg['recovery_fractions'])):
                for j,direction in enumerate(svd['directions']):
                    direction=direction*min(1.,trust/max(np.linalg.norm(direction),1e-300))
                    for k,h in enumerate(steps):
                        y=x+h*svd['all_scalings']*direction
                        o=observe(b,key+f'_ridge{j}_{group}{k}',grids,y,theta,sectors)
                        if not o['regular']:continue
                        sw,sf=o['work'],o['independent']
                        if sw['rms_plus_shape']>=w['rms_plus_shape'] or sf['rms_plus_shape']>=f['rms_plus_shape']:continue
                        if any(hard(a,cfg) and not hard(z,cfg) for a,z in ((w,sw),(f,sf))):continue
                        pool.append((sf['rms_plus_shape'],y,o,j,group,k))
                if pool:break
            if not pool:station['status']='all_actual_steps_exhausted';break
            _,x,current,j,group,k=min(pool,key=lambda z:z[0]);trust=min(5.,1.18*trust)
            b.once(key+'_accepted_actual_all_parameters',lambda:dict(x=x.tolist(),theta=theta,trust=trust,observation=current))
            station['accepted'].append(dict(iteration=it,ridge=j,step=[group,k],x=x.tolist(),
                work_eta=current['work']['eta'],fine_eta=current['independent']['eta'],curvature=current['independent']['curvature'],trust=trust))
            print('R792_ACCEPT',st,it,theta,current['independent']['eta'],current['independent']['curvature'],flush=True)
        station.setdefault('status','iteration_limit')
        last=observe(b,tag+'_last_all7',grids,x,theta,sectors,True)
        station.update(last=last,current_metric_goal=qualified(last,cfg,cfg['metric_goal']),
                       current_solver_tolerance=qualified(last,cfg,cfg['solver_tolerance']))
    return dict(status='complete_actual_schedule',history=history,theta=theta,actual_x=x.tolist(),
        current_metric_goal=history[-1].get('current_metric_goal',False),current_solver_tolerance=history[-1].get('current_solver_tolerance',False),
        exact_continuous_isometry=None,continuous_global_reach=None)


def main():
    public();a=argparse.ArgumentParser();a.add_argument('--configuration',required=True,type=Path)
    a.add_argument('--source-dir',required=True,type=Path);a.add_argument('--max-seconds',required=True,type=float);args=a.parse_args()
    cfg=json.loads(args.configuration.read_bytes());req=json.loads(Path(os.environ['R792_REQUEST']).read_bytes())
    b=Book(req,cfg,args.max_seconds);kind='terminal';error=None;src=None;actual=None
    try:
        inputs,src=source(args.source_dir,b,cfg)
        actual=optimize(b,*inputs,cfg) if inputs is not None else dict(status='true_deep_source_unclosed')
    except Pause:kind='paid_partial'
    except Exception as e:kind='scientific_error';error=type(e).__name__+': '+str(e);raise
    finally:
        b.file.close()
        keys=[k for k in b.data if k.endswith('_accepted_actual_all_parameters')]
        final=dict(kind=kind,error=error,fingerprint=b.identity,source=src,actual=actual,next=b.next,
          retained_units=len(b.data),new_units=len(b.data)-b.opening,real_accepted=len(keys),last_accepted=b.data[keys[-1]] if keys else None,
          complete_saved_columns=sum('_complete_column_' in k for k in b.data),
          complete_saved_svd=sum(k.endswith('_actual_svd_and_directions') for k in b.data),
          exclusive_science_seconds=sum(b.costs.values()),allocation_wall=time.monotonic()-b.start,
          original_R773_J_replayed=0,prior_R771_signed_work_replayed=0,global_continuous_certificate=None)
        (b.root/'final.json').write_bytes(pack(final));print('R792_FINAL',pack(final).decode(),flush=True)


if __name__=='__main__':main()
