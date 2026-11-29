"""Use the real R937 terminal strip at w=2a as full boundary data for the entire remaining bridge."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r937_terminal_strip_as_six_physical_boundary_values import (
    EndCap,Truncated,TerminalSystem,Extended,filtered,TerminalObserver,CUT,LEFT,PORTS)
from r937_fit_both_rims_and_replay_the_clamped_world import Mix,put,differences
from r937_solve_the_fixed_metric_on_both_true_collars import improves


def main():
    ap=argparse.ArgumentParser();ap.add_argument('parameters',type=Path);ap.add_argument('output',type=Path)
    A=ap.parse_args();cfg=json.loads(A.parameters.read_bytes());out=A.output;out.mkdir(exist_ok=True,parents=True)
    cap=EndCap(cfg['terminal_speed_intervals']);old=cap
    grids=[TerminalObserver(*g,bool(k),cap) for k,g in enumerate(cfg['grids'])]
    phases=np.linspace(0.,np.pi,cfg['phases'])
    state=dict(run=os.getenv('GITHUB_RUN_ID'),commit=os.getenv('GITHUB_SHA'),complete=False,stages=[],
               terminal=cap.finite_debit(),whole_verified=False,qualitative_rigid_theorem='four distinct unchanged physical circles, conditional on true separated embedded images',
               rigorous_geometry_for_current_trial=False,angular_bound_of_canonical_terminal_strip='1e-14')
    start=monotonic_ns();err=None
    try:
        for j,l in enumerate(cfg['levels']):
            M=Truncated(l['sub']);S=TerminalSystem(M,l['angles'],cap,None if j==0 else old)
            r=dict(level=j,rims=[float(S.t[0]),float(S.t[-1])],angles=S.n,nodes=len(S.t),trials=[],chosen=None,
               true_r937_shear_and_material='all replayed observations read original fixed R937 rows',
               surrogate=M.interpolation)
            state['stages'].append(r);put(out/'summary.json',state)
            z,stats=S.solve(cfg['solver']);r['system']=stats
            free=Extended(S,z);candidates=[('full-Hermite',free)]
            for tag,nb,rough,cut in cfg['smooth_proposals']:
                candidates.append((tag,filtered(free,nb,rough,cut)))
            arrays=dict(t=S.t,angle=S.p,hard_six=S.exact_six,oracle_tensors=M.values,
                        actual_slopes=M.actual_factor_slopes,limited_slopes=M.used_factor_slopes,
                        first_state=S.initial,solved_state=z,twist=S.omega.c,baseline_cap_speed=cap.speed.c,cap_w=cap.w)
            for tag,f in candidates:
                arrays[tag+'_control']=f.poly.c
                arrays[tag+'_knots']=f.poly.x if hasattr(f.poly,'x') else f.poly.t
            file=out/('physical-worlds-%d.npz'%j)
            np.savez_compressed(file,**arrays);r['worlds_sha256']=hashlib.sha256(file.read_bytes()).hexdigest()
            before=[g.evaluate(old,phases) for g in grids];r['before']=before
            put(out/'summary.json',state);chosen=None;best=None
            for tag,f in candidates:
                for h in cfg['trial_scales']:
                    test=Mix(old,f,h)
                    try:
                        obs=[g.evaluate(test,phases) for g in grids]
                        passed=improves(obs,before);score=max(g['eta'] for g in obs)
                        rec=dict(method=tag,scale=h,signed_physical=obs,passes=bool(passed),debits=differences(obs,before))
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        rec=dict(method=tag,scale=h,passes=False,error=str(exc));passed=False
                    r['trials'].append(rec);put(out/'summary.json',state)
                    if passed and (best is None or score<best):
                        chosen=test;best=score;r['chosen']=[tag,h]
            if chosen is not None:old=chosen
            put(out/'summary.json',state)
        state['complete']=True
    except Exception as exc:err=type(exc).__name__+': '+str(exc);raise
    finally:
        state.update(error=err,elapsed_ns=monotonic_ns()-start);put(out/'summary.json',state)
        print(json.dumps(dict(run=state['run'],complete=state['complete'],error=err,terminal=state['terminal'],
          stages=[dict(level=r['level'],chosen=r.get('chosen'),cost=r.get('system',{}).get('objective_after'),
                    trials=[dict(shape=e['method'],scale=e['scale'],pass_gate=e['passes'],
                             gram=[v['eta'] for v in e.get('signed_physical',[])],
                             failed=[v['failed_physical'] for v in e.get('debits',[])]) for e in r['trials']])
                  for r in state['stages']],whole_verified=False,
          summary_sha256=hashlib.sha256((out/'summary.json').read_bytes()).hexdigest()),separators=(',',':')),flush=True)


if __name__=='__main__':main()
