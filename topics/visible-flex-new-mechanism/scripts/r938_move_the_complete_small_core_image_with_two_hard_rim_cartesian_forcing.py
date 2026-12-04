"""Perform actual complete-image steps using new two-rim Cartesian force columns on the fixed reciprocal target."""
import json,sys,time,math
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import (
    FixedReciprocalClock,FrozenLapseField,TwoRimBudget,PoseField,GlobalForcingField,ForceLayout)
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import restore_seed
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import arrays,verify,plain
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm,archive,measures
from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import phase

def working(field,cfg):
    out=[]
    for k,(nr,nu) in enumerate(cfg['force_working_layouts']):
        r=np.unique(np.r_[np.linspace(.001,field.r0,9),np.linspace(field.r0,1,nr),
            field.breaks[::3],(field.breaks[:-1:3]+field.breaks[1::3])/2
                if len(field.breaks[:-1:3])==len(field.breaks[1::3]) else field.breaks[::3],
            .997,.9997,.99998])
        u=TAU*(np.arange(nu)+(.173,.617)[k])/nu
        out.append(ForceLayout(field,r,np.unique(np.r_[u,0,np.pi/2,np.pi,3*np.pi/2]),cfg))
    return out

def both_sides(X,N,s,u,field):
    flip=np.array([1.,1.,-1.]);positive=s>0
    pts=np.vstack([X.reshape(-1,3),(X[positive]*flip).reshape(-1,3),[field.pole,field.pole*flip]])
    normals=np.vstack([N.reshape(-1,3),(N[positive]*flip).reshape(-1,3),[field.pole_normal,field.pole_normal*flip]])
    pole_s=field.sh.s[-1]+field.g.arclength([1.])[0]
    ss=np.r_[np.repeat(s,len(u)),np.repeat(-s[positive],len(u)),pole_s,-pole_s]
    us=np.r_[np.tile(u,len(s)),np.tile(u,np.sum(positive)),0.,0.]
    diameter=0.;rho=np.inf;labels=None;dup=0
    for i in range(0,len(pts),96):
        ds=pts[None]-pts[i:i+96,None];sq=np.einsum('ijk,ijk->ij',ds,ds)
        row=np.arange(len(ds));sq[row,i+row]=np.nan
        dup+=int(np.count_nonzero(np.isfinite(sq)&(sq<1e-24)))
        h=abs(np.einsum('ijk,ik->ij',ds,normals[i:i+96]))
        rad=np.divide(sq,2*h,out=np.full_like(sq,np.inf),where=(h>0)&(sq>1e-24))
        j=np.unravel_index(np.argmin(rad),rad.shape)
        if rad[j]<rho:
            rho=float(rad[j]);a=i+j[0];b=j[1];labels=[ss[a],us[a],ss[b],us[b]]
        diameter=max(diameter,float(np.sqrt(np.nanmax(sq))))
    return dict(points=len(pts),number_ordered=len(pts)*(len(pts)-1),sampled_D_lower=diameter,
        minimum_ordered_radius=rho,ordered_labels=labels,duplicate_distinct_ordered=dup,
        scope='Finite ordered-pair minimum is an upper bound on possible reach, never a lower certificate.')

def final_report(field,z,cfg,out):
    answer=[]
    for k,(nr,nu) in enumerate(cfg['force_final_layouts']):
        p=field.breaks
        frac=(.219,.741)[k]
        r=np.unique(np.r_[np.linspace(.00032,1,nr),p,p[:-1]+frac*np.diff(p),.00012,.9999])
        u=TAU*(np.arange(nu)+(.219,.741)[k])/nu
        X=field.jets(r,u,z);g=field.g;P=g.geometry(r)[0];s=field.sh.s[-1]+g.arclength([1.])[0]-g.arclength(r)
        rep,I,N,K=measures(X,P,s,u)
        target=g.geometry(r)[2][:,None];actual=K[...,0]*K[...,1];error=abs(actual-target)
        ij=np.unravel_index(np.argmax(error),error.shape)
        L=field.sh.left(u);hard=np.stack([L[i,j] for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        rows=r<=field.r0
        core=field.posed.complete_core(r[rows],u)
        def signed():
            val=np.where(target>0,cfg['tube_radius']*K[...,1]+cfg['tube_radius']**2*target,-1e50)
            i,j=np.unravel_index(np.argmax(val),val.shape)
            return dict(excess=float(val[i,j]),r=float(r[i]),u=float(u[j]))
        rep.update(actual_Gauss_error=dict(value=float(error[ij]),r=float(r[ij[0]]),u=float(u[ij[1]]),
            actual=float(actual[ij]),target=float(target[ij[0],0])),
            common_negative_deficit=signed(),six_rim_error=np.max(norm(X[:,-1]-hard),axis=-1),
            entire_core_six_error=np.max(norm(X[:,rows]-core),axis=(1,2)),phase=phase(I,u,s),
            world=archive(out,'whole-poisson-position-layout-'+str(k),r=r,u=u,s=s,xyz=X[0],gram=I,principal=K))
        answer.append(rep)
    rr=np.unique(np.r_[np.linspace(.015,1,cfg['pair_rings']),field.r0])
    u=TAU*np.arange(cfg['pair_angles'])/cfg['pair_angles']
    si=np.unique(np.r_[np.linspace(0,len(field.sh.s)-1,cfg['shoulder_pair_rings'],dtype=int),len(field.sh.s)-1])
    X=np.concatenate((field.sh.original_rings(si,u),field.jets(rr[:-1],u,z)),axis=1)
    p=np.r_[field.sh.clock[si,0],field.g.geometry(rr[:-1])[0]]
    s=np.r_[field.sh.s[si],field.sh.s[-1]+field.g.arclength([1.])[0]-field.g.arclength(rr[:-1])]
    _,I,N,_=measures(X,p,s,u)
    return dict(independent=answer,all_piece_ordered_balls=both_sides(X[0],N,s,u,field),
        all_piece_phase=phase(I,u,s),physical_pole=field.pole,pole_normal=field.pole_normal)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,core,selected,out=map(Path,sys.argv[2:8]);out.mkdir(exist_ok=True)
    started=time.perf_counter_ns();doc=dict(status='entered',new_poses=[],new_steps=[],
        old_PDE=0,old_FFT=0,old_poses=0,old_LP=0,old_amplitudes=0,old_lapse_selection=0,old_diagonals=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        verify(selected/cfg['selected_state']['name'],cfg['selected_state'])
        for h in cfg['selected_held']:verify(selected/h['name'],h)
        position,metadata=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name'])
        g=FixedReciprocalClock(metadata['new_metric_windows'][cfg['take_profile']],state,cfg)
        parent=FrozenLapseField(position,g);oldz=state['position_control'].copy()
        checks=[]
        for h in cfg['selected_held']:
            d=arrays(selected/h['name']);ir=np.arange(0,len(d['r']),11);iu=np.arange(0,len(d['u']),13)
            Y=parent.jets(d['r'][ir],d['u'][iu],oldz);G=positive_spectra(Y,g.geometry(d['r'][ir])[0])
            rep=dict(position=float(np.max(norm(Y[0]-d['xyz'][ir[:,None],iu[None,:]]))),
                Gram=float(np.max(abs(G['I']-d['gram'][ir[:,None],iu[None,:]]))),
                principal=float(np.max(abs(G['k']-d['principal'][ir[:,None],iu[None,:]]))))
            checks.append(rep)
            if max(rep.values())>5e-7:raise ValueError('Restored actual field differs from its selected saved image')
        doc['restored_same_world']=checks;doc['fixed_target']=cfg['selected_state'];save()
        budget=TwoRimBudget(parent,oldz,cfg);poses,doc['new_pose_bending_budget']=budget.poses();save()
        best=None
        for index,pose in enumerate(poses):
            rec=dict(index=index,pose=pose,trials=[]);doc['new_poses'].append(rec);save()
            f=GlobalForcingField(PoseField(parent,oldz,pose['O'],pose['omega'],pose['pole'],cfg),budget,cfg)
            rec['new_force_construction']=f.read
            rec['force_archive']=archive(out,'complete-new-pose-and-two-forcing-families-'+str(index),
                O=pose['O'],material_phase=np.array(pose['omega']),pole=pose['pole'],
                r=f.breaks,harmonic_coefficients=f.profiles[0].c,normal_coefficients=f.profiles[1].c,
                source_position_control=oldz,clock_control=g.qcontrol,clock_knots=g.qs.t,
                inverse_lapse_knots=g.js.t,inverse_lapse_control=g.jcontrol,base_abc=np.array([g.a,g.b,g.cut]),base_co=g.co)
            work=working(f,cfg);zero=np.zeros(f.n)
            candidates=[('no new force displacement',zero)]
            for family in (0,1):
                for amount in cfg['global_forcing_amplitudes']:
                    q=zero.copy();q[family*6:(family+1)*6]=amount
                    candidates.append((str(family)+'@'+str(amount),q))
            for label,q in candidates:
                try:
                    reads=[L.assess(q) for L in work];score=max(a[0] for a in reads)
                    row=dict(label=label,regular=True,merit=score,control=q,working=[a[1] for a in reads])
                    if best is None or score<best[0]:best=(score,f,q.copy(),work,index,rec['force_archive'])
                except (ValueError,np.linalg.LinAlgError) as e:row=dict(label=label,regular=False,error=str(e))
                rec['trials'].append(row);save()
        if best is None:raise ValueError('Every actual new pose lost sampled regularity')
        score,field,z,work,index,force_archive=best
        doc['selected_pose_index']=index;doc['selected_force_archive']=force_archive
        r=np.unique(np.r_[np.linspace(field.r0,1,cfg['force_trust_layout'][0]),field.breaks,
            (field.breaks[:-1]+field.breaks[1:])/2])
        u=TAU*(np.arange(cfg['force_trust_layout'][1])+.371)/cfg['force_trust_layout'][1]
        trust=field.factors(r,u);limits=np.asarray(cfg['six_force_trust'])
        rejected=0;checked=False
        for step in range(cfg['force_steps']):
            tuples=[L.assess(z,True) for L in work];v=np.concatenate([a[2][0] for a in tuples])
            J=np.vstack([a[2][1] for a in tuples])
            bounds=[(max(-cfg['force_coefficient_trust'],cfg['force_control_bounds'][0]-x),
                     min(cfg['force_coefficient_trust'],cfg['force_control_bounds'][1]-x)) for x in z]+[(0,None)]
            res=linprog(np.r_[np.zeros(field.n),1.],A_ub=np.c_[J,-np.ones(len(v))],b_ub=-v,bounds=bounds,method='highs')
            row=dict(index=step,LP_status=res.message,before=max(a[0] for a in tuples),trials=[])
            doc['new_steps'].append(row);save()
            if not res.success:row['accepted']=False;save();break
            raw=res.x[:-1];effects=np.einsum('arucj,j->aruc',trust,raw,optimize=True)
            peak=np.max(norm(effects),axis=(1,2));ratio=float(np.max(peak/limits))
            alpha=min(1.,1/max(ratio,1e-30));dz=alpha*raw
            row.update(raw_six_peak=peak,full_six_trust_rescale=alpha,LP_predicted=res.x[-1],
                direction=archive(out,'new-whole-forcing-direction-'+str(step),control=z,direction=dz,raw_direction=raw))
            if not checked:
                errors=[];scales=[];eps=1e-6
                for L in work:
                    X,G,_=L.values(z);ids=np.unique(np.linspace(0,L.size-1,31,dtype=int))
                    _,_,vp=L.values(z+eps*dz);_,_,vm=L.values(z-eps*dz)
                    for kind in (0,2,3,4):
                        fd=(vp[kind].ravel()[ids]-vm[kind].ravel()[ids])/(2*eps)
                        exact=L.shape_row(kind,ids,X,G)@dz
                        errors.append(float(np.max(abs(fd-exact))));scales.append(float(np.max(abs(fd))))
                row['new_global_source_derivative_check']=dict(error=errors,magnitude=scales)
                if max(errors)>1e-4*(1+max(scales)):raise ValueError('Actual new source rows failed their derivative identity')
                checked=True
            current=(row['before'],z.copy(),0,None)
            for amount in cfg['force_step_amplitudes']:
                candidate=z+amount*dz
                try:
                    vals=[L.assess(candidate) for L in work];merit=max(a[0] for a in vals)
                    trial=dict(amount=amount,regular=True,merit=merit,working=[a[1] for a in vals])
                    if merit<current[0]-1e-9:current=(merit,candidate.copy(),amount,trial['working'])
                except (ValueError,np.linalg.LinAlgError) as e:trial=dict(amount=amount,regular=False,error=str(e))
                row['trials'].append(trial);save()
            merit,z,amount,reads=current
            row.update(after=merit,selected_amount=amount,working=reads,
                state=archive(out,'whole-poisson-control-step-'+str(step),control=z))
            rejected=rejected+1 if amount==0 else 0;save()
            # With unchanged z, layouts, source columns and trust box the next LP is identical.
            # Preserve the paid rejection and leave this source space immediately.
            if amount==0:
                row['stopped_unchanged_direction_space']=True;save();break
        doc['final_control']=archive(out,'whole-poisson-final-control',control=z)
        doc['final']=final_report(field,z,cfg,out);doc['final_working']=[L.assess(z)[1] for L in work]
        if not np.array_equal(g.jcontrol,state['inverse_lapse_control']) or not np.array_equal(g.qcontrol,state['clock_control']):
            raise ValueError('The frozen new target changed')
        doc['status']='complete_new_two_rim_cartesian_forcing_on_one_fixed_reciprocal_metric'
        doc['scope']='Actual complete single C2 positions, original full high-angle complement, complete posed analytic core, whole retained shoulder and explicit clamped force polynomials. Finite normal-ball and curvature samples are not global lower reach certificates. Harmonic and source bounds remain construction tools; neither pure target selection nor an auxiliary force proves isometry.'
    finally:
        save()
        print('WHOLE_POISSON_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k not in ('new_poses','new_steps')}),allow_nan=False),flush=True)
        for r in doc['new_poses']:print('WHOLE_POISSON_POSE',json.dumps(plain(r),allow_nan=False),flush=True)
        for r in doc['new_steps']:print('WHOLE_POISSON_STEP',json.dumps(plain(r),allow_nan=False),flush=True)

if __name__=='__main__':main()
