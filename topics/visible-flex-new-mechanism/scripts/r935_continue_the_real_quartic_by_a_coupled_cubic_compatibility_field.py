"""Continue both actual quartic branches with coupled cubic compatibility and one registered time curve."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,labels
from r935_global_twofold_stresses_and_higher_spatial_corrections import columns,Stress,fit,polynomial_bound
from r935_one_registered_quartic_time_path_and_its_finite_corrections import enlarge,path,value,score,refine,direction
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_certify_short_continuous_intervals_of_the_actual_whole_quartic_path import prefix


def main(cfg,parent,out):
    start=time.monotonic_ns();io_ns=0;costs={}
    def pay(name,fn):
        t=time.monotonic_ns()
        try:return fn()
        finally:
            stat=costs.setdefault(name,[0,0]);stat[0]+=1;stat[1]+=time.monotonic_ns()-t
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    def save():
        rest='remaining real load, relative-tensor and spatial-step comparisons'
        costs[rest]=[1,max(0,time.monotonic_ns()-start-io_ns-sum(v[1] for k,v in costs.items() if k!=rest))]
        doc.update(costs=costs,exclusive_science_ns=sum(v[1] for v in costs.values()))
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n')
            p.replace(out/'summary.json')
        io(write)
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    par=io(lambda:json.loads((parent/'summary.json').read_text()));model=par['calibrations'][-1]
    digest=hashlib.sha256(json.dumps(par['model'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if par['fixed_metric_sha256']!=digest or digest!=cfg['target_metric'] or model['b_hex']!=par['model']['b']:
        raise ValueError('the true quartic material or its ground-state field has changed')
    modes=[(j,k,h) for k in range(10) for j in range(cfg['radial_degree']+1) for h in range(1 if k==0 else 2)]
    cohorts=pay('entire refined sphere chart including the two actual poles',
                lambda:[Chart(model,*labels(*s),modes) for s in cfg['grids']])
    stresses=pay('signed angular-origin stress and real radial defects on three full-body rules',
                 lambda:[Stress(C,model['b'],model['A']) for C in cohorts])
    C0,C1,H=cohorts;S0,S1,SH=stresses
    raw=pay('regular global Cartesian vector harmonics and fourth-order dictionaries',
            lambda:[columns(modes,k) for k in ([0,4],[2,6],[0,4,8])])
    spaces=[r[0] for r in raw];doc=dict(identity=cfg['identity'],actual_parent=cfg['parent_run'],
          parent_metric=digest,model=par['model'],calibration=model,mode_labels=modes,
          previous_original_cost_ns=par['exclusive_science_ns'],initial_ball_proof=par['initial_directed_ball_cover'],
          positive_initial_test=par['directed_positive_seed_polynomial'],formal_solves=[],branches=[],
          physical_clock='single quintic smootherstep at start and end, load ranges over [0,1]',
          continuous_qualification=False,qualified=False)
    fmaps=[]
    for ridge in cfg['formal_ridges']:
        cc,am=pay('simultaneous second and third tensor coefficients followed by fourth spatial correction',
                 lambda ridge=ridge:fit(C0,C1,S0,spaces,ridge,cfg['formal_stress_weight']))
        doc['formal_solves'].append(dict(ridge=ridge,**am));fmaps.append(cc)
    save()
    print('FORMAL',digest,[(f['ridge'],f['order_coefficient_spectral_peaks'][1][:4],
                            f['cubic_joint_stress'].tolist()) for f in doc['formal_solves']],flush=True)
    tr=np.asarray(cfg['train_loads']);validation=np.sort(np.unique(np.r_[np.asarray(cfg['hold_loads']),1.]))
    goal=2*cfg['goal_fraction'];oldm=par['all_modes']
    for old in par['branches']:
        sign=old['sign'];observed=[a for a in old['loads'] if 'control' in a]
        branch=dict(sign=sign,parent_accepted=old['accepted_corrections'],predictors=[],steps=[],accepted_spatial_time_updates=0)
        doc['branches'].append(branch);save()
        cand=[]
        # Keep the true earlier terminal state and a smaller measured macro/metric compromise, if present.
        choices=[a for a in observed if 'independent' in a]
        tails=[]
        if choices:
            tails=[choices[-1],min(choices,key=lambda a: np.log1p(a['independent']['eta'])+6*max(0.,goal-a['independent']['registration_lower']))]
        endpoints=[]
        for a in tails:
            q=enlarge(a['control'],oldm,modes)
            if not any(np.array_equal(q,z) for z in endpoints):endpoints.append(q)
        hs=sorted(set([abs(e[0]) for e in endpoints if 1.e-6<abs(e[0])<cfg['largest_seed']]
                      +cfg['reference_amplitudes']))
        for fi,cc in enumerate(fmaps):
            for h0 in hs:
                h=sign*h0;qf=sum(cc[j]*h**j for j in range(1,5))
                for tag,desired in [('pure twofold fourth-order predictor',qf)]+[(f'earlier measured endpoint {j}',e) for j,e in enumerate(endpoints)]:
                    poly=path(cc,h,desired-qf,np.zeros(C0.dim))
                    try:
                        nv,rr=pay('one real nonlinear candidate on multiple phases with both O3 registrations',
                                 lambda:score(C0,S0,poly,tr,goal,cfg))
                    except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                        branch['predictors'].append([fi,h,tag,repr(ex)]);continue
                    branch['predictors'].append([fi,h,tag,nv,rr[-1]['physical']['eta'],rr[-1]['physical']['registration_lower']])
                    cand.append((nv,fi,h,tag,desired-qf))
        if not cand:
            branch['outcome']='no regular finite predictor';save();continue
        best=None
        for _,fi,h,tag,end in sorted(cand,key=lambda z:z[0])[:cfg['shortlist']]:
            middle=np.zeros_like(end);poly=path(fmaps[fi],h,end,middle)
            try:
                res=[pay('both design grids after a finite complete-path predictor',
                     lambda C=C,S=S:score(C,S,poly,tr,goal,cfg)) for C,S in zip(cohorts[:2],stresses[:2])]
            except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            loss=max(r[0] for r in res)+.17*sum(r[0] for r in res)/2
            if best is None or loss<best[0]:best=(loss,fi,h,tag,end,middle,res)
        if best is None:branch['outcome']='independent design grid singular';save();continue
        loss,fi,h,tag,end,middle,res=best;cc=fmaps[fi]
        branch['choice']=[fi,h,tag];branch['initial_design']=res
        for it in range(cfg['iterations']):
            lim=(.5 if sign==1 else 1.)*cfg['seconds']-cfg['reserve']
            if (time.monotonic_ns()-start)*1e-9>lim:break
            poly=path(cc,h,end,middle)
            ids=[i for i,(j,k,s) in enumerate(modes) if ((j<=5 and k<=5) if it%3!=2 else (j<=cfg['radial_degree'] and k<=8))]
            ix=np.r_[0,[1+3*i+a for i in ids for a in range(3)]].astype(int)
            sy=pay('common finite all-XYZ endpoint and intermediate fields including both global true stresses',
                 lambda:[refine(C,S,poly,tr,goal,cfg,ix) for C,S in zip(cohorts[:2],stresses[:2])])
            up=pay('ridge-scaled coupled finite spatial and temporal control correction',
                  lambda:direction(sy,C0.dim,ix,cfg['ridge'],cfg['trust']))
            won=False
            for l in cfg['step_sizes']:
                p1,p2=end+l*up[0],middle+l*up[1];poly=path(cc,h,p1,p2)
                try:data=[pay('whole Cartesian body and both signed normal balls across candidate time phases',
                           lambda C=C,S=S:score(C,S,poly,tr,goal,cfg)) for C,S in zip(cohorts[:2],stresses[:2])]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    branch['steps'].append([it,l,repr(ex)]);continue
                nv=max(r[0] for r in data)+.17*sum(r[0] for r in data)/2
                branch['steps'].append([it,l,nv,[a[-1][-1]['physical']['eta'] for a in data],
                                         [a[-1][-1]['physical']['registration_lower'] for a in data]])
                if nv<loss-1e-9:
                    loss,end,middle,res=nv,p1,p2,data;won=True;branch['accepted_spatial_time_updates']+=1;break
            if not won and it%3==2:break
        poly=path(cc,h,end,middle)
        held=pay('third whole sphere, intermediate phases, both contacts and global quadratic identity',
                 lambda:score(H,SH,poly,validation,goal,cfg))
        bounds=pay('Bernstein bound across all time on each independently measured spatial label',
                 lambda:[polynomial_bound(H,poly,lo,hi) for lo,hi in zip(cfg['bernstein_cuts'][:-1],cfg['bernstein_cuts'][1:])])
        short_proof=pay('rational whole spatial and temporal prefix of this exact frozen path',
                        lambda:prefix(model,modes,poly,doc['initial_ball_proof'],doc['positive_initial_test']))
        branch.update(continuous_initial_intervals=short_proof,power_controls=poly,final_design=res,independent=held,unbroken_time_gram_at_independent_labels=bounds,
             strict_positive_image_change_somewhere=bool(h!=0 and doc['positive_initial_test']['complete']
                                                      and doc['positive_initial_test']['all_odd_coefficients_exact_zero']))
        save()
        z=held[1][-1]['physical'];print('HIGHER_PATH',sign,branch['accepted_spatial_time_updates'],loss,z['eta'],
          z['curvature_ratio'],z['min_normal_ball_squared_gap_in_tau_units'],z['registration_lower']/2,
          max(a['finite_labels_whole_time_gram_bound'] for a in bounds),flush=True)
    save()
    print('FINAL',digest,doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('config','parent','output'):ap.add_argument('--'+k,required=True,type=Path)
    a=ap.parse_args();main(json.loads(a.config.read_text()),a.parent,a.output)
