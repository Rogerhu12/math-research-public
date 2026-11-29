"""R811. Recoverable public full-ring position solver on the actual R743/R750 fixed material."""
import argparse
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np

import r802_actual_curvature_and_signed_ball_rows as repair
import r802_native_grid_transfer as material
import r805_complete_angular_position as position
import r805_unrestricted_annulus_solver as predecessor
import r811_completed_native_object_and_nested_payment as payment
import r811_eight_marked_length_roots as roots
import r811_finite_amplitudes_on_the_three_original_material_grids as warmup
import r811_registered_ring_state_and_all_controls as model
import r811_three_gram_rows_and_nested_full_operator as op
import r811_whole_material_curvature_and_both_ball_signs as world


engine=predecessor.engine
NEW=('r811_eight_marked_length_roots.py','r811_shifted_true_angular_displacements.py',
     'r811_literal_periodic_displacement.py','r811_full_original_material_ring_operands.py',
     'r811_registered_ring_state_and_all_controls.py','r811_three_gram_rows_and_nested_full_operator.py',
     'r811_whole_material_curvature_and_both_ball_signs.py','r811_completed_native_object_and_nested_payment.py',
     'r811_finite_amplitudes_on_the_three_original_material_grids.py','r811_actual_complete_marked_annulus_solver.py')


class Search:
    array_id=staticmethod(engine.array_id)
    def __init__(self,p,source,old796,old805,level,iterations):
        self.p,self.build,self.level,self.iterations=p,source.build,level,iterations
        self.parent=old805;self.half=self.build.ring.length/2.
        # This is a read-through host of the actual immutable R805 operators,
        # not an R805 solve. Its continuation, costs and next step stay separate.
        raw=predecessor.Continuation.__new__(predecessor.Continuation)
        raw.level,raw.iterations,raw.p,raw.source,raw.donor,raw.build=level,iterations,p,source,old796,self.build
        raw.specs={};raw.registrations={};raw.samples={};raw.fields={}
        raw.reader=material.ReadThrough(p,old796);old796.half=self.half
        raw.s=dict(hulls=[]);self.raw=raw;self.rings=model.Rings(raw)
        path=p.root/'continuation.json'
        if path.exists():
            self.s=json.loads(path.read_bytes())
            if self.s['model']!='R811 complete marked rings':raise ValueError('Different R811 continuation.')
            return
        oldidx=old805.state['index'];oldorder=list(old805.state['phase_order'])
        order=oldorder[oldidx:]+oldorder[:oldidx]
        # A previous three-grid pass is retained verbatim in the parent. The
        # fourth observation on its second literal surface is new arithmetic.
        inherited=[dict(phase=r['phase'],degree=r['degree'],q=r['q'])
                   for r in old805.state['records'] if r['all_finite_physical']]
        ph=order[0] if order else None
        opts=[(d,q) for h,d,q,_ in old805.rows if h==ph]
        d,x=max(opts,key=lambda z:z[0]) if opts else (3,np.zeros(position.count(3,self.half)))
        self.s=dict(model='R811 complete marked rings',phase_order=order,index=0,degree=d,
                    q=np.r_[x,0.].tolist(),warm=False,stage_mode='initial',iteration=0,mode=0,line=0,
                    records=[],hulls=[],original_finite_passes=inherited,accepted=0,current=None,repairing=False,verified_geometry=[],
                    original_exact_next=old805.terminal.get('active_operation'))
        self.save()

    def save(self):engine.write_json(self.p.root/'continuation.json',self.s)

    def readings(self,ph,d,q):
        return [op.reading(self,ph,d,p,r,q) for p,r in warmup.GRIDS]

    def operator_grid(self,values):
        peaks=[v['maximum'] for v in values]
        worst=int(np.argmax(peaks))
        index=worst if peaks[worst]>2.*peaks[0] or peaks[0]<2.e-7 else 0
        purpose,ref=warmup.GRIDS[index]
        return purpose,ref,values[index]

    def initial(self,ph,d,continued):
        n=position.count(d,self.half)
        options=[]
        if continued is not None:
            x=position.extend(continued[:-1],d,self.half);options.append(('continued',x,float(continued[-1])))
        options.extend((kind,x,0.) for kind,_,x in self.parent.seeds(ph,d,self.half))
        options.append(('original_zero_controls',np.zeros(n),0.))
        seen=set();attempts=[];best=None;fallback=None;qualified=None
        for kind,x,t in options:
            ident=self.array_id(x);h=(ident['sha256'],t)
            if h in seen:continue
            seen.add(h);key=[ph,d,self.level,ident,t]
            zero=np.r_[x,0.]
            vals=self.readings(ph,d,zero)
            raw_rank=(max(v['rms'] for v in vals),max(v['maximum'] for v in vals))
            actual=dict(q=self.array_id(zero),four_readings=self.raw.short(vals),rank=raw_rank)
            if fallback is None or raw_rank<fallback[0]:fallback=(raw_rank,zero,kind)
            if raw_rank[1]<=1.e-7:
                physical=world.assess(self,ph,d,zero)
                merit=repair.merit(self,ph,d,zero,vals,physical)
                actual.update(qualification=physical,merit=merit)
                if merit['qualified'] and (qualified is None or raw_rank<qualified[0]):
                    qualified=(raw_rank,zero,kind)
                if merit['qualified']:
                    attempts.append(dict(name=kind,q=ident,unaltered_material=actual,
                                         eligible_without_an_angular_chart=True))
                    break
            def try_chart():
                try:
                    trials=warmup.seeds(self,ph,d,x,t)
                    return dict(regular=True,true_finite_choices=trials)
                except roots.BranchUnavailable as exc:
                    return dict(regular=False,unavailable=str(exc),original_raw_q=ident)
            receipt=self.p.get('r811_warm_actual_four_grid_displacements',key,try_chart)
            attempts.append(dict(name=kind,q=ident,unaltered_material=actual,receipt=receipt))
            if not receipt['regular']:continue
            for trial in receipt['true_finite_choices']:
                rank=(max(trial['rms']),max(trial['peaks']))
                if best is None or rank<best[0]:best=(rank,np.r_[x,trial['tau']],kind)
        selected=qualified or best or fallback
        if selected is None:raise ValueError('Missing original zero-control material seed.')
        self.s['selection']=dict(phase=ph,degree=d,all_real_inputs=attempts,
                                 selected=selected[2],qualified_original=qualified is not None,
                                 all_new_charts_unavailable=best is None)
        self.save()
        return selected[1]

    def finish(self,ph,d,q,vals,reason,physical=None):
        s=self.s;fit=bool(vals and max(v['maximum'] for v in vals)<=1.e-7)
        row=dict(phase=ph,degree=d,q=self.array_id(q),q_values=q.tolist(),reason=reason,
                 actual_three_Gram_fit=fit,all_finite_physical=False,
                 actual_qualification=physical,unpaid_qualification=physical is None,
                 measured=None if vals is None else predecessor.inherited.Continuation.short(vals),
                 literal_surfaces_and_grids=warmup.GRIDS,continuous_space_and_time=False)
        if fit and physical:
            good=all(z['finite_sample_gates'] for z in physical['two_real_full_physical_shells'])
            if good:
                previous=[z for z in s['records'] if z['all_finite_physical']]
                common=predecessor.retained_common([*previous,row]);row['common_ratios']=common
                row['all_finite_physical']=bool(common['all_retained_pass'])
        row['physical_status']=('retained_finite' if row['all_finite_physical'] else
                                'checked_unqualified' if physical is not None else 'unpaid_no_fit')
        if row['all_finite_physical']:
            sk=[ph,d,self.level,self.array_id(q)]
            s['hulls'].append(dict(kind='r811_physical_hull_each_phase',key=sk))
        s['records'].append(row)
        if d==3 and not row['all_finite_physical']:
            x=np.r_[position.extend(q[:-1],5,self.half),q[-1]]
            s.update(degree=5,q=x.tolist(),warm=False,iteration=0,mode=0,line=0,
                     current=None,repairing=False,stage_mode='initial')
        else:
            s.update(index=s['index']+1,warm=False,iteration=0,mode=0,line=0,
                     current=None,repairing=False,stage_mode='initial')
            if s['index']<len(s['phase_order']):
                nxt=s['phase_order'][s['index']]
                stored=[(nd,x) for h,nd,x,_ in self.parent.rows if h==nxt]
                if stored:
                    nd,x=max(stored,key=lambda z:z[0]);s.update(degree=nd,q=np.r_[x,0.].tolist())
                # If there is no paid parent q at the next phase, carry the
                # actual preceding accepted state, not an invented source.
        self.raw.samples.clear();self.raw.fields.clear();self.raw.specs.clear()
        self.raw.registrations.clear();self.rings.tables.clear();self.save()
        print('R811_COMPLETE_PHASE '+engine.plain(row),flush=True)

    def run(self):
        s=self.s
        while s['index']<len(s['phase_order']):
            ph=s['phase_order'][s['index']];d=s['degree'];q=np.asarray(s['q'],float)
            if not s['warm']:
                y=self.initial(ph,d,q)
                q=y;s.update(warm=True,q=q.tolist(),stage_mode='Gram');self.save()
            vals=self.readings(ph,d,q);peaks=[v['maximum'] for v in vals];pk=max(peaks);fit=pk<=1.e-7
            physical=None;before=None;geo=False
            s['current']=dict(phase=ph,degree=d,iteration=s['iteration'],q=self.array_id(q),tau=float(q[-1]),
                              readings=self.raw.short(vals),finite_Gram_fit=fit)
            self.save()
            if fit or s['repairing']:
                physical=world.assess(self,ph,d,q);before=repair.merit(self,ph,d,q,vals,physical)
                known=any(z['phase']==ph and z['degree']==d and z['q']==self.array_id(q)
                          for z in s['verified_geometry'])
                if not known:s['verified_geometry'].append(dict(phase=ph,degree=d,q=self.array_id(q),merit=before))
                self.save()
                if before['qualified'] or d==3:
                    self.finish(ph,d,q,vals,'physical_checked',physical);continue
                geo=True;s['repairing']=True;s['stage_mode']='active_geometry';self.save()
            if s['selection']['all_new_charts_unavailable']:
                self.finish(ph,d,q,vals,'unchanged_original_measured_no_new_regular_chart',physical);continue
            if s['iteration']>=self.iterations:
                self.finish(ph,d,q,vals,'original_iteration_limit',physical);continue
            purpose,ref,base=self.operator_grid(vals)
            if geo:
                try:fac=world.joint(self,ph,d,q,vals,physical)
                except roots.BranchUnavailable as exc:fac=dict(available=False,failure=str(exc))
            else:fac=op.factor(self,ph,d,purpose,ref,q,base)
            if not fac['available']:
                self.finish(ph,d,q,vals,'complete_operator_or_active_direction_unavailable',physical);continue
            s['current']['operator']=dict(rows=fac['rows'],columns=fac['columns'],source_grid=purpose,
                                          refinement=ref,active_geometry=geo,spectrum=fac['full_spectrum'].tolist())
            self.save();accepted=False
            k=[ph,d,self.level,self.array_id(q),purpose,ref,geo]
            for mode in range(s['mode'],3):
                rate=(.0002,.004,.04)[mode]
                def solve():
                    z=fac['full_spectrum'];lam=max(1.e-14,rate*z[0])
                    dx=-fac['scale']*(fac['full_Vt'].T@(z*fac['projected']/(z*z+lam*lam)))
                    return dx*min(1.,.65/max(1.e-25,float(abs(dx).max())))
                dx=self.p.get('r811_true_spectral_step_all_native_controls',k+[rate],solve)
                for j in range(s['line'],13):
                    x=q+(.5**j)*dx;sk=k+[rate,j,self.array_id(x)]
                    def trial():
                        try:
                            vv=self.readings(ph,d,x);new=[v['rms'] for v in vv]
                            old=[v['rms'] for v in vals];maximum=max(v['maximum'] for v in vv)
                            if geo:
                                f=world.assess(self,ph,d,x);m=repair.merit(self,ph,d,x,vv,f)
                                success=m['maximum']<before['maximum']
                            else:
                                m=None;success=(max(new)<max(old) and all(new[i]<=old[i]*(1.+1.e-5) for i in (0,3)) and maximum<=1.03*pk)
                            return dict(regular=True,accepted=bool(success),actual_q=x,merit=m,
                                        four_actual_grids=self.raw.short(vv),tau=float(x[-1]))
                        except roots.BranchUnavailable as exc:
                            return dict(regular=False,accepted=False,unavailable=str(exc),actual_q=x)
                        except ArithmeticError as exc:
                            if str(exc) not in ('Singular actual active material immersion.',
                                                'actual reconstructed immersion lost a physical tangent'):raise
                            return dict(regular=False,accepted=False,unavailable=str(exc),actual_q=x)
                    result=self.p.get('r811_actual_four_grid_solved_material_line_search',sk,trial)
                    if result['accepted']:
                        s.update(q=x.tolist(),accepted=s['accepted']+1,iteration=s['iteration']+1,mode=0,line=0)
                        self.save();accepted=True;break
                    s.update(line=j+1);self.save()
                if accepted:break
                s.update(mode=mode+1,line=0);self.save()
            if not accepted:self.finish(ph,d,q,vals,'all_new_actual_full_steps_exhausted',physical)
        return 'all_declared_nonzero_positions_visited'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):raise SystemExit('R811 is a public scientific Actions entry.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--state',default='r811-paid-state')
    for src in ('meridian','cartesian','angular'):
        p.add_argument('--'+src,required=True);p.add_argument('--'+src+'-identity',required=True)
    p.add_argument('--seconds',type=float,default=1800.);p.add_argument('--iterations',type=int,default=8)
    p.add_argument('--level',type=int,default=1);a=p.parse_args()
    if min(a.level,a.iterations)<1 or a.seconds<=0.:raise ValueError('Invalid R811 allocation.')
    prev=predecessor.previous;orig=prev.original
    for cls in (orig.early.weak.ring.Line,orig.early.weak.ring.Ring,orig.early.weak.pulse.Pulse,
                orig.early.weak.physical.Profile,orig.early.weak.physical.Build,orig.InsertedMeridian,orig.R733Profile,
                orig.early.EarlyProfile,orig.early.LongMeridian,orig.early.R743Build,orig.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    source=prev.archive.Archive(a.meridian,a.meridian_identity)
    old796=predecessor.archive.Donor(a.cartesian,a.cartesian_identity,source.identity)
    old805=payment.Original(a.angular,a.angular_identity,old796.identity,source.identity,a.level)
    engine.FILES=(*engine.FILES,*orig.BASE,*orig.NEW,*prev.meridian.FILES,*prev.NEW,
                  *predecessor.inherited.NEW,*predecessor.NEW,*NEW)
    engine.PHASES=predecessor.PHASES;engine.DEGREES=(3,5)
    engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    roots_paths=dict(R791=a.meridian,R796=a.cartesian,R805=a.angular)
    receipts={key:orig.hash_file(Path(v)/'completed-provider-receipt.json') for key,v in roots_paths.items()}
    fee=payment.Paid(a.state,a.seconds,dict(meridian=source.identity,cartesian=old796.identity,angular=old805.identity,
                        receipts=receipts,level=a.level,iterations=a.iterations,model='R811 marked exact-angular family and literal full Gram'),
                        original=old805)
    engine.write_json(fee.root/'parent-natural-cost-and-unfinished-original.json',old805.opening)
    job=None;error=None
    try:
        job=Search(fee,source,old796,old805,a.level,a.iterations);reason=job.run()
    except engine.ClockStop:reason='wall_clock_exact_next_unpaid'
    except Exception as exc:reason='scientific_or_interface_failure';error=repr(exc);traceback.print_exc()
    st={} if job is None else job.s
    terminal=dict(reason=reason,error=error,input_identity=fee.identity,run=fee.run,native_parent=old805.opening,
                  wall=time.monotonic()-fee.start,archive_io=fee.io,events=dict(fee.now),accepted=st.get('accepted'),
                  phase_index=st.get('index'),phase_order=st.get('phase_order'),active_operation=fee.current,
                  records=st.get('records'),current=st.get('current'),mode=st.get('mode'),line=st.get('line'),
                  retained_common=predecessor.retained_common([r for r in st.get('records',[]) if r['all_finite_physical']]),
                  exact_whole_shell_and_all_time=False)
    engine.write_json(fee.root/'terminal.json',terminal)
    print('R811_ACTUAL_FULL_MARKED_FINAL '+engine.plain(terminal),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
