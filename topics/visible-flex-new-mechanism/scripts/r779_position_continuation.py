"""R779 continuation with two true axial controls, both actual boundaries and original R775 records."""
import argparse
import json
import os
from pathlib import Path
import time
import traceback
from types import FunctionType, SimpleNamespace

import numpy as np

import r732_disk_solver as engine
import r775_two_metric_solver as old
import r775_periodic_material_controls as controls
import r779_actual_nested_grids as grids
import r779_all_nested_position_columns as operator
import r779_complete_nested_qualification as physical
import r779_monotone_axis_and_U_controls as axes
import r779_original_position_objects as lineage
import r779_same_nested_position as position


NEW=('r779_monotone_axis_and_U_controls.py','r779_same_nested_position.py','r779_actual_nested_grids.py',
     'r779_original_position_objects.py','r779_all_nested_position_columns.py',
     'r779_complete_nested_qualification.py','r779_position_continuation.py')
counts=SimpleNamespace(controls_count=lambda degree:controls.controls_count(degree)+2)


def bind(fn,**changes):
    return FunctionType(fn.__code__,{**fn.__globals__,**changes},fn.__name__,fn.__defaults__,fn.__closure__)


class Continuation(old.Continuation):
    setup=bind(old.Continuation.__init__,controls=counts)
    run=bind(old.Continuation.run,operator=operator)
    finish=bind(old.Continuation.done_or_refine,controls=counts)
    original_qualify=bind(old.Continuation.qualify,physical=physical)

    def __init__(self,paid,original,level,iterations):
        self.setup(paid,original,level,iterations)
        self.grids=grids.Grids(self)

    def done_or_refine(self,phase,degree,q,fit,reason):
        self.finish(phase,degree,q,fit,reason)
        self.grids.nodes.clear();self.grids.samples.clear()

    def fields(self,phase,degree,purpose,ref=1):
        k=[degree,self.level,purpose]
        r,s=self.p.get('r775_actual_evaluation_labels',k,lambda:controls.meshes(self.build,degree,self.level,purpose))
        return self.grids.at(phase,degree,r,s,ref)

    def measure(self,phase,degree,purpose,q):
        qo,theta=position.project(q);qid=engine.array_id(q)
        key=[phase,degree,self.level,purpose,qid]
        kind='r779_actual_three_Gram_and_sleeve_position'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        parentkey=key[:-1]+[engine.array_id(qo)]
        prior=None
        if not np.any(theta) and self.p.donor.member('r775_actual_three_Gram_and_sleeve_position',parentkey):
            prior=self.p.donor.get('r775_actual_three_Gram_and_sleeve_position',parentkey)
        node,sample=self.fields(phase,degree,purpose)
        def compute():
            try:
                if prior is not None:
                    if not prior['available']:return prior
                    inner=position.node_delta(node['refined'],degree,qo,theta)[1]
                    return {**prior,'base':dict(original=prior['base'],refined=inner),
                            'original_exact_measure':parentkey}
                jets,base=position.evaluate(node,sample,degree,q,False)
            except ValueError as exc:
                if str(exc)!='R775 real projected angular chart margin failed':raise
                return dict(available=False,reason=str(exc))
            raw,stats=position.gram(sample,jets)
            if not np.isfinite(raw).all():raise ArithmeticError('nonfinite complete nested residual')
            return dict(available=True,raw=raw,base=base,stats=stats,
                        maximum=float(max(stats['full_Gram_max'],stats['position_max']/.05)))
        return self.p.get(kind,key,compute)

    def U_readout(self,phase,degree,q,ref):
        lu=self.build.ring.LU;om=np.pi/(.998*lu)
        e=np.array([.325]);_,tags=axes.extra_material_cuts(lu)
        fs=tags[[1,2,4,5]]
        self.grids.at(phase,degree,e,fs,ref)
        key=[phase,degree,self.level,engine.array_id(q),ref]
        volume=self.p.get('r779_four_real_material_points',key,lambda:self.grids.witness(phase,degree,q,ref))
        qn,wt=old.native.weak.physical.quadrature(12*ref)
        s=2.+lu/2.+axes.D*qn/om
        node,sample=self.grids.at(phase,degree,e,s,ref)
        def measure():
            v,_=position.evaluate(node,sample,degree,q,True)
            m=old.native.dot(v[1],v[2])/sample['source']['h']
            energy=float(.5*axes.D/om*np.sum(m[0]**2*wt))
            return dict(original_sigma=s,jets=np.asarray(v),mixed=m,energy=energy,
                        opposite_sigma=s+self.build.ring.length/2,opposite_energy=energy)
        observed=self.p.get('r779_actual_central_U_mixed_integral',key,measure)
        return dict(ref=ref,right_triple=volume['right_triple'],opposite_triple=volume['opposite_triple'],
                    finite_U_mixed_energy=observed['energy'])

    def initial(self,phase,degree,q):
        no=len(q);zero=np.zeros(no)
        options=[('continued',q),('old_unshifted',zero)]
        original=self.p.donor.warm(phase,degree)
        if original is not None:options.append(('old_R775_natural',original))
        if phase:
            for t in (0.,.003,.02,.10):
                test=zero.copy();test[position.FIRST:position.FIRST+2]=(1.,t)
                options.append(('monotone_axis_and_U_'+str(t),test))
        ranked=[];seen=set();rows=[]
        for label,trial in options:
            qid=engine.array_id(trial)
            if qid['sha256'] in seen:continue
            seen.add(qid['sha256'])
            vals=self.readings(phase,degree,trial)
            row=dict(label=label,q=qid,controls=trial.tolist(),actual=self.summary(vals))
            if all(v['available'] for v in vals):
                row['actual_two_U']=[self.U_readout(phase,degree,trial,ref) for ref in (1,2)]
                rank=(max(v['stats']['rms'] for v in vals),max(v['maximum'] for v in vals))
                ranked.append((rank,label,trial))
            rows.append(row)
        if not ranked:raise ValueError('no real nested position on both original meshes')
        _,label,best=min(ranked,key=lambda x:x[0])
        self.p.append('warm-receipts.jsonl',dict(phase=phase,degree=degree,trials=rows,selected=label))
        return best

    def qualify(self,phase,degree,q,key):
        result=self.original_qualify(phase,degree,q,key)
        result['actual_pair_of_U_readouts']=[self.U_readout(phase,degree,q,ref) for ref in (1,2)]
        return result


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R779 runs only on public Actions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--parent-zip',required=True);p.add_argument('--parent-receipt',required=True)
    p.add_argument('--state',default='r779-paid-state');p.add_argument('--seconds',type=float,default=1800.)
    p.add_argument('--level',type=int,default=1);p.add_argument('--iterations',type=int,default=6)
    a=p.parse_args()
    if a.level<1 or a.iterations<1 or a.seconds<=0:raise ValueError('invalid R779 allocation')
    orig=old.Original(a.state)
    donor=lineage.Donor(a.parent_zip,a.parent_receipt,a.state,a.level)
    engine.FILES=(*engine.FILES,*old.BASE,*old.NEW,*NEW)
    engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    engine.PHASES=old.PHASES;engine.DEGREES=(3,5)
    for cls in (old.early.weak.ring.Line,old.early.weak.ring.Ring,old.early.weak.pulse.Pulse,
                old.early.weak.physical.Profile,old.early.weak.physical.Build,old.InsertedMeridian,
                old.R733Profile,old.early.EarlyProfile,old.early.LongMeridian,old.early.R743Build,old.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    class Paid(engine.Paid):
        def get(self,kind,key,compute):
            if donor.compatible(kind,key):
                before=time.monotonic();v=donor.get(kind,key);self.io+=time.monotonic()-before
                self.now['inherited_R775_'+kind]+=1;return v
            return super().get(kind,key,compute)
    paid=Paid(a.state,a.seconds,dict(level=a.level,iterations=a.iterations,
                material_receipt_sha256=old.hash_file(orig.file),R775_original=donor.spec,
                source_chart='R779 nested same-position two real axes'))
    paid.donor=donor
    job=None;error=None
    try:
        job=Continuation(paid,orig,a.level,a.iterations)
        reason=job.run()
    except engine.ClockStop:
        reason='wall_clock_with_next_unpaid_operation'
    except Exception as exc:
        reason='scientific_or_interface_failure';error=repr(exc);traceback.print_exc()
    s=job.s if job is not None else {}
    result=dict(reason=reason,error=error,run=paid.run,input_identity=paid.identity,original=donor.identity,
                wall=time.monotonic()-paid.start,phase_index=s.get('phase_index'),accepted=s.get('accepted'),
                completed_phase_records=len(s.get('records',[])),current=s.get('current'),
                next_backtrack=s.get('line'),active_operation=paid.current,paid_events=dict(paid.now),
                archive_io_seconds=paid.io,continuous_full_shell=False,completion_claim=False)
    engine.write_json(paid.root/'terminal.json',result)
    print('R779_POSITION_FINAL '+engine.plain(result),flush=True)
    donor.z.close()
    if error:raise SystemExit(1)


if __name__=='__main__':
    main()
