"""All three physical Gram entries on both material halves of the R750/R796 shell."""
import argparse
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np

import r796_whole_position_solver as previous
import r802_actual_curvature_and_signed_ball_rows as repair
import r802_native_grid_transfer as material
import r802_original_cartesian_donor as archive
import r802_registered_position_and_all_six as position
import r802_two_half_gram_operator as operator
import r802_whole_material_qualification as geometry


engine=previous.engine
PHASES=previous.PHASES
NEW=('r802_whole_ring_physical_seeds.py','r802_registered_position_and_all_six.py',
     'r802_two_half_gram_operator.py','r802_original_cartesian_donor.py','r802_whole_material_qualification.py',
     'r802_native_grid_transfer.py','r802_actual_curvature_and_signed_ball_rows.py','r802_complete_two_half_annulus_solver.py')


class Continuation:
    engine=engine
    original_degrees=staticmethod(material.original_degrees)
    array_id=staticmethod(engine.array_id)

    def __init__(self,p,source,donor,level,iterations):
        self.p,self.source,self.donor,self.build=p,source,donor,source.build
        self.reader=material.ReadThrough(p,donor);donor.half=self.build.ring.length/2.
        self.level,self.iterations=level,iterations
        self.statefile=p.root/'continuation.json'
        self.specs={};self.registrations={};self.samples={};self.fields={}
        n=position.parent.count(3,self.build.ring.length/2.)+position.EXTRA
        self.s=(json.loads(self.statefile.read_text()) if self.statefile.exists() else
                dict(index=0,degree=3,iteration=0,mode=0,line=0,warm=False,accepted=0,
                     q=np.zeros(n).tolist(),records=[],hulls=[],current=None,selection=None,repairing=False,checked_geometry=[]))
        self.save()

    def save(self):
        engine.write_json(self.statefile,self.s)

    def setup(self,phase,ref):
        tag=(phase,ref)
        if tag not in self.specs:
            self.specs[tag]=self.source.lift(self.reader,phase,ref)
        return self.specs[tag]

    def registration(self,phase,ref):
        tag=(phase,ref);key=[phase,self.level,ref]
        if tag not in self.registrations:
            kind='r802_literal_periodic_and_radial_position_spline'
            if self.p.filename(kind,key).exists():
                rep=self.p.get(kind,key,None)
            else:
                measured=position.table(self.build,self.p,phase,self.level,ref,engine.array_id)
                rep=self.p.get(kind,key,lambda:position.freeze_radial(measured))
            self.registrations[tag]=rep
        return self.registrations[tag]

    def field(self,phase,degree,purpose,ref):
        sk=(phase,degree,purpose);fk=(*sk,ref)
        if fk not in self.fields:
            specs=[self.setup(phase,k) for k in (1,2)]
            if sk not in self.samples:
                self.samples[sk]=material.layers(self.p,self.reader,self.build,phase,degree,self.level,
                                                purpose,specs,engine)
            sample,_=self.samples[sk];g=sample['source']
            rep=self.registration(phase,ref)
            key=[phase,ref,self.level,engine.array_id(g['ell']),engine.array_id(g['sigma'])]
            extra=self.p.get('r802_five_actual_position_columns_with_all_six_jets',key,
                             lambda:position.columns(rep,g['ell'],g['sigma'],phase))
            self.fields[fk]=(specs[ref-1],sample,extra)
        return self.fields[fk]

    def reading(self,phase,d,purpose,ref,q):
        spec,sample,extra=self.field(phase,d,purpose,ref)
        old,new=position.split(q);key=[phase,d,self.level,purpose,ref,engine.array_id(q)]
        def make():
            equal=None
            if not np.any(new):
                for od,oq in material.original_degrees(old,d,self.build.ring.length/2.):
                    oldkey=[phase,od,self.level,purpose,ref,engine.array_id(oq)]
                    record=self.donor.maybe('r796_three_Gram_and_true_forced_positions',oldkey)
                    if record is None:continue
                    if od==d:
                        _,pieces=self.samples[phase,d,purpose]
                        equal=material.base_rows(record,sample,spec,d,old,pieces)
                    else:
                        ids=[engine.array_id(self.setup(phase,z)['knots']) for z in (1,2)]
                        labels=self.donor.maybe('r796_complete_physical_material_labels',[od,self.level,purpose,ids])
                        if labels is None:raise ValueError('stored original Gram is missing its material labels')
                        equal=material.overlapping_record(record,*labels,sample,spec,d,old)
                    if equal is not None:break
            if equal is None:
                for od,oq in material.original_degrees(old,d,self.build.ring.length/2.):
                    if od==d:continue
                    eq=np.r_[oq,new];previous_key=[phase,od,self.level,purpose,ref,engine.array_id(eq)]
                    kind='r802_all_original_Gram_and_forced_position_rows_on_two_halves'
                    if not self.p.filename(kind,previous_key).is_file():continue
                    data=self.p.get(kind,previous_key,None);length=data['one_length']
                    ids=[engine.array_id(self.setup(phase,z)['knots']) for z in (1,2)]
                    key_labels=[od,self.level,purpose,ids]
                    labels=(self.reader.get('r796_complete_physical_material_labels',key_labels,None) if purpose=='train'
                            else self.p.get('r802_independent_extended_physical_labels',key_labels,None))
                    both=[]
                    for idx,side in enumerate((1,-1)):
                        if side==-1 and not np.any(new[-2:]):
                            both.append(both[0]);continue
                        frozen=dict(raw=data['raw'][idx*length:(idx+1)*length],stats=data['halves'][idx])
                        def physical(tile,i,j):
                            return position.evaluate(tile,spec,d,q,extra[:,i[:,None],j[None,:]],side,False)
                        both.append(material.overlapping_record(frozen,*labels,sample,spec,d,old,physical))
                    if all(x is not None for x in both):
                        equal=tuple(both);break
            return operator.measure(sample,spec,d,q,extra,equal)
        return self.p.get('r802_all_original_Gram_and_forced_position_rows_on_two_halves',key,make)

    def readings(self,phase,d,q):
        return [self.reading(phase,d,p,r,q) for p,r in (('train',1),('validation',1),('validation',2))]

    @staticmethod
    def short(vals):
        return [dict(metric=float(x['metric']),rms=float(x['rms']),position=float(x['position']),
                     component=x['component'].tolist(),half_Gram=[v['full_Gram_max'] for v in x['halves']])
                for x in vals]

    def seed_witness(self,phase,d,q,reading):
        _,sample,_=self.field(phase,d,'validation',2);g=sample['source']
        def independent_integrals():
            energies=[]
            for half in reading['halves']:
                T,W=half['T'],half['W']
                jets=(None,g['b'][...,None]*W+g['a'][...,None]*T,g['h'][...,None]*T)
                energies.append(position.energy_and_tilt(self.build,sample,jets))
            return dict(halves=energies,full_S_integral=sum(a['half_integral'] for a in energies))
        return self.p.get('r802_real_warm_S_energy_and_two_U_slopes',[phase,d,self.level,2,engine.array_id(q)],
                          independent_integrals)

    def initial(self,phase,d,continued):
        half=self.build.ring.length/2.;n=position.parent.count(d,half)
        nested=position.extend(continued,d,half)
        olds=self.donor.admission(phase,d,half)
        options=[('R796_'+label,np.r_[old,np.zeros(5)]) for label,old in olds]
        options.append(('continued',nested))
        # These are genuinely different curves. A global sign change only of
        # the centre translates the two half metrics into each other and does
        # not add another independent two-half merit trial.
        for label,v in (('unpitched',(1.,0.,0.,0.,0.)),
                        ('positive_pitch_and_world_z',(0.,1.,1.,0.,1.)),
                        ('negative_pitch_and_world_z',(0.,1.,-1.,0.,1.)),
                        ('positive_pitch_and_world_y',(0.,1.,1.,1.,0.))):
            options.append((label,np.r_[np.zeros(n),v]))
        if olds:
            options.append(('measured_R796_and_pitched_moving_centres',np.r_[olds[-1][1],0.,1.,1.,0.,1.]))
        seen=set();trials=[]
        for label,x in options:
            ident=engine.array_id(x);key=ident['sha256']
            if key in seen:
                continue
            seen.add(key)
            vals=self.readings(phase,d,x)
            score=(max(v['rms'] for v in vals),max(v['maximum'] for v in vals))
            witness=self.seed_witness(phase,d,x,vals[2])
            obs=dict(full_S=witness['full_S_integral'],two_U=[z['U_maximum_observed_slope'] for z in witness['halves']])
            trials.append((score,label,x,self.short(vals),obs))
        best=min(trials,key=lambda a:a[0])
        rec=dict(phase=phase,degree=d,original_input=self.donor.identity,selected=best[1],
                 trials=[dict(name=b,q=engine.array_id(x),readings=h,measured=w) for _,b,x,h,w in trials])
        self.p.append('r802-actual-candidate-cost.jsonl',rec)
        self.s['selection']=rec
        return best[2]

    def physical(self,phase,d,q):
        key=[phase,d,self.level,engine.array_id(q)]
        receipt=key+[self.s['hulls']]
        name='r802_full_physical_assessment_on_the_current_retained_pool'
        if self.p.filename(name,receipt).is_file():return self.p.get(name,receipt,None)
        result=geometry.qualify(self,phase,d,q,key)
        return self.p.get(name,receipt,lambda:result)

    def correction(self,ph,d,q,vals,physical):
        s=self.s;ident=engine.array_id(q);key=[ph,d,self.level,ident]
        before=repair.merit(self,ph,d,q,vals,physical)
        paidkey=key+[s['hulls']]
        if not any(r['key']==paidkey for r in s['checked_geometry']):
            s['checked_geometry'].append(dict(key=paidkey,physical=physical,merit=before,
                                               actual_Gram=self.short(vals)))
            self.save()
        if before['qualified']:return 'qualified'
        fac=repair.fitted_operator(self,ph,d,q,key,vals,physical)
        if fac is None:return 'no_movable_active_curvature_or_normal_ball'
        s['current']['complete_joint_operator']=dict(columns=fac['columns'],rows=fac['rows'],
                                      original_Gram_rows=fac['raw_Gram_rows'],
                                      geometry_rows=len(fac['positive_geometry_margins']),
                                      full_spectrum=fac['full_spectrum'].tolist())
        self.save()
        for mode in range(s['mode'],3):
            rate=(.0002,.004,.04)[mode]
            def step():
                z=fac['full_spectrum'];lam=max(1.e-14,rate*z[0])
                dx=-fac['scale']*(fac['full_Vt'].T@(z*fac['projected']/(z*z+lam*lam)))
                return dx*min(1.,.65/max(1.e-25,float(np.max(abs(dx)))))
            dx=self.p.get('r802_all_rows_geometry_and_Gram_step',key+[rate],step)
            for j in range(s['line'],13):
                other=q+(.5**j)*dx;readings=self.readings(ph,d,other)
                try:
                    newphys=self.physical(ph,d,other)
                    trial=repair.merit(self,ph,d,other,readings,newphys)
                except ArithmeticError as exc:
                    if str(exc)!='actual reconstructed immersion lost a physical tangent':raise
                    kind='r802_failed_geometric_immersion'
                    self.p.get(kind,[ph,d,self.level,engine.array_id(other)],lambda:dict(error=str(exc)))
                    trial=dict(maximum=None,qualified=False,error=str(exc))
                accepted=(trial['maximum'] is not None and trial['maximum']<before['maximum'])
                self.p.append('r802-physical-geometry-and-three-grid-line-search.jsonl',
                              dict(phase=ph,degree=d,base=ident,trial=engine.array_id(other),rate=rate,
                                   halvings=j,accepted=bool(accepted),old_merit=before,new_merit=trial,
                                   measured_three_grids=self.short(readings)))
                if accepted:
                    s.update(q=other.tolist(),iteration=s['iteration']+1,accepted=s['accepted']+1,
                             mode=0,line=0,repairing=True)
                    self.save();return 'accepted'
                s.update(line=j+1);self.save()
            s.update(mode=mode+1,line=0);self.save()
        return 'complete_joint_steps_exhausted'

    def finish(self,phase,d,q,fit,reason):
        s=self.s
        if not fit and d==3:
            s.update(degree=5,warm=False,q=position.extend(q,5,self.build.ring.length/2.).tolist(),
                     iteration=0,mode=0,line=0,current=None)
            self.samples.clear();self.fields.clear();self.save();return
        key=[phase,d,self.level,engine.array_id(q)]
        phys=self.physical(phase,d,q) if fit or s.get('repairing') else None
        passed=bool(fit and phys and all(r['finite_sample_gates'] for r in phys['two_real_full_physical_shells']))
        row=dict(phase=phase,degree=d,q=engine.array_id(q),q_values=q.tolist(),reason=reason,
                 actual_three_Gram_fit=fit,all_finite_physical=passed,current=s['current'],
                 actual_qualification=phys,unpaid_qualification=(phys is None),continuous_shell_and_phase=False)
        if passed:
            kept=[r for r in s['records'] if r['all_finite_physical']]
            common=retained_common([*kept,row])
            row['candidate_common_ratios']=common;passed=common['all_retained_pass']
            row['all_finite_physical']=passed
            if passed:s['hulls'].append(key)
        row['physical_status']='retained_finite' if passed else ('checked_unqualified' if phys is not None else 'unpaid_no_fit')
        s['records'].append(row)
        if fit and not passed and d==3:
            s.update(degree=5,q=position.extend(q,5,self.build.ring.length/2.).tolist(),warm=True,
                     iteration=0,mode=0,line=0,current=None)
            self.samples.clear();self.fields.clear();self.save()
            print('R802_TWO_HALF_STAGE '+engine.plain(row),flush=True)
            return
        s.update(index=s['index']+1,warm=False,iteration=0,mode=0,line=0,current=None,repairing=False)
        self.fields.clear();self.samples.clear();self.registrations.clear();self.specs.clear();self.save()
        print('R802_TWO_HALF_STAGE '+engine.plain(row),flush=True)

    def run(self):
        s=self.s
        while s['index']<len(PHASES):
            ph=PHASES[s['index']];d=s['degree'];q=np.asarray(s['q'],float)
            if not s['warm']:
                q=self.initial(ph,d,q);s.update(q=q.tolist(),warm=True);self.save()
            v=self.readings(ph,d,q)
            peak=max(t['maximum'] for t in v);fit=peak<=1.e-7
            s['current']=dict(phase=ph,degree=d,iteration=s['iteration'],q=engine.array_id(q),
                              actual_two_half_readings=self.short(v),finite_fit=fit)
            self.save()
            if d==5 and (fit or s.get('repairing')) and s['iteration']<self.iterations:
                physical=self.physical(ph,d,q)
                candidate=repair.merit(self,ph,d,q,v,physical)
                if not candidate['qualified']:
                    s['repairing']=True;self.save()
                    answer=self.correction(ph,d,q,v,physical)
                    if answer=='accepted':continue
                    if answer!='no_movable_active_curvature_or_normal_ball' or fit:
                        self.finish(ph,d,q,fit,answer);continue
                    # Only Gram is left for the current measured geometry, or
                    # the remaining gate is a different global restriction.
                    s.update(repairing=False,mode=0,line=0);self.save()
            if fit or s['iteration']>=self.iterations:
                self.finish(ph,d,q,fit,'actual_checked' if fit else 'iteration_limit');continue
            # Zero-extension retains the exact original train matrix, including
            # already paid tiles. Off that space a bad independent grid obtains
            # its own complete derivative and both halves enter every line search.
            embedded=not np.any(q[-position.EXTRA:])
            fine=not embedded and (v[2]['maximum']>2.*v[0]['maximum'] or v[0]['maximum']<2.e-7)
            purpose,ref,base=('validation',2,v[2]) if fine else ('train',1,v[0])
            spec,sample,extra=self.field(ph,d,purpose,ref)
            k=[ph,d,self.level,purpose,ref,engine.array_id(q)]
            fac=operator.factor(self.p,k,sample,spec,d,q,extra,base,engine,self.donor,embedded)
            s['current']['complete_operator']=dict(rows=fac['rows'],columns=fac['columns'],refinement=ref,
                                                  source_grid=purpose,s=fac['full_spectrum'].tolist())
            self.save();accepted=False
            for mode in range(s['mode'],3):
                rate=(.0002,.004,.04)[mode]
                def step():
                    sv=fac['full_spectrum'];damp=max(1.e-14,rate*sv[0])
                    dx=-fac['scale']*(fac['full_Vt'].T@(sv*fac['projected']/(sv*sv+damp*damp)))
                    return dx*min(1.,.65/max(1.e-25,float(np.max(abs(dx)))))
                dx=self.p.get('r802_two_half_spectral_step',k+[rate],step)
                for j in range(s['line'],13):
                    other=q+(.5**j)*dx;trial=self.readings(ph,d,other)
                    before=[x['rms'] for x in v];after=[x['rms'] for x in trial]
                    accepted=bool(max(after)<max(before) and after[0]<=before[0]*(1.+1.e-5) and
                                  max(t['maximum'] for t in trial)<=1.03*peak)
                    self.p.append('r802-true-three-grid-backtracks.jsonl',dict(phase=ph,degree=d,old=k[-1],
                                  test=engine.array_id(other),rate=rate,halvings=j,accepted=accepted,actual=self.short(trial)))
                    if accepted:
                        s.update(q=other.tolist(),iteration=s['iteration']+1,accepted=s['accepted']+1,line=0,mode=0)
                        self.save();break
                    s.update(line=j+1);self.save()
                if accepted:break
                s.update(mode=mode+1,line=0);self.save()
            if not accepted:self.finish(ph,d,q,False,'all_actual_two_half_steps_exhausted')
        return 'complete_nonzero_whole_ring_schedule'


def retained_common(rows):
    return previous.geometry.common_ratios([dict(phase=r['phase'],degree=r['degree'],q=r['q'],
                                                  physical=r['actual_qualification']) for r in rows])


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R802 is a public scientific Actions entry')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--state',default='r802-paid-state');ap.add_argument('--meridian',required=True)
    ap.add_argument('--meridian-identity',required=True);ap.add_argument('--cartesian',required=True)
    ap.add_argument('--cartesian-identity',required=True);ap.add_argument('--seconds',type=float,default=1800.)
    ap.add_argument('--iterations',type=int,default=8);ap.add_argument('--level',type=int,default=1)
    a=ap.parse_args()
    if a.seconds<=0. or min(a.iterations,a.level)<1:raise ValueError('invalid R802 allocation')
    orig=previous.original
    for cls in (orig.early.weak.ring.Line,orig.early.weak.ring.Ring,orig.early.weak.pulse.Pulse,
                orig.early.weak.physical.Profile,orig.early.weak.physical.Build,orig.InsertedMeridian,
                orig.R733Profile,orig.early.EarlyProfile,orig.early.LongMeridian,orig.early.R743Build,orig.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    source=previous.archive.Archive(a.meridian,a.meridian_identity)
    donor=archive.Donor(a.cartesian,a.cartesian_identity,source.identity)
    engine.FILES=(*engine.FILES,*orig.BASE,*orig.NEW,*previous.meridian.FILES,*previous.NEW,*NEW)
    engine.PHASES=PHASES;engine.DEGREES=(3,5)
    engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    receipts={k:orig.hash_file(Path(base)/'completed-provider-receipt.json')
              for k,base in (('R791',a.meridian),('R796',a.cartesian))}
    paid=engine.Paid(a.state,a.seconds,dict(meridian=source.identity,cartesian=donor.identity,receipts=receipts,
                     level=a.level,iterations=a.iterations,model='two physical halves, registered ring and world centre'))
    job=None;error=None
    try:
        job=Continuation(paid,source,donor,a.level,a.iterations);reason=job.run()
    except engine.ClockStop:reason='wall_clock_with_exact_next_unpaid_operation'
    except Exception as exc:
        reason='scientific_or_interface_failure';error=repr(exc);traceback.print_exc()
    s={} if job is None else job.s
    terminal=dict(reason=reason,error=error,input_identity=paid.identity,parent_cartesian=donor.identity,
                  original_meridian=source.identity,run=paid.run,wall=time.monotonic()-paid.start,archive_io=paid.io,
                  events=dict(paid.now),accepted=s.get('accepted'),phase_index=s.get('index'),
                  active_operation=paid.current,current=s.get('current'),mode=s.get('mode'),line=s.get('line'),
                  retained_common_ratios=retained_common([r for r in s.get('records',[]) if r['all_finite_physical']]),
                  checked_geometry_count=len(s.get('checked_geometry',[])),records=s.get('records'),original_zero_phase='R750 fixed source',exact_all_time_shell=False)
    engine.write_json(paid.root/'terminal.json',terminal)
    print('R802_TWO_HALF_COMPLETE_FINAL '+engine.plain(terminal),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
