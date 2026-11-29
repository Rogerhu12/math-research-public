"""Complete two-annulus Cartesian continuation starting from a published true Darboux trajectory."""
import argparse
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np

import r775_two_metric_solver as original
import r791_complete_meridian_continuation as meridian
import r796_complete_cartesian_position as position
import r796_complete_sparse_position_operator as operator
import r796_completed_meridian_material as archive
import r796_true_material_and_full_shell as geometry


engine=original.engine
PHASES=meridian.PHASES
NEW=('r796_darboux_position_lift.py','r796_complete_cartesian_position.py','r796_completed_meridian_material.py',
     'r796_complete_sparse_position_operator.py','r796_true_material_and_full_shell.py','r796_whole_position_solver.py')


class Continuation:
    def __init__(self,p,source,level,iterations):
        self.p,self.source,self.build,self.level,self.iterations=p,source,source.build,level,iterations
        self.statefile=p.root/'continuation.json';self.cache={};self.specs={}
        n=position.count(3,self.build.ring.length/2)
        self.s=(json.loads(self.statefile.read_text()) if self.statefile.exists() else
                dict(index=0,degree=3,iteration=0,accepted=0,mode=0,line=0,warm=False,
                     branch=0,q=np.zeros(n).tolist(),current=None,records=[],hulls=[]))
        self.save()

    def save(self):engine.write_json(self.statefile,self.s)

    def spec(self,phase,ref):
        idx=(phase,ref)
        if idx not in self.specs:self.specs[idx]=self.source.lift(self.p,phase,ref)
        return self.specs[idx]

    def field(self,phase,degree,purpose,ref=1):
        idx=(phase,degree,purpose)
        specs=[self.spec(phase,i) for i in (1,2)]
        if idx not in self.cache:
            labels=[engine.array_id(x['knots']) for x in specs]
            e,s=self.p.get('r796_complete_physical_material_labels',[degree,self.level,purpose,labels],
                           lambda:geometry.grid(self.build,degree,self.level,purpose,specs))
            key=[engine.array_id(e),engine.array_id(s)]
            native=original.native
            layer=self.p.get('r796_fixed_source_complete_orthogonal_metric',key,lambda:native.fixed_layer(self.build,e,s))
            def target():
                target=native.native(self.build,phase,e,s,layer)
                return target['ref']
            refjet=self.p.get('r796_actual_two_hard_component_reference',[phase,*key],target)
            data={k:layer[k] for k in ('ell','sigma','perimeter','h','a','b','sleeve_weight',
                                       'sleeve_weight_s','sleeve_weight_ss','source')}
            data['ref']=refjet
            self.cache[idx]=dict(source=data)
        return specs[ref-1],self.cache[idx]

    def measure(self,phase,degree,purpose,ref,q):
        spec,sample=self.field(phase,degree,purpose,ref)
        k=[phase,degree,self.level,purpose,ref,engine.array_id(q)]
        def compute():
            j=position.evaluate(sample,spec,degree,q,False)
            raw,stats=position.old.gram(sample,j)
            if not np.isfinite(raw).all():raise ArithmeticError('nonfinite full Gram')
            return dict(raw=raw,stats=stats,maximum=max(stats['full_Gram_max'],stats['position_max']/.05))
        return self.p.get('r796_three_Gram_and_true_forced_positions',k,compute)

    def readings(self,phase,degree,q):
        return [self.measure(phase,degree,p,r,q) for p,r in (('train',1),('validation',1),('validation',2))]

    @staticmethod
    def short(vals):
        return [dict(metric=float(v['stats']['full_Gram_max']),rms=float(v['stats']['rms']),
                     component=v['stats']['Gram_component_maxima'].tolist(),position=float(v['stats']['position_max']))
                for v in vals]

    def initial(self,phase,degree,old,branch):
        n=position.count(degree,self.build.ring.length/2)
        if len(old)>n:raise ValueError('unexpected loss of real Cartesian controls')
        q=np.zeros(n);q[:len(old)]=old
        options=[('continued',q)]
        for a in ((0.,0.,0.),(1.,1.,1.),(.70,.70,.45),(.40,.55,.22),(.20,.20,.12),(1.05,.75,.15)):
            trial=np.zeros(n);trial[:3]=a;options.append(('Darboux_'+str(a),trial))
        values=[];seen=set()
        for label,y in options:
            uid=engine.array_id(y)['sha256']
            if uid in seen:continue
            seen.add(uid);r=self.readings(phase,degree,y)
            score=(max(v['stats']['rms'] for v in r),max(v['maximum'] for v in r))
            values.append((score,label,y,self.short(r)))
        ordered=sorted(values,key=lambda r:r[0])
        if branch:
            ordered=[r for r in ordered if r[1].startswith('Darboux_') and np.linalg.norm(r[2][:3])>.8] or ordered
        chosen=ordered[0]
        self.p.append('actual-seed-cost.jsonl',dict(phase=phase,degree=degree,branch=branch,selected=chosen[1],
                      trials=[dict(label=r[1],q=engine.array_id(r[2]),readings=r[3]) for r in values]))
        return chosen[2]

    def finish(self,phase,degree,q,fit,why):
        s=self.s
        if not fit and degree==3:
            n=position.count(5,self.build.ring.length/2)
            s.update(degree=5,q=np.r_[q,np.zeros(n-len(q))].tolist(),warm=False,iteration=0,mode=0,line=0,current=None)
            self.cache.clear();self.save();return
        key=[phase,degree,self.level,engine.array_id(q)]
        phys=geometry.qualify(self,phase,degree,q,key) if fit else None
        passed=bool(phys and all(t['finite_sample_gates'] for t in phys['two_real_full_physical_shells']))
        row=dict(phase=phase,degree=degree,q=engine.array_id(q),q_values=q.tolist(),reason=why,
                 finite_Gram_fit=fit,all_finite_physical=passed,physical=phys,
                 branch=s['branch'],current=s['current'],continuous_shell_and_time=False)
        retained=[r for r in s['records'] if r['all_finite_physical']]
        if passed:
            common=geometry.common_ratios([*retained,row])
            row['candidate_common_ratios']=common
            passed=common['all_retained_pass'];row['all_finite_physical']=passed
            if passed:
                s['hulls'].append(key);s['retained_common_ratios']=common
        row['physical_status']='retained_finite' if passed else ('checked_unqualified' if phys is not None else 'unpaid_no_fit')
        s['records'].append(row)
        if fit and not passed and degree==3:
            # Keep this entire measured failed shell and start the first wide
            # observation at the identical position with every new coefficient zero.
            n=position.count(5,self.build.ring.length/2)
            s.update(degree=5,q=np.r_[q,np.zeros(n-len(q))].tolist(),warm=True,
                     iteration=0,mode=0,line=0,current=None)
            self.cache.clear();self.save()
            print('R796_POSITION_PHASE '+engine.plain(row),flush=True)
            return
        if not passed and s['branch']==0 and phase==1.:
            s.update(branch=1,warm=False,mode=0,line=0,iteration=0,current=None)
        else:
            s.update(index=s['index']+1,branch=0,warm=False,mode=0,line=0,iteration=0,current=None)
        self.cache.clear();self.specs.clear();self.save()
        print('R796_POSITION_PHASE '+engine.plain(row),flush=True)

    def run(self):
        s=self.s
        while s['index']<len(PHASES):
            phase=PHASES[s['index']];d=s['degree'];q=np.asarray(s['q'],float)
            if not s['warm']:
                q=self.initial(phase,d,q,s['branch']);s.update(q=q.tolist(),warm=True);self.save()
            vals=self.readings(phase,d,q)
            fit=max(z['maximum'] for z in vals)<=1.e-7
            s['current']=dict(phase=phase,degree=d,q=engine.array_id(q),iteration=s['iteration'],
                              three_true_readings=self.short(vals),finite_Gram_fit=fit)
            self.save()
            if fit or s['iteration']>=self.iterations:
                self.finish(phase,d,q,fit,'true_fit' if fit else 'iteration_limit');continue
            # If a coarse fit conceals a fine actual defect, take the full derivative of that finer physical representative.
            use_fine=vals[2]['maximum']>2.*vals[0]['maximum'] or vals[0]['maximum']<2.e-7
            purpose,ref,base=('validation',2,vals[2]) if use_fine else ('train',1,vals[0])
            spec,sample=self.field(phase,d,purpose,ref)
            k=[phase,d,self.level,purpose,ref,engine.array_id(q)]
            fac=operator.factor(self.p,k,sample,spec,d,q,base['raw'],base['stats'])
            s['current']['complete_operator']=dict(rows=fac['rows'],columns=fac['columns'],
                        source_purpose=purpose,source_refinement=ref,s=fac['full_spectrum'].tolist())
            self.save();accepted=False
            for mode in range(s['mode'],3):
                rate=(.0002,.004,.04)[mode]
                def make():
                    v=fac['full_spectrum'];damp=max(1.e-14,rate*v[0])
                    dx=-fac['scale']*(fac['full_Vt'].T@(v*fac['projected']/(v*v+damp*damp)))
                    return dx*min(1.,.65/max(1.e-25,float(np.max(abs(dx)))))
                dx=self.p.get('r796_actual_full_spectral_step',k+[rate],make)
                for j in range(s['line'],13):
                    other=q+(.5**j)*dx
                    trial=self.readings(phase,d,other)
                    before=[v['stats']['rms'] for v in vals];after=[v['stats']['rms'] for v in trial]
                    accepted=(max(after)<max(before) and after[0]<=before[0]*(1.+1.e-5) and
                              max(v['maximum'] for v in trial)<=1.03*max(v['maximum'] for v in vals))
                    self.p.append('actual-three-grid-backtracks.jsonl',dict(phase=phase,degree=d,old=k[-1],
                                  new=engine.array_id(other),rate=rate,halvings=j,accepted=bool(accepted),
                                  actual=self.short(trial)))
                    if accepted:
                        s.update(q=other.tolist(),iteration=s['iteration']+1,accepted=s['accepted']+1,line=0,mode=0)
                        self.save();break
                    s.update(line=j+1);self.save()
                if accepted:break
                s.update(mode=mode+1,line=0);self.save()
            if not accepted:self.finish(phase,d,q,False,'all_three_grid_steps_exhausted')
        return 'complete_nonzero_physical_schedule'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):raise SystemExit('R796 requires public science Actions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state',default='r796-paid-state');parser.add_argument('--parent',required=True)
    parser.add_argument('--parent-identity',required=True);parser.add_argument('--seconds',type=float,default=1800.)
    parser.add_argument('--iterations',type=int,default=8);parser.add_argument('--level',type=int,default=1)
    args=parser.parse_args()
    if args.seconds<=0 or args.iterations<1 or args.level<1:raise ValueError('positive R796 allocation required')
    for cls in (original.early.weak.ring.Line,original.early.weak.ring.Ring,original.early.weak.pulse.Pulse,
                original.early.weak.physical.Profile,original.early.weak.physical.Build,original.InsertedMeridian,
                original.R733Profile,original.early.EarlyProfile,original.early.LongMeridian,original.early.R743Build,
                original.old.R750Build):engine.TYPES[cls.__name__]=cls
    parent=archive.Archive(args.parent,args.parent_identity)
    engine.FILES=(*engine.FILES,*original.BASE,*original.NEW,*meridian.FILES,*NEW)
    engine.PHASES=PHASES;engine.DEGREES=(3,5)
    engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    directory=Path(args.parent)
    receipt={k:original.hash_file(directory/(k+'.json')) for k in ('input-identity','continuation','terminal')}
    receipt['provider_receipt']=original.hash_file(directory/'completed-provider-receipt.json')
    paid=engine.Paid(args.state,args.seconds,dict(parent=parent.identity,parent_receipt=receipt,level=args.level,
                                                  iterations=args.iterations,model='three direct Cartesian materials'))
    job=None;error=None
    try:
        job=Continuation(paid,parent,args.level,args.iterations);reason=job.run()
    except engine.ClockStop:
        reason='wall_clock_with_next_unpaid_operation'
    except Exception as exc:
        reason='scientific_or_interface_failure';error=repr(exc);traceback.print_exc()
    s={} if job is None else job.s
    terminal=dict(reason=reason,error=error,input_identity=paid.identity,original_parent_identity=parent.identity,
                  run=paid.run,wall=time.monotonic()-paid.start,archive_io=paid.io,events=dict(paid.now),
                  accepted=s.get('accepted'),phase_index=s.get('index'),active_operation=paid.current,
                  current=s.get('current'),mode=s.get('mode'),line=s.get('line'),records=s.get('records'),
                  retained_common_ratios=geometry.common_ratios([r for r in s.get('records',[]) if r['all_finite_physical']]),
                  exact_all_time_shell=False,original_zero_phase='R750 exact held source')
    engine.write_json(paid.root/'terminal.json',terminal)
    print('R796_WHOLE_POSITION_FINAL '+engine.plain(terminal),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
