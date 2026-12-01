"""Freeze a calibrated initial surface and continue a genuine loaded twofold spatial motion."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import calibrate,Chart,labels
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import cover,positive_A
from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import grade,time_bound


def native(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)


def clock(f):
    return f**3*(10+f*(-15+6*f))


def main(cfg,out):
    start=time.monotonic_ns();costs={};io_ns=0
    def pay(name,fun):
        t=time.monotonic_ns()
        try:return fun()
        finally:
            row=costs.setdefault(name,[0,0]);row[0]+=1;row[1]+=time.monotonic_ns()-t
    def io(fun):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fun()
        finally:io_ns+=time.monotonic_ns()-t
    def save():
        etc='remaining actual load scans, line searches and comparisons'
        costs[etc]=[1,max(0,time.monotonic_ns()-start-io_ns-sum(v[1] for k,v in costs.items() if k!=etc))]
        doc.update(costs=costs,exclusive_science_ns=sum(x[1] for x in costs.values()))
        def write():
            p=out/'summary.tmp'
            p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        io(write)
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    tables=pay('two physical ground-state calibrations',lambda:[calibrate(*s) for s in cfg['calibration']])
    mod=tables[-1];desc=dict(form='P=(1-z*z)*(b+(1-b)*z*z); X=(sqrt(P)cos p,sqrt(P)sin p,z); whole initial metric X*dEuclidean',b=mod['b_hex'])
    digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    modes=[(j,k,h) for k in range(cfg['mmax']+1) for j in range(cfg['zdeg']+1) for h in range(1 if k==0 else 2)]
    grids=pay('closed Cartesian charts including both poles and fixed Gram normalization',
             lambda:[Chart(mod,*labels(*shape),modes) for shape in cfg['grids']])
    tr,other,hold=grids
    zero=np.zeros(tr.dim);tau=.2
    doc=dict(identity=cfg['identity'],model=desc,fixed_metric_sha256=digest,calibrations=tables,
             all_modes=modes,coefficient_order='scalar analytic twofold velocity, then every (j,k,h) with x,y,z components',
             actual_linear_gram_peak=pay('independent unposed initial velocity measurements',lambda:[C.material_modes() for C in grids]),
             independent_sigma_table_discrepancy=abs(tables[0]['b']-mod['b']),D0=2.,
             radius=tau,physical_clock='on equal physical-time knot intervals load uses quintic Bezier (0,0,0,1,1,1)',
             branches=[],continuous_qualification=False,qualified=False)
    save()
    f=Q.from_float(mod['b'])
    doc['initial_directed_ball_cover']=pay('directed entire initial sphere at one frozen binary material',
                lambda:cover(f,f,Q(201,1000),cfg['interval_budget']))
    doc['directed_positive_seed_polynomial']=pay('positive twofold polynomial on the entire meridian',lambda:positive_A(mod['A']))
    doc['family_initial_directed_ball_cover']=pay('all rational parameter intervals and ordered initial meridians',
                lambda:cover(Q(1,16),Q(1),Q(1,5),cfg['family_budget']))
    doc['initial_observations']=pay('two handed registration, curvature and normal balls of the restored initial body',
                lambda:[grade(C,zero,tau,0.,cfg) for C in grids])
    save()
    print('CALIBRATION',digest,mod['b_hex'],doc['actual_linear_gram_peak'],doc['initial_directed_ball_cover'],flush=True)

    def value(r,goal):
        return (np.log1p(r['eta'])+.4*np.log1p(r['rms'])+2.7*max(0.,r['curvature_ratio']-1)
                +3.8*max(0.,-r['min_normal_ball_squared_gap_in_tau_units'])
                +cfg['amplitude_weight']*max(0.,goal-r['registration_lower']))
    def pair_value(points,goal):
        v=[value(r,goal) for r in points];return max(v)+.15*sum(v)/len(v)
    for sign in (1,-1):
        controls=[zero];target_lengths=[];branch=dict(sign=sign,loads=[],accepted_corrections=0)
        doc['branches'].append(branch);save()
        for ii,fraction in enumerate(cfg['load_fractions']):
            # Reserve time for the second real sign and give both a terminal attempt.
            share=(.49 if sign==1 else 1.)*cfg['seconds']
            tight=(time.monotonic_ns()-start)*1e-9>share-cfg['reserve']
            if tight and ii>0 and ii+1<len(cfg['load_fractions']):continue
            goal=2*fraction;p=controls[-1]
            seed=np.zeros_like(p);seed[0]=sign
            dirs=[('initial twofold field',seed)]
            if len(controls)>1:dirs.append(('previous load secant',(p-controls[-2])/max(target_lengths[-1]-(target_lengths[-2] if len(target_lengths)>1 else 0),1e-6)))
            choices=[]
            for nm,d in dirs:
                for amp in cfg['predictor_scales']:
                    # Ratios here choose directions; both actual registrations are read again.
                    q=p+amp*max(1e-5,goal-(target_lengths[-1] if target_lengths else 0))*d
                    try:
                        z=pay('genuine predictor on the closed training body',lambda:grade(tr,q,tau,goal,cfg))
                        if z['closest_distinct_sample']>1e-9:
                            choices.append((value(z,goal),nm,amp,q))
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            level=dict(target_fraction=fraction,predictors=[list(r[:3]) for r in choices],attempts=[])
            branch['loads'].append(level)
            if not choices:level['status']='no regular tested predictor';save();continue
            _,name,amp,q=min(choices,key=lambda x:x[0]);level.update(chosen=[name,amp])
            pair=pay('both training grids after chosen predictor',lambda:[grade(C,q,tau,goal,cfg) for C in (tr,other)])
            val=pair_value(pair,goal)
            for step in range(cfg['iterations']):
                if (time.monotonic_ns()-start)*1e-9>share-cfg['reserve']:break
                data=pay('all Cartesian finite-position Gram, curvature, contacts and fixed-weight active registrations',
                         lambda:[grade(C,q,tau,goal,cfg,True) for C in (tr,other)])
                r=np.concatenate([a[1] for a in data]);J=np.vstack([a[2] for a in data])
                def solve_direction():
                    scale=np.maximum(np.sqrt((J*J).sum(axis=0)),.12)
                    JS=J/scale;H=JS.T@JS+cfg['ridge']**2*np.eye(len(q))
                    return solve(H,-JS.T@r,assume_a='pos')/scale
                d=pay('genuine joint first and second spatial jet correction',solve_direction)
                d*=min(1.,cfg['trust']/max(1e-12,np.max(abs(d))))
                won=False
                for mult in cfg['step_sizes']:
                    candidate=q+mult*d
                    try:new=pay('two independent full finite bodies and both O3 components after a finite step',
                                lambda:[grade(C,candidate,tau,goal,cfg) for C in (tr,other)])
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                        level['attempts'].append([step,mult,repr(ex)]);continue
                    vv=pair_value(new,goal)
                    level['attempts'].append([step,mult,vv,max(a['eta'] for a in new),max(a['curvature_ratio'] for a in new),
                        min(a['min_normal_ball_squared_gap_in_tau_units'] for a in new),min(a['registration_lower'] for a in new)])
                    if vv<val-1e-9 and min(a['closest_distinct_sample'] for a in new)>1e-9:
                        val,q,pair=vv,candidate,new;won=True;branch['accepted_corrections']+=1;break
                if not won:break
            # The first path is X+l*q0 V+l^2*(Cartesian remainder). The later segments are affine.
            first=len(controls)==1
            if first and q[0]*sign<=0:
                level.update(status='first coefficient lost its prescribed nonzero signed velocity',unretained=q);save();continue
            mids=[]
            for l in cfg['mid_loads']:
                qq=p*(1-l)+q*l
                if first:qq[1:]=l*l*q[1:]
                mids.append(pay('intermediate physical load with full true held-out XYZ, curvatures and two-sided balls',
                                lambda:grade(hold,qq,tau,goal*l,cfg)))
            check=pay('fresh endpoint evaluation on the third entire physical cloud',lambda:grade(hold,q,tau,goal,cfg))
            tm=pay('uniform in the physical-time segment at all independent material labels',
                   lambda:time_bound(hold,p,q,first))
            controls.append(q.copy());target_lengths.append(goal)
            level.update(status='retained trial load; qualification separate',training=pair,independent=check,
                         intermediate=mids,time_gram=tm,control=q,first_segment=first,
                         normalized_physical_knot_index=len(controls)-1)
            branch.update(controls=controls,requested_distances=target_lengths,
                          strict_positive_image_change_somewhere_on_first_segment=bool(doc['directed_positive_seed_polynomial']['complete']
                              and doc['directed_positive_seed_polynomial']['all_odd_coefficients_exact_zero'] and controls[1][0]!=0))
            # Full curve on [0,1] uses equal intervals across the retained knots of this sign.
            save()
            print('LOAD',sign,fraction,branch['accepted_corrections'],check['eta'],check['curvature_ratio'],
                  check['min_normal_ball_squared_gap_in_tau_units'],check['registration_lower']/2,tm['relative_gram_upper'],flush=True)
    save()
    print('FINAL',digest,[(z['sign'],z['accepted_corrections'],len(z.get('controls',[]))) for z in doc['branches']],doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True,type=Path);ap.add_argument('--output',required=True,type=Path)
    args=ap.parse_args();main(json.loads(args.config.read_text()),args.output)
