"""Actual positive-constant-amplitude R938 base and complete rotating PL orbit on two independent meshes."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r910_entire_wider_stationary_shell_and_hard_jets import sample
from r929_actual_broadened_Enneper_connector_and_whole_world import pack,unpack
from r938_take_whole_shell_steps_in_both_registered_cartesian_angle_fields import (
    ROOT,setup,read,selected,prepare,Candidate,actual_material,operator,save_json,ID,VERSION)
from r938_swept_moving_triangles_against_the_entire_registered_reference import directed_sweep


def run(req,config,state_path,out,history):
    if (config['active_target_for_the_new_rows']!=ID or history['fixed_material']!=ID or
        history['spatial_source']!=VERSION or history['family']!='fully-inserted-positive-constant-cone-amplitude'
        or history['phase_interval_turns']!=[0,1]):raise ValueError('different fixed target or orbit')
    req['scope']['active_metric_variant']=ID;req['scope']['active_spatial_input']=VERSION
    open_state={};host=setup(req,config,ROOT,open_state)
    material=prepare(host);method,sign=config['shoulder_constructions'][0]
    widths,off=config['transition_widths_and_six_start_offsets'][0]
    port=Candidate(host,material,method,sign,config['cone_radial_cells'],config['angular_control_nodes'],
                   config['positive_length_nodes'],widths,config['radius'],off)
    if state_path:
        prev=read(state_path)
        if prev['identity']!=VERSION or prev['material_target']!=ID:
            raise ValueError('the selected stored q belongs to a different buffered Cartesian world')
        z=np.asarray(prev['q'],dtype=float);origin=prev.get('q_id',prev.get('initial_id'))
        if aid(z)!=origin:raise ValueError('sampled coordinates disagree with their stored identity')
    else:
        a,b=config['positive_R917_A_and_insertion'][0];base=dict(host.seeds)['893']
        z=pack(port.pack(base,*host.seed_amplitudes['893']),a,b);origin=aid(z)
    q,gamma,blend=unpack(z);q=q.copy()
    if blend!=1. or not .075<=gamma<=.125:raise ValueError('this construction needs positive amplitude and full spatial insertion')
    source_B=float(q[port.endpoint_column]);q[port.endpoint_column]=gamma
    value=port.split(q)[-1];phasezero=pack(q,gamma,1.)
    out.mkdir(exist_ok=True)
    summary=dict(requested_phase_zero_source='selected public state' if state_path else history['initial_source'],source_q=origin,constant_history_q=aid(phasezero),source_endpoint_amplitudes=[gamma,source_B],
                 history_endpoint_amplitudes=[gamma,gamma],input_metric=ID,range='0 through 2*pi',meshes=[],
                 smooth_reach_certified=False,smooth_macro_certified=False,paid_new_shell_units=0)
    save_json(out/'constant-amplitude-orbit.json',summary)
    np.save(out/'constant-amplitude-q.npy',phasezero,allow_pickle=False)
    grids=history['registered_grids_and_subdivisions']
    if grids!=[[17,32,8],[27,48,16]]:raise ValueError('two specified complete grids required')
    for stage,(nr,na,n) in enumerate(grids):
        cuts=np.asarray(port.cuts(),float)
        t=np.unique(np.r_[0.,cuts,np.linspace(0.,1.,nr),1.])
        p=2*np.pi*(np.arange(na)+(.375 if stage else 0.))/na
        body=port.meridians(t,p,gamma,value)['six']
        order=config['levels'][0]['independent' if stage else 'work']['rim_order']
        P,N,K,L,F=sample(SimpleNamespace(t=t,s=p),{'Y':body},order,phase=0.,static_angles=p)
        np.savez_compressed(out/('registered-phase-zero-'+str(stage)+'.npz'),
                           vertices=P,faces=F,piece=L,normals=N,curvatures=K,t=t,phi=p,q=phasezero)
        report=directed_sweep(P,F,L,n)
        report.update(measured_min_moving_z=float(P[L<=1,2].min()),phase_zero_six=aid(body),
                      true_radial_labels=aid(t),angular_labels=aid(p),rim_order=order)
        summary['meshes'].append(report);summary['paid_new_shell_units']=open_state['fresh'].new;summary['new_exclusive_seconds']=open_state['fresh'].cost
        save_json(out/'constant-amplitude-orbit.json',summary)
        print('R938_ORBIT_ON_REGISTERED_PL',stage,report['lower'],report['upper'],
              report['reference_PL_D_lower'],report['reference_PL_D_upper'],report['PL_ratio_lower'],flush=True)


def main():
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    p.add_argument('--request',type=Path,required=True);p.add_argument('--config',type=Path,required=True)
    p.add_argument('--state',type=Path);p.add_argument('--out',type=Path,default=Path('r938-constant-amplitude-orbit'))
    p.add_argument('--history',type=Path,required=True)
    args=p.parse_args();req=read(args.request);history=read(args.history)
    for path,sha in history['source_sha256'].items():
        if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=sha:raise ValueError('different orbit source '+path)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=req['source_sha256'][str(args.config)]:
        raise ValueError('configuration digest mismatch')
    args.out.mkdir(exist_ok=True);save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(args.out),operator(args.out):run(req,read(args.config),args.state,args.out,history)


if __name__=='__main__':main()
