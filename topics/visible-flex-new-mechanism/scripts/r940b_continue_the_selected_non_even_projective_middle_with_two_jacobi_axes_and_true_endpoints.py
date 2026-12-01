"""Continue the actual non-even quartic parent with two spatial rotation axes and a common Cartesian position."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r940b_directed_material_witnesses_for_the_full_projective_two_axis_sphere import certificate
from r940b_three_material_axes_for_both_actual_angular_jets_of_the_projective_sphere import (
    W0,V0,TripleFields,angular_acceleration_bound,safe_scale)
from r940b_two_material_axes_from_the_actual_projective_Jacobi_rotation_and_acceleration import JacobiFields
from r940b_complete_projective_Jacobi_spin_and_physical_two_axis_positions import (
    spin_bound,conjugate_displacement,Path as PhysicalPath,observation)
from r940b_all_time_Gram_curvatures_and_selected_true_ball_partners_of_the_projective_sphere import complete_time


GRIDS=[(15,35,.417),(21,45,.693),(37,75,.271)]
PHASES=(0.,.41,1.18,2.1,np.pi,4.06,5.39)
OPTIONS=dict(active=12,peak_weight=1.,curvature_weight=5.,ball_weight=6.,knee=.91,ball_margin=.00018)


def metrics(readings):
    return dict(eta=max(v['eta'] for v in readings),curvature=max(v['curvature'] for v in readings),
                ball_gap=min(v['ball_gap'] for v in readings),
                material=min(v['material_lower_over_D_upper'] for v in readings))


def objective(m,priority):
    return (m['eta']+1.6*max(0.,m['curvature']-1.)
            +4.*np.sqrt(max(0.,-m['ball_gap']))+priority*max(0.,.301-m['material']))


def increment(equations):
    n=equations[0][1].shape[1];AA=np.zeros((n,n));rhs=np.zeros(n)
    for r,J in equations:
        AA+=J.T@J;rhs-=J.T@r
    scale=np.sqrt(np.maximum(np.diag(AA),1.e-7))
    solve=cho_factor(AA/scale[:,None]/scale[None,:]+.075**2*np.eye(n),lower=True)
    dx=cho_solve(solve,rhs/scale)/scale
    return dx*min(1.,.40/max(1.e-12,np.linalg.norm(dx)))


def run(parent_file,out,parent_run,parent_sha,shared=None):
    begin=perf_counter_ns();io_ns=0;costs={};timers=[]
    def io(f):
        nonlocal io_ns
        start=perf_counter_ns()
        try:return f()
        finally:io_ns+=perf_counter_ns()-start
    def charge(key,f):
        start=perf_counter_ns();old=io_ns;timers.append(0)
        try:return f()
        finally:
            d=perf_counter_ns()-start-(io_ns-old);inner=timers.pop()
            if timers:timers[-1]+=d
            c=costs.setdefault(key,[0,0]);c[0]+=1;c[1]+=d-inner
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    state=dict(physical_parent_run=parent_run,parent_archive_sha256=parent_sha,accepted=[],probes=[],trials=[],
               time_interval=[0.,float(2*np.pi)],finite_spectral_qualification=False,continuous_qualification=False,
               initial_body='actual fixed H88 middle',branches={},complete=False)
    arrays={};dirty=False
    def save():
        nonlocal dirty
        total=max(0,perf_counter_ns()-begin-io_ns)
        state['new_exclusive_ns']=total
        state['exclusive_by_class']={**costs,'other_mathematics_and_program_decisions':[1,total-sum(v[1] for v in costs.values())]}
        def wr():
            if dirty:
                p=out/'two-axes.tmp.npz';np.savez_compressed(p,**arrays);p.replace(out/'two-axes.npz')
            p=out/'summary.tmp';p.write_text(json.dumps(state,default=native,separators=(',',':'),allow_nan=False)+'\n');p.replace(out/'summary.json')
        io(wr);dirty=False
    def fit():
        nonlocal dirty
        world=shared
        if world is None:
            original=io(lambda:json.loads(parent_file.read_text()))
            world=charge('receive frozen projective arrays',lambda:ProjectiveWorld(original))
        original=world.original
        desc=world.descriptor;digest=world.digest
        model=world.model;axes=np.asarray(world.axis);modes=world.modes
        state['shared_metric_and_three_material_charts']=shared is not None
        mother=original['middle'];exact_D=Fraction(mother['middle_diameter_upper'])
        D=float(np.nextafter(float(exact_D),np.inf));radius=float(np.nextafter(float(exact_D/10),np.inf))
        maxw=charge('outward material spin range on all latitudes and all angular labels',lambda:spin_bound(model,axes))
        if maxw<=0:raise ValueError('empty Jacobi spin range')
        amp=float(min(Fraction(5,4),Fraction(7,8)/maxw))
        if Fraction.from_float(amp)*maxw>=1:raise ArithmeticError('the two axis field leaves its global chart')
        active=np.array([j for j,(n,k,h) in enumerate(modes) if n<=5 and k<=6],dtype=int)
        if len(active)==0:raise ValueError('no actual free Cartesian scalar in the saved sphere basis')
        # The shared launcher already pays for these material charts exactly once.
        grids=[world.chart(rule) for rule in GRIDS] if shared is not None else [
            charge('full projective body chart',lambda rule=rule:world.chart(rule)) for rule in GRIDS]
        endpoints=[(i,world.powers(i)) for i,rec in enumerate(original['branches'])
                   if rec.get('status')=='returned']
        state.update(fixed_metric_sha256=digest,descriptor=desc,grids=GRIDS,active_scalar_indices=active,
            parent_physical_updates=[x.get('accepted',0) for x in original['branches']],parent_science_ns=original['exclusive_science_ns'],
            physical_time_basis='three Fourier harmonics plus independent odd and even real fields at the conjugate material poles, including an exactly null leading-residue seed',
            certified_middle_diameter_upper=str(exact_D),middle_reach_lower=mother['middle_reach_lower'],
            spin_norm_upper=str(maxw),true_Jacobi_first_scale=amp,
            small_phase_noncongruence_from_preserved_actual_first_velocity=bool(mother['first_moment_positive'] and amp>0.))
        controls={};paths_cache={};seeds={};full={};starts={}
        varying=next((j for j,i in enumerate(active) if modes[i][0]>0 or modes[i][1]>0),None)
        amax=charge('outward polar field derivative bound for the true second angular jet',
                    lambda:angular_acceleration_bound(world,maxw))
        exact_scale=safe_scale(maxw,amax)
        state.update(global_second_angular_upper=str(amax),uniform_three_axis_scale=exact_scale)
        for gidx in range(4):
            if gidx<2:
                spin,sign=((np.array([0.,0.,1.]),1.),(np.array([1.,0.,0.]),-1.))[gidx]
                alpha=sign*amp;rate=np.zeros(3);angle=np.zeros(9);angle[0]=gidx*np.pi/2
                JF=[charge('angular velocity acceleration and regular polar material derivatives',
                    lambda C=C:JacobiFields(C[0],len(modes),alpha,spin,rate,0.)) for C in grids]
                angle,fitlog=charge('fit the true second rotation and four closure equations on one full rule',
                        lambda:JF[0].solve_angle(angle,19))
                co,_,ls=charge('one global Cartesian fit to four temporal coefficients',
                                 lambda:JF[0].fit(angle))
                report=[charge('four true coframe curls and projected six-jet residuals',
                       lambda j=j:j.residual(angle,True)[1]) for j in JF]
            else:
                spin,rate=W0,V0;angle=np.empty(0)
                alpha=exact_scale if gidx==2 else .4*amp
                rejected=[]
                while True:
                    try:
                        two=[charge('explicit triple axis inverse and six true spatial exterior derivatives',
                            lambda C=C:TripleFields(C[0],len(modes),alpha)) for C in grids[:2]]
                        break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                        rejected.append([alpha,repr(ex)]);alpha*=.5
                        if gidx==2 or alpha<=0. or len(rejected)>65:raise
                try:third=charge('diagnose the fitted three-axis branch on independent material labels',
                                 lambda:TripleFields(grids[2][0],len(modes),alpha))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                    if gidx==2:raise
                    # Only the local coframe diagnostic is guarded here. Held positions are read
                    # from the unique already fitted global scalar basis and the actual V,W2.
                    third=charge('independent diagnostic of broader coframe at regularized output',
                                  lambda:TripleFields(grids[2][0],len(modes),alpha,guard=True))
                JF=[*two,third]
                natural,ls=charge('global true positions for the six triple-axis differential coefficients',JF[0].fit)
                # Convert c^(6-j)s^j to c^3s,c²s²,cs³,s^4,sin(theta)^3,s^6.
                b1,b2,b3,b4,b5,b6=natural
                co=np.stack((b1,b2,b5,b4-b2,(b3-b1-b5)/8.,b2-b4+b6))
                report=[f.diagnostics() for f in JF]
                fitlog=dict(direct_three_axis_inverse=True,full_sphere_open_chart_from_directed_geometry=(gidx==2),
                            trial_scale_reductions=rejected)
            arrays['angle_'+str(gidx)]=angle;arrays['coframe_'+str(gidx)]=co;dirty=True
            controls[gidx]=JF,co
            state.setdefault('rotation_fields',[]).append(dict(gauge=gidx,rigid_spin=spin,rigid_rate=rate,scale=alpha,
                axis_count=(2 if gidx<2 else 3),fit=fitlog,spatial_fit=ls,
                angle_coefficients=angle,diagnostics=report));save()
            for lock in (False,True):
                # Either use the recovered physical endpoint or a genuine saved displaced end from either side.
                strategies=[(None,False,0.)]+[(p,other,gain) for p,q in endpoints for other in (False,True) for gain in (1.,1.65)]
                original=[(*u,False) for u in strategies]
                if gidx>=2 and not lock and varying is not None:
                    original.extend((*u,True) for u in strategies if u[0] is None or (u[1] and u[2]==1.))
                for branch,other,gain,paired in original:
                    i=len(state['probes'])
                    if lock and branch is not None and gain!=1.:continue
                    def make(j):
                        endpoint=None
                        if branch is not None:
                            q=next(q for b,q in endpoints if b==branch)
                            endpoint=gain*conjugate_displacement(grids[j],q,other)
                        return PhysicalPath(JF[j],co,lock,endpoint,active)
                    pp=[make(j) for j in range(3)];zeros=np.zeros((7,len(active),3))
                    if paired:
                        zeros[5,varying,0]=.075*D;zeros[6,varying,1]=.075*D
                    try:
                        o=charge('full physical proposal both tangent eigenvalues rolling contacts and O3 material correspondence',
                                 lambda:observation(pp[0],zeros,PHASES,D,radius,OPTIONS,9)[0])
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                        state['probes'].append(dict(index=i,gauge=gidx,parent_branch=branch,opposite=other,gain=gain,error=repr(ex)));continue
                    mm=metrics([o]);rec=dict(index=i,gauge=gidx,retain_second_initial_proposal=lock,parent_branch=branch,
                                    opposite=other,endpoint_gain=gain,initial_paired_isotropic_pole=paired,metrics=mm)
                    state['probes'].append(rec);seeds[i]=rec;paths_cache[i]=pp;full[i]=o;starts[i]=zeros
                save()
        if not seeds:raise ArithmeticError('no regular physical motion on the donor chart')
        # Reuse the first new evaluation. Validate different material rules before choosing both branches.
        candidates=[]
        for priority in (1.,5.):
            candidates.extend(sorted(seeds,key=lambda i:objective(seeds[i]['metrics'],priority))[:2])
        candidates.append(max(seeds,key=lambda i:(min(.32,seeds[i]['metrics']['material']),-seeds[i]['metrics']['eta'])))
        Z=np.zeros((7,len(active),3));valid={}
        for i in dict.fromkeys(candidates):
            try:
                o=charge('second material grid of the distinct complete physical proposals',
                         lambda:observation(paths_cache[i][1],starts[i],PHASES,D,radius,OPTIONS,11)[0])
                valid[i]=[full[i],o]
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                state['trials'].append(dict(seed=i,stage='validation',error=repr(ex)))
        if not valid:raise ArithmeticError('all first proposals failed geometric evaluation on the second material rule')
        for name,priority in (('stable',1.),('amplitude',5.)):
            seed=min(valid,key=lambda i:objective(metrics(valid[i]),priority))
            pp=paths_cache[seed];corr=starts[seed].copy();ob=valid[seed];loss=objective(metrics(ob),priority)
            branch=dict(seed=seeds[seed],initial=metrics(ob),accepted=0,steps=[])
            state['branches'][name]=branch
            for it in range(4):
                eq=[]
                # Second derivatives, both ball signs and the actual two rigid-minimized material endpoints share one motion.
                for path in pp[:2]:
                    _,jj=charge('actual common spatial derivative of both native six-jets three Gram entries and ball partners',
                           lambda path=path:observation(path,corr,PHASES,D,radius,OPTIONS,10,True))
                    eq.extend(jj)
                dx=charge('coupled Cartesian update in all released endpoint and interior fields',lambda:increment(eq)).reshape(Z.shape)
                got=False
                for fac in (1.,.42,.16,.055,.015):
                    q=corr+fac*dx
                    try:
                        nxt=[charge('actual common changed physical positions on both material and time rules',
                                lambda path=path:observation(path,q,PHASES,D,radius,OPTIONS,11)[0]) for path in pp[:2]]
                        mm=metrics(nxt);new=objective(mm,priority)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
                        branch['steps'].append(dict(it=it,scale=fac,error=repr(ex)));continue
                    branch['steps'].append(dict(it=it,scale=fac,cost=new,metrics=mm))
                    if new<loss:
                        corr=q;ob=nxt;loss=new;branch['accepted']+=1;got=True
                        arrays[name+'_correction']=corr;dirty=True;break
                branch.update(loss=loss,design=metrics(ob));save()
                if not got:break
            arrays[name+'_correction']=corr;dirty=True
            times=2*np.pi*np.arange(29)/29
            held=charge('independent true full-body spatial contacts and two material alignments at new times',
                        lambda:observation(pp[-1],corr,times,D,radius,OPTIONS,22)[0])
            across=charge('one shared all-time position and six-jet evaluation for Gram curvature and returned ordered contact partners',
                          lambda:complete_time(pp[-1],corr,held,radius,128))
            branch.update(held=held,all_times_on_held_labels=across,finite_branch_accepted=branch['accepted'])
            save()
            gauge=state['rotation_fields'][seeds[seed]['gauge']]
            branch['directed_material']=charge('verified both rigid components and exact rational material points on the saved physical motion',
                lambda:certificate(world,seeds[seed],controls[seeds[seed]['gauge']][1],corr,active,gauge,grids[-1][0],held,exact_D))
            state['accepted'].append([name,branch['accepted']])
            save()
        state['complete']=True
    try:fit()
    except Exception as ex:state['error']=repr(ex);raise
    finally:
        save();print('TWO_MATERIAL_AXES_H88_RETURN',state.get('fixed_metric_sha256'),state.get('accepted'),
                     [(k,v.get('design'),None if 'held' not in v else metrics([v['held']])) for k,v in state['branches'].items()],
                     state['new_exclusive_ns'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--parent',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--parent-run',type=int,required=True);p.add_argument('--archive-sha',required=True)
    a=p.parse_args();run(a.parent,a.out,a.parent_run,a.archive_sha)
