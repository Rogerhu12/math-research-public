"""Choose and refine one physical metric on the complete two-cap R930 family."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Pause,aid,put,raw,sha
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT,labels as spatial_labels
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import ID as CAP_ID
from r930_two_monotone_maps_and_exact_circle_action import labels as material_labels
from r930_registered_cartesian_surface_and_full_orbit import World
from r930_coupled_potential_generator_and_true_metric_residual import Observations
from r930_complete_physical_shape_and_periodic_action_operator import FAIL,shifted,operator,proposal,check
from r930_receive_complete_r925_and_exclusive_operands import Ledger
from r930_original_paid_world_comparison_at_registered_labels import compare
from r930_complete_marked_whole_sphere_and_contacts import snapshot
from r930_certify_full_time_material_family_and_corrected_shape import run as certificate
from fractions import Fraction as Q


def descriptor(W):
    return dict(space=IDENT,stationary_cap=CAP_ID,labels=list(map(list,W.labels)),q=W.q.tolist(),
                degrees=list(W.action.degrees),action=W.action_q.tolist())


def build(book,z):
    if z['space']!=IDENT or z['stationary_cap']!=CAP_ID:raise ValueError('physical template changed')
    return World(book,z['labels'],z['q'],z['degrees'],z['action'])


def transferred(book,st,level):
    prev=st['candidate'];orig=dict(zip(map(tuple,prev['labels']),prev['q'],strict=True))
    names=list(dict.fromkeys([*orig,*spatial_labels(*level['modes'])]))
    old={k:v for k,v in zip(material_labels(*prev['degrees']),prev['action'],strict=True)}
    deg=level['action_degree']
    if deg[0]!=prev['degrees'][0] or not set(old)<=set(material_labels(*deg)):
        raise ValueError('angular enlargement must preserve the existing normalized radial rule')
    return World(book,names,[orig.get(k,0.) for k in names],deg,[old.get(k,0.) for k in material_labels(*deg)])


def peek(rows):
    def peak(k):return float(np.max(abs(rows[k])))
    return dict(eta=rows['eta'],hessian=peak('hessian'),alignment=peak('generator_one_form'),
            action_lie=peak('actual_lie'),geometry=rows['peak_shape_debit'],hard_two_jet=peak('hard_six'),
            rms=float(np.linalg.norm(rows['rows'])),shell=rows['physical_summaries'])


def scores(sets,W,F,phases):
    key=[W.tag(),None if F is None else F.tag(),[o.id for o in sets],list(phases)]
    def measure():
        base=[peek(o.read(W,F,phases)) for o in sets]
        d=sets[1].common_potential(W,sets[0])
        base[1]['same_work_hessian']=float(np.max(abs(d['hessian'])))
        base[1]['same_work_alignment']=float(np.max(abs(d['one_form'])))
        base[1]['same_label_potential_gradient_and_hessian_difference']=float(np.max(abs(d['independent_psi_gap'])))
        return base
    return W.book.unit('R930_both_full_physical_grids_and_shared_work_potential_summary',key,measure)


def metric_gate(pair,tol):
    return all(z['eta']<=tol and z['geometry']<=1e-10 and z['hard_two_jet']<=1e-8 and
               all(s['chi']==2 and s['curvature']<=1. and
                   min(v['squared_clearance'] for v in s['ordered'])>=-1e-13 and
                   s['held_lower']>.30*s['diameter_upper'] for s in z['shell'])
               for z in pair)


def better(new,old):
    # Decreases in the surrogate cannot substitute for the new whole-shell readings.
    return all(n['rms']+1e-12<o['rms'] and n['eta']<=o['eta']+1e-12 and
               n['geometry']<=max(1e-10,o['geometry']) for n,o in zip(new,old,strict=True))


def hessian_seed(O,W,radius,cfg):
    key=[O.id,W.tag()[:3],radius,cfg]
    def work():
        pc=O.fit(W);cols=[]
        for label in W.labels:cols.append(O.fit(W,label)['delta_hessian'].ravel())
        A=np.stack(cols,axis=1);U,s,V=np.linalg.svd(A,full_matrices=False)
        if not np.isfinite(s).all() or s[0]<=0.:raise ArithmeticError('potential shape model unavailable')
        rng=np.random.default_rng(cfg['seeds'][0])
        d=rng.normal(size=len(W.q));d/=np.linalg.norm(d)
        w=np.r_[d,np.zeros(len(W.action_q))];errors=[]
        for h in cfg['independent_steps']:
            a=O.fit(shifted(W,w,h))['signed_hessian'];b=O.fit(shifted(W,w,-h))['signed_hessian']
            fd=(a-b).ravel()/(2*h)
            errors.append(float(np.linalg.norm(fd-A@d)/max(1.,np.linalg.norm(fd))))
        ridge=max(1.e-10,.025*s[0])
        step=-V.T@((s/(s*s+ridge*ridge))*(U.T@pc['signed_hessian'].ravel()))
        step*=min(1.,radius/max(1.e-18,np.linalg.norm(step)))
        return dict(columns=A,spectrum=s,step=step,signed_errors=errors,
                    verified=min(errors)<=cfg['verification_tolerance'])
    return O.book.unit('R930_complete_analytic_Killing_shape_predictor_with_signed_rebuild',key,work)


def export_world(book,root,W,O,phases):
    folder=root/'meshes';folder.mkdir(exist_ok=True)
    result=[]
    for i,beta in enumerate(phases):
        k=[W.tag(),O.id,float(beta)]
        def make():
            cur=snapshot(W,O.x,O.p,beta,O.order)
            v=np.ascontiguousarray(cur['complete_six'][:,0,:],dtype='<f8')
            f=np.asarray(cur['triangles'],dtype='<i4')
            face=np.zeros(len(f),dtype=[('n','u1'),('idx','<i4',(3,))])
            face['n']=3;face['idx']=f
            head=(f'ply\nformat binary_little_endian 1.0\nelement vertex {len(v)}\n'
                  'property double x\nproperty double y\nproperty double z\n'
                  f'element face {len(face)}\nproperty list uchar int vertex_indices\nend_header\n')
            payload=head.encode('ascii')+v.tobytes()+face.tobytes()
            return dict(payload=np.frombuffer(payload,dtype='u1'),digest=sha(payload),vertices=len(v),
                        triangles=len(face),chi=cur['chi'])
        a=book.unit('R930_complete_two_grip_mesh_double_precision_export',k,make)
        p=folder/(a['digest']+'.ply')
        if not p.exists():p.write_bytes(a['payload'].tobytes())
        result.append(dict(path=str(p.relative_to(root)),sha256=a['digest'],beta=float(beta),
                       vertices=a['vertices'],triangles=a['triangles'],chi=a['chi']))
    return result


def alternate_centers(book,W,F,O,P,level,cfg,st,append,save):
    before=scores(O,W,F,P);old=W
    zero=World(book,W.labels,np.zeros_like(W.q),W.action.degrees,np.zeros_like(W.action_q))
    pair=scores(O,zero,F,P)
    append('warm',dict(method='canonical_unmodified_R925_q_zero',world=descriptor(zero),score=pair))
    append('warm',dict(method='center_after_first_full_operator_and_available_true_trials',world=descriptor(old),score=before))
    if better(pair,before):W=zero;before=pair
    for name in ('full_positive_action','true_spatial_Killing_predictor'):
        try:
            if name=='full_positive_action':
                delta=O[0].align(W)['step'];n=np.linalg.norm(delta)
                dd=np.r_[np.zeros(len(W.q)),delta*min(1.,level['action_trust']/max(n,1.e-18))]
            else:
                a=hessian_seed(O[0],W,level['shape_trust'],cfg['model'])
                if not a['verified']:
                    append('warm',dict(method=name,signed_errors=a['signed_errors'],admitted=False));continue
                dd=np.r_[a['step'],np.zeros(len(W.action_q))]
            trial=shifted(W,dd,1.);pair=scores(O,trial,F,P)
            keep=better(pair,before)
            append('warm',dict(method=name,world=descriptor(trial),score=pair,accepted=keep))
            if keep:W=trial;before=pair
        except FAIL as e:append('warm',dict(method=name,error=str(e)))
    st.update(warm_done=True,candidate=descriptor(W));save()
    return W


def solve(book,root,cfg,previous,st):
    cp=root/'checkpoint.json'
    def save():put(cp,st)
    def append(name,obj):
        if obj not in st[name]:st[name].append(obj)
        save()
    if st.get('ancestor_comparison') is None:
        W=build(book,st['candidate'])
        st['ancestor_comparison']=compare(book,W,previous);save()
    for lev in range(st['level'],len(cfg['levels'])):
        level=cfg['levels'][lev]
        if level.get('requires_frozen') and not st['frozen']:
            append('levels',dict(level=lev,status='finer fixed target awaits an actual eligible source'))
            st.update(level=lev+1,it=0);save();continue
        if st.get('active_level')!=lev:
            W=transferred(book,st,level)
            st.update(active_level=lev,candidate=descriptor(W),it=0);save()
        W=build(book,st['candidate'])
        F=build(book,st['frozen']['world']) if st['frozen'] else None
        if F and st['frozen']['target_angles']!=level['target_angles']:
            raise ValueError('fixed full target changed across levels')
        O=[Observations(book,level,independent) for independent in (False,True)]
        P=list(np.linspace(0.,2*np.pi,level['phase_count']))
        if np.pi not in P:raise ValueError('the antipodal complete phase is required')
        for it in range(st['it'],level['iterations']+1):
            before=scores(O,W,F,P);st['current_score']=before;save()
            if F is None and metric_gate(before,cfg['freeze_gate']):
                F=W
                st['frozen']=dict(world=descriptor(W),target_angles=level['target_angles'],
                    rule='2*pi*j/N, weights 1/N, all real y',id=sha(raw([descriptor(W),level['target_angles']])))
                save()
            if F is not None and metric_gate(before,level['metric_goal']):break
            if it==level['iterations']:break
            models=[operator(o,W,F,P,cfg['model']) for o in O]
            checks=[[check(o,W,F,P,m,seed,cfg['model']) for seed in cfg['model']['seeds']]
                    for o,m in zip(O,models,strict=True)]
            append('operators',dict(level=lev,it=it,space=descriptor(W),checks=checks,
                spectra=[m['spectrum'].tolist() for m in models],shape=list(models[0]['columns']['rows'].shape)))
            if not all(v['all_groups_passed'] and v['shape_hessian_passed'] for vv in checks for v in vv):
                append('stops',dict(level=lev,it=it,reason='complete independent direction check failed'))
                if lev==0 and not st.get('warm_done') and F is None:
                    new=alternate_centers(book,W,F,O,P,level,cfg,st,append,save)
                    if new.tag()!=W.tag():
                        W=new;st.update(it=it+1);save();continue
                break
            accepted=False
            for method in cfg['proposals']:
                step=proposal(O[0],W,F,P,models[0],method,level['shape_trust'])
                for t in cfg['fractions']:
                    trial=shifted(W,step,t)
                    try:pair=scores(O,trial,F,P);ok=better(pair,before)
                    except FAIL as e:pair=dict(error=str(e));ok=False
                    record=dict(level=lev,it=it,method=method,step=t,world=descriptor(trial),scores=pair,accepted=ok)
                    append('trials',record)
                    if ok:
                        W=trial;st.update(it=it+1,candidate=descriptor(W))
                        append('accepted',record);accepted=True;break
                if accepted:break
            if lev==0 and not st.get('warm_done') and F is None:
                new=alternate_centers(book,W,F,O,P,level,cfg,st,append,save)
                if new.tag()!=W.tag():
                    W=new;accepted=True;st.update(it=it+1);save()
            if not accepted:
                append('stops',dict(level=lev,it=it,reason='all tested signed physical proposals exhausted'));break
        before=scores(O,W,F,P);st['current_score']=before;save()
        st['mesh']=export_world(book,root,W,O[1],P);save()
        certificates=st.setdefault('interval_results',{})
        state=certificates.setdefault(str(lev),{})
        certificate(book,O[1],W,F,descriptor(W),descriptor(F) if F else None,
                    Q(str(level['metric_goal'])),level['target_angles'],cfg['interval'],state,save,
                    metric_gate(before,level['metric_goal']))
        append('levels',dict(level=lev,space=W.tag(),score=before,frozen=st['frozen'] is not None))
        st.update(level=lev+1,it=0);save()
    st['finite_schedule_complete']=True;save()


def main():
    a=argparse.ArgumentParser();a.add_argument('--request-path',type=Path,required=True)
    a.add_argument('--config',type=Path,required=True);args=a.parse_args()
    req=json.loads(args.request_path.read_bytes());cfg=json.loads(args.config.read_bytes())
    if sha(args.config.read_bytes())!=req['source_sha256'][str(args.config)]:raise ValueError('changed R930 configuration')
    root=Path('r930-complete-state');prev=json.loads((root/'originals/r925-final.json').read_bytes())
    receipt=json.loads((root/'originals/r925-receipt.json').read_bytes())
    if prev['identity']!=receipt['pins']['identity'] or receipt['pins']!=req['scope']['r925_complete']:
        raise ValueError('different actual complete R925 parent')
    ident=sha(raw([IDENT,CAP_ID,cfg,req['source_sha256'],receipt['pins']]))
    book=Ledger(root,ident,cfg['seconds'],receipt);cp=root/'checkpoint.json';begin=monotonic_ns();error=None
    if not cp.exists():
        old=prev['current'];degrees=cfg['levels'][0]['action_degree']
        W=World(book,old['labels'],old['q'],degrees,np.zeros(len(material_labels(*degrees))))
        put(cp,dict(identity=ident,level=0,it=0,candidate=descriptor(W),frozen=None,levels=[],stops=[],
                     warm=[],operators=[],accepted=[],trials=[],finite_schedule_complete=False))
    st=json.loads(cp.read_bytes())
    if st['identity']!=ident:raise ValueError('mismatched complete R930 state')
    try:solve(book,root,cfg,prev['current'],st)
    except Pause:pass
    except FAIL as e:error=type(e).__name__+': '+str(e)
    finally:
        st=json.loads(cp.read_bytes());book.close()
        out=dict(identity=ident,parent=receipt['pins'],current=st,exact_next_operand=book.next,
                 new_units=book.new,reread_units=book.old,original_reads=book.borrowed,
                 exclusive_scientific_ns=book.ns,unfinished_exclusive_ns=book.partial_ns,
                 archive_io_ns=book.io,wall_ns=monotonic_ns()-begin,checked_error=error,
                 whole_continuous_tolerance_certificates=[dict(level=k,tolerance=cfg['levels'][int(k)]['metric_goal'],
                     input=v['input']) for k,v in st.get('interval_results',{}).items()
                     if v.get('whole_continuous_tolerance_certified')],
                 exact_common_metric_established=False)
        put(root/'final.json',out)
        compact=dict(out);compact['current']={k:v for k,v in st.items() if k not in ('operators','warm','trials','accepted')}
        compact['accepted_count']=len(st['accepted'])
        compact['current']['interval_results']={k:{a:b for a,b in v.items() if a not in ('certified','unresolved')}
            | {'unresolved_boxes':len(v.get('unresolved',[])),'verified_boxes':len(v.get('certified',[]))}
            for k,v in st.get('interval_results',{}).items()}
        print('R930_FINAL '+raw(compact).decode(),flush=True)
    if error:raise RuntimeError(error)

if __name__=='__main__':main()
