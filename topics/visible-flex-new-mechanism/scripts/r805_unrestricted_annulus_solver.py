"""R805 complete even-and-odd Cartesian positions on both actual annuli."""
import argparse
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np

import r802_complete_two_half_annulus_solver as inherited
import r802_actual_curvature_and_signed_ball_rows as repair
import r802_native_grid_transfer as material
import r802_original_cartesian_donor as archive
import r805_complete_angular_position as position
import r805_physical_geometry_and_coupled_corrections as geometry
import r805_signed_full_odd_second_variation as signed
import r805_whole_paired_gram_derivative as operator


previous=inherited.previous
engine=inherited.engine
PHASES=inherited.PHASES
NEW=('r805_complete_angular_position.py','r805_signed_full_odd_second_variation.py',
     'r805_exact_cartesian_column_inheritance.py','r805_whole_paired_gram_derivative.py',
     'r805_physical_geometry_and_coupled_corrections.py','r805_unrestricted_annulus_solver.py')
retained_common=inherited.retained_common


class Continuation(inherited.Continuation):
    def __init__(self,p,source,donor,level,iterations):
        is_new=not (p.root/'continuation.json').exists()
        super().__init__(p,source,donor,level,iterations)
        half=self.build.ring.length/2.
        if is_new:
            index=donor.state['index']
            order=(list(PHASES[index:])+list(PHASES[:index]) if index<len(PHASES) else list(PHASES))
            first=order[0]
            candidates=[(d,q) for ph,d,q,_ in donor.rows if ph==first]
            d,x=max(candidates,key=lambda z:z[0]) if candidates else (3,np.zeros(position.old.parent.count(3,half)))
            q=position.from_previous(np.r_[x,np.zeros(5)],d,half)
            self.s.update(phase_order=order,degree=d,q=q.tolist(),model='R805 opposite angular material',
                          parent_terminal=donor.terminal['run'],parent_next=donor.terminal['active_operation'])
            self.save()
        if self.s['model']!='R805 opposite angular material':raise ValueError('Not a genuine R805 continuation.')

    def attach(self,phase,ref,sample,extra):
        g=sample['source']
        if 'compensating_axial' not in g:
            key=[phase,self.level,self.array_id(g['ell']),self.array_id(g['sigma'])]
            g['compensating_axial']=self.p.get('r805_true_source_compensating_axial_six_jets',key,
                              lambda:position.compensating_columns(self.build,phase,sample,extra))

    def field(self,phase,degree,purpose,ref):
        spec,sample,extra=super().field(phase,degree,purpose,ref)
        self.attach(phase,ref,sample,extra)
        return spec,sample,extra

    def inherited_reading(self,phase,d,purpose,ref,b):
        return super().reading(phase,d,purpose,ref,b)

    def reading(self,phase,d,purpose,ref,q):
        half=self.build.ring.length/2.;b,a,c=position.split(q,d,half)
        if not np.any(a) and not np.any(c):
            return self.inherited_reading(phase,d,purpose,ref,b)
        spec,sample,extra=self.field(phase,d,purpose,ref);g=sample['source']
        key=[phase,d,self.level,purpose,ref,self.array_id(q)]
        kind='r805_all_original_marked_Gram_and_true_forced_rows'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        if d==5:
            n0,nt=position.sizes(3,half);p0=n0-5
            if not np.any(b[p0:-5]) and not np.any(c[nt:]):
                coarse=np.r_[b[:p0],b[-5:],a,c[:nt].ravel()]
                ck=[phase,3,self.level,purpose,ref,self.array_id(coarse)]
                if self.p.filename(kind,ck).is_file():
                    giv=self.p.get(kind,ck,None);_,old_sample,_=self.field(phase,3,purpose,ref)
                    oe,os=(old_sample['source'][k] for k in ('ell','sigma'))
                    L=giv['one_length'];parts=[]
                    for j,sg in enumerate((1,-1)):
                        old=dict(raw=giv['raw'][j*L:(j+1)*L],stats=giv['halves'][j])
                        def eval_tile(tile,i,k):
                            tile['source']['compensating_axial']=g['compensating_axial'][:,i[:,None],k[None,:]]
                            return position.evaluate(tile,spec,d,q,extra[:,i[:,None],k[None,:]],sg,False)
                        parts.append(material.overlapping_record(old,oe,os,sample,spec,d,b[:-5],eval_tile))
                    if all(x is not None for x in parts):
                        return self.p.get(kind,key,lambda:inherited.operator.measure(sample,spec,d,q,extra,tuple(parts)))
        even=b.copy();even[-2:]=0.
        paid_even=self.inherited_reading(phase,d,purpose,ref,even)
        def actual():
            v=position.odd_field(sample,d,a,c,False)
            if np.any(b[-2:]):
                v+=np.einsum('erscj,j->ersc',extra[:3,...,3:],b[-2:],optimize=True)
            return operator.states(g,paid_even,v)
        return self.p.get(kind,key,actual)

    def initial(self,phase,d,continued):
        half=self.build.ring.length/2.;p=position.old.parent.count(d,half)
        options=[('inherited_segment',position.extend(continued,d,half))]
        for name,x in self.donor.admission(phase,d,half):
            options.append(('actual_R796_'+name,position.from_previous(np.r_[x,np.zeros(5)],d,half)))
        for name,a in (('unpitched',[1.,0.,0.]),('pitch_plus',[0.,1.,1.]),('pitch_minus',[0.,1.,-1.])):
            options.append((name,position.from_previous(np.r_[np.zeros(p),a,0.,0.],d,half)))
        seen=set();measured=[]
        def take(name,x,expectation=None):
            k=self.array_id(x)['sha256']
            if k in seen:return
            seen.add(k);v=self.readings(phase,d,x)
            actual=[z['rms'] for z in v]
            if expectation is not None and np.max(abs(np.asarray(expectation['predicted_rms'])-actual))>3.e-9*max(1.,max(actual)):
                raise ArithmeticError('Three actual finite two-half physical fields do not match the full quartic.')
            w=self.seed_witness(phase,d,x,v[2]);pk=max(z['maximum'] for z in v)
            row=dict(name=name,q=self.array_id(x),readings=self.short(v),full_S=w['full_S_integral'],
                     two_U=[z['U_maximum_observed_slope'] for z in w['halves']],quadratic=expectation)
            measured.append(((max(actual),pk),x,v,row))
        for name,x in options:take(name,x)
        odd=signed.odd_indices(d,half)
        even=[m for m in measured if not np.any(m[1][odd])]
        if even:
            _,b,vals,_=min(even,key=lambda m:m[0])
            if max(z['maximum'] for z in vals)>1.e-7:
                for name,x,read in signed.finite_trials(self,phase,d,b,vals):
                    take(name,x,read)
        best=min(measured,key=lambda m:m[0])
        rec=dict(phase=phase,degree=d,selected=best[3]['name'],trials=[m[3] for m in measured])
        self.s['selection']=rec
        self.p.append('r805-all-new-symmetry-breaking-finite-material-trials.jsonl',rec)
        return best[1]

    def physical(self,phase,d,q):
        key=[phase,d,self.level,engine.array_id(q)]
        receipt=key+[self.s['hulls']]
        name='r805_full_physical_assessment_on_the_current_retained_pool'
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
        fac=geometry.fitted_operator(self,ph,d,q,key,vals,physical)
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
            dx=self.p.get('r805_all_rows_geometry_and_Gram_step',key+[rate],step)
            for j in range(s['line'],13):
                other=q+(.5**j)*dx;readings=self.readings(ph,d,other)
                try:
                    newphys=self.physical(ph,d,other)
                    trial=repair.merit(self,ph,d,other,readings,newphys)
                except ArithmeticError as exc:
                    if str(exc)!='actual reconstructed immersion lost a physical tangent':raise
                    kind='r805_failed_geometric_immersion'
                    self.p.get(kind,[ph,d,self.level,engine.array_id(other)],lambda:dict(error=str(exc)))
                    trial=dict(maximum=None,qualified=False,error=str(exc))
                accepted=(trial['maximum'] is not None and trial['maximum']<before['maximum'])
                self.p.append('r805-physical-geometry-and-three-grid-line-search.jsonl',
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
            print('R805_TWO_HALF_STAGE '+engine.plain(row),flush=True)
            return
        s.update(index=s['index']+1,warm=False,iteration=0,mode=0,line=0,current=None,repairing=False)
        self.fields.clear();self.samples.clear();self.registrations.clear();self.specs.clear();self.save()
        print('R805_TWO_HALF_STAGE '+engine.plain(row),flush=True)

    def run(self):
        s=self.s
        while s['index']<len(PHASES):
            ph=s['phase_order'][s['index']];d=s['degree'];q=np.asarray(s['q'],float)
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
            b,a,c=position.split(q,d,self.build.ring.length/2.)
            embedded=not(np.any(b[-5:]) or np.any(a) or np.any(c))
            fine=not embedded and (v[2]['maximum']>2.*v[0]['maximum'] or v[0]['maximum']<2.e-7)
            purpose,ref,base=('validation',2,v[2]) if fine else ('train',1,v[0])
            spec,sample,extra=self.field(ph,d,purpose,ref)
            k=[ph,d,self.level,purpose,ref,engine.array_id(q)]
            fac=operator.factor(self,k,sample,spec,d,q,extra,base)
            s['current']['complete_operator']=dict(rows=fac['rows'],columns=fac['columns'],refinement=ref,
                                                  source_grid=purpose,s=fac['full_spectrum'].tolist())
            self.save();accepted=False
            for mode in range(s['mode'],3):
                rate=(.0002,.004,.04)[mode]
                def step():
                    sv=fac['full_spectrum'];damp=max(1.e-14,rate*sv[0])
                    dx=-fac['scale']*(fac['full_Vt'].T@(sv*fac['projected']/(sv*sv+damp*damp)))
                    return dx*min(1.,.65/max(1.e-25,float(np.max(abs(dx)))))
                dx=self.p.get('r805_two_half_spectral_step',k+[rate],step)
                for j in range(s['line'],13):
                    other=q+(.5**j)*dx;trial=self.readings(ph,d,other)
                    before=[x['rms'] for x in v];after=[x['rms'] for x in trial]
                    accepted=bool(max(after)<max(before) and after[0]<=before[0]*(1.+1.e-5) and
                                  max(t['maximum'] for t in trial)<=1.03*peak)
                    self.p.append('r805-true-three-grid-backtracks.jsonl',dict(phase=ph,degree=d,old=k[-1],
                                  test=engine.array_id(other),rate=rate,halvings=j,accepted=accepted,actual=self.short(trial)))
                    if accepted:
                        s.update(q=other.tolist(),iteration=s['iteration']+1,accepted=s['accepted']+1,line=0,mode=0)
                        self.save();break
                    s.update(line=j+1);self.save()
                if accepted:break
                s.update(mode=mode+1,line=0);self.save()
            if not accepted:self.finish(ph,d,q,False,'all_actual_two_half_steps_exhausted')
        return 'complete_unrestricted_angular_position_schedule'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R805 is a public scientific Actions entry')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--state',default='r805-paid-state');ap.add_argument('--meridian',required=True)
    ap.add_argument('--meridian-identity',required=True);ap.add_argument('--cartesian',required=True)
    ap.add_argument('--cartesian-identity',required=True);ap.add_argument('--seconds',type=float,default=1800.)
    ap.add_argument('--iterations',type=int,default=8);ap.add_argument('--level',type=int,default=1)
    a=ap.parse_args()
    if a.seconds<=0. or min(a.iterations,a.level)<1:raise ValueError('invalid R805 allocation')
    orig=previous.original
    for cls in (orig.early.weak.ring.Line,orig.early.weak.ring.Ring,orig.early.weak.pulse.Pulse,
                orig.early.weak.physical.Profile,orig.early.weak.physical.Build,orig.InsertedMeridian,
                orig.R733Profile,orig.early.EarlyProfile,orig.early.LongMeridian,orig.early.R743Build,orig.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    source=previous.archive.Archive(a.meridian,a.meridian_identity)
    donor=archive.Donor(a.cartesian,a.cartesian_identity,source.identity)
    engine.FILES=(*engine.FILES,*orig.BASE,*orig.NEW,*previous.meridian.FILES,*previous.NEW,*inherited.NEW,*NEW)
    engine.PHASES=PHASES;engine.DEGREES=(3,5)
    engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    receipts={k:orig.hash_file(Path(base)/'completed-provider-receipt.json')
              for k,base in (('R791',a.meridian),('R796',a.cartesian))}
    paid=engine.Paid(a.state,a.seconds,dict(meridian=source.identity,cartesian=donor.identity,receipts=receipts,
                     level=a.level,iterations=a.iterations,model='full even and angular-odd material position, exact signed quadratic and both actual shells'))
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
                  checked_geometry_count=len(s.get('checked_geometry',[])),phase_order=s.get('phase_order'),original_pending=donor.terminal['active_operation'],records=s.get('records'),original_zero_phase='R750 fixed source',exact_all_time_shell=False)
    engine.write_json(paid.root/'terminal.json',terminal)
    print('R805_TWO_HALF_COMPLETE_FINAL '+engine.plain(terminal),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
