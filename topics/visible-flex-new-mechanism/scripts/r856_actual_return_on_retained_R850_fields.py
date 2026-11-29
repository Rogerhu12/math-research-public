"""R856. Consume actual R850 fields and measure their closed C2 return, full energy and added rank."""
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
import r811_finite_amplitudes_on_the_three_original_material_grids as grids
import r856_four_physical_area_quartics_and_common_return as quartic
import r856_complete_original_rows_rank_and_signed_response as rank
import r856_actual_two_shell_curvature_and_ordered_chords as physical
import r835_positive_triangular_material_map as gauge
import r821_original_screw_journal_and_native_object_binding as ring_store
import r827_verified_material_ancestor_and_full_paid_transfer as speedstore
import r827_physical_fixed_speed_annulus_continuation as speed_job
import r827_full_physical_shells_and_control_trials as speed_step
import r829_actual_whole_material_annulus_with_torque_and_phase as circulation_job
import r829_full_material_shells_and_two_window_steps as circulation_step
import r829_original_fixed_speed_receipts_and_native_transfer as circulation_store
import r852_original_axial_parent_and_native_transfer as store
import r856_original_gram_rows_and_complete_new_operator as step
import r821_true_material_closure_and_implicit_columns as closure


engine=marked.engine
NEW=["r856_complete_true_angular_gradient_and_energy.py","r856_closed_rational_radial_primitive.py","r856_return_on_two_actual_R850_halves.py","r856_original_gram_rows_and_complete_new_operator.py","r856_four_physical_area_quartics_and_common_return.py","r856_complete_original_rows_rank_and_signed_response.py","r856_actual_two_shell_curvature_and_ordered_chords.py","r856_actual_return_on_retained_R850_fields.py","r852_original_axial_parent_and_native_transfer.py","r852_transverse_phase_return_and_one_material_surface.py","r852_material_circulation_holonomy_and_all_columns.py"]
serial=axial_job.serial


class Search:
    def __init__(self,paid,mer,c,raw,mark,old,ring,speed,circulation,moment,reg,circle,returned,stress,vertical,axial_parent,level,iterations):
        self.p=paid
        self.path=paid.root/'continuation.json'
        if axial_parent is None:
            raise ValueError('A complete naturally finished R850 donor is required')
        self.donor=axial_parent
        original=marked.predecessor.Continuation.__new__(marked.predecessor.Continuation)
        original.level,original.iterations,original.p=level,iterations,paid
        original.source,original.donor,original.build=mer,c,mer.build
        original.specs={};original.registrations={};original.samples={};original.fields={}
        original.reader=transfer.ReadThrough(paid,c);c.half=mer.build.ring.length/2.
        original.s=dict(hulls=[])
        native=marked.Search.__new__(marked.Search)
        native.p,native.build,native.level,native.iterations,native.parent=paid,mer.build,level,iterations,raw
        native.half,native.raw,native.rings,native.s=c.half,original,registered.Rings(original),dict(hulls=[],records=[])
        self.mat=step.Material(axial_step.Material(vertical_step.Material(stress_step.Material(returned_step.Material(circle_step.Material(register_step.Material(moment_step.Material(circulation_step.Material(speed_step.Material(old_step.Material(screw.Material(native))))))))))))

        unique={}
        for ph,d,q,origin in reversed(axial_parent.rows):
            uid=(float(ph),int(d),self.mat.array_id(q)['sha256'])
            unique.setdefault(uid,(ph,d,q,origin))
        self.rows=list(unique.values())
        order=[[float(ph),d,self.mat.array_id(q),origin] for ph,d,q,origin in self.rows]
        if self.path.is_file():
            self.s=json.loads(self.path.read_bytes())
            if self.s['identity']!=paid.identity or self.s['donor_order']!=order:
                raise ValueError('Different R856 field journal or donor rows')
        else:
            self.s=dict(identity=paid.identity,donor_order=order,index=0,accepted=0,records=[],retained=[],current=None)
            self.save()

    def save(self):
        engine.write_json(self.path,self.s)

    def physical_set(self,ph,d,q):
        proposed=[*self.s['retained'],dict(phase=ph,degree=d,q=q.tolist())]
        frames=[]
        flags=[]
        current=[]
        for ref in (1,2):
            group=[physical.shell(self.mat,v['phase'],v['degree'],ref,np.asarray(v['q'])) for v in proposed]
            current.append(group[-1])
            flags.append(axial_step.common_phase_set(self.mat,group,[v['phase'] for v in proposed]))
            frames.extend(group)
        key=[[x['phase'],x['degree'],x['q'],x['refinement']] for x in frames]
        def measure():
            D=float(axial_step.physics.diameter(np.vstack([v for x in frames for v in (x['hull'],x['source_hull'])])))
            checks=[dict(phase=x['phase'],ref=x['refinement'],q=x['q'],held_margin=x['lower_held']-.2*D,
                         reach_fraction_margin=x['tested_radius']-.03*D,
                         support_margin=None if x['lower_full_support'] is None else x['lower_full_support']-.3*D)
                    for x in frames]
            good=all(z['held_margin']>=0. and z['reach_fraction_margin']>=0. and
                     (z['support_margin'] is None or z['support_margin']>=0.) for z in checks)
            return dict(D=D,checks=checks,common_ratio_passed=good)
        common=self.p.get('r856_complete_current_four_grid_trial_and_both_global_hulls',key,measure)
        diff=self.p.get('r856_difference_of_the_two_literal_material_six_jets',key[-1],
                        lambda:np.linalg.norm(current[0]['full_six']-current[1]['full_six'],
                                              axis=-1).max(axis=(1,2)))
        return dict(per_ref=flags,common=common,refinement_six_peak=diff,
                    all_supplied_finite=common['common_ratio_passed'] and all(x['all_supplied_finite'] for x in flags))

    def run(self):
        if not self.rows:
            return 'natural_R850_parent_had_no_retained_control_vector'
        while self.s['index']<len(self.rows):
            i=self.s['index'];ph,d,b,origin=self.rows[i]
            key=[ph,d,self.mat.level,self.mat.array_id(b)]
            case=dict(phase=ph,degree=d,origin=origin,parent_q=self.mat.array_id(b))
            if self.s['current'] is None:
                self.s['current']=dict(case,fields=[])
                self.save()
            current=self.s['current']
            if any(current[k]!=v for k,v in case.items()):
                raise ValueError('Different retained R850 field in the active R856 case')
            name='r856_true_parent_field_four_quartics_and_common_actual_trial'
            if self.p.filename(name,key).is_file():
                decision=self.p.get(name,key,None)
            else:
                try:
                    proposal=quartic.finite_trial(self.mat,ph,d,b)
                except (chart.BranchUnavailable,closure.ClosureUnavailable) as exc:
                    proposal=dict(accepted=False,reason='original_parameter_branch_unavailable',error=str(exc))
                decision=self.p.get(name,key,lambda:proposal)
            if decision.get('reason')=='original_parameter_branch_unavailable':
                self.s['records'].append(dict(phase=ph,degree=d,origin=origin,parent_q=self.mat.array_id(b),
                                       measured=False,reason=decision['reason'],error=decision['error']))
                self.s.update(index=i+1,current=None)
                self.save()
                continue
            current['strict_four_energy_decrease']=bool(decision['accepted'])
            fields=[('literal_parent_zero_extension',np.r_[b,0.])]
            if decision.get('accepted'):
                fields.append(('returned_fourfold_energy_decrease',decision['q']))
                current['returned_q_values']=np.asarray(decision['q']).tolist()
            records=current['fields']
            if not records:
                records.extend(dict(label=label,q=self.mat.array_id(q),four=[],rank=[]) for label,q in fields)
                self.save()
            if [(r['label'],r['q']) for r in records]!=[(label,self.mat.array_id(q)) for label,q in fields]:
                raise ValueError('Different R856 candidate or retained parent')
            for (_,q),item in zip(fields,records,strict=True):
                for purpose,ref in grids.GRIDS[len(item['four']):]:
                    rd=self.mat.reading(ph,d,purpose,ref,q)
                    item['four'].append(serial(dict(purpose=purpose,ref=ref,maximum=rd['maximum'],rms=rd['rms'])))
                    self.save()
            for (label,q),item in zip(fields,records,strict=True):
                if label!='literal_parent_zero_extension' or max(v['maximum'] for v in item['four'])<=1.e-6:
                    summaries=item.setdefault('physical',[])
                    for ref in (1,2)[len(summaries):]:
                        geom=physical.shell(self.mat,ph,d,ref,q)
                        summaries.append(serial({k:v for k,v in geom.items() if k not in ('hull','source_hull','full_six')}))
                        self.save()
                    if 'across_supplied_poses' not in item:
                        item['across_supplied_poses']=serial(self.physical_set(ph,d,q))
                        self.save()
            # The full parent and returned spectra keep their original field and grid order.
            for (_,q),item in zip(fields,records,strict=True):
                for purpose,ref in grids.GRIDS[len(item['rank']):]:
                    measured=rank.whole_rank(self.mat,ph,d,purpose,ref,q)
                    item['rank'].append(serial({k:v for k,v in measured.items() if k not in ('raw_parent_s','raw_child_s')}))
                    self.save()
            self.s['records'].append(serial(dict(phase=ph,degree=d,original=origin,full=records,
                                             common_energy=decision.get('analysis'),true_trial_checks=decision.get('checks'),
                                             rejected_reason=decision.get('reason'))))
            self.s['accepted']+=int(decision['accepted'])
            if decision['accepted']:
                self.s['retained'].append(dict(phase=ph,degree=d,q=np.asarray(decision['q']).tolist(),
                                               scope='strict physical-area-energy improvement on the four finite grids'))
            self.s.update(index=i+1,current=None)
            self.save()
        return 'finished_all_original_R850_fields'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or
        os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public' or
        not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R856 requires a genuine public science allocation.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state',default='r856-paid-state')
    for name in ('meridian','cartesian','angular','marked','screw','ring','speed','circulation','moment','registered','circle','returned','stress','vertical','axial'):
        p.add_argument('--'+name,required=name in ('meridian','cartesian','angular','axial'))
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
    paid=store.Paid(a.state,a.seconds,dict(model='R856 single rational-knot returned transverse gradient on complete natural R850 fields',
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
           all_recorded_parent_cases_visited=(reason=='finished_all_original_R850_fields'),
           every_parent_had_strict_finite_area_descent=bool(st.get('donor_order') and reason=='finished_all_original_R850_fields' and len(st['retained'])==len(st['donor_order'])),
           continuous_spatial_or_global_shell_fit=False,
           continuous_spatial_and_phase_certificate=False)
    engine.write_json(paid.root/'terminal.json',result);print('R856_REAL_FOUR_MATERIAL_ENERGIES_AND_PARENT_RANK_FINAL '+engine.plain(result),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
