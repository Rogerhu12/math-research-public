"""Build and alter the actual nonlinear Euclidean horizontal-bearing body on each observed fixed width."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_aspect_ratio_dependence_of_the_whole_quartic_cubic_and_its_polar_fields import full_charts
from r935_the_quartic_cubic_source_and_two_complete_spatial_harmonic_corrections import install
from r935_the_actual_global_nonlinear_horizontal_bearing_field_on_both_poles import Nonlinear,primitive,clock,clock_margin
from r935_enclose_the_actual_nonlinear_bearing_endpoints_and_two_handed_witnesses import Body,certify
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import system,increment,dilate
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,m,parent,out):
    t0=time.monotonic_ns();io_ns=0;costs={};stack=[]
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    def pay(name,fn):
        t=time.monotonic_ns();before=io_ns;stack.append(0)
        try:return fn()
        finally:
            dt=time.monotonic_ns()-t-(io_ns-before);inside=stack.pop()
            if stack:stack[-1]+=dt
            a=costs.setdefault(name,[0,0]);a[0]+=1;a[1]+=dt-inside
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],order=m,status='restoring the true width-selected material',continuous_qualification=False)
    def save():
        if not stack:
            rem='remaining nonlinear physical trial decisions'
            costs[rem]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(a[1] for k,a in costs.items() if k!=rem))]
        doc.update(exclusive_science_ns=time.monotonic_ns()-t0-io_ns,costs=costs)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        old=io(lambda:json.loads(parent.read_text()));src=cfg['parents'][str(m)]
        if old['native_angular_order']!=m or old['fixed_metric_sha256']!=src['frozen_metric'] or hashlib.sha256(json.dumps(old['model'],sort_keys=True,separators=(',',':')).encode()).hexdigest()!=src['frozen_metric']:
            raise ValueError('incorrect received width or physical source')
        mod=old['calibration'];modes=list(map(tuple,old['mode_labels']));fs=[Chebyshev(c) for c in old['radial_field']['coefficients']]
        third=None if 'restored_harmonics' not in old else [[Chebyshev(c) for c in v['actual_cartesian_polynomials']] for v in old['restored_harmonics']]
        J=pay('whole radial primitive for the actual retained meridian polynomial',lambda:primitive(mod))
        cb=pay('directed positive inverse-bearing clock for the entire material sphere',lambda:clock(mod,cfg['clock_bins']))
        doc.update(model=old['model'],calibration=mod,mode_labels=modes,radial_field=old['radial_field'],restored_harmonics=old.get('restored_harmonics'),
                   fixed_metric_sha256=src['frozen_metric'],parent=src,source_cost_ns=old['exclusive_science_ns'],clock=cb,middle=old['initial_radius_tests'],
                   actual_primitive=J.coef.tolist(),branches=[],status='solving real nonlinear end images and both registered legs')
        def score(o):return max(x['score'] for x in o)+.18*np.mean([x['score'] for x in o])
        for bi,prior in enumerate(old['branches']):
            if 'power_controls' not in prior:continue
            turn=prior['turn'];sign=prior['sign'];orig=list(map(np.asarray,prior['power_controls']));dim=len(orig[0])
            row=dict(sign=sign,turn=turn,parent_updates=prior['accepted'],initial=[],steps=[],accepted=0)
            doc['branches'].append(row)
            raw=[]
            for grid in cfg['grids']:
                def create():
                    c,b,r=full_charts(mod,grid,modes,turn,fs)
                    if third is not None:install(c,third);install(b,third)
                    return c,b,r
                raw.append(pay('native full material fields and both actual conjugate label grids',create))
            cache={}
            def charts(i,blend,remove):
                key=(i,blend,bool(remove))
                if key not in cache:
                    c,b,r=raw[i];cache[key]=pay('two complete polar implicit material fields with the same true primitive',
                       lambda:(Nonlinear(c,mod,J,blend,remove),Nonlinear(b,mod,J,blend,remove),r))
                return cache[key]
            def inspect(cur,bs,rm,ts,ids):
                margin=clock_margin(cur,cb)
                if not margin['complete']:raise ValueError('whole-time inverse clock margin '+margin['squared_clock_deviation_upper'])
                return [pay('fresh physical nonlinear positions and controlled finite O3, Gram, curvature and ordered balls',
                            lambda i=i:observe(charts(i,bs,rm),cur,ts,cfg)) for i in ids]
            cmax=float(Q(cb['fixed_ell']))/np.sqrt(float(Q(cb['squared_clock_factor'])))
            proposed=[]
            for a in cfg['load_scales']:
                initial=dilate(orig,a);proposed.append(('full source',a,initial))
            for u in cfg['pure_fractions']:
                bare=[np.zeros_like(p) for p in orig];bare[1][0]=sign*cmax*u
                proposed.append(('direct finite bearing',u,bare))
            work=[]
            for name,a,cur in proposed:
                for blend,rm in cfg['nonlinear_fields']:
                    if name=='direct finite bearing' and (blend!=1 or rm):continue
                    try:d=inspect(cur,blend,rm,cfg['initial_times'],[0])[0]
                    except (ValueError,np.linalg.LinAlgError) as ex:row['initial'].append([name,a,blend,rm,repr(ex)]);continue
                    rec=[name,a,blend,rm,d['score'],d['anchor']['material_ratio_to_observed_D'],max(v['eta'] for v in d['phases']),
                         max(v['curvature_ratio'] for v in d['phases']),min(v['ball_gap'] for v in d['phases'])]
                    row['initial'].append(rec);work.append((d['score'],len(work),blend,rm,cur,name,a))
            if not work:row['status']='no initial admissible clock and regular physical shape';save();continue
            best=None
            for _,_,blend,rm,cur,name,a in sorted(work,key=lambda s:s[:2])[:cfg['finalists']]:
                try:o=inspect(cur,blend,rm,cfg['loads'],[0,1])
                except (ValueError,np.linalg.LinAlgError):continue
                v=score(o)
                if best is None or v<best[0]:best=(v,blend,rm,cur,o,name,a)
            if best is None:row['status']='independent design grids did not admit an initial nonlinear body';save();continue
            loss,blend,rm,p,obs,name,a=best;row.update(selected=[name,a,blend,rm],power_controls=p)
            # The primitive has a genuine analytic first load derivative, including all two spatial derivatives.
            nend=18 if third is not None else 9
            for it in range(cfg['iterations']):
                if (time.monotonic_ns()-t0)/1.e9>cfg['seconds']*(bi+1)/len(old['branches'])-cfg['reserve']:break
                jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+d for i in ids for d in range(3)]+list(range(dim-nend,dim)))
                mats=[pay('analytic angular inverse load and spatial derivatives at all selected labels',
                          lambda i=i:system(charts(i,blend,rm),p,cfg['loads'],cfg,ix)) for i in (0,1)]
                dr,up=pay('common physical load and actual nonlinear Cartesian step',lambda:increment(mats,dim,ix,cfg))
                won=False
                for a in cfg['scales']:
                    q=dilate(p,1+a*dr);q[3]+=a*(up[0]+up[1]);q[4]-=a*up[1]
                    try:o=inspect(q,blend,rm,cfg['loads'],[0,1])
                    except (ValueError,np.linalg.LinAlgError) as ex:row['steps'].append([it,a,repr(ex)]);continue
                    v=score(o);row['steps'].append([it,a,dr,v,[x['anchor']['material_ratio_to_observed_D'] for x in o]])
                    if v<loss-1e-9:p,obs,loss=q,o,v;row['accepted']+=1;won=True;break
                row.update(power_controls=p,design=obs,whole_clock=clock_margin(p,cb));save()
                if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            H,B,R=charts(2,blend,rm);end=value(p,1.)
            held=inspect(p,blend,rm,cfg['held_loads'],[2])[0]
            diag=pay('exact same positions in the meridional rank-one comparison including both poles',
                     lambda:[H.diagnostic(value(p,s)[0]) for s in cfg['held_loads']])
            reg=pay('both actual handedness witnesses at the two nonlinear endpoints',
                    lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('whole initial nonlinear meridian body and exact shared-label lower bounds',
                     lambda:certify(Body(mod,modes,p,fs,third,J,blend,rm),Q(str(turn)),H,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            trueD=pay('new endpoint-diameter normalization for both actual ordered ball and curvature gates',
                      lambda:[[physical(c,value(p,s),tau,cfg) for s in cfg['held_loads']] for c in (H,B)])
            g=held['phases'];row.update(power_controls=p,design=obs,held=held,nonlinear_auxiliary_comparison=diag,directed_endpoint=cert,
                   whole_clock=clock_margin(p,cb),physical_at_upper_diameter=trueD,whole_time_metric_certified=False,
                   image_change_somewhere=bool(prior['strict_image_change_somewhere'] and p[1][0]))
            save();print('HORIZONTAL_TRUE_PATH',m,sign,row['accepted'],[name,blend,rm],held['anchor']['D'],float(D),
                held['anchor']['material_ratio_to_observed_D'],float(Q(cert['material_ratio_lower'])),max(x['eta'] for x in g),
                max(x['curvature_ratio'] for x in g),min(x['ball_gap'] for x in g),
                max(x['actual_binary_debit_beyond_rank_one'] for x in diag),max(x['bearing_root_residual'] for x in diag),flush=True)
            cache.clear()
        doc.update(status='completed nonlinear spatial schedule on its actual frozen material');save()
        print('HORIZONTAL_RETURN',m,doc['fixed_metric_sha256'],doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,choices=(2,3),required=True)
    for k in ('config','parent','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.order,a.parent,a.output)
