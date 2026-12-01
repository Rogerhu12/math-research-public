"""Choose and freeze a noncircular static metric, then continue its actual half-turn bending legs."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F
from r935_elliptic_cubic_with_the_ordinary_meridional_second_derivative import stress
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import source_fields,pack
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import charts,derivatives,midpoint,Body,endpoint
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,system,increment
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,source,initial,checkpoint,out):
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
    doc=dict(identity=cfg['identity'],status='reading actual threefold source',qualified=False,continuous_qualification=False)
    def save():
        if not stack:
            k='remaining nonrotational physical decisions'
            costs[k]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(v[1] for n,v in costs.items() if n!=k))]
        doc.update(exclusive_science_ns=time.monotonic_ns()-t0-io_ns,costs=costs)
        def wr():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(wr)
    save()
    try:
        old=io(lambda:json.loads(source.read_text()));original=io(lambda:json.loads(initial.read_text()))
        if old['fixed_metric_sha256']!=cfg['parent_metric'] or original['fixed_metric_sha256']!=cfg['original_metric']:
            raise ValueError('mismatched actual source pair')
        model=old['calibration'];m=model['m'];modes=list(map(tuple,old['mode_labels']))
        source_q=next(v for v in old['branches'] if v['sign']==1 and 'power_controls' in v)
        original_q=list(map(np.asarray,source_q['power_controls']));tau=max(Q(v['tau']) for v in original['axisymmetric_midpoint_radius_tests'] if v['whole_initial_reach'])
        doc.update(parent=cfg['parent'],original=cfg['original'],source_cost_ns=old['exclusive_science_ns'],source_updates=source_q['accepted'],
                   original_cost_ns=original['exclusive_science_ns'],original_directed_reach=str(tau),calibration=model,mode_labels=modes)
        saved=io(lambda:json.loads(checkpoint.read_text()))
        if saved.get('exception')!="NameError(\"name 'F' is not defined\")" or saved.get('mode_labels')!=old['mode_labels'] or saved.get('calibration')!=model:
            raise ValueError("unexpected elliptic design checkpoint")
        doc.update(previous_failed_job=cfg['checkpoint'],previous_cost_ns=saved['exclusive_science_ns'],previous_costs=saved['costs'],
                   prior_cubic_with_wrong_last_factor=saved['cubic'],prior_static_records=len(saved['static_trials']))
        print('RECEIVED_ELLIPTIC_COST',saved['exclusive_science_ns'],len(saved['static_trials']),saved['exception'],flush=True)
        iso=saved['exact_root_and_gaps']
        doc['exact_root_and_gaps']=iso;save()
        print('ELLIPTIC_GROUND',iso['complete'],iso.get('bracket'),iso.get('strict_positive_codimension_one'),flush=True)
        hh,vv=pay('reconstruct required original radial arrays absent from the returned elliptic checkpoint',lambda:source_fields(old,cfg['secondary']))
        spectra=saved['traceless_modes']
        diff={r['k']:[Chebyshev(v) for v in r['cartesian_coefficients']] for r in spectra}
        originals={(row[0],row[1],row[3],row[4]):row for row in saved['static_trials'] if len(row)==11}
        doc['unarchived_reconstruction']='The previous run did not store the isolated unit-width five radial functions or either design grid of the final six candidates.'
        def scalar(s,q,u):return stress(model,pack(hh,vv,diff,s,q,u,m),s,q,u,cfg['secondary']['check'])[0]
        cHH,cZZ,unit,cEE=pay('independent opposite and equal angular-weight components of the complete cubic',
                              lambda:(scalar(1,0,0),scalar(0,0,1),scalar(1,0,1),scalar(0,1,0)))
        cHZ=unit-cHH-cZZ;doc.update(cubic=[cHH,cHZ,cZZ,cEE],traceless_modes=spectra,static_trials=[])
        print('ELLIPTIC_CUBIC_CORRECTED',doc['cubic'],[(r['k'],r['signed_eigenvalues'][:2]) for r in spectra],flush=True)
        cand=set()
        for s in cfg['trace_means']:
            root2=-(cHH*s*s+cHZ*s+cZZ)/cEE if cEE else -1
            ratios=set(cfg['relative_anisotropy'])
            if 0<root2<s*s:ratios.add(float(np.sqrt(root2)/s))
            for q in ratios:
                if not 0<q<1:continue
                cand.add((float(s),float(s*q)))
        storage={}
        def make(s,q):
            key=(s,q)
            if key not in storage:
                axis=(float(1/np.sqrt(s+q)),float(1/np.sqrt(s-q)),1.)
                sx,sy,sz=[1/t**2 for t in axis];s0=(sx+sy)/2;dq=(sx-sy)/2
                fields=pack(hh,vv,diff,s0,dq,sz,m);mid=midpoint(model,axis,tau)
                cc=stress(model,fields,s0,dq,sz,cfg['secondary']['check']+9)
                storage[key]=(axis,fields,mid,cc)
            return storage[key]
        def score(o):return max(v['score'] for v in o)+.18*np.mean([v['score'] for v in o])
        ranked=[]
        for s,q in sorted(cand):
            axis,fs,mid,cc=pay('real nonrotational candidate tensor, rolling radius and fresh signed work',lambda:make(s,q))
            base=None
            def initial_charts():
                return pay('complete nonrotational seed, discrete half-turn and new signed polar field',lambda:charts(model,cfg['grids'][0],modes,fs,axis))
            pure=[p.copy() for p in original_q];pure[1][0]*=old['calibration']['aspect']
            for k in cfg['initial_scales']:
                seed=dilate(pure,k);h=seed[1][0];direct=[a.copy() for a in seed];w=np.zeros_like(seed[0]);w[-9:]=np.eye(3).ravel()
                direct[2]=h*h*w;direct[3]+=seed[2]-direct[2]
                for label,cur in [('transported controls',seed),('double harmonic endpoint compensation',direct)]:
                    key=(s,q,label,k)
                    if key in originals:
                        prev=originals[key]
                        rank=prev[5]+cfg['cubic_weight']*(np.log1p(abs(cc[0]))-np.log1p(abs(prev[6][0])))
                        rec=list(prev);rec[5]=rank;rec[6]=cc
                        doc['static_trials'].append(rec);ranked.append((rank,len(ranked),s,q,cur,k,label));continue
                    if base is None:base=initial_charts()
                    try:o=pay('whole-body actual shape and both new handedness amplitudes on a proposed fixed material',
                              lambda:observe(base,cur,cfg['design_loads'],cfg))
                    except (ValueError,np.linalg.LinAlgError) as ex:doc['static_trials'].append([s,q,label,k,repr(ex)]);continue
                    rank=o['score']+cfg['cubic_weight']*np.log1p(abs(cc[0]))+cfg['initial_reach_weight']*max(0,.1-float(Q(mid['middle_relative_lower'])))
                    rec=[s,q,axis,label,k,rank,cc,mid['middle_relative_lower'],max(z['eta'] for z in o['phases']),
                         o['anchor']['material_ratio_to_observed_D'],min(z['ball_gap'] for z in o['phases'])]
                    doc['static_trials'].append(rec);ranked.append((rank,len(ranked),s,q,cur,k,label))
        doc['reused_first_grid_keys']=len(originals);save()
        if not ranked:doc.update(status='no finite initial candidate');save();return
        finals=[];seen=set()
        for item in sorted(ranked,key=lambda a:a[:2]):
            k=(item[2],item[3])
            if k in seen:continue
            finals.append(item);seen.add(k)
            if len(finals)>=cfg['finalists']:break
        best=None
        for _,_,s,q,cur,k,tag in finals:
            axis,fs,mid,cc=make(s,q)
            cs=[pay('independent prefreeze elliptic surface on two actual spatial rules',
                   lambda i=i:charts(model,cfg['grids'][i],modes,fs,axis)) for i in (0,1)]
            try:o=[pay('all actual physical observables before material selection',lambda c=c:observe(c,cur,cfg['loads'],cfg)) for c in cs]
            except (ValueError,np.linalg.LinAlgError):continue
            mer=score(o);loss=mer+cfg['cubic_weight']*np.log1p(abs(cc[0]))+cfg['initial_reach_weight']*max(0,.1-float(Q(mid['middle_relative_lower'])))
            if best is None or loss<best[0]:best=(loss,mer,s,q,cur,k,tag,cs,o)
        if best is None:doc.update(status='no independent prefreeze candidate');save();return
        _,mer,s,q,p,factor,tag,cs,obs=best;axis,fs,mid,cc=make(s,q);dim=len(p[0])
        descriptor=dict(b=model['b_hex'],diagonal=[float(x).hex() for x in axis],surface='diag(Lx,Ly,Lz)*(sqrt(b+(1-b)z^2)*nx,sqrt(b+(1-b)z^2)*ny,z)')
        digest=hashlib.sha256(json.dumps(descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        positive=original['positive_first_meridian']['positive'];ss0=(1/F(axis[0])**2+1/F(axis[1])**2)/2
        def check(c):return derivatives(c[0])
        doc.update(fixed_metric_sha256=digest,model=descriptor,axis=axis,middle=mid,cubic_at_selection=cc,
                   accepted=0,power_controls=p,selection=[s,q,factor,tag],steps=[],mixed_polar_fields={str(k):[f.coef.tolist() for f in v] for k,v in fs.items()},
                   early_coefficients=[pay('actual full first and second metric coefficients at the selected spatial input',lambda c=c:check(c)) for c in cs])
        save();print('ELLIPTIC_SELECTED',digest,axis,cc,mid,[r['second']['peak'] for r in doc['early_coefficients']],flush=True)
        for it in range(cfg['iterations']):
            if (time.monotonic_ns()-t0)/1.e9>cfg['seconds']-cfg['reserve']:break
            jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
            ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(dim-9,dim)))
            eq=[pay('coupled true new nonrotational Cartesian and load Jacobian with both diameter and angular half-turn',
                   lambda c=c:system(c,p,cfg['loads'],cfg,ix)) for c in cs]
            dr,outq=pay('new finite coupled shape update on the frozen elliptic tensor',lambda:increment(eq,dim,ix,cfg))
            won=False
            for a in cfg['scales']:
                cur=dilate(p,1+a*dr);cur[3]+=a*(outq[0]+outq[1]);cur[4]-=a*outq[1]
                try:o=[pay('whole two-leg deformation trial including both spatial normal-ball orders',lambda c=c:observe(c,cur,cfg['loads'],cfg)) for c in cs]
                except (ValueError,np.linalg.LinAlgError) as ex:doc['steps'].append([it,a,repr(ex)]);continue
                val=score(o);doc['steps'].append([it,a,dr,val,[d['anchor']['material_ratio_to_observed_D'] for d in o]])
                if val<mer-1e-9:p,obs,mer=cur,o,val;doc['accepted']+=1;won=True;break
            doc.update(power_controls=p,design=obs);save()
            if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
        H,B,R=pay('independent whole sphere including the canonical two Cartesian pole jets',
                  lambda:charts(model,cfg['grids'][2],modes,fs,axis));end=value(p,1.)
        final=pay('actual two-handed, geometric and measured full-tensor return',lambda:observe((H,B,R),p,cfg['held_loads'],cfg))
        doc['held_first_and_second']=pay('independent polar and entire first and second coefficients',lambda:derivatives(H))
        reg=pay('both actual registrations at the two measured noncircular ends',lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
        cert=pay('rational all-sphere nonlinear initial diameter and both material witnesses at the exact half-turn',
                 lambda:endpoint(Body(model,modes,p,fs,axis),H,reg,cfg))
        D=Q(cert['diameter_upper']);rad=np.nextafter(float(D/10),np.inf)
        geo=pay('actual held curvatures and all ordered normal balls at the conservative true diameter radius',
                lambda:[[physical(c,value(p,s),rad,cfg) for s in cfg['held_loads']] for c in (H,B)])
        tb=pay('full-time polynomial Bernstein bounds at both independent sets of fixed material labels',
               lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
        # The divergence calculation of this moment uses the defining c formula and positivity of A, independently of a zero eigenvalue.
        doc.update(held=final,endpoint=cert,physical_at_upper_diameter=geo,whole_time_at_held_material=tb,
                   sufficient_moment_bracket_on_binary_input=bool(ss0>(1-2*F(model['b']))/(m*m*F(axis[2])**2)),
                   positive_binary_A=bool(positive),positive_image_discrepancy_somewhere=bool(positive and p[1][0] and ss0>(1-2*F(model['b']))/(m*m*F(axis[2])**2)),
                   status='selected metric and finite whole trajectory complete')
        save();z=final['phases'];print('ELLIPTIC_RETURN',digest,doc['accepted'],final['anchor']['D'],float(D),final['anchor']['material_ratio_to_observed_D'],
             float(Q(cert['lower_ratio'])),max(v['eta'] for v in z),max(v['curvature_ratio'] for v in z),min(v['ball_gap'] for v in z),
             max(x['finite_labels_whole_time_gram_bound'] for s in tb for x in s),doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','original','checkpoint','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.source,a.original,a.checkpoint,a.output)
