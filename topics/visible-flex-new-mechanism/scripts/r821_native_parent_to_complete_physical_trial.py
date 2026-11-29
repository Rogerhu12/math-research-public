"""R821 actual native continuation from a verified completed R805, R811 or R817 parent."""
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
import r821_actual_complete_shell_and_every_material_label as world
import r821_original_screw_journal_and_native_object_binding as store
import r821_paid_complete_columns_and_real_step_trials as step
import r821_true_material_closure_and_implicit_columns as closure


engine=marked.engine
NEW=(*step.SOURCES,'r821_original_screw_journal_and_native_object_binding.py',
     'r821_native_parent_to_complete_physical_trial.py')


class Search:
    def __init__(self,paid,mer,c,raw,mark,old,level,iterations):
        self.p=paid;self.limit=iterations;self.level=level
        self.donors=(raw,mark,old)
        latest=old or mark or raw
        store.verify_selection_source(latest)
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
        self.mat=step.Material(screw.Material(native));step.require_new_child_journal(self.mat)
        if self.path.is_file():
            self.s=json.loads(self.path.read_bytes())
            if self.s['identity']!=paid.identity:raise ValueError('Different child shape continuation.')
            return
        st=latest.state;k=st['index'];order=st['phase_order'][k:]+st['phase_order'][:k]
        self.s=dict(identity=paid.identity,donor_order=order,index=0,degree=None,q=None,
                    iteration=0,accepted=0,records=[],checked=[],retained=[],selection=None,current=None)
        self.save()

    def save(self):engine.write_json(self.path,self.s)

    def starter(self,ph,carry):
        candidate=store.actual_candidates(*self.donors,ph)
        if carry is not None:candidate.insert(0,('previous_real_phase',carry[0],carry[1]))
        if not candidate:candidate=[('native_zero_on_new_phase',3,np.zeros(angular.count(3,self.mat.half)+18))]
        candidates=[];tested=set();best=None
        for how,d,q in candidate:
            key=(d,self.mat.array_id(q)['sha256'])
            if key in tested:continue
            tested.add(key)
            # A zero marked amplitude is the exact same physical position in
            # the raw chart, even where its extra true-length derivative fails.
            b,_=self.mat.rings.split(d,q);p,x,has=self.mat.parent.parts(d,b)
            if has and p[-1]==0.:
                regular=all(self.mat.parent.host.rings.table(ph,d,ref,p[:-1])['regular'] for ref in (1,2))
                if not regular:q=np.r_[p[:-1],x,q[-12:]]
            try:measure=world.four_grid_observation(self.mat,ph,d,q)['positions']
            except (closure.ClosureUnavailable,chart.BranchUnavailable) as err:
                candidates.append(dict(kind=how,degree=d,q_values=q.tolist(),unavailable=str(err)));continue
            rank=(max(v['rms'] for v in measure),max(v['maximum'] for v in measure))
            candidates.append(dict(kind=how,degree=d,q_values=q.tolist(),rank=rank))
            if best is None or rank<best[0]:best=rank,d,q
        if best is None:
            # The raw parent, with no angular registration or rotation
            # coordinates, is always a separately observable candidate.
            d=3;q=np.zeros(angular.count(d,self.mat.half)+18)
            obs=world.four_grid_observation(self.mat,ph,d,q)['positions']
            best=(max(v['rms'] for v in obs),max(v['maximum'] for v in obs)),d,q
            candidates.append(dict(kind='unchanged_original_zero',degree=d,q_values=q.tolist(),rank=best[0]))
        self.s.update(degree=best[1],q=best[2].tolist(),iteration=0,selection=candidates,needs_selection=False)
        self.save()

    def measured(self,ph,d,q):
        proposals=[*self.s['retained'],dict(phase=ph,degree=d,q=q.tolist())]
        reports=[world.shell(self.mat,ph,d,ref,q) for ref in (1,2)]
        A,B=reports
        if A['full_six'].shape!=B['full_six'].shape:raise ValueError('Different actual same-material comparison labels.')
        key=[ph,d,self.level,self.mat.array_id(q)]
        diff=self.p.get('r821_true_full_six_jet_difference_across_finite_representations',key,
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
        both=self.p.get('r821_all_retained_poses_and_both_source_representations_common_diameter',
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
            self.mat.raw.registrations.clear();self.mat.parent.host.rings.tables.clear()
            self.save()
        return 'all_declared_phases_visited'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or
        os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public' or
        not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R821 requires a genuine public science allocation.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state',default='r821-paid-state')
    for name in ('meridian','cartesian','angular','marked','screw'):
        p.add_argument('--'+name,required=name in ('meridian','cartesian','angular'))
        p.add_argument('--'+name+'-identity',required=name in ('meridian','cartesian','angular'))
    p.add_argument('--level',type=int,default=1);p.add_argument('--iterations',type=int,default=8)
    p.add_argument('--seconds',type=float,default=1800.)
    a=p.parse_args()
    if (a.level<1 or a.iterations<1 or a.seconds<=0 or bool(a.marked)!=bool(a.marked_identity) or
        bool(a.screw)!=bool(a.screw_identity)):raise ValueError('Wrong material ancestry or allocation.')
    old=marked.predecessor;parent=old.previous;geom=parent.original
    for cls in (geom.early.weak.ring.Line,geom.early.weak.ring.Ring,geom.early.weak.pulse.Pulse,
                geom.early.weak.physical.Profile,geom.early.weak.physical.Build,geom.InsertedMeridian,geom.R733Profile,
                geom.early.EarlyProfile,geom.early.LongMeridian,geom.early.R743Build,geom.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    mer=parent.archive.Archive(a.meridian,a.meridian_identity)
    cart=old.archive.Donor(a.cartesian,a.cartesian_identity,mer.identity)
    raw=rawstore.Original(a.angular,a.angular_identity,cart.identity,mer.identity,a.level)
    mark=markstore.Marked(a.marked,a.marked_identity,raw,a.level) if a.marked else None
    donor=store.Screw(a.screw,a.screw_identity,mer,cart,raw,mark,a.level) if a.screw else None
    engine.FILES=tuple(dict.fromkeys((*engine.FILES,*geom.BASE,*geom.NEW,*parent.meridian.FILES,*parent.NEW,
                  *old.inherited.NEW,*old.NEW,*marked.NEW,*prior.NEW,*NEW)))
    engine.PHASES=old.PHASES;engine.DEGREES=(3,5);engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    dirs={k:getattr(a,k) for k in ('meridian','cartesian','angular','marked','screw') if getattr(a,k)}
    docs={k:geom.hash_file(Path(v)/'completed-provider-receipt.json') for k,v in dirs.items()}
    paid=store.Paid(a.state,a.seconds,dict(model='R821 compensated periodic true radial material shape',
                meridian=mer.identity,cartesian=cart.identity,angular=raw.identity,marked=mark.identity if mark else None,
                screw=donor.identity if donor else None,receipts=docs,level=a.level,iterations=a.iterations),
                original=raw,marked=mark,screw=donor)
    parents=dict(angular=raw.opening,marked=mark.opening if mark else None,screw=donor.opening if donor else None)
    engine.write_json(paid.root/'original-parent-costs-and-independent-frontiers.json',parents)
    job=None;error=None
    try:
        job=Search(paid,mer,cart,raw,mark,donor,a.level,a.iterations);reason=job.run()
    except engine.ClockStop:reason='exact_next_unpaid_at_clock'
    except Exception as exc:reason='source_or_scientific_failure';error=repr(exc);traceback.print_exc()
    st=job.s if job is not None else {}
    result=dict(reason=reason,error=error,input_identity=paid.identity,run=paid.run,parents=parents,wall=time.monotonic()-paid.start,
           archive_io=paid.io,unit_counts=dict(paid.now),accepted=st.get('accepted'),phase_index=st.get('index'),
           current=st.get('current'),records=st.get('records'),retained=st.get('retained'),next=paid.current,
           all_declared_finite=bool(st.get('donor_order') and len(st.get('retained',[]))==len(st['donor_order'])),
           continuous_spatial_and_phase_certificate=False)
    engine.write_json(paid.root/'terminal.json',result);print('R821_CLOSED_RING_FINAL '+engine.plain(result),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
