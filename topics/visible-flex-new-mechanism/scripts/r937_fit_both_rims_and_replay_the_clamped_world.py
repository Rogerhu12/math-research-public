"""Solve both true R937 end conditions and replay one complete clamped physical shell at each grid level."""
import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r937_periodic_two_route_cauchy_shooting import Material,LEFT,RIGHT
from r937_gauss_codazzi_between_two_complete_hard_circles import System,Physical
from r937_actual_fixed_target_and_whole_shell_principal_steps import Tables,read,PORTS
from r937_solve_the_fixed_metric_on_both_true_collars import improves,feasibility


class Original:
    def field(self,t,p):return read(list(PORTS),np.zeros(3),np.zeros(3),t,p)[0]


class Mix:
    def __init__(self,old,new,z):self.old,self.new,self.z=old,new,z
    def field(self,t,p):
        if self.z==1:return self.new.field(t,p)
        a=self.old.field(t,p)
        return a+self.z*(self.new.field(t,p)-a)


class ClosedSamples(Tables):
    def evaluate(self,F,phases):
        self.evaluator=F
        return self.close(np.zeros(3),phases)
    def field(self,q,beta):
        return self.evaluator.field(*np.meshgrid(self.t,self.p+beta,indexing='ij'))


def put(p,obj):
    temp=p.with_suffix('.tmp');temp.write_text(json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n');temp.replace(p)


def differences(trial,base):
    out=[]
    for v,b in zip(trial,base,strict=True):
        d=feasibility(v);lim=np.maximum(1.e-11,feasibility(b)*(1.+1.e-4))
        out.append(dict(metric_eta=float(v['eta']-b['eta']),metric_rms=float(v['rms']-b['rms']),
                        clearance=float(v['ball']),curvature_ratio=float(v['k']),hold=float(v['held']),
                        diameter=float(v['D']),failed_physical=[name for name,q,h in
                           zip(('ordered_signed_ball','curvature_ratio','waist_to_opposite_image'),d,lim,strict=True) if q>h]))
    return out


def previous(path):
    if path is None or not path.is_file():return dict(available=False)
    raw=path.read_bytes();expected='4985303e7465344193a7aa9787d78686d158a2e53087c35fa47b8a59fbb7b14f'
    if hashlib.sha256(raw).hexdigest()!=expected or len(raw)!=67410:raise ValueError('different prior BVP artifact')
    with zipfile.ZipFile(path) as f:
        names=[n for n in f.namelist() if n.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('different prior BVP summary layout')
        old=json.loads(f.read(names[0]))
    return dict(available=True,old_artifact=15334619667,old_run=46323787488,
                previous_error=old.get('error'),stages=[dict(level=r['level'],selected=r.get('selected'),
                trials=[dict(scale=z['scale'],differences=differences(z['replay'],r['before'])) for z in r['trials'] if 'replay' in z])
                for r in old['stages'] if r.get('before')])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('parameters',type=Path);ap.add_argument('output',type=Path)
    ap.add_argument('--previous-zip',type=Path)
    arg=ap.parse_args();cfg=json.loads(arg.parameters.read_bytes());out=arg.output;out.mkdir(parents=True,exist_ok=True)
    rule=cfg['solver'];ph=np.linspace(0.,np.pi,cfg['phases']);obs=[
        ClosedSamples(list(PORTS),*g,bool(k),np.zeros(3)) for k,g in enumerate(cfg['independent_grids'])]
    old=Original();start=monotonic_ns();err=None
    log=dict(run=os.getenv('GITHUB_RUN_ID'),commit=os.getenv('GITHUB_SHA'),fixed_r937_material=True,
        complete=False,continuous_verified=False,stages=[])
    try:
        log['previous_unchanged_public_run']=previous(arg.previous_zip)
        put(out/'summary.json',log)
        for j,level in enumerate(cfg['levels']):
            mat=Material(level['subintervals']);S=System(mat,level['angles'],None if j==0 else old)
            row=dict(level=j,angles=S.n,nodes=len(S.t),unknowns=S.initial[1:-1].size,
                fixed_left=LEFT,fixed_right=RIGHT,interpolation=mat.interpolation,
                limited_slopes=int(np.count_nonzero(mat.actual_factor_slopes!=mat.used_factor_slopes)),independent_material_midpoints=np.max(mat.midpoint[:,1:],axis=0).tolist(),
                hard_data='two actual full-circle position, unit radial and angular tangents, and second form',
                trials=[])
            log['stages'].append(row);put(out/'summary.json',log)
            z,stats=S.solve(rule);row['equations']=stats;new=Physical(S,z)
            path=out/('entire-bvp-state-%d.npz'%j)
            np.savez_compressed(path,t=S.t,angle=S.p,fixed_tensor=mat.values,tensor_derivative=mat.rates,
                                actual_factor_slopes=mat.actual_factor_slopes,used_factor_slopes=mat.used_factor_slopes,
                                signed_shear_controls=S.omega.c,whole_first_state=S.initial,whole_solved_state=z,
                                clamped_hermite_fourier_controls=new.poly.c,frequencies=new.k)
            row['state_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
            old_score=[g.evaluate(old,ph) for g in obs];row['before']=old_score;row['selected']=None
            put(out/'summary.json',log)
            for scale in cfg['trial_scales']:
                f=Mix(old,new,scale)
                try:
                    result=[g.evaluate(f,ph) for g in obs];good=improves(result,old_score)
                    row['trials'].append(dict(scale=scale,replay=result,passes=bool(good),differences=differences(result,old_score)))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    row['trials'].append(dict(scale=scale,passes=False,error=str(exc)));good=False
                if good:
                    old=f;row['selected']=scale;break
            put(out/'summary.json',log)
        log['complete']=True
    except Exception as exc:err=type(exc).__name__+': '+str(exc);raise
    finally:
        log['error']=err;log['elapsed_ns']=monotonic_ns()-start
        put(out/'summary.json',log)
        brief=[dict(level=v['level'],chosen_scale=v.get('selected'),status=v.get('equations',{}).get('status'),
                    initial=v.get('equations',{}).get('objective_before'),final=v.get('equations',{}).get('objective_after'),
                    actual_initial_metric=[z['eta'] for z in v.get('before',[])],
                    actual_trials=[(z['scale'],[w['eta'] for w in z.get('replay',[])],z.get('differences')) for z in v['trials']])
               for v in log['stages']]
        print(json.dumps(dict(complete=log['complete'],prior=log.get('previous_unchanged_public_run'),stages=brief,error=err,continuous_verified=False,
             summary_sha256=hashlib.sha256((out/'summary.json').read_bytes()).hexdigest()),separators=(',',':')),flush=True)


if __name__=='__main__':main()
