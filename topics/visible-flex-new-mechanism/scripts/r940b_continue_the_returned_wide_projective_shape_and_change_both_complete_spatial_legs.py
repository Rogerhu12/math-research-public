"""A single material and two freely moving physical arms after the returned wide projective branch."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.linalg import solve
from r940b_continue_the_actual_closed_projective_sphere_by_changing_a_full_rotation_word_and_its_position import (
    ProjectiveWorld, Parent, OPT, ProjectedWord, native, selected_branch, inherited_labels,
    augmented_chart, extend, FullEndpoint, power_six, free_endpoint)
from r940b_two_independent_physical_legs_from_actual_integrable_projective_trajectories import Shell,measure
from r940b_certify_two_separately_moving_projective_end_surfaces_and_their_true_chord import Endpoint,certified


def merit(rows,ratio):
    strain=max(r['eta'] for r in rows)
    curvature=max(r['curvature'] for r in rows)
    ball=min(r['ball'] for r in rows)
    return strain+1.2*max(0.,curvature-1)+2*np.sqrt(max(0.,-ball))+2.7*max(0.,.31-ratio)


def physical_labels(old,donor,word):
    tag,ph=inherited_labels(old)
    other,t2=inherited_labels(donor)
    lookup={tuple(x):x for x in np.vstack((tag,other))}
    times=set(ph)|set(t2)
    def keep(x,leg):
        if leg:x=np.asarray(x)*[-1.,-1.,1.]
        lookup[tuple(x)]=x
    for obs in word['parent_metric_and_geometry_new_rules']:
        for v in obs['anchor']['diameter_material']:keep(v,0)
        for v in obs['anchor']['explicit_pair']['material_labels']:keep(v,0)
        for row in obs['phase_details']:
            t=row['angle'];times.add(t);leg=row['leg']
            keep(row['curvature_label'],leg)
            for v in row['ball_pair'][1:]:keep(v,leg)
            for v in row['worst_grams']:keep(v['label'],leg)
    return np.asarray(list(lookup.values())),np.array(sorted(times))


def restored(world,grids,old,donor,word,coeff):
    def fields(row):
        p=world.powers(row['parent_index'])*row['parent_polynomial_multiplier']
        return p,np.asarray(row['A']),np.asarray(row['B'])
    p,a,b=fields(old);d,da,db=fields(donor)
    home=FullEndpoint(world,list(p)+list(a),b)
    alt=FullEndpoint(world,list(d)+list(da),db)
    ix=min((j for j,row in enumerate(word['cases']) if 'case%d_coefficients'%j in coeff and 'score' in row),
           key=lambda j:word['cases'][j]['score'],default=None)
    if ix is None:
        ix=min((j for j,row in enumerate(word['cases']) if 'case%d_coefficients'%j in coeff),
               key=lambda j:word['cases'][j].get('coframe_loss',float('inf')),default=None)
    if ix is None:
        raise ValueError('the official word archive contains no measured spatial coefficient field')
    variant=word['cases'][ix]['config'];co=np.asarray(coeff['case%d_coefficients'%ix])
    k=variant['retained_order'];scale=variant['half_angle_clock_scale'];lock=variant['fixed_outer_endpoint']
    body1=home if lock else free_endpoint(world,co)
    groups=[]
    for g in grids:
        shells=[]
        for leg,ch in enumerate(g[:2]):
            initial=Parent(ch,p,a,b)
            _,_,seq,_=power_six(ch,p,a,b,k)
            path=ProjectedWord(ch,seq,scale,co,initial.six(np.pi) if lock else None)
            shells.append(Shell(ch,initial,[Parent(ch,d,da,db),path],leg))
        groups.append((shells,g[2]))
    return groups,(home,[alt,body1]),ix


def run(original,source,wordfile,archive,cfg,output):
    start=perf_counter_ns();io_ns=0;record={'status':'opening','qualification':False,'trials':[]};controls={}
    def io(fn):
        nonlocal io_ns
        at=perf_counter_ns()
        try:return fn()
        finally:io_ns+=perf_counter_ns()-at
    def save():
        record['new_exclusive_ns']=perf_counter_ns()-start-io_ns
        def write():
            output.mkdir(exist_ok=True,parents=True)
            if controls:
                path=output/'legs.tmp.npz';np.savez_compressed(path,**controls);path.replace(output/'legs.npz')
            path=output/'summary.tmp'
            path.write_text(json.dumps(record,default=native,allow_nan=False,separators=(',',':'))+'\n')
            path.replace(output/'summary.json')
        io(write)
    def print_now(*args):io(lambda:print(*args,flush=True))
    try:
        initial,original_branches,word=io(lambda:[json.loads(x.read_text()) for x in (original,source,wordfile)])
        coef=io(lambda:dict(np.load(archive,allow_pickle=False)))
        world=ProjectiveWorld(initial)
        if (world.digest!=cfg['same_reference_material'] or word['frozen_metric']!=world.digest or
            word['source_selected_record']!=cfg['source_selected_record'] or word['new_physical_selections']!=0 or
            word['new_exclusive_ns']!=cfg['word_cost_ns'] or original_branches['exclusive_science_ns']!=cfg['source_cost_ns']):
            raise ValueError('actual fixed material, returned family or source receipts differ')
        _,old=selected_branch(original_branches,cfg['source_selected_record'])
        _,donor=selected_branch(original_branches,cfg['donor_branch'])
        tags,ph=physical_labels(old,donor,word)
        grids=[world.chart(r) for r in cfg['rules']]+[augmented_chart(world,tags)]
        world,grids=extend(world,grids)
        if list(map(tuple,original_branches['mode_labels']))!=world.modes:raise ValueError('spatial dictionary mismatch')
        groups,(home,alts),ix=restored(world,grids,old,donor,word,coef)
        record.update(status='running',prior_word_run=cfg['word_run'],prior_word_sha256=cfg['word']['sha256'],
            prior_word_fee_ns=word['new_exclusive_ns'],original_family_fee_ns=original_branches['exclusive_science_ns'],
            metric=world.digest,source_branch=cfg['source_selected_record'],donor_branch=cfg['donor_branch'],
            returned_word_field=ix,word_field_prior_acceptance=False,number_of_preserved_labels=len(tags),
            native_retained_labels=tags,inherited_times=ph,
            actual_clock='theta=pi*S5(abs(2*time-1)) on each leg, conjugation of leg one by the original half turn')
        settings=dict(OPT,active=8,rounds=12)
        train=np.pi*np.asarray([0.,.163,.379,.617,.842,1.])
        phases=np.unique(np.r_[ph,np.pi*np.asarray([.047,.231,.459,.723,.949])])
        q=np.zeros(groups[0][0][0].size);controls['actual']=q
        def read(c,D,clocks,indices):
            return [measure(pair,turn,clocks,c,settings,False,D) for i in indices for pair,turn in [groups[i]]]
        def endpoints(c):
            bodies=[Endpoint(home,alts,c,side) for side in (0,1)]
            return certified(groups[2][0],bodies,c,settings)
        def verify(c):
            cert=endpoints(c);D=Q(cert['diameter_upper']);r=float(Q(cert['material_lower_over_true_initial_diameter']))
            rr=read(c,D,phases,range(len(grids)))
            return rr,cert,merit(rr,r)
        zeroD=Q(old['endpoint']['diameter_upper']);baseRatio=Q(old['endpoint']['lower_ratio'])
        rr=read(q,zeroD,phases,range(len(grids)));best=merit(rr,float(baseRatio))
        initial_witness=bool(old.get('inherited_initial_speed_image_witness',False))
        necessary_image=initial_witness;current_ratio=baseRatio
        record.update(baseline_finite=rr,best=best,actual_certified_start_ratio=str(baseRatio),
            baseline_diameter_upper=str(zeroD),physical_updates=0,initial_first_velocity_image_witness=initial_witness)
        save(); print_now('ACTUAL_WIDE_PROJECTIVE_LEGS',len(tags),ix,q.size,best)
        for it in range(3):
            pair,turn=groups[0]
            before,H,rhs=measure(pair,turn,train,q,settings,True)
            for mode in ('full','retained_middle_velocity'):
                ids=np.arange(len(q))
                if mode=='retained_middle_velocity':
                    # The linear-clock free spatial fields can affect the middle velocity. Donor differences vanish there.
                    mask=np.ones((2,2,pair[0].local),bool);mask[:,1,8:]=False;ids=ids[mask.ravel()]
                S=H[np.ix_(ids,ids)];scale=np.maximum(np.sqrt(np.maximum(0.,np.diag(S))),.015)
                v=solve(S/scale[:,None]/scale[None,:]+.038**2*np.eye(len(ids)),rhs[ids]/scale,assume_a='pos')/scale
                delta=q*0.;delta[ids]=v;delta*=min(1.,.65/max(1.e-12,np.max(abs(delta))))
                seq=[(gain,q+gain*delta) for gain in (1.,.4,.12,.03)]
                if it==0 and mode=='full':
                    for l,r in ((1.,0.),(0.,1.),(.4,-.3),(-.3,.4)):
                        z=q.copy().reshape(2,2,-1);z[0,0,0]=l;z[1,0,4]=r;seq.append(([l,r],z.ravel()))
                quick=[]
                for gain,c in seq:
                    try:
                        test=read(c,None,train,(0,1))
                        r=min(z['finite_material_lower']/z['D'] for z in test)
                        quick.append((merit(test,r),c,gain))
                    except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                        record['trials'].append(dict(iteration=it,mode=mode,gain=gain,error=str(exc)))
                if not quick:continue
                approximate,c,gain=min(quick,key=lambda z:z[0])
                row=dict(iteration=it,mode=mode,proposed_gain=gain,screened=[dict(gain=t,loss=s) for s,_,t in quick])
                record['trials'].append(row)
                try:
                    reads,cert,loss=verify(c)
                    actual_image=(Q(cert['unlabelled_gap'])>0 or (initial_witness and np.all(c.reshape(2,2,-1)[:,1,8:]==0)))
                    keep=(min(z['distinct'] for z in reads)>1.e-11 and
                          (not necessary_image or actual_image) and
                          (current_ratio<Q(3,10) or Q(cert['material_lower_over_true_initial_diameter'])>=Q(3,10)) and
                          (max(z['curvature'] for z in rr)>1. or max(z['curvature'] for z in reads)<=1.) and
                          (min(z['ball'] for z in rr)<0. or min(z['ball'] for z in reads)>=0.))
                    row.update(complete_preference=loss,directed=cert,finite=reads,retains_completed_bounds=bool(keep),
                               positive_image_witness=bool(actual_image))
                    controls['trial%d_%s'%(it,mode)]=c
                    if keep and loss<best:
                        q=c.copy();best=loss;rr=reads;controls['actual']=q
                        necessary_image=bool(actual_image);current_ratio=Q(cert['material_lower_over_true_initial_diameter'])
                        record.update(best=best,physical_updates=record['physical_updates']+1,
                                      selected_trial=[it,mode],actual_image_witness=bool(actual_image))
                        save();print_now('PROJECTIVE_ENDPOINT_AND_SHAPE_STEP',it,mode,best)
                        break
                except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:row['error']=repr(exc)
                save()
            else:break
        record.update(status='completed',whole_metric_proved=False,whole_reach_proved=False)
        save();print_now('RETURNED_FREE_PHYSICAL_LEGS',record['physical_updates'],best,record['new_exclusive_ns'])
    except Exception as exc:
        record.update(status='interrupted',error=repr(exc));save();raise


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for key in ('original','source','word','archive','config','output'):ap.add_argument('--'+key,type=Path,required=True)
    p=ap.parse_args()
    run(p.original,p.source,p.word,p.archive,json.loads(p.config.read_text()),p.output)
