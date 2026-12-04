"""Use only newly advanced Cauchy material and one global shape sign to change the saved whole world."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb,ctx
import r938_continue_only_the_negative_part_of_the_frozen_spindle_metric_from_the_paid_full_shoulder_frame as cc
import r938_integrate_the_same_signed_positive_gauss_fields_and_the_retained_negative_cauchy_germ_into_one_complete_spindle as signfit
import r938_continue_the_last_complete_spindle_position_with_full_angle_left_collar_and_physical_extremum_exchange as last
sp=signfit.sp

def groups(grid,W,B,op):
    r,arrays=grid.read(W,B,op)
    new=signfit.signed_read(W,grid.param,B,op['positive_sign'])
    score=np.r_[r['peak'],new['gaussian_residual']/B**2,new['maximum_positive_island_shortfall']/B]
    return r,new,score,arrays

def main():
    ap=argparse.ArgumentParser()
    for name in ('config','parent','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=160
    out=args.out;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_shoulder_developments=0,old_stiffness_LP=0,old_positions_repeated=0,new_Cauchy=[],steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;q=out/'summary.tmp';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save();files=[]
        for pin in cfg['files']:
            path=args.parent/pin.get('as_name',pin['name']);files.append(path)
            with path.open('rb') as h:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=pin['sha256']:raise ValueError('A paid object differs')
        exact=json.loads(files[0].read_bytes());paid=json.loads(files[3].read_bytes());earlier=json.loads(files[9].read_bytes())
        if earlier['fixed_metric']!=cfg['files'][0]['sha256'] or earlier['status']!='complete_physical_extremum_exchange':raise ValueError('Wrong fixed-metric predecessor')
        ref=exact['original_radius'];knobs=paid['selected']['knobs'];clock=exact['metric'];sel=cc.gate.sel
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clock['clock_knots'],endpoint_fraction=clock['collar_fraction']))
        M.delta=[[arb(v) for v in row] for row in paid['endpoint_corrections']];M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
        H=float(F(exact['H']));P=float(F(exact['P']));B=5/H
        banks=[];control=None
        for i in range(2):
            with np.load(files[1+i],allow_pickle=False) as g,np.load(files[7+i],allow_pickle=False) as a:
                if not np.array_equal(g['material_s'],a['material_t']) or not np.array_equal(g['material_u'],a['material_u']) or not np.array_equal(g['control'],a['original_world_label_controls']):
                    raise ValueError('Wrong stored complete chart')
                if control is not None and (not np.array_equal(control,a['extremum_controls']) or not np.array_equal(previous,a['projection_controls'])):
                    raise ValueError('Different saved world functions')
                control=a['extremum_controls'];previous=a['projection_controls'];origin=a['original_world_label_controls']
                banks.append(dict(H=H,s=a['material_t'],u=a['material_u'],six=a['material_six'],p=g['evaluation_target_radius'],lam=g['evaluation_target_speed']))
        co=op['cauchy'];cut,limits=cc.negative_prefix(M,knobs,co['direct_subdivisions'],F(co['maximum_t']))
        # Round down once, keeping every advanced station inside the certified negative interval.
        cut=F((cut*2**28).__floor__(),2**28)
        doc.update(fixed_metric=cfg['files'][0]['sha256'],numerical_positive_target_sign=op['positive_sign'],
            negative_prefix=limits,cauchy_stop=str(cut));save()
        full=[(b['s'],b['u']) for b in banks];cauchy=None
        def keep(history,state):
            doc['new_Cauchy']=history
            for i,(m,w) in enumerate(state):
                np.savez_compressed(out/('new-fixed-clock-negative-cauchy-%d.npz'%i),mask=m,material_six=w,
                    symmetric_angles=history[-1]['angles'],inherited_theta=32768,ending_t=float(cut))
            save()
        if cut>=F(co['minimum_t']):
            with np.load(files[4],allow_pickle=False) as f:
                old={key:f[name] for key,name in [('theta','theta'),('u','material_u'),('rho','rho'),('rhot','rho_theta'),('body','final_unprojected_radial_frame')]}
                if len(old['theta'])!=32768:raise ValueError('Expected the resolved parent circle')
                old['state']=f['residual_C_and_signed_Y'][-1];old['v']=float(f['meridian'][-1,1]);old['p']=float(f['meridian'][-1,0])
            try:
                cauchy,history=cc.develop(M,knobs,old,cut,full,co,keep)
                fine=history[-1]
                good=fine['maximum_raw_Gram']<co['accept_raw_gram'] and fine['maximum_raw_k']<co['accept_raw_k']
                if fine['change_from_coarse'] is None or np.max(np.array(fine['change_from_coarse'])[:,0:3])>co['accept_first_difference']:good=False
                doc['cauchy_target_retained']=bool(good)
                if not good:cauchy=None
            except (ArithmeticError,ValueError) as ex:
                cauchy=None;doc['cauchy_target_retained']=False
                doc['cauchy_failure']=dict(type=type(ex).__name__,detail=str(ex),traceback=traceback.format_exc());save()
        else:doc['cauchy_target_retained']=False
        for i,b in enumerate(banks):
            b['CG']=np.zeros_like(b['six']);b['given']=np.zeros_like(b['s'],dtype=bool)
            if cauchy is not None:
                mask,W=cauchy[i];b['CG'][:,mask]=W;b['given']=mask
        basis=sp.Basis(M.L,op['radial_knots'],op['modes'])
        fixed=sp.hard_samples(files[4],files[5],files[6],P,H,*op['hard_strides'])
        dense=sp.hard_samples(files[4],files[5],files[6],P,H,*op['held_hard_strides'])
        grids=[last.Grid(b,basis,M,knobs,op['selection'][j],fixed,op) for j,b in enumerate(banks)]
        for b,g in zip(banks,grids,strict=True):
            g.cauchy=b['CG'][:,g.take];g.given=b['given'][g.take]
        z=np.zeros(3*basis.n);states=[g.base.copy() for g in grids]
        reads=[groups(g,w,B,op) for g,w in zip(grids,states,strict=True)]
        metrics=np.max([v[2] for v in reads],axis=0);weights=np.array(op['total_weights']);score=float(weights@np.log1p(metrics))
        doc.update(columns=len(z),initial=[dict(physical=q[0],signed=q[1]) for q in reads],initial_score=score);save()
        stale=0
        for it,sw in enumerate(op['curvature_weights']):
            i=it%2;g=grids[i];W=states[i]
            gr,k,rad=reads[i][3]
            # Full-band samples on these compressed grids are not a Cartesian product.
            ids=np.arange(len(gr));base=ids[::op['sample_point_stride']]
            hard_peak=signfit.prior.worst(k,g.s,g.u,op,op['tail_sites'])
            metric_peak=signfit.prior.worst(gr,g.s,g.u,op,op['tail_sites'])
            gc_sites=np.flatnonzero(g.given)[::op['cauchy_site_stride']]
            ix=np.unique(np.r_[base,hard_peak,metric_peak,gc_sites])
            extra=sp.active_constraints(basis,g.f,W,ix,g.param,g.fixed,H,B,op)
            dy,rep=signfit.solve(g,W,ix,g.param,B,H,op,sw,op['positive_sign'],extra)
            D=[h.change(dy) for h in grids];mag=np.max([np.linalg.norm(d,axis=2).max(axis=1) for d in D],axis=0)
            fac=float(min(1.,np.min(np.array(op['jet_trust'])/np.maximum(mag,1e-14))))
            dy*=fac;D=[d*fac for d in D];win=None
            step=dict(iteration=it,second_weight=sw,projection=rep,scale=fac,center=z.tolist(),direction=dy.tolist(),trials=[],accepted=0.)
            doc['steps'].append(step);save()
            for amt in op['amplitudes']:
                proposal=[w+amt*d for w,d in zip(states,D,strict=True)]
                try:cand=[groups(h,q,B,op) for h,q in zip(grids,proposal,strict=True)]
                except ValueError as ex:step['trials'].append(dict(factor=amt,error=str(ex)));save();continue
                peak=np.max([q[2] for q in cand],axis=0);val=float(weights@np.log1p(peak));ok=bool(np.all(peak<=metrics+op['true_slack']))
                step['trials'].append(dict(factor=amt,peak=peak.tolist(),merit=val,budget=ok));save()
                if ok and val<score-1e-6 and (win is None or val<win[0]):win=val,amt,proposal,cand,peak
            if win is not None:
                score,f,states,reads,metrics=win;z=z+f*dy;step['accepted']=f;stale=0
            else:stale+=1
            step.update(selected=z.tolist(),merit=score,physical_peaks=metrics.tolist(),stalled=stale)
            np.savez_compressed(out/'signed-cauchy-projection-parameters.npz',control=z,previous=control,earlier=previous,original=origin)
            save()
            if stale>=op['stop_after_stalls']:break
        for i,b in enumerate(banks):
            gg=last.Grid(b,basis,M,knobs,op['selection'][i],dense,op,True);W=gg.base+gg.change(z)
            item=gg.full_return(out,i,z,control,origin,op)
            src=out/item['object']['name'];new=out/('complete-signed-cauchy-spindle-%d.npz'%i)
            with np.load(src,allow_pickle=False) as f:
                shell={k:f[k] for k in ('material_t','material_u','material_six','arc_six','local_refinement_breaks','modes')}
            np.savez_compressed(new,**shell,signed_projection_controls=z,extremum_controls=control,projection_controls=previous,
                original_world_label_controls=origin)
            src.unlink();item['object']=dict(name=new.name,bytes=new.stat().st_size,sha256=hashlib.sha256(new.read_bytes()).hexdigest())
            doc['held'].append(dict(physical=item,
                all_signed=signfit.signed_read(W,gg.param,B,op['positive_sign']),
                old_signed=signfit.signed_read(gg.base,gg.param,B,op['positive_sign'])));save()
        doc.update(status='whole_frozen_spindle_with_signed_gauss_targets',scope='All targets and both complete immersions refer to the frozen compatible spindle metric. The Cauchy advance uses a finite approximation of the original true shoulder on a directed negative-curvature prefix. Its two new resolutions and the selected physical shape are numerical. Hard world rim jets are preserved by the final clamped physical correction.');save()
    except Exception as e:
        doc.update(status='failed',error=str(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
