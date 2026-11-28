"""Public complete R775 two-field position continuation with the original two material boundaries."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import traceback

import numpy as np

import r732_disk_solver as engine
from r733_inserted_meridian import InsertedMeridian
from r733_physical_disk import R733Profile
import r743_early_material_disk as early
import r750_rigid_annulus as old
import r775_all_position_columns as operator
import r775_complete_position_qualification as physical
import r775_periodic_material_controls as controls
import r775_same_position_primitive as primitive
import r775_true_annulus_data as native


PHASES=(0.,.002,.008,.02,.08,.2,.4,.65,.85,1.)
BASE=('r733_inserted_meridian.py','r733_physical_disk.py','r740_weak_material_disk.py',
      'r740_material_rotation_space.py','r740_disk_solver.py','r742_native_tsqr.py',
      'r743_early_material_disk.py','r743_native_disk_solver.py',
      'r750_rigid_annulus.py','r750_relative_boundary.py','r750_annulus_solver.py',
      'r760_meridian_moments.py')
NEW=('r775_true_annulus_data.py','r775_periodic_material_controls.py','r775_same_position_primitive.py',
     'r775_all_position_columns.py','r775_complete_position_qualification.py','r775_two_metric_solver.py')


def hash_file(name):
    h=hashlib.sha256()
    with Path(name).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''):
            h.update(b)
    return h.hexdigest()


def plain_result(value):
    if isinstance(value,np.ndarray):
        return value.tolist()
    if isinstance(value,np.generic):
        return value.item()
    if isinstance(value,dict):
        return {str(k):plain_result(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):
        return [plain_result(v) for v in value]
    return value


class Original:
    def __init__(self, directory):
        self.root=Path(directory)/'original-material'
        self.file=self.root/'material-receipt.json'
        self.meta=json.loads(self.file.read_text())
        required=['2c6e610dcfc7f58328aa9dd3e51799df6ded740e4007caafec0ef69848a48197',
                  'cbe3599a59cc97a6b6d4238d909ab0602926cc84d4f0f5c627fa928cefbc1786']
        if ([p['identity'] for p in self.meta['sources']]!=required or
                self.meta['schema']!='R775-fixed-original-material-members-v1'):
            raise ValueError('different R750/R754 original material')
        for name,sha in self.meta['common'].items():
            if hash_file(Path(__file__).parent/name)!=sha:
                raise ValueError('original common material module changed: '+name)

    def read(self, kind, key=None):
        if key is None:
            choices=[d for d in self.meta['objects'].values() if d['semantic'][1]==kind]
            if len(choices)!=1:
                raise ValueError('ambiguous original '+kind)
            obj=choices[0]
        else:
            obj=self.meta['objects'][engine.plain([kind,key])]
        provider=self.root/obj['provider']
        if obj['member']!='paid/'+kind+'-'+engine.digest(engine.plain(obj['semantic']).encode())+'.npz':
            raise ValueError('unexpected original member path')
        path=provider/obj['member']
        if path.stat().st_size!=obj['bytes'] or hash_file(path)!=obj['sha256']:
            raise ValueError('original material member bytes differ')
        with np.load(path,allow_pickle=False) as record:
            header=json.loads(record['meta'].tobytes())
            if header['semantic']!=obj['semantic']:
                raise ValueError('original semantic key differs')
            return engine.Pack.decode(header['tree'],record)


class Continuation:
    def __init__(self,paid,original,level,iterations):
        self.p=paid;self.old=original;self.level=level;self.iterations=iterations
        self.build=original.read('source_build',[])
        if type(self.build) is not old.R750Build:
            raise ValueError('restore the actual compensated R750 build')
        source_record=dict(material_receipt=hash_file(original.file),native=self.build.seed_identity,
                           inherited_providers=original.meta['sources'])
        source_file=paid.root/'source-identity.json'
        if source_file.exists() and engine.plain(json.loads(source_file.read_text()))!=engine.plain(source_record):
            raise ValueError('changed R775 source identity')
        engine.write_json(source_file,source_record)
        self.statefile=paid.root/'continuation.json'
        if self.statefile.exists():
            self.s=json.loads(self.statefile.read_text())
        else:
            self.s=dict(phase_index=0,degree=3,iteration=0,accepted=0,line=0,warm=False,
                        q=np.zeros(controls.controls_count(3)).tolist(),records=[],hulls=[],current=None)
            self.save()
        self.samples={}
        self.nodes={}

    def save(self):
        engine.write_json(self.statefile,self.s)

    def phase_material(self,phase):
        if phase and phase not in self.build.rings:
            self.build.rings[phase]=self.old.read('phase_ring',[phase])
        if phase and phase not in self.build.pulse_cache:
            self.build.pulse_cache[phase]=self.old.read('phase_pulses',[phase])
        if self.build.target(phase).phase!=phase:
            raise ValueError('different actual original material phase')

    def fields(self,phase,degree,purpose,ref=1):
        idx=(phase,degree,purpose,ref)
        if idx in self.samples:
            return self.samples[idx]
        lev=self.level
        nr,ns=self.p.get('r775_fixed_representation_knots',[degree,lev,ref],
                         lambda:controls.meshes(self.build,degree,lev*ref,'representative'))
        r,s=self.p.get('r775_actual_evaluation_labels',[degree,lev,purpose],
                       lambda:controls.meshes(self.build,degree,lev,purpose))
        kr=lambda a:engine.array_id(np.ascontiguousarray(a))
        def native_data(r,s):
            labels=[kr(r),kr(s)]
            layer=self.p.get('r775_fixed_physical_material',labels,lambda:native.fixed_layer(self.build,r,s))
            def target_only():
                data=native.native(self.build,phase,r,s,layer)
                return dict(ref=data['ref'],angular_gap=data['angular_gap'])
            target=self.p.get('r775_actual_prescribed_reference_and_speed_gap',[phase,*labels],target_only)
            return {**{k:layer[k] for k in ('source','h','a','b','ell','sigma','perimeter',
                    'sleeve_weight','sleeve_weight_s','sleeve_weight_ss')},**target}
        rr,R=self.p.get('r775_same_radial_primitive_derivatives',[kr(nr),kr(r)],
                         lambda:primitive.radial_matrices(nr,r))
        A=self.p.get('r775_same_angular_primitive_derivatives',[kr(ns),kr(s)],
                     lambda:primitive.angular_matrices(ns,s))
        node_id=(phase,degree,ref)
        if node_id not in self.nodes:
            self.nodes[node_id]=dict(ell=rr,sigma=ns[:-1],source=native_data(rr,ns[:-1]))
        sample=dict(ell=r,sigma=s,source=native_data(r,s),R=R,A=A)
        self.samples[idx]=(self.nodes[node_id],sample)
        return self.samples[idx]

    def measure(self,phase,degree,purpose,q):
        k=[phase,degree,self.level,purpose,engine.array_id(q)]
        node,sample=self.fields(phase,degree,purpose)
        def compute():
            try:
                jets,base=primitive.evaluate(node,sample,degree,q,False)
            except ValueError as exc:
                if str(exc)!='R775 real projected angular chart margin failed':
                    raise
                return dict(available=False,reason=str(exc))
            raw,stats=primitive.gram(sample,jets)
            if not np.isfinite(raw).all():
                raise ArithmeticError('nonfinite complete R775 Gram or real positions')
            return dict(available=True,raw=raw,base=base,stats=stats,
                        maximum=float(max(stats['full_Gram_max'],stats['position_max']/.05)))
        return self.p.get('r775_actual_three_Gram_and_sleeve_position',k,compute)

    def readings(self,phase,degree,q):
        return [self.measure(phase,degree,p,q) for p in ('train','validation')]

    @staticmethod
    def summary(vals):
        return [dict(maximum=v['maximum'],rms=v['stats']['rms'],metric=v['stats']['full_Gram_max'],
                     Gram_components=v['stats']['Gram_component_maxima'].tolist(),
                     forced_position=v['stats']['position_max']) if v['available'] else
                dict(maximum=None,reason=v['reason']) for v in vals]

    def initial(self,phase,degree,q):
        n=len(q);half=self.build.ring.length/2.
        labels=controls.scalar_tags(degree,half)
        options=[('continued',q),('unshifted',np.zeros(n))]
        if phase:
            for sign in (-1.,1.):
                trial=np.zeros(n)
                for j,(r,a) in enumerate(labels):
                    if r==('ell',.185,.625) and a==('fourier',1,'cos'):
                        trial[2*j]=sign*.025*phase**.25
                    if r==('ell',.060,.480) and a==('fourier',1,'sin'):
                        trial[2*j+1]=-sign*.18*phase**.25
                options.append(('signed_periodic_buckle_'+str(sign),trial))
        evaluated=[];ids=set()
        for label,trial in options:
            qid=engine.array_id(trial)['sha256']
            if qid in ids:
                continue
            ids.add(qid)
            values=self.readings(phase,degree,trial);out=self.summary(values)
            if all(v['available'] for v in values):
                score=(max(v['stats']['rms'] for v in values),max(v['maximum'] for v in values))
                evaluated.append((score,label,trial,out))
        if not evaluated:
            raise ArithmeticError('no physical R775 starting position in the positive projection chart')
        best=min(evaluated,key=lambda z:z[0])
        self.p.append('warm-receipts.jsonl',dict(phase=phase,degree=degree,
                      trials=[dict(name=e[1],q=engine.array_id(e[2]),readings=e[3]) for e in evaluated],
                      selected=best[1]))
        return best[2]

    def qualify(self,phase,degree,q,key):
        if phase==0. and not np.any(q):
            record=self.old.read('qualification')
            hull=self.old.read('sampled_shell_hull')
            for ref in (1,2):
                self.p.get('r775_accepted_physical_hull',key+[ref],lambda:hull)
            return dict(inherited_R750_exact_source_qualification=record,original_sampled_hull=engine.array_id(hull),
                        sampled_qualification='identical full source at zero controls, original paid arrays retained',
                        continuous_material_and_time='open',README_complete=False)
        fn=lambda purpose,ref:self.fields(phase,degree,purpose,ref)
        return physical.qualify(self.p,self.build,phase,degree,q,key,fn,self.s['hulls'])

    def done_or_refine(self,phase,degree,q,fit,reason):
        s=self.s
        if not fit and degree==3:
            newq=np.zeros(controls.controls_count(5))
            newq[:len(q)]=q
            s.update(degree=5,iteration=0,line=0,warm=True,q=newq.tolist(),current=None)
            self.samples.clear();self.nodes.clear();self.save()
            return
        key=[phase,degree,self.level,engine.array_id(q)]
        phys=self.qualify(phase,degree,q,key) if fit else None
        row={**s['current'],'phase':phase,'degree':degree,'q':engine.array_id(q),'q_values':q.tolist(),
             'finite_fit':fit,'completion_reason':reason,'physical':plain_result(phys)}
        s['records'].append(row)
        if fit:
            s['hulls'].append(key)
        s.update(phase_index=s['phase_index']+1,iteration=0,line=0,warm=False,current=None)
        self.samples.clear();self.nodes.clear();self.save()
        print('R775_PHASE '+engine.plain(row),flush=True)

    def run(self):
        s=self.s
        while s['phase_index']<len(PHASES):
            phase=PHASES[s['phase_index']];degree=s['degree'];q=np.asarray(s['q'],float)
            self.phase_material(phase)
            if not s['warm']:
                q=self.initial(phase,degree,q)
                s.update(q=q.tolist(),warm=True);self.save()
            vals=self.readings(phase,degree,q)
            if not all(v['available'] for v in vals):
                raise ValueError('selected current position has left the chart')
            key=[phase,degree,self.level,engine.array_id(q)]
            fit=max(v['maximum'] for v in vals)<=1.e-7
            s['current']=dict(phase=phase,degree=degree,q=key[-1],iteration=s['iteration'],
                              finite_fit=fit,readings=self.summary(vals))
            self.save()
            if fit or s['iteration']>=self.iterations:
                self.done_or_refine(phase,degree,q,fit,'finite_fit' if fit else 'iteration_limit')
                continue
            node,sample=self.fields(phase,degree,'train')
            train=vals[0]
            factor=operator.full(self.p,key,node,sample,degree,q,train['raw'],train['base'],train['stats'])
            singular=factor['scaled']['s']
            s['current']['operator']=dict(rows=factor['rows'],columns=factor['columns'],
                                         complete_scaled_spectrum=singular.tolist(),
                                         physical_equations='two continuum scalar Gram, actual angular defect, forced positions')
            self.save()
            damp=max(1.e-14,singular[0]*1.e-4)
            f=factor['scaled']
            def paid_direction():
                return -factor['scale']*(f['Vt'].T@(singular*f['projected']/(singular**2+damp**2)))
            direction=self.p.get('r775_full_damped_direction',key+[damp],paid_direction)
            accepted=False
            for j in range(s['line'],14):
                s['line']=j;self.save()
                y=q+direction*(.5**j)
                res=self.readings(phase,degree,y)
                if all(z['available'] for z in res):
                    oldr=[z['stats']['rms'] for z in vals];newr=[z['stats']['rms'] for z in res]
                    accepted=(newr[0]<oldr[0] and newr[1]<=oldr[1]*(1.+2.e-5)
                              and max(z['maximum'] for z in res)<=1.05*max(z['maximum'] for z in vals))
                self.p.append('nonlinear-trials.jsonl',dict(phase=phase,iteration=s['iteration'],degree=degree,
                              old=key[-1],new=engine.array_id(y),halvings=j,accepted=bool(accepted),
                              measured=self.summary(res)))
                if accepted:
                    s.update(q=y.tolist(),line=0,iteration=s['iteration']+1,accepted=s['accepted']+1,current=None)
                    self.save();break
                s['line']=j+1;self.save()
            if not accepted:
                self.done_or_refine(phase,degree,q,False,'all_actual_backtracks_exhausted')
        return 'finished_original_phase_schedule'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('R775 runs only on the public research Actions runner')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state',default='r775-paid-state')
    parser.add_argument('--seconds',type=float,default=1800.)
    parser.add_argument('--level',type=int,default=1)
    parser.add_argument('--iterations',type=int,default=6)
    args=parser.parse_args()
    if args.level<1 or args.iterations<1 or args.seconds<=0:
        raise ValueError('invalid physical allocation')
    original=Original(args.state)
    engine.FILES=(*engine.FILES,*BASE,*NEW);engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    engine.PHASES=PHASES;engine.DEGREES=(3,5)
    for cls in (early.weak.ring.Line,early.weak.ring.Ring,early.weak.pulse.Pulse,early.weak.physical.Profile,
                early.weak.physical.Build,InsertedMeridian,R733Profile,early.EarlyProfile,early.LongMeridian,
                early.R743Build,old.R750Build):
        engine.TYPES[cls.__name__]=cls
    paid=engine.Paid(args.state,args.seconds,dict(level=args.level,iterations=args.iterations,
                     material_receipt_sha256=hash_file(original.file),source_chart='R775 same two-field position'))
    job=None;error=None;reason=None
    try:
        job=Continuation(paid,original,args.level,args.iterations)
        reason=job.run()
    except engine.ClockStop:
        reason='wall_clock_with_next_unpaid_operation'
    except Exception as exc:
        reason='scientific_or_interface_failure';error=repr(exc)
        traceback.print_exc()
    s=job.s if job is not None else {}
    report=dict(reason=reason,error=error,run=paid.run,input_identity=paid.identity,wall=time.monotonic()-paid.start,
                original_source_and_pulse_receipt=hash_file(original.file),phase_index=s.get('phase_index'),
                accepted=s.get('accepted'),current=s.get('current'),next_backtrack=s.get('line'),
                completed_phase_records=len(s.get('records',[])),active_operation=paid.current,
                paid_events=dict(paid.now),archive_io_seconds=paid.io,continuous_full_shell=False,
                completion_claim=False)
    engine.write_json(paid.root/'terminal.json',report)
    print('R775_POSITION_FINAL '+engine.plain(report),flush=True)
    if error:
        raise SystemExit(1)


if __name__=='__main__':
    main()
