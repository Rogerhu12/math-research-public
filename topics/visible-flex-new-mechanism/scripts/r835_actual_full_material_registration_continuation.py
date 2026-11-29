"""R835. Positive fully registered normal coordinates and actual three-component annulus solves."""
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
import r835_actual_four_grid_trials_and_complete_registered_shells as world
import r835_positive_triangular_material_map as gauge
import r821_original_screw_journal_and_native_object_binding as ring_store
import r827_verified_material_ancestor_and_full_paid_transfer as speedstore
import r827_physical_fixed_speed_annulus_continuation as speed_job
import r827_full_physical_shells_and_control_trials as speed_step
import r829_actual_whole_material_annulus_with_torque_and_phase as circulation_job
import r829_full_material_shells_and_two_window_steps as circulation_step
import r829_original_fixed_speed_receipts_and_native_transfer as circulation_store
import r835_original_three_moment_parent_and_native_transfer as store
from r835_full_three_gram_operator_and_true_material_spectrum import observed
import r835_actual_four_grid_trials_and_complete_registered_shells as step
import r821_true_material_closure_and_implicit_columns as closure


engine=marked.engine
NEW=(*step.SOURCES,'r835_original_three_moment_parent_and_native_transfer.py',
     'r835_actual_full_material_registration_continuation.py')


class Search:
    def __init__(self,paid,mer,c,raw,mark,old,ring,speed,circulation,moment,level,iterations):
        self.p=paid;self.limit=iterations;self.level=level
        self.donors=(raw,mark,old,ring,speed,circulation,moment)
        latest=moment or circulation or speed or ring or old or mark or raw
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
        self.mat=step.Material(moment_step.Material(circulation_step.Material(speed_step.Material(old_step.Material(screw.Material(native))))));step.require_new_child_journal(self.mat)
        if self.path.is_file():
            self.s=json.loads(self.path.read_bytes())
            if self.s['identity']!=paid.identity:raise ValueError('Different child shape continuation.')
            return
        st=latest.state;k=st['index'];phases=st['donor_order'] if (moment or circulation or speed or ring) else st['phase_order']
        order=phases[k:]+phases[:k]
        self.s=dict(identity=paid.identity,donor_order=order,index=0,degree=None,q=None,
                    iteration=0,accepted=0,records=[],checked=[],retained=[],selection=None,current=None)
        self.save()

    def save(self):engine.write_json(self.path,self.s)

    def starter(self,ph,carry):
        old=store.old_candidates(*self.donors,ph)
        raw=np.zeros(angular.count(3,self.mat.half)+22)
        old.append(('complete_raw_reference',3,raw))
        if ph:
            bend=raw.copy();bend[-14]=bend[-11]=.02*ph;bend[-4:-2]=1.;bend[-1]=1.
            old.append(('complete_nonplanar_later_moment_reference',3,bend))
        candidates=[];tested=set();best=None
        def test(how,d,q):
            nonlocal best
            key=(d,self.mat.array_id(q)['sha256'])
            if key in tested:return
            tested.add(key)
            try:obs=world.four_grid_observation(self.mat,ph,d,q)['positions']
            except (closure.ClosureUnavailable,chart.BranchUnavailable) as err:
                candidates.append(dict(kind=how,degree=d,q_values=q.tolist(),unavailable=str(err)));return
            rank=(max(v['rms'] for v in obs),max(v['maximum'] for v in obs))
            candidates.append(dict(kind=how,degree=d,q_values=q.tolist(),rank=rank))
            if best is None or rank<best[0]:best=rank,d,q
        if carry is not None:test('previous_actual_retained_field',*carry)
        for how,d,b in old:
            # Original candidates and their actual uncoupled fallback remain admissible.
            z=np.zeros(gauge.count(d));test(how,d,np.r_[b,z])
            base=angular.count(d,self.mat.half)
            if len(b)==base+23 and b[base]==0.:test(how+'_literal_raw_subspace',d,np.r_[np.delete(b,base),z])
        if best is None:raise ArithmeticError('No available finite original material field.')
        if ph!=0.:
            _,d,q=best;b,_=self.mat.rings.split(d,q);fitted=[]
            for ref in (1,2):
                z=self.mat.rings.shoot(ph,d,ref,b)
                candidates.append(dict(kind='actual_flow_fit',degree=d,refinement=ref,available=z['available'],
                                       reason=z.get('reason'),ranks=z.get('ranks'),radial=z.get('radial_fit_error'),
                                       angular=z.get('angular_fit_error'),origin=z.get('origin_fit_error')))
                if z['available']:
                    fitted.append(z['q']);test('true_Fermi_fit_ref_'+str(ref),d,np.r_[b,z['q']])
            if len(fitted)==2:test('two_actual_flow_fits_mean',d,np.r_[b,(fitted[0]+fitted[1])/2])
            n,m=gauge.dims(d)
            for sign in (-1.,1.):
                v=np.zeros((2,n,m));v[1,3*(n//4),0]=sign*.04*ph
                test('true_finite_angular_material_shear_'+str(sign),d,np.r_[b,v.ravel()])
        self.s.update(degree=best[1],q=best[2].tolist(),iteration=0,selection=candidates,needs_selection=False)
        self.save()

    def measured(self,ph,d,q):
        proposals=[*self.s['retained'],dict(phase=ph,degree=d,q=q.tolist())]
        reports=[world.shell(self.mat,ph,d,ref,q) for ref in (1,2)]
        A,B=reports
        if A['full_six'].shape!=B['full_six'].shape:raise ValueError('Different actual same-material comparison labels.')
        key=[ph,d,self.level,self.mat.array_id(q)]
        diff=self.p.get('r835_true_full_six_jet_difference_across_finite_representations',key,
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
        both=self.p.get('r835_all_retained_poses_and_both_source_representations_common_diameter',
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
            st['current']['true_registered_material_flows']=[]
            for ref in (1,2):
                meas=observed(self.mat,ph,d,ref,q)
                st['current']['true_registered_material_flows'].append(dict(refinement=ref,
                      unchanged_parent=meas.get('unchanged_parent',False),seed_fit=meas.get('available'),
                      numerical_radial_fit=meas.get('radial_fit_error'),numerical_angular_fit=meas.get('angular_fit_error'),
                      complete_true_gram_maxima=np.asarray(meas.get('complete_true_gram_maxima',[])).tolist(),
                      reason=meas.get('reason'),continuous_scalar_certificate=False))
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
            self.mat.raw.registrations.clear();self.mat.original.original.original.original.parent.host.rings.tables.clear()
            self.save()
        return 'all_declared_phases_visited'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or
        os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public' or
        not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R835 requires a genuine public science allocation.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state',default='r835-paid-state')
    for name in ('meridian','cartesian','angular','marked','screw','ring','speed','circulation','moment'):
        p.add_argument('--'+name,required=name in ('meridian','cartesian','angular'))
        p.add_argument('--'+name+'-identity',required=name in ('meridian','cartesian','angular'))
    p.add_argument('--level',type=int,default=1);p.add_argument('--iterations',type=int,default=8)
    p.add_argument('--seconds',type=float,default=1800.)
    a=p.parse_args()
    if (a.level<1 or a.iterations<1 or a.seconds<=0 or bool(a.marked)!=bool(a.marked_identity) or
        bool(a.screw)!=bool(a.screw_identity) or bool(a.ring)!=bool(a.ring_identity) or bool(a.speed)!=bool(a.speed_identity) or
        bool(a.circulation)!=bool(a.circulation_identity) or bool(a.moment)!=bool(a.moment_identity)):raise ValueError('Wrong material ancestry or allocation.')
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
    moment=store.MomentParent(a.moment,a.moment_identity,mer,cart,raw,mark,donor,ring,speed,circulation,a.level) if a.moment else None
    engine.FILES=tuple(dict.fromkeys((*engine.FILES,*geom.BASE,*geom.NEW,*parent.meridian.FILES,*parent.NEW,
                  *old.inherited.NEW,*old.NEW,*marked.NEW,*prior.NEW,*ring_job.NEW,*speed_job.NEW,*circulation_job.NEW,*moment_job.NEW,*NEW)))
    engine.PHASES=old.PHASES;engine.DEGREES=(3,5);engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    dirs={k:getattr(a,k) for k in ('meridian','cartesian','angular','marked','screw','ring','speed','circulation','moment') if getattr(a,k)}
    docs={k:geom.hash_file(Path(v)/'completed-provider-receipt.json') for k,v in dirs.items()}
    paid=store.Paid(a.state,a.seconds,dict(model='R835 literal positive radial and angular material registration plus every R832 field control',
                meridian=mer.identity,cartesian=cart.identity,angular=raw.identity,marked=mark.identity if mark else None,
                screw=donor.identity if donor else None,ring=ring.identity if ring else None,speed=speed.identity if speed else None,circulation=circulation.identity if circulation else None,moment=moment.identity if moment else None,receipts=docs,level=a.level,iterations=a.iterations),
                original=raw,marked=mark,screw=donor,ring_parent=ring,speed_parent=speed,circulation_parent=circulation,moment_parent=moment)
    parents=dict(angular=raw.opening,marked=mark.opening if mark else None,screw=donor.opening if donor else None,
                 ring=ring.opening if ring else None,speed=speed.opening if speed else None,circulation=circulation.opening if circulation else None,moment=moment.opening if moment else None)
    engine.write_json(paid.root/'original-parent-costs-and-independent-frontiers.json',parents)
    job=None;error=None
    try:
        job=Search(paid,mer,cart,raw,mark,donor,ring,speed,circulation,moment,a.level,a.iterations);reason=job.run()
    except engine.ClockStop:reason='exact_next_unpaid_at_clock'
    except Exception as exc:reason='source_or_scientific_failure';error=repr(exc);traceback.print_exc()
    st=job.s if job is not None else {}
    result=dict(reason=reason,error=error,input_identity=paid.identity,run=paid.run,parents=parents,wall=time.monotonic()-paid.start,
           archive_io=paid.io,unit_counts=dict(paid.now),accepted=st.get('accepted'),phase_index=st.get('index'),
           current=st.get('current'),records=st.get('records'),retained=st.get('retained'),next=paid.current,
           all_declared_finite=bool(st.get('donor_order') and len(st.get('retained',[]))==len(st['donor_order'])),
           continuous_spatial_and_phase_certificate=False)
    engine.write_json(paid.root/'terminal.json',result);print('R835_ACTUAL_FULL_REGISTERED_MATERIAL_FINAL '+engine.plain(result),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
