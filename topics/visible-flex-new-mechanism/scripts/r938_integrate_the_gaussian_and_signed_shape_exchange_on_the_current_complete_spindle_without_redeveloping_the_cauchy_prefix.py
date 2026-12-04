"""Advance the saved complete positions on their fixed metric using actual Gaussian and signed curvature rows."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_exchange_the_actual_gaussian_curvature_and_signed_positive_shape_extrema_of_a_complete_registered_spindle as ex
import r938_refine_the_fixed_spindle_with_new_cauchy_collar_data_and_one_shape_sign_on_its_positive_annuli as pred
sp=ex.sp


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['operator'];ctx.prec=160
    out=a.out;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='load',steps=[],held=[],old_PDE=0,old_shape_directions=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    try:
        save();files=[]
        for pin in cfg['files']:
            path=a.parent/pin.get('as_name',pin['name']);files.append(path)
            with path.open('rb') as fd:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Source file mismatch')
        exact=json.loads(files[0].read_bytes());paid=json.loads(files[3].read_bytes());last=json.loads(files[9].read_bytes())
        if last['status']!='whole_frozen_spindle_with_signed_gauss_targets' or last['fixed_metric']!=cfg['files'][0]['sha256']:raise ValueError('Wrong prior whole spindle')
        sel=pred.cc.gate.sel;ref=exact['original_radius'];knobs=paid['selected']['knobs'];clock=exact['metric']
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clock['clock_knots'],endpoint_fraction=clock['collar_fraction']))
        M.delta=[[arb(v) for v in row] for row in paid['endpoint_corrections']];M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
        H=float(F(exact['H']));P=float(F(exact['P']));B=5/H
        names=('signed_projection_controls','extremum_controls','projection_controls','original_world_label_controls')
        saved={};banks=[]
        for i in range(2):
            with np.load(files[1+i],allow_pickle=False) as g,np.load(files[7+i],allow_pickle=False) as f:
                if not np.array_equal(g['material_s'],f['material_t']) or not np.array_equal(g['material_u'],f['material_u']) or not np.array_equal(g['control'],f[names[-1]]):raise ValueError('Original material mismatch')
                if any(k in saved and not np.array_equal(saved[k],f[k]) for k in names):raise ValueError('The two checks have different physical inputs')
                saved={k:f[k] for k in names}
                banks.append(dict(H=H,s=f['material_t'],u=f['material_u'],six=f['material_six'],p=g['evaluation_target_radius'],lam=g['evaluation_target_speed']))
        basis=sp.Basis(M.L,op['radial_knots'],op['modes'])
        fixed=sp.hard_samples(files[4],files[5],files[6],P,H,*op['hard_strides'])
        dense=sp.hard_samples(files[4],files[5],files[6],P,H,*op['held_hard_strides'])
        grids=[pred.last.Grid(b,basis,M,knobs,op['selection'][i],fixed,op) for i,b in enumerate(banks)]
        z=np.zeros(3*basis.n);states=[g.base.copy() for g in grids]
        def inspect(current):
            return [ex.readings(g,w,B,H,op) for g,w in zip(grids,current,strict=True)]
        reads=inspect(states);peak=np.max([r[0] for r in reads],axis=0)
        weights=np.array(op['merit_weights']);value=float(weights@np.log1p(peak))
        doc.update(columns=len(z),fixed_metric=cfg['files'][0]['sha256'],initial=[r[1] for r in reads],initial_score=value,
            inherited_controls={k:len(v) for k,v in saved.items()});save()
        stalls=0
        for it in range(op['iterations']):
            dy,sol,der=ex.exchange(grids,states,peak,B,H,op,it)
            row=dict(iteration=it,center=z.tolist(),linear_solves=sol,analytic_checks=der,trials=[],accepted=0.)
            doc['steps'].append(row);save()
            if dy is None:
                row['stopped']='No working minimax direction';save();break
            row['direction']=dy.tolist();delta=[g.change(dy) for g in grids];win=None
            for f in op['fractions']:
                ys=[w+f*d for w,d in zip(states,delta,strict=True)]
                try:trial=inspect(ys)
                except (ValueError,np.linalg.LinAlgError) as err:
                    row['trials'].append(dict(factor=f,failed=str(err)));save();continue
                pk=np.max([r[0] for r in trial],axis=0);val=float(weights@np.log1p(pk))
                ok=bool(np.all(pk<=peak+op['true_slack']))
                row['trials'].append(dict(factor=f,physical=pk.tolist(),score=val,guard=ok));save()
                if ok and val<value-op['step_floor'] and (win is None or val<win[0]):win=val,f,ys,pk
            if win is not None:
                value,f,states,peak=win;z=z+f*dy;row['accepted']=f;stalls=0
            else:stalls+=1
            row.update(score=value,actual_peaks=peak.tolist(),selected=z.tolist(),stalls=stalls)
            np.savez_compressed(out/'physical-determinant-controls.npz',gauss_controls=z,**saved);save()
            if stalls>=op['stop_after_stalls']:break
        for i,b in enumerate(banks):
            held=pred.last.Grid(b,basis,M,knobs,op['selection'][i],dense,op,True);W=held.base+held.change(z)
            _,first=ex.readings(held,held.base,B,H,op);_,measured=ex.readings(held,W,B,H,op)
            item=held.full_return(out,i,z,saved[names[0]],saved[names[-1]],op);src=out/item['object']['name']
            with np.load(src,allow_pickle=False) as f:shell={k:f[k] for k in ('material_t','material_u','material_six','arc_six','local_refinement_breaks','modes')}
            path=out/('whole-spindle-after-physical-gauss-exchange-%d.npz'%i)
            np.savez_compressed(path,**shell,gauss_controls=z,**saved);src.unlink()
            item['object']=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            doc['held'].append(dict(physical=item,physical_gauss=measured,starting_gauss=first));save()
        doc.update(status='complete_physical_gaussian_exchange',scope='The determinant is formed with the actual Cartesian first form. The signed test is the negative branch chosen on every positive-curvature annulus. Both are measured on each full returned chart. The finite comparisons are not a certificate of an exact isometry or a global reach bound.');save()
    except Exception as e:
        doc.update(status='failed',error=str(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
