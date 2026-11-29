"""Complete three-dimensional hard endpoint and frame on the original U meridian."""
import argparse
import json
import os
import time
import traceback

import numpy as np

import r775_two_metric_solver as donor
import r791_gauss_darboux_terminal_field as field
import r791_true_spatial_meridian as trace

engine=donor.engine
PHASES=(1.,.85,.65,.4,.2,.08,.02,.008,.002)
FILES=('r791_true_spatial_meridian.py','r791_gauss_darboux_terminal_field.py','r791_complete_meridian_continuation.py')
SPACING=(.0026,.00155,.00079,.00039)


def exact_example(ends,ell,order):
    obj=trace.ExactTrace(ends,order)
    return dict(ell=ell,jets=np.asarray([obj.jets(x) for x in ell]),dwells=obj.dwells,planar_length=obj.S,
                projected=np.array([obj.X,obj.V,obj.W]),ends=ends,planar_cuts=obj.cuts,planar_positions=obj.prefix)


def projection(data,example):
    # Frenet estimates are used exclusively to choose an initial q.
    ell,jets=example['ell'],example['jets']
    a,acc=jets[:,1],jets[:,2];cur=np.linalg.norm(acc,axis=1)
    sign=np.where(data['L0']<0.,-1.,1.)
    normal=acc*sign[:,None]/np.maximum(cur[:,None],.01)
    B=np.cross(a,normal)
    m=np.clip(-np.einsum('ij,ij->i',B,np.gradient(normal,ell,axis=0,edge_order=2)),-9.,9.)
    available=(cur>.2)&(np.roll(sign,1)==sign)&(np.roll(sign,-1)==sign)
    m=np.where(available,m,0.);lt=sign*cur
    score=np.full(len(ell),np.inf);zu=np.zeros(len(ell));ph=zu.copy()
    for z in np.linspace(-5.,5.,25):
        u=data['low']+(data['high']-data['low'])*field.expit(data['logit']+z)
        l=data['L0']*np.exp(2*u);n=data['N0']*np.exp(-2*u)
        for ang in np.linspace(-1.55,1.55,27):
            c,s=np.cos(ang),np.sin(ang)
            L=l*c*c+n*s*s;M=(n-l)*s*c
            loss=(L-lt)**2+.65*(M-m)**2+.003*z*z+.012*ang*ang
            better=loss<score
            zu[better]=z;ph[better]=ang;score=np.minimum(loss,score)
    basis=data['phi'];n=basis.shape[1]
    reg=np.vstack((basis,.35*np.eye(n)))
    q=np.column_stack([np.linalg.lstsq(reg,np.r_[v,np.zeros(n)],rcond=None)[0] for v in (zu,ph)]).ravel()
    return dict(q=q,target_L=lt,target_m=m,eligible_twist=available,z=zu,phi=ph,loss=score)


def spectrum(J,y):
    scale=1./np.maximum(np.linalg.norm(J,axis=0),1.e-7)
    U,s,Vt=np.linalg.svd(J*scale,full_matrices=True)
    ur,sr,vr=np.linalg.svd(J,full_matrices=True)
    return dict(scale=scale,s=s,Vt=Vt,U=U,projected=U.T@y,raw_s=sr,raw_Vt=vr,raw_U=ur,
                structural_nulls=J.shape[1]-len(s),J=J,y=y)


def direction(fac,relative):
    s=fac['s']; damp=max(1.e-13,relative*s[0])
    dx=-fac['scale']*(fac['Vt'][:len(s)].T@(s*fac['projected'][:len(s)]/(s*s+damp*damp)))
    return dx*min(1.,12./max(1.e-30,float(np.max(abs(dx)))))


class Continuation:
    def __init__(self,paid,original,iterations):
        self.p,self.original,self.iterations=paid,original,iterations
        self.build=original.read('source_build',[])
        if type(self.build) is not donor.old.R750Build:raise ValueError('actual R750 build required')
        self.statefile=paid.root/'continuation.json';self.rules={};self.boundaries={}
        self.s=(json.loads(self.statefile.read_text()) if self.statefile.exists() else
                dict(index=0,degree=3,q=np.zeros(2*len(field.labels(3))).tolist(),warm=False,
                     accepted=0,iteration=0,line=0,damp=0,current=None,records=[]))
        self.save()

    def save(self):engine.write_json(self.statefile,self.s)

    def ends(self,phase):
        if phase not in self.boundaries:
            if phase and phase not in self.build.rings:self.build.rings[phase]=self.original.read('phase_ring',[phase])
            if self.build.target(phase).phase!=phase:raise ValueError('different material phase')
            self.boundaries[phase]=self.p.get('original_hard_position_and_frame',[phase],
                                               lambda:trace.boundary(self.build,phase))
        return self.boundaries[phase]

    def grid(self,degree,ref):
        key=(degree,ref)
        if key not in self.rules:
            self.rules[key]=self.p.get('whole_material_Gauss_rule',[degree,SPACING[ref]],
                                        lambda:field.rule(self.build,degree,SPACING[ref]))
        return self.rules[key]

    def measure(self,phase,degree,q,ref,cols=False,whole=False):
        rule,ends=self.grid(degree,ref),self.ends(phase)
        k=[phase,degree,ref,engine.array_id(q)]
        kind='full_Darboux_variations' if cols else 'actual_meridian_frame' if whole else 'full_hard_endpoint'
        return self.p.get(kind,k,lambda:field.evaluate(rule,ends,q,columns=cols,trajectory=whole))

    def seed(self,degree):
        ends=self.ends(1.);ell=np.linspace(trace.START,trace.END,399)
        for order in (8,10):
            ex=self.p.get('literal_spatial_trace',[order,engine.array_id(ell)],lambda:exact_example(ends,ell,order))
        data=self.p.get('projection_Gauss_material',[degree,engine.array_id(ell)],
                        lambda:field.field_data(self.build,ell,degree))
        return self.p.get('bounded_Frenet_projection',[degree],lambda:projection(data,ex))['q']

    def start(self,phase,degree,old):
        fit=self.seed(degree);n=len(fit)
        if len(old)>n:raise ValueError('lost old controls')
        q=np.zeros(n);q[:len(old)]=old
        choices=[('continued',q),('original',np.zeros(n))]
        for a in (.45,.85,1.20):
            y=a*phase**.25*fit;choices.append(('spatial_'+str(a),y))
            opposite=y.copy();opposite[1::2]*=-1.
            choices.append(('spatial_reverse_'+str(a),opposite))
        rows=[];seen=set()
        for name,y in choices:
            uid=engine.array_id(y)['sha256']
            if uid in seen:continue
            seen.add(uid);vals=[self.measure(phase,degree,y,j) for j in (0,1)]
            rows.append((max(float(np.linalg.norm(v['residual'])) for v in vals),name,y))
        best=min(rows,key=lambda item:item[0])
        self.p.append('warm-starts.jsonl',dict(phase=phase,degree=degree,selected=best[1],
                      trials=[dict(name=name,q=engine.array_id(y),l2=score) for score,name,y in rows]))
        return best[2]

    def check_direction(self,phase,degree,q,ref,measured):
        saved=self.s.setdefault('verified_first_operators',{})
        if str(degree) in saved:return True
        k=[phase,degree,ref,engine.array_id(q)]
        def original_direction():
            j=np.arange(len(q));d=(-1.)**j*(1.+(j%7)/11.)
            d/=np.linalg.norm(d)
            return dict(direction=d,Jd=measured['J']@d,untouched=q,original_residual=measured['residual'])
        original=self.p.get('whole_nonzero_signed_direction_and_Jd',k,original_direction)
        d,target=original['direction'],original['Jd']
        tests=[]
        for h in (2.e-5,6.e-6):
            both=[self.measure(phase,degree,q+sign*h*d,ref)['residual'] for sign in (-1.,1.)]
            def compare():
                diff=(both[1]-both[0])/(2*h)
                error=float(np.linalg.norm(diff-target)/max(1.e-7,np.linalg.norm(target)))
                return dict(minus=both[0],plus=both[1],original_Jd=target,central_difference=diff,
                            relative_error=error,passed=bool(error<=3.e-5),step=h)
            tests.append(self.p.get('full_real_twelve_row_difference',k+[h],compare))
        receipt=dict(original_grid_ref=ref,phase=phase,q=k[-1],direction=engine.array_id(d),
                     original_Jd=target.tolist(),errors=[x['relative_error'] for x in tests],
                     step_sizes=[x['step'] for x in tests],tolerance=3.e-5)
        self.s['current']['first_full_direction_check']=receipt
        ok=all(x['passed'] for x in tests)
        if ok:saved[str(degree)]=receipt
        self.save()
        return ok

    def finish(self,phase,degree,q,fit,why,refs=None):
        s=self.s
        if not fit and degree==3:
            upgraded=field.uplift(q,3,5)
            s.update(degree=5,q=upgraded.tolist(),warm=False,iteration=0,line=0,damp=0,current=None)
            self.save();return
        readings=[self.measure(phase,degree,q,j,whole=True) for j in ((2,3) if fit else (0,1))]
        row=dict(phase=phase,degree=degree,q=engine.array_id(q),q_values=q.tolist(),finite_endpoint_fit=fit,
                 reason=why,iteration=s['iteration'],endpoint_residuals=[v['residual'].tolist() for v in readings],
                 determinant_roundoff=[v['maximum_sampled_Gauss_error'] for v in readings],
                 frame_roundoff=[v['orthogonality'] for v in readings],refined_differences=refs,
                 exact_continuum_root=False,whole_shell=False)
        s['records'].append(row);print('R791_MERIDIAN_PHASE '+engine.plain(row),flush=True)
        s.update(index=s['index']+1,degree=degree,iteration=0,warm=False,line=0,damp=0,current=None)
        self.save()

    def run(self):
        s=self.s
        while s['index']<len(PHASES):
            phase=PHASES[s['index']];degree=s['degree'];q=np.asarray(s['q'],float)
            if not s['warm']:
                q=self.start(phase,degree,q);s.update(warm=True,q=q.tolist());self.save()
            vals=[self.measure(phase,degree,q,j) for j in (0,1)]
            s['current']=dict(phase=phase,degree=degree,q=engine.array_id(q),iteration=s['iteration'],
                              train=vals[0]['residual'].tolist(),validation=vals[1]['residual'].tolist())
            self.save()
            if max(v['peak'] for v in vals)<2.e-7:
                fine=[self.measure(phase,degree,q,j) for j in (2,3)]
                dif=[float(np.max(abs(vals[1]['residual']-v['residual']))) for v in fine]
                if max(v['peak'] for v in fine)<2.e-7:
                    self.finish(phase,degree,q,True,'all_four_actual_integrations',dif);continue
            if s['iteration']>=self.iterations:
                self.finish(phase,degree,q,False,'full_iteration_limit');continue
            ref=1 if vals[0]['peak']<1.e-4 else 0
            k=[phase,degree,ref,engine.array_id(q)]
            data=self.measure(phase,degree,q,ref,cols=True)
            if not self.check_direction(phase,degree,q,ref,data):
                return 'original_full_J_and_q_retained_direction_check_unclosed'
            fac=self.p.get('complete_raw_and_scaled_spectra',k,lambda:spectrum(data['J'],data['residual']))
            accepted=False
            for mode in range(s['damp'],3):
                damp=(.0007,.009,.06)[mode]
                dx=self.p.get('bounded_full_spectral_direction',k+[damp],lambda:direction(fac,damp))
                for j in range(s['line'],12):
                    y=q+2.**(-j)*dx
                    trial=[self.measure(phase,degree,y,i) for i in (0,1)]
                    before=[float(np.linalg.norm(v['residual'])) for v in vals]
                    after=[float(np.linalg.norm(v['residual'])) for v in trial]
                    accepted=all(b<a for b,a in zip(after,before))
                    self.p.append('true-backtracks.jsonl',dict(phase=phase,degree=degree,old=k[-1],
                                  new=engine.array_id(y),damping=damp,halvings=j,
                                  before=before,after=after,accepted=accepted))
                    if accepted:
                        s.update(q=y.tolist(),iteration=s['iteration']+1,accepted=s['accepted']+1,damp=0,line=0)
                        self.save();break
                    s.update(line=j+1);self.save()
                if accepted:break
                s.update(line=0,damp=mode+1);self.save()
            if not accepted:self.finish(phase,degree,q,False,'all_two_grid_steps_exhausted')
        return 'completed_nonzero_endpoint_schedule'


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'
            or not os.environ.get('GITHUB_RUN_ID','').isdigit()):
        raise SystemExit('science requires public math-research Actions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state',default='r791-paid-state');parser.add_argument('--seconds',type=float,default=700.)
    parser.add_argument('--iterations',type=int,default=32);args=parser.parse_args()
    if args.seconds<=0 or args.iterations<1:raise ValueError('positive allocation required')
    original=donor.Original(args.state)
    engine.FILES=(*engine.FILES,*donor.BASE,*donor.NEW,*FILES);engine.PHASES=PHASES;engine.DEGREES=(3,5)
    engine.OPTIONS=dict(baseline=.0052,modes=8192,steps=12,order=48)
    for cls in (donor.early.weak.ring.Line,donor.early.weak.ring.Ring,donor.early.weak.pulse.Pulse,
                donor.early.weak.physical.Profile,donor.early.weak.physical.Build,donor.InsertedMeridian,
                donor.R733Profile,donor.early.EarlyProfile,donor.early.LongMeridian,donor.early.R743Build,
                donor.old.R750Build):
        engine.TYPES[cls.__name__]=cls
    source=donor.hash_file(original.file)
    paid=engine.Paid(args.state,args.seconds,dict(source_receipt=source,iterations=args.iterations,
                     spacing=SPACING,shape='conjugated determinant preserving U field'))
    job=None;error=None
    try:
        job=Continuation(paid,original,args.iterations);reason=job.run()
    except engine.ClockStop:
        reason='wall_budget_with_exact_next_unpaid_operation'
    except Exception as exc:
        reason='scientific_or_interface_failure';error=repr(exc);traceback.print_exc()
    s={} if job is None else job.s
    out=dict(reason=reason,error=error,run=paid.run,identity=paid.identity,source_receipt=source,
             wall=time.monotonic()-paid.start,archive_io=paid.io,events=dict(paid.now),next=paid.current,
             accepted=s.get('accepted'),index=s.get('index'),current=s.get('current'),line=s.get('line'),
             damping=s.get('damp'),records=s.get('records'),phase_zero='original unmodified R750 source',
             full_position_shell_qualification=False,exact_continuum_root=False)
    engine.write_json(paid.root/'terminal.json',out);print('R791_DARBOUX_FINAL '+engine.plain(out),flush=True)
    if error:raise SystemExit(1)


if __name__=='__main__':main()
