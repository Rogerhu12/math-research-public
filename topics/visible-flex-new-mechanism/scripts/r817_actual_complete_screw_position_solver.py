"""R817: full screw and native shape controls with four physical grids and both closed-shell refinements."""
import argparse
import json
import os
import time
import traceback
from pathlib import Path

import numpy as np
import r802_actual_curvature_and_signed_ball_rows as repair
import r802_native_grid_transfer as material_tools
import r805_complete_angular_position as angular
import r811_actual_complete_marked_annulus_solver as marked
import r811_completed_native_object_and_nested_payment as older
import r811_eight_marked_length_roots as charts
import r811_finite_amplitudes_on_the_three_original_material_grids as warm
import r811_registered_ring_state_and_all_controls as registered
import r817_all_screw_and_underlying_material_columns as operator
import r817_complete_material_shape_and_active_inequalities as geometry
import r817_completed_marked_source_and_exact_native_payment as payment
import r817_real_material_screw_observer as actual


engine=marked.engine;prev=marked.predecessor
NEW=('r817_world_screw_and_all_position_jets.py','r817_complete_screw_gram_quartics.py',
     'r817_real_material_screw_observer.py','r817_all_screw_and_underlying_material_columns.py',
     'r817_complete_material_shape_and_active_inequalities.py','r817_completed_marked_source_and_exact_native_payment.py',
     'r817_actual_complete_screw_position_solver.py')


class Search:
    array_id=staticmethod(engine.array_id)
    operator_grid=marked.Search.operator_grid

    def __init__(self,p,meridian,cartesian,angular_parent,marked_parent,level,iterations,radius):
        self.p=p;self.build=meridian.build;self.half=self.build.ring.length/2.
        self.level=level;self.iterations=iterations;self.radius=radius
        self.original_angular=angular_parent;self.original_marked=marked_parent
        raw=prev.Continuation.__new__(prev.Continuation)
        raw.level,raw.iterations,raw.p,raw.source,raw.donor,raw.build=level,iterations,p,meridian,cartesian,self.build
        raw.specs={};raw.registrations={};raw.samples={};raw.fields={}
        raw.reader=material_tools.ReadThrough(p,cartesian);cartesian.half=self.half;raw.s=dict(hulls=[])
        host=marked.Search.__new__(marked.Search)
        host.p,host.build,host.level,host.iterations,host.parent=p,self.build,level,iterations,angular_parent
        host.half,host.raw,host.rings,host.s=self.half,raw,registered.Rings(raw),dict(hulls=[],records=[])
        self.material=actual.Material(host);self.raw=raw
        own=p.root/'continuation.json'
        if own.is_file():
            self.s=json.loads(own.read_bytes())
            if self.s['model']!='R817 literal full screw':raise ValueError('Different R817 continuation.')
            return
        parent=marked_parent if marked_parent is not None else angular_parent
        saved=parent.state;idx=saved['index'];order=saved['phase_order'][idx:]+saved['phase_order'][:idx]
        d,q=self.frontier(order[0]) if order else (3,np.zeros(angular.count(3,self.half)+6))
        self.s=dict(model='R817 literal full screw',phase_order=order,index=0,degree=d,q=q.tolist(),
                    warm=False,iteration=0,mode=0,line=0,accepted=0,records=[],hulls=[],checked=[],
                    current=None,repairing=False,unchanged_subspace_fallbacks=[])
        self.save()

    def save(self):engine.write_json(self.p.root/'continuation.json',self.s)

    def frontier(self,ph):
        for parent in (self.original_marked,self.original_angular):
            if parent is None:continue
            matches=[(d,x) for s,d,x,_ in parent.rows if s==ph]
            if matches:
                d,x=max(enumerate(matches),key=lambda z:(z[1][0],z[0]))[1]
                return d,np.r_[x,np.zeros(6)]
        return 3,np.zeros(angular.count(3,self.half)+6)

    def readings(self,ph,d,q):
        return [self.material.reading(ph,d,p,r,q) for p,r in warm.GRIDS]

    def initial(self,ph,d,q):
        n=angular.count(d,self.half);options=[('continued',q)]
        for donor in (self.original_marked,self.original_angular):
            if donor is None:continue
            options.extend((name,payment.extend(np.r_[x,np.zeros(6)],d,self.half))
                           for h,nd,x,name in donor.rows if h==ph and nd<=d)
        options.append(('original_zero',np.zeros(n+6)))
        done=set();trials=[];best=None;real=None
        for name,state in options:
            base,screw,haschart=self.material.parts(d,state)
            raw_used=False
            if haschart and base[-1]==0.:
                # If this extra amplitude has no derivative, the same position
                # still has the entire unrestricted R805 + six-screw space.
                active=[self.material.host.rings.table(ph,d,ref,base[:-1])['regular'] for ref in (1,2)]
                if not all(active):base=base[:-1];haschart=False;raw_used=True
            ident=(self.array_id(base)['sha256'],self.array_id(screw)['sha256'])
            if ident in done:continue
            done.add(ident)
            seed=np.r_[base,screw]
            try:
                vals=self.readings(ph,d,seed)
                rank=(max(z['rms'] for z in vals),max(z['maximum'] for z in vals))
                trials.append(dict(name=name,q=self.array_id(seed),native_quartic_unpaid=True,rank=rank,
                                   same_raw_space_when_original_extra_branch_unavailable=raw_used))
                if best is None or rank<best[0]:best=(rank,seed)
                if rank[1]<=1.e-7:
                    phys=geometry.assess(self,ph,d,seed)
                    if repair.merit(self,ph,d,seed,vals,phys)['qualified']:real=seed;break
                measured=self.material.finite_trials(ph,d,base,self.radius)
            except charts.BranchUnavailable as exc:
                trials.append(dict(name=name,q=self.array_id(seed),regular=False,error=str(exc)));continue
            for z in measured:
                candidate=z['q'];rank=(float(np.sqrt(np.max(z['rms_squared']))),z['maximum'])
                trials.append(dict(name=name,q=self.array_id(candidate),rank=rank,actual_four_quartic_error=z['comparison_error']))
                if best is None or rank<best[0]:best=(rank,candidate)
                if rank[1]<=1.e-7:
                    vals=self.readings(ph,d,candidate);phys=geometry.assess(self,ph,d,candidate)
                    if repair.merit(self,ph,d,candidate,vals,phys)['qualified']:real=candidate;break
            if real is not None:break
        if real is None:
            if best is None:raise ValueError('Missing original raw zero-control screw trial.')
            real=best[1]
        self.s['selection']=dict(phase=ph,degree=d,choices=trials,selected=self.array_id(real))
        self.save();return real

    def finish(self,ph,d,q,vals,reason,physical):
        s=self.s;fit=max(v['maximum'] for v in vals)<=1.e-7
        row=dict(phase=ph,degree=d,q=self.array_id(q),q_values=q.tolist(),reason=reason,
                 actual_three_Gram_fit=bool(fit),all_finite_physical=False,actual_qualification=physical,
                 unpaid_qualification=physical is None,measured=self.raw.short(vals),material_grids=warm.GRIDS,
                 continuous_space_and_time=False)
        if fit and physical is not None:
            prior=[r for r in s['records'] if r['all_finite_physical']]
            common=prev.retained_common([*prior,row]);row['common_ratios']=common
            row['all_finite_physical']=all(v['finite_sample_gates'] for v in physical['two_real_full_physical_shells']) and common['all_retained_pass']
        row['physical_status']='retained_finite' if row['all_finite_physical'] else ('checked_unqualified' if physical else 'unpaid_no_fit')
        if row['all_finite_physical']:
            s['hulls'].append(dict(kind='r817_physical_hull_each_phase',key=[ph,d,self.level,self.array_id(q)]))
        s['records'].append(row)
        if d==3 and not row['all_finite_physical']:
            s.update(degree=5,q=payment.extend(q,5,self.half).tolist())
        else:
            s['index']+=1
            if s['index']<len(s['phase_order']):
                h=s['phase_order'][s['index']]
                if any(v[0]==h for donor in (self.original_marked,self.original_angular) if donor for v in donor.rows):
                    nd,x=self.frontier(h);s.update(degree=nd,q=x.tolist())
        s.update(warm=False,iteration=0,mode=0,line=0,current=None,repairing=False)
        self.raw.samples.clear();self.raw.fields.clear();self.raw.specs.clear()
        self.raw.registrations.clear();self.material.host.rings.tables.clear();self.save()
        print('R817_COMPLETE_PHASE '+engine.plain(row),flush=True)

    def run(self):
        s=self.s
        while s['index']<len(s['phase_order']):
            ph=s['phase_order'][s['index']];d=s['degree'];q=np.asarray(s['q'],float)
            if not s['warm']:
                q=self.initial(ph,d,q);s.update(warm=True,q=q.tolist());self.save()
            vals=self.readings(ph,d,q);pk=max(v['maximum'] for v in vals);fit=pk<=1.e-7
            p,x,haschart=self.material.parts(d,q)
            s['current']=dict(phase=ph,degree=d,iteration=s['iteration'],q=self.array_id(q),screw=x.tolist(),
                              chart='marked' if haschart else 'raw',actual_four_Gram=self.raw.short(vals),fit=fit)
            self.save();physical=None;geo=False
            if fit or s['repairing']:
                physical=geometry.assess(self,ph,d,q);before=repair.merit(self,ph,d,q,vals,physical)
                key=[ph,d,self.array_id(q),s['hulls']]
                if not any(v['key']==key for v in s['checked']):s['checked'].append(dict(key=key,physical=physical,merit=before))
                self.save()
                if before['qualified'] or d==3:
                    self.finish(ph,d,q,vals,'physical_checked',physical);continue
                geo=True;s['repairing']=True;self.save()
            if s['iteration']>=self.iterations:
                self.finish(ph,d,q,vals,'actual_iteration_limit',physical);continue
            purpose,ref,base=self.operator_grid(vals)
            try:fac=geometry.joint(self,ph,d,q,vals,physical) if geo else operator.factor(self,ph,d,purpose,ref,q,base)
            except charts.BranchUnavailable as exc:fac=dict(available=False,failure=str(exc))
            if not fac['available']:
                if haschart and p[-1]==0.:
                    reduced=np.r_[p[:-1],x]
                    s['unchanged_subspace_fallbacks'].append(dict(q=self.array_id(q),reduced=self.array_id(reduced),
                                                               unavailable=fac.get('failure','signed_direction_check')))
                    s.update(q=reduced.tolist(),warm=True,mode=0,line=0);self.save();continue
                self.finish(ph,d,q,vals,'full_operator_or_geometry_direction_unavailable',physical);continue
            k=[ph,d,self.level,self.array_id(q),purpose,ref,geo]
            s['current']['full_operator']=dict(rows=fac['rows'],columns=fac['columns'],grid=[purpose,ref],
                                               full_spectrum=fac['full_spectrum'].tolist(),geometry=geo)
            self.save();accepted=False
            for mode in range(s['mode'],3):
                rate=(.0002,.004,.04)[mode]
                def solve():
                    eig=fac['full_spectrum'];lam=max(1.e-14,rate*eig[0])
                    dx=-fac['scale']*(fac['full_Vt'].T@(eig*fac['projected']/(eig*eig+lam*lam)))
                    return dx*min(1.,.65/max(1.e-25,float(abs(dx).max())))
                dx=self.p.get('r817_true_spectral_direction_all_chosen_position_columns',k+[rate],solve)
                for j in range(s['line'],13):
                    y=q+(.5**j)*dx;sk=k+[rate,j,self.array_id(y)]
                    def trial():
                        try:
                            vv=self.readings(ph,d,y);new=[v['rms'] for v in vv];old=[v['rms'] for v in vals]
                            if geo:
                                obs=geometry.assess(self,ph,d,y);merit=repair.merit(self,ph,d,y,vv,obs)
                                ok=merit['maximum']<before['maximum']
                            else:
                                merit=None;peak=max(v['maximum'] for v in vv)
                                ok=(max(new)<max(old) and all(new[i]<=old[i]*(1.+1.e-5) for i in (0,3)) and peak<=1.03*pk)
                            return dict(accepted=bool(ok),actual_q=y,merit=merit,actual_four=self.raw.short(vv))
                        except charts.BranchUnavailable as exc:return dict(accepted=False,actual_q=y,error=str(exc))
                        except ArithmeticError as exc:
                            if str(exc) not in ('Singular actual active material immersion.',
                                                'actual reconstructed immersion lost a physical tangent'):raise
                            return dict(accepted=False,actual_q=y,error=str(exc))
                    obs=self.p.get('r817_full_four_grid_physical_trial',sk,trial)
                    if obs['accepted']:
                        s.update(q=y.tolist(),accepted=s['accepted']+1,iteration=s['iteration']+1,line=0,mode=0)
                        self.save();accepted=True;break
                    s['line']=j+1;self.save()
                if accepted:break
                s.update(line=0,mode=mode+1);self.save()
            if not accepted:self.finish(ph,d,q,vals,'complete_finite_trust_steps_exhausted',physical)
        return 'all_declared_full_screw_phases_visited'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):raise SystemExit('R817 runs only on the actual public scientific allocation.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state',default='r817-paid-state')
    for k in ('meridian','cartesian','angular'):
        parser.add_argument('--'+k,required=True);parser.add_argument('--'+k+'-identity',required=True)
    parser.add_argument('--marked');parser.add_argument('--marked-identity')
    parser.add_argument('--seconds',type=float,default=1800.);parser.add_argument('--iterations',type=int,default=8)
    parser.add_argument('--level',type=int,default=1);parser.add_argument('--screw-search-radius',type=float,default=.35)
    a=parser.parse_args()
    if min(a.level,a.iterations)<1 or a.seconds<=0 or a.screw_search_radius<=0 or bool(a.marked)!=bool(a.marked_identity):
        raise ValueError('Different R817 allocation or incomplete input.')
    prev2=prev.previous;orig=prev2.original
    for cls in (orig.early.weak.ring.Line,orig.early.weak.ring.Ring,orig.early.weak.pulse.Pulse,
                orig.early.weak.physical.Profile,orig.early.weak.physical.Build,orig.InsertedMeridian,orig.R733Profile,
                orig.early.EarlyProfile,orig.early.LongMeridian,orig.early.R743Build,orig.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    source=prev2.archive.Archive(a.meridian,a.meridian_identity)
    c=prev.archive.Donor(a.cartesian,a.cartesian_identity,source.identity)
    u=older.Original(a.angular,a.angular_identity,c.identity,source.identity,a.level)
    m=payment.Marked(a.marked,a.marked_identity,u,a.level) if a.marked else None
    engine.FILES=(*engine.FILES,*orig.BASE,*orig.NEW,*prev2.meridian.FILES,*prev2.NEW,
                  *prev.inherited.NEW,*prev.NEW,*marked.NEW,*NEW)
    engine.PHASES=prev.PHASES;engine.DEGREES=(3,5);engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    parents=dict(meridian=a.meridian,cartesian=a.cartesian,angular=a.angular)
    if m:parents['marked']=a.marked
    receipts={key:orig.hash_file(Path(v)/'completed-provider-receipt.json') for key,v in parents.items()}
    p=payment.Paid(a.state,a.seconds,dict(meridian=source.identity,cartesian=c.identity,angular=u.identity,
            marked=m.identity if m else None,receipts=receipts,level=a.level,iterations=a.iterations,radius=a.screw_search_radius,
            model='R817 literal rings and complete 6D screw quartics'),original=u,marked=m)
    previous=dict(angular=u.opening,marked=m.opening if m else None)
    engine.write_json(p.root/'parents-natural-cost-and-exact-unfinished-operations.json',previous)
    job=None;error=None
    try:
        job=Search(p,source,c,u,m,a.level,a.iterations,a.screw_search_radius);reason=job.run()
    except engine.ClockStop:reason='wall_clock_exact_next_unpaid'
    except Exception as exc:reason='scientific_or_interface_failure';error=repr(exc);traceback.print_exc()
    st={} if job is None else job.s
    out=dict(reason=reason,error=error,input_identity=p.identity,run=p.run,parents=previous,wall=time.monotonic()-p.start,
        archive_io=p.io,allocation_receipts=dict(p.now),accepted=st.get('accepted'),phase_index=st.get('index'),
        records=st.get('records'),current=st.get('current'),active_operation=p.current,mode=st.get('mode'),line=st.get('line'),
        retained_common=prev.retained_common([z for z in st.get('records',[]) if z['all_finite_physical']]),
        continuous_whole_shell_and_time=False)
    engine.write_json(p.root/'terminal.json',out);print('R817_SCREW_FINAL '+engine.plain(out),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
