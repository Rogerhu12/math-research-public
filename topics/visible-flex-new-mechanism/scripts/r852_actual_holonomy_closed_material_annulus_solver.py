"""R852. A closed transverse material phase with the two physical endpoint frames and axial position fixed."""
import argparse
import json
import os
from pathlib import Path
import time
import traceback

import numpy as np
import r802_native_grid_transfer as transfer
import r805_complete_angular_position as angular
import r811_actual_complete_marked_annulus_solver as marked
import r811_completed_native_object_and_nested_payment as rawstore
import r811_eight_marked_length_roots as chart
import r811_registered_ring_state_and_all_controls as registered
import r817_actual_complete_screw_position_solver as prior
import r817_completed_marked_source_and_exact_native_payment as markstore
import r817_real_material_screw_observer as screw
import r821_paid_complete_columns_and_real_step_trials as old_step
import r821_native_parent_to_complete_physical_trial as ring_job
import r832_actual_three_moment_complete_annulus_solver as moment_job
import r832_complete_shells_and_coupled_physical_steps as moment_step
import r832_original_circulation_parent_and_full_native_transfer as moment_store
import r835_actual_full_material_registration_continuation as register_job
import r835_actual_four_grid_trials_and_complete_registered_shells as register_step
import r835_original_three_moment_parent_and_native_transfer as register_store
import r841_actual_whole_annulus_with_three_complete_circle_controls as circle_job
import r841_full_coupled_native_steps_and_two_true_shells as circle_step
import r841_original_registered_parent_and_all_paid_objects as circle_store
import r841_true_three_latitude_reference_fields as circle_modes
import r842_complete_periodic_material_annulus_solver as returned_job
import r842_global_coupled_shape_step_and_complete_shells as returned_step
import r842_original_three_circle_parent_and_complete_native_transfer as returned_store
import r842_full_period_shape_and_all_material_columns as returned_modes
import r846_full_coupled_steps_and_qualified_shells as stress_step
import r846_actual_stress_balanced_complete_annulus_solver as stress_job
import r846_original_returned_meridian_and_exact_native_transfer as stress_store
import r846_two_stress_balanced_world_position_columns as axial
import r849_full_physical_trials_and_both_shells as vertical_step
import r849_actual_vertical_cap_and_transverse_shape_solver as vertical_job
import r849_complete_stress_parent_and_original_transfer as vertical_store
import r849_world_transverse_position_and_all_controls as vertical_modes
import r850_actual_preserved_axial_coordinate_annulus_solver as axial_job
import r850_verified_vertical_cap_parent_and_original_objects as axial_store
import r850_all_coupled_columns_and_true_shell_trials as axial_step
import r850_installed_world_surface_and_transverse_primitive as old_axial_modes
import r852_all_columns_two_shells_and_material_step as world
import r852_transverse_phase_return_and_one_material_surface as modes
import r835_positive_triangular_material_map as gauge
import r821_original_screw_journal_and_native_object_binding as ring_store
import r827_verified_material_ancestor_and_full_paid_transfer as speedstore
import r827_physical_fixed_speed_annulus_continuation as speed_job
import r827_full_physical_shells_and_control_trials as speed_step
import r829_actual_whole_material_annulus_with_torque_and_phase as circulation_job
import r829_full_material_shells_and_two_window_steps as circulation_step
import r829_original_fixed_speed_receipts_and_native_transfer as circulation_store
import r852_original_axial_parent_and_native_transfer as store
from r852_complete_gram_and_true_circulation_observations import observed
import r852_all_columns_two_shells_and_material_step as step
import r821_true_material_closure_and_implicit_columns as closure


engine=marked.engine
NEW=(*step.SOURCES,'r852_original_axial_parent_and_native_transfer.py',
     'r852_actual_holonomy_closed_material_annulus_solver.py')


def serial(value):
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,dict):return {key:serial(item) for key,item in value.items()}
    if isinstance(value,(list,tuple)):return [serial(item) for item in value]
    return value


class Search:
    def __init__(self,paid,mer,c,raw,mark,old,ring,speed,circulation,moment,reg,circle,returned,stress,vertical,axial_parent,level,iterations):
        self.p=paid;self.limit=iterations;self.level=level
        self.donors=(raw,mark,old,ring,speed,circulation,moment,reg,circle,returned,stress,vertical,axial_parent)
        latest=axial_parent or vertical or stress or returned or circle or reg or moment or circulation or speed or ring or old or mark or raw
        ring_store.verify_selection_source(latest)
        self.path=paid.root/'continuation.json'
        original=marked.predecessor.Continuation.__new__(marked.predecessor.Continuation)
        original.level,original.iterations,original.p=level,iterations,paid
        original.source,original.donor,original.build=mer,c,mer.build
        original.specs={};original.registrations={};original.samples={};original.fields={}
        original.reader=transfer.ReadThrough(paid,c);c.half=mer.build.ring.length/2.
        original.s=dict(hulls=[])
        native=marked.Search.__new__(marked.Search)
        native.p,native.build,native.level,native.iterations,native.parent=paid,mer.build,level,iterations,raw
        native.half,native.raw,native.rings,native.s=c.half,original,registered.Rings(original),dict(hulls=[],records=[])
        self.mat=step.Material(axial_step.Material(vertical_step.Material(stress_step.Material(returned_step.Material(circle_step.Material(register_step.Material(moment_step.Material(circulation_step.Material(speed_step.Material(old_step.Material(screw.Material(native))))))))))));step.require_new_child_journal(self.mat)
        if self.path.is_file():
            self.s=json.loads(self.path.read_bytes())
            if self.s['identity']!=paid.identity:raise ValueError('Different child shape continuation.')
            return
        st=latest.state;k=st['index'];phases=st['donor_order'] if (axial_parent or vertical or stress or returned or circle or reg or moment or circulation or speed or ring) else st['phase_order']
        order=phases[k:]+phases[:k]
        self.s=dict(identity=paid.identity,donor_order=order,index=0,degree=None,q=None,
                    iteration=0,accepted=0,records=[],checked=[],retained=[],selection=None,current=None)
        self.save()

    def save(self):engine.write_json(self.path,self.s)

    def starter(self,ph,carry):
        prior=store.old_candidates(*self.donors,ph);base=angular.count(3,self.mat.half)+22
        raw=np.zeros(base+gauge.count(3)+circle_modes.count(3)+returned_modes.count(3)+axial.count(3)+vertical_modes.count(3)+old_axial_modes.count(3));prior.append(('literal_R850_raw_reference',3,raw))
        if ph:
            z=raw.copy();z[base-14]=z[base-11]=.02*ph;z[base-4:base-2]=1.;z[base-1]=1.
            prior.append(('earlier_nonplanar_physical_reference',3,z))
        for kind,degree,base in prior:
            if kind!='original_R827_active_field' or not ph:continue
            baseline=np.r_[base,np.zeros(3)]
            self.s['initial_observed_parent']=dict(phase=ph,degree=degree,q=self.mat.array_id(baseline),
                                                    source=kind,observations=[])
            self.save()
            # Each selected parent has the original signed residuals and each test interval stored in the paid archive.
            for ref in (1,2):
                rec=self.mat.rings.profile(ph,degree,ref,baseline)
                item=dict(ref=ref,ok=rec['ok'],detail=({f:rec[f] for f in ('K','J','D','Q','raw_endpoint')}
                                    if rec['ok'] else dict(error=rec['error'],bad_ell=rec.get('bad_ell'))))
                self.s['initial_observed_parent']['observations'].append(serial(item));self.save()
        candidates=[];tested=set();best=None
        def test(how,d,q):
            nonlocal best
            uid=(d,self.mat.array_id(q)['sha256'])
            if uid in tested:return
            tested.add(uid)
            try:vals=world.four_grid_observation(self.mat,ph,d,q)['positions']
            except (closure.ClosureUnavailable,chart.BranchUnavailable) as exc:
                candidates.append(dict(kind=how,degree=d,q_values=q.tolist(),failure=str(exc)));return
            rank=(max(x['rms'] for x in vals),max(x['maximum'] for x in vals))
            candidates.append(dict(kind=how,degree=d,q_values=q.tolist(),rank=rank))
            if best is None or rank<best[0]:best=rank,d,q
        if carry is not None:test('retained_real_previous_pose',*carry)
        for how,d,p in prior:
            zz=np.zeros(modes.count(d));test(how,d,np.r_[p,zz])
            n=angular.count(d,self.mat.half)
            if len(p)==n+23+gauge.count(d)+circle_modes.count(d)+returned_modes.count(d)+axial.count(d)+vertical_modes.count(d)+old_axial_modes.count(d) and p[n]==0.:test(how+'_raw',d,np.r_[np.delete(p,n),zz])
        if best is None:raise ArithmeticError('No eligible original physical field.')
        if ph:
            _,d,baseline=best
            p,_=self.mat.rings.split(d,baseline)
            # Prefer a genuine R827 donor for a new trial even when another warm field ranks higher.
            genuine=[(degree,base) for how,degree,base in prior if how=='original_R827_active_field']
            proposals=[*genuine,(d,p)]
            for degree,base in proposals:
                for z in ((0.,0.,1.),(0.,.02,1.),(0.,-.02,1.),(0.,.02,0.)):
                    test('closed_transverse_circulation_'+str(z),degree,np.r_[base,z])
                for amplitude in (.1,1.):
                    installed=base.copy();installed[-3:]=(1.,amplitude,1.)
                    for pre in (0.,.02,-.02):
                        test('true_nonplanar_fillets_with_return_'+str((amplitude,pre)),degree,
                             np.r_[installed,amplitude,pre,1.])
        self.s.update(degree=best[1],q=best[2].tolist(),iteration=0,selection=candidates,needs_selection=False)
        self.save()

    def measured(self,ph,d,q):
        proposals=[*self.s['retained'],dict(phase=ph,degree=d,q=q.tolist())]
        reports=[world.shell(self.mat,ph,d,ref,q) for ref in (1,2)]
        A,B=reports
        if A['full_six'].shape!=B['full_six'].shape:raise ValueError('Different actual same-material comparison labels.')
        key=[ph,d,self.level,self.mat.array_id(q)]
        diff=self.p.get('r852_true_full_six_jet_difference_across_finite_representations',key,
               lambda:np.linalg.norm(A['full_six']-B['full_six'],axis=-1).max(axis=(1,2)))
        common=[];all_shells=[]
        for ref in (1,2):
            posed=[world.shell(self.mat,r['phase'],r['degree'],ref,np.asarray(r['q'])) for r in proposals[:-1]]
            complete=[*posed,reports[ref-1]];all_shells.extend(complete)
            common.append(world.common_phase_set(self.mat,complete,[v['phase'] for v in proposals]))
        def across_both():
            D=float(world.physics.diameter(np.vstack([v for sh in all_shells for v in (sh['hull'],sh['source_hull'])])))
            checks=[dict(phase=sh['phase'],refinement=sh['refinement'],
                       passed=bool(sh['lower_held']>=.2*D and sh['tested_radius']>=.03*D and
                          (sh['lower_full_support'] is None or sh['lower_full_support']>=.3*D))) for sh in all_shells]
            return dict(common_D=D,checks=checks,passed=all(v['passed'] for v in checks))
        both=self.p.get('r852_all_retained_poses_and_both_source_representations_common_diameter',
                    [[z['phase'],z['degree'],z['q'],z['refinement']] for z in all_shells],across_both)
        return dict(finite_all=all(r['all_supplied_finite'] for r in common) and both['passed'],
                    common=common,both_representations=both,refinement_difference=diff.tolist())

    def run(self):
        st=self.s
        while st['index']<len(st['donor_order']):
            ph=st['donor_order'][st['index']]
            if st['q'] is None or st.get('needs_selection',False):
                carry=None if st['q'] is None else (st['degree'],np.asarray(st['q'],float))
                self.starter(ph,carry)
            d=st['degree'];q=np.asarray(st['q'],float)
            m=world.four_grid_observation(self.mat,ph,d,q)
            st['current']=dict(phase=ph,degree=d,iteration=st['iteration'],q=self.mat.array_id(q),
                 rms=[x['rms'] for x in m['positions']],maximum=[x['maximum'] for x in m['positions']])
            st['current']['material_regions']=[]
            for ref in (1,2):
                result=observed(self.mat,ph,d,ref,q)
                st['current']['material_regions'].append(serial(dict(refinement=ref,observations=result)))
            self.save()
            if m['finite_Gram_candidate']:
                state=self.measured(ph,d,q);reason='checked_finite_all' if state['finite_all'] else 'checked_unqualified'
                st['checked'].append(dict(phase=ph,degree=d,q=self.mat.array_id(q),geometry=state))
            elif st['iteration']>=self.limit:
                state=None;reason='checked_iteration_limit'
            else:
                trial=step.finite_step(self.mat,ph,d,q);reason=trial['reason'];state=None
                if 'accepted_q' in trial:
                    st.update(q=trial['accepted_q'].tolist(),iteration=st['iteration']+1,accepted=st['accepted']+1)
                    self.save();continue
            st['records'].append(dict(phase=ph,degree=d,iteration=st['iteration'],q_values=q.tolist(),reason=reason,
                                      metrics=st['current'],geometry=state))
            if state and state['finite_all']:
                st['retained'].append(dict(phase=ph,degree=d,q=q.tolist()))
            elif d==3:
                st.update(degree=5,q=store.extend(q,5,self.mat.half).tolist(),iteration=0)
                self.save();continue
            st.update(index=st['index']+1,iteration=0,needs_selection=True,current=None)
            self.mat.raw.samples.clear();self.mat.raw.fields.clear();self.mat.raw.specs.clear()
            self.mat.raw.registrations.clear();self.mat.original.original.original.original.original.original.original.original.original.original.parent.host.rings.tables.clear()
            self.save()
        return 'all_declared_phases_visited'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or
        os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public' or
        not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R852 requires a genuine public science allocation.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state',default='r852-paid-state')
    for name in ('meridian','cartesian','angular','marked','screw','ring','speed','circulation','moment','registered','circle','returned','stress','vertical','axial'):
        p.add_argument('--'+name,required=name in ('meridian','cartesian','angular'))
        p.add_argument('--'+name+'-identity',required=name in ('meridian','cartesian','angular'))
    p.add_argument('--level',type=int,default=1);p.add_argument('--iterations',type=int,default=8)
    p.add_argument('--seconds',type=float,default=1800.)
    a=p.parse_args()
    if (a.level<1 or a.iterations<1 or a.seconds<=0 or bool(a.marked)!=bool(a.marked_identity) or
        bool(a.screw)!=bool(a.screw_identity) or bool(a.ring)!=bool(a.ring_identity) or bool(a.speed)!=bool(a.speed_identity) or
        bool(a.circulation)!=bool(a.circulation_identity) or bool(a.moment)!=bool(a.moment_identity) or bool(a.registered)!=bool(a.registered_identity) or bool(a.circle)!=bool(a.circle_identity) or bool(a.returned)!=bool(a.returned_identity) or bool(a.stress)!=bool(a.stress_identity) or bool(a.vertical)!=bool(a.vertical_identity) or bool(a.axial)!=bool(a.axial_identity)):raise ValueError('Wrong material ancestry or allocation.')
    old=marked.predecessor;parent=old.previous;geom=parent.original
    for cls in (geom.early.weak.ring.Line,geom.early.weak.ring.Ring,geom.early.weak.pulse.Pulse,
                geom.early.weak.physical.Profile,geom.early.weak.physical.Build,geom.InsertedMeridian,geom.R733Profile,
                geom.early.EarlyProfile,geom.early.LongMeridian,geom.early.R743Build,geom.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    mer=parent.archive.Archive(a.meridian,a.meridian_identity)
    cart=old.archive.Donor(a.cartesian,a.cartesian_identity,mer.identity)
    raw=rawstore.Original(a.angular,a.angular_identity,cart.identity,mer.identity,a.level)
    mark=markstore.Marked(a.marked,a.marked_identity,raw,a.level) if a.marked else None
    donor=ring_store.Screw(a.screw,a.screw_identity,mer,cart,raw,mark,a.level) if a.screw else None
    ring=speedstore.RingParent(a.ring,a.ring_identity,mer,cart,raw,mark,donor,a.level) if a.ring else None
    speed=circulation_store.SpeedParent(a.speed,a.speed_identity,mer,cart,raw,mark,donor,ring,a.level) if a.speed else None
    circulation=moment_store.CirculationParent(a.circulation,a.circulation_identity,mer,cart,raw,mark,donor,ring,speed,a.level) if a.circulation else None
    moment=register_store.MomentParent(a.moment,a.moment_identity,mer,cart,raw,mark,donor,ring,speed,circulation,a.level) if a.moment else None
    reg=circle_store.RegisteredParent(a.registered,a.registered_identity,mer,cart,raw,mark,donor,ring,speed,circulation,moment,a.level) if a.registered else None
    circle=returned_store.ThreeCircleParent(a.circle,a.circle_identity,mer,cart,raw,mark,donor,ring,speed,circulation,moment,reg,a.level) if a.circle else None
    returned=stress_store.ReturnedParent(a.returned,a.returned_identity,mer,cart,raw,mark,donor,ring,speed,circulation,moment,reg,circle,a.level) if a.returned else None
    stress=vertical_store.StressParent(a.stress,a.stress_identity,mer,cart,raw,mark,donor,ring,speed,circulation,moment,reg,circle,returned,a.level) if a.stress else None
    vertical=axial_store.VerticalParent(a.vertical,a.vertical_identity,mer,cart,raw,mark,donor,ring,speed,circulation,moment,reg,circle,returned,stress,a.level) if a.vertical else None
    axial_parent=store.AxialParent(a.axial,a.axial_identity,mer,cart,raw,mark,donor,ring,speed,circulation,moment,reg,circle,returned,stress,vertical,a.level) if a.axial else None
    engine.FILES=tuple(dict.fromkeys((*engine.FILES,*geom.BASE,*geom.NEW,*parent.meridian.FILES,*parent.NEW,
                  *old.inherited.NEW,*old.NEW,*marked.NEW,*prior.NEW,*ring_job.NEW,*speed_job.NEW,*circulation_job.NEW,*moment_job.NEW,*register_job.NEW,*circle_job.NEW,*returned_job.NEW,*stress_job.NEW,*vertical_job.NEW,*axial_job.NEW,*NEW)))
    engine.PHASES=old.PHASES;engine.DEGREES=(3,5);engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    dirs={k:getattr(a,k) for k in ('meridian','cartesian','angular','marked','screw','ring','speed','circulation','moment','registered','circle','returned','stress','vertical','axial') if getattr(a,k)}
    docs={k:geom.hash_file(Path(v)/'completed-provider-receipt.json') for k,v in dirs.items()}
    paid=store.Paid(a.state,a.seconds,dict(model='R852 true transverse arclength return with fixed axial coordinate and full mixed circulation',
                meridian=mer.identity,cartesian=cart.identity,angular=raw.identity,marked=mark.identity if mark else None,
                screw=donor.identity if donor else None,ring=ring.identity if ring else None,speed=speed.identity if speed else None,circulation=circulation.identity if circulation else None,moment=moment.identity if moment else None,registered=reg.identity if reg else None,circle=circle.identity if circle else None,returned=returned.identity if returned else None,stress=stress.identity if stress else None,vertical=vertical.identity if vertical else None,axial_parent=axial_parent.identity if axial_parent else None,receipts=docs,level=a.level,iterations=a.iterations),
                original=raw,marked=mark,screw=donor,ring_parent=ring,speed_parent=speed,circulation_parent=circulation,moment_parent=moment,registered_parent=reg,circle_parent=circle,returned_parent=returned,stress_parent=stress,vertical_parent=vertical,axial_parent=axial_parent)
    parents=dict(angular=raw.opening,marked=mark.opening if mark else None,screw=donor.opening if donor else None,
                 ring=ring.opening if ring else None,speed=speed.opening if speed else None,circulation=circulation.opening if circulation else None,moment=moment.opening if moment else None,registered=reg.opening if reg else None,circle=circle.opening if circle else None,returned=returned.opening if returned else None,stress=stress.opening if stress else None,vertical=vertical.opening if vertical else None,axial_parent=axial_parent.opening if axial_parent else None)
    engine.write_json(paid.root/'original-parent-costs-and-independent-frontiers.json',parents)
    job=None;error=None
    try:
        job=Search(paid,mer,cart,raw,mark,donor,ring,speed,circulation,moment,reg,circle,returned,stress,vertical,axial_parent,a.level,a.iterations);reason=job.run()
    except engine.ClockStop:reason='exact_next_unpaid_at_clock'
    except Exception as exc:reason='source_or_scientific_failure';error=repr(exc);traceback.print_exc()
    st=job.s if job is not None else {}
    result=dict(reason=reason,error=error,input_identity=paid.identity,run=paid.run,parents=parents,wall=time.monotonic()-paid.start,
           archive_io=paid.io,unit_counts=dict(paid.now),accepted=st.get('accepted'),phase_index=st.get('index'),
           current=st.get('current'),initial_observed_parent=st.get('initial_observed_parent'),records=st.get('records'),retained=st.get('retained'),next=paid.current,
           all_declared_finite=bool(st.get('donor_order') and len(st.get('retained',[]))==len(st['donor_order'])),
           continuous_spatial_and_phase_certificate=False)
    engine.write_json(paid.root/'terminal.json',result);print('R852_COMPLETE_TRANSVERSE_HOLONOMY_AND_MIXED_MATERIAL_FINAL '+engine.plain(result),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
