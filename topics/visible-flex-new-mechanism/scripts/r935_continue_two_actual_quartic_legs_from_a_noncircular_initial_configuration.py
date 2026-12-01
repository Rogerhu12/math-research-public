"""Continue the true H57 controls between two conjugate noncircular configurations of one fixed quartic."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_one_registered_quartic_time_path_and_its_finite_corrections import direction,value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import cover
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import particular
from r935_whole_cartesian_second_order_field_at_both_quartic_poles import radial,install,direct_control
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,patch,charts,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import verify


def main(cfg,parent,out,study_dir):
    start=time.monotonic_ns();io_ns=0;costs={};children=[]
    def pay(name,fn):
        t=time.monotonic_ns();children.append(0)
        try:return fn()
        finally:
            elapsed=time.monotonic_ns()-t;inside=children.pop()
            if children:children[-1]+=elapsed
            r=costs.setdefault(name,[0,0]);r[0]+=1;r[1]+=elapsed-inside
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    def save():
        rest='full remaining candidate selection and spatial comparisons'
        costs[rest]=[1,max(0,time.monotonic_ns()-start-io_ns-sum(v[1] for k,v in costs.items() if k!=rest))]
        doc['exclusive_science_ns']=sum(x[1] for x in costs.values());doc['costs']=costs
        def write():
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n')
            tmp.replace(out/'summary.json')
        io(write)
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    old=io(lambda:json.loads((parent/'summary.json').read_text()))
    form=old['model'];model=old['calibration']
    digest=hashlib.sha256(json.dumps(form,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if digest!=cfg['fixed_metric'] or old['parent_metric']!=digest or model['b_hex']!=form['b']:raise ValueError('wrong H57 material')
    modes=[tuple(q) for q in old['mode_labels']]
    doc=dict(identity=cfg['identity'],actual_source=cfg['parent_run'],fixed_metric_sha256=digest,model=form,
             calibration=model,mode_labels=modes,positive_seed=old['positive_initial_test'],
             inherited_cost_ns=old['exclusive_science_ns'],
             inherited_short_initial_intervals=[dict(sign=b['sign'],result=b.get('continuous_initial_intervals')) for b in old['branches']],
             corrected_reference_diameter='diameter of each noncircular initial configuration, two is the diameter at the middle',
             physical_time_clock='s=1-S5(2t) on the first half; s=S5(2t-1) on the conjugate second half',
             branches=[],qualified=False,continuous_qualification=False)
    save()
    if study_dir is not None:
        study=io(lambda:json.loads((study_dir/'summary.json').read_text()))
        record=study['static_profile_design']['original_stored_quartic_and_new_cubic']
        if record[0]['b_hex']!=model['b_hex'] or record[0]['A']!=model['A']:raise ValueError('the fourth harmonic belongs to another profile')
        part=record[1];doc['original_fourth_harmonic_source']=cfg['study_run']
    else:
        model4={**model,'U_power':[model['b'],0.,1-model['b']]}
        part=pay('higher radial resolution true regular fourth-mode reconstruction on actual H57 material',
                 lambda:particular(model4,*cfg['distinct_particular_resolution']))
        doc['original_fourth_harmonic_source']='new continuous-coordinate fit at stated spatial resolution'
    fs,stored=pay('smooth Cartesian polar continuation of the full second-order meridian to its quintic and primitive fields',
                  lambda:radial(model,part,cfg['polar_degree']))
    doc['second_field']=stored;doc['radial_fourth_particular']=part;save()
    cache={}
    def build(i,turn):
        key=(i,turn)
        if key not in cache:
            def new():
                C,B,Q0=charts(model,cfg['grids'][i],modes,turn)
                return install(C,fs),install(B,fs),Q0
            cache[key]=pay('both exact material label rotations and their whole polar Cartesian fields',new)
        return cache[key]
    def second_row(i):
        C=build(i,cfg['turns'][0])[0];T=C.L@C.X[:,1:3];V=C.L@C.V[:,1:3]
        W=C.L@(C.six(direct_control(C.dim))-C.X)[:,1:3]
        g=T@W.swapaxes(1,2)+W@T.swapaxes(1,2)+V@V.swapaxes(1,2)
        ev=np.linalg.eigvalsh(g);ix=np.unravel_index(np.argmax(abs(ev)),ev.shape)[0]
        return dict(peak=float(np.max(abs(ev))),label=C.labels[ix],eigenvalues=ev[ix])
    doc['direct_polar_second_order_gram']=[pay('actual whole polar second-order coefficient on an independent material lattice',
                                         lambda i=i:second_row(i)) for i in range(3)]
    print('DIRECT_POLAR_SECOND',doc['direct_polar_second_order_gram'],flush=True);save()
    for b in old['branches']:
        if 'power_controls' not in b:continue
        sg=b['sign'];org=[np.r_[np.asarray(q),np.zeros(9)] for q in b['power_controls']]
        if np.any(org[0]) or np.any(org[1][1:]) or not org[1][0]:raise ValueError('lost the true midpoint motion')
        dim=len(org[0]);zero=np.zeros(dim);direct=direct_control(dim)
        rep=dict(sign=sg,original_full_path_updates=b['accepted_spatial_time_updates'],candidates=[],trials=[],accepted=0)
        doc['branches'].append(rep)
        def assess(C,p,ts):return observe(C,p,ts,cfg)
        def combined(ans):
            loss=[v['score'] for v in ans];return max(loss)+.18*np.mean(loss)
        candidates=[]
        for f in cfg['meridian_load_fractions']:
            base=patch(org,f,zero,zero)
            # Preserve each actual earlier terminal position when substituting the new second-order field.
            new=[j.copy() for j in base];h=new[1][0]
            new[2]=h*h*direct;new[3]+=base[2]-new[2]
            for tag,p in [('parent polynomial',base),('direct Cartesian polar second field',new)]:
                opts=[]
                for turn in cfg['turns']:
                    ch=build(0,turn);a=pay('real initial and terminal positions after angular material conjugation',
                                    lambda:anchor(*ch,value(p,1.),cfg,False))
                    opts.append((a['material_ratio_to_observed_D'],turn))
                for _,turn in sorted(opts,reverse=True)[:cfg['phase_finalists']]:
                    try:r=pay('first true entire two-legged phase and metric comparisons',lambda:assess(build(0,turn),p,cfg['selection_loads']))
                    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as ex:
                        rep['candidates'].append([f,tag,turn,repr(ex)]);continue
                    rep['candidates'].append([f,tag,turn,r['score'],r['anchor']['material_ratio_to_observed_D']])
                    candidates.append((r['score'],f,tag,turn,p))
        best=None
        for _,f,tag,turn,p in sorted(candidates,key=lambda x:x[0])[:cfg['spatial_finalists']]:
            try:r=[pay('two distinct labeled cohorts on both complete legs and their full initial diameter',
                       lambda i=i:assess(build(i,turn),p,cfg['train_loads'])) for i in range(2)]
            except (ValueError,np.linalg.LinAlgError,FloatingPointError):continue
            score=combined(r)
            if best is None or score<best[0]:best=(score,f,tag,turn,p,r)
        if best is None:
            rep['outcome']='no regular finite input on the two design rules';save();continue
        score,f,tag,turn,base,data=best;rep.update(chosen=[f,tag,turn],initial_observations=data)
        E=zero.copy();M=zero.copy();cs=[build(i,turn) for i in range(2)]
        delkeys=[k for k in cache if k[1]!=turn]
        for k in delkeys:del cache[k]
        p=patch(base,1.,E,M);save()
        for it in range(cfg['steps']):
            if (time.monotonic_ns()-start)*1e-9>cfg['seconds']*(.5 if sg==1 else 1.)-cfg['reserve']:break
            ids=[i for i,(j,k,sgn) in enumerate(modes) if (j<=cfg['radials'][it%len(cfg['radials'])] and k<=cfg['angles'][it%len(cfg['angles'])])]
            ix=np.r_[0,[1+3*i+j for i in ids for j in range(3)],np.arange(dim-9,dim)].astype(int)
            sy=[pay('true three-dimensional coefficients on both legs, all active diameter, contact and two-handed material derivatives',
                    lambda c=c:observe(c,p,cfg['train_loads'],cfg,ix)[1]) for c in cs]
            u=pay('shared finite endpoint and intermediate Cartesian reconstruction',lambda:direction(sy,dim,ix,cfg['ridge'],cfg['trust']))
            won=False
            for l in cfg['step_sizes']:
                e=E+l*u[0];m=M+l*u[1];z=patch(base,1.,e,m)
                try:r=[pay('fresh two-leg Cartesian realization including the new starting diameter',
                           lambda c=c:assess(c,z,cfg['train_loads'])) for c in cs]
                except (ValueError,np.linalg.LinAlgError,FloatingPointError) as ex:
                    rep['trials'].append([it,l,repr(ex)]);continue
                loss=combined(r);rep['trials'].append([it,l,float(loss),[s0['anchor']['material_ratio_to_observed_D'] for s0 in r]])
                if loss<score-1e-9:
                    score,E,M,p,data=loss,e,m,z,r;rep['accepted']+=1;won=True;break
            if not won and it%3==2:break
        hc=build(2,turn);H,B,Q0=hc
        held=pay('new independent full physical grid, both material halves and all held time loads',lambda:assess(hc,p,cfg['held_loads']))
        end=value(p,1.)
        reg=pay('actual two-handed weighted witnesses of the noncircular endpoint pair',
                lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
        cert=pay('rational brackets over every initial sphere position and both handednesses at exact common material labels',
                 lambda:verify(model,modes,p,fs,Q(str(turn)),H,reg,cfg))
        D=Q(cert['D_initial_upper']);bf=Q.from_float(model['b'])
        middle=pay('directed initial-model midpoint reach with the denominator of this new physical initial configuration',
                   lambda:cover(bf,bf,D/10,cfg['cover_budget']))
        upper_geo=pay('new finite-label physical observations at a radius dominating the true initial-diameter requirement',
                      lambda:[dict(leg=j,load=t,physical=physical(c,value(p,t),np.nextafter(float(D/10),np.inf),cfg))
                              for j,c in enumerate((H,B)) for t in cfg['held_loads']])
        upperlight=pay('all-time degree-twelve Gram bound on both independent sets of rotated material labels',
                lambda:[[polynomial_bound(c,p,lo,hi) for lo,hi in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
        rep.update(power_controls=p,final_design=data,independent=held,directed_material=cert,midpoint_at_actual_initial_upper=middle,
                   independent_at_D_upper=upper_geo,finite_spatial_unbroken_time=upperlight,strict_image_change_somewhere=bool(old['positive_initial_test']['complete']
                      and old['positive_initial_test']['all_odd_coefficients_exact_zero'] and p[1][0]),
                   full_continuous_reach=False)
        save()
        geo=held['phases']
        print('TWO_LEGS',sg,rep['accepted'],f,turn,held['anchor']['D'],float(D),
                held['anchor']['material_ratio_to_observed_D'],float(Q(cert['material_over_true_D_lower'])),
                max(a['eta'] for a in geo),max(a['curvature_ratio'] for a in geo),min(a['ball_gap'] for a in geo),flush=True)
    save();print('RETURN',digest,doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('parent','output','config'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--study',type=Path);a=p.parse_args()
    main(json.loads(a.config.read_text()),a.parent,a.output,a.study)
