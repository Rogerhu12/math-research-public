"""Choose the shape and metric jointly, then refine a fixed complete metric when both whole-world gates qualify."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.optimize import linprog
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import Velocity
from r885_complete_named_scientific_operands import Book,Pause,aid,put,raw,sha
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT,geometry_receipt,labels
from r925_paid_full_axes_gauss_and_new_cartesian_operands import Reader,projection
from r925_complete_marked_shell_and_both_ordered_phase_balls import full_time_read

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def phase_read(r,q,o,phase,steps,source):
    reference,refobs=source;own_key=r.key(q);source_key=reference.key(q)
    key=[own_key,source_key,list(phase),steps]
    kind='R925_full_marked_two_jet_flow_on_registered_labels_and_complete_spatial_contacts'
    def evaluate():
        return full_time_read(r,q,o,phase,steps,Velocity(reference,q,refobs))
    try:
        a=r.book.unit(kind,key,evaluate)
        summary=dict(valid=True,kind=kind,key=key,eta=a['full_phase_eta'],jac=a['minimum_phase_jacobian'],
            balls=a['minimum_sampled_ball_squared_clearance'],peri=a['sampled_periodicity_debit'],
            displacement=a['base_image_hausdorff_change_upper'],tau=a['tested_rolling_radius'],
            D_upper=a['continuous_diameter_upper'],witness_lower=a['continuous_held_witness_lower'],
            pl_diameter_upper=a['finite_pl_diameter_upper'],pl_witness_lower=a['antipodal_pl_box_distance_lower'],
            curvature_radius=a['peak_sampled_principal_curvature_times_radius'])
        return summary,a
    except FAIL as e:return dict(valid=False,key=key,error=str(e)),None


def summaries(readers,q,phases,steps,reference=None):
    result=[];ref=readers[0] if reference is None else reference;refobs=ref.evaluation(q)
    for r in readers:
        o=r.evaluation(q);ns=steps*(1+int(r.independent))
        common,first=phase_read(r,q,o,phases,ns,(ref,refobs))
        if ref.key(q)==r.key(q):own=common;difference=0.
        else:
            own,second=phase_read(r,q,o,phases,ns,(r,o));difference=None
            if first is not None and second is not None:
                def compare():
                    return max(float(np.max(abs(x['complete_world_six']-y['complete_world_six'])))
                               for x,y in zip(first['phases'],second['phases'],strict=True))
                difference=r.book.unit('R925_same_phase_same_material_grid_two_independent_velocity_reconstructions',
                                      [common['key'],own['key']],compare)
        result.append(dict(eta_flow=common,independently_reconstructed=own,same_label_six_difference=difference,
                           observation=r.key(q),rms=o['rms_scaled'],direct_rms=float(np.linalg.norm(o['rows'][o['direct_rows']])),
                           route=o['full_route_peak'],cap=o['disk_target_peak'],geometry=o['physical_debit'],
                           direct_geometry=o['direct_geometry_debit']))
    return result


def finite_score(z):
    static=('rms','direct_rms','route','cap','geometry','direct_geometry','same_label_six_difference')
    physical=('eta','jac','balls','peri','displacement','tau','D_upper','witness_lower',
              'pl_diameter_upper','pl_witness_lower','curvature_radius')
    return (all(z[k] is not None and np.isfinite(z[k]) for k in static) and
            all(a.get('valid',False) and all(np.isfinite(a[k]) for k in physical)
                for a in (z['eta_flow'],z['independently_reconstructed'])))


def qualified(pair,tol):
    if not all(finite_score(z) for z in pair):return False
    return all(z['direct_geometry']<=1.e-12 and max(z['cap'],z['route'])<=tol and
               all(a['valid'] and a['eta']<=tol and a['balls']>=-1.e-12 and a['curvature_radius']<=1. and
                   a['jac']>0 and a['witness_lower']>.30*a['D_upper']
                   for a in (z['eta_flow'],z['independently_reconstructed'])) for z in pair)


def merit(x):
    a=x['eta_flow']
    if not finite_score(x):return None
    return (x['direct_rms']+x['route']+x['cap']+a['eta']+
            8*x['direct_geometry']+100*max(0.,-a['balls'])+max(0.,-a['jac']))


def better(new,old):
    for n,o in zip(new,old,strict=True):
        a,b=merit(n),merit(o)
        if a is None or not n['independently_reconstructed']['valid']:return False
        for physical in (n['eta_flow'],n['independently_reconstructed']):
            if (physical['jac']<=0 or physical['curvature_radius']>1. or physical['balls']< -1.e-12 or
                max(physical['witness_lower']-.30*physical['D_upper'],
                    physical['pl_witness_lower']-.30*physical['pl_diameter_upper'])<=0):return False
        if b is not None and (a>=b-1.e-10*max(1.,b) or
                              n['direct_geometry']>max(o['direct_geometry'],1.e-10) or
                              n['eta_flow']['eta']>o['eta_flow']['eta']*(1+1.e-5)+1.e-9):return False
    return True


def model(r,q):
    o=r.evaluation(q);vec=o['rows']
    cols=[r.evaluation(q,axis) for axis in np.eye(len(q))]
    def factor():
        J=np.stack(cols,axis=1);_,s,V=np.linalg.svd(J,full_matrices=False)
        return dict(J=J,s=s,V=V,jtr=J.T@vec)
    return r.book.unit('R925_whole_cauchy_data_geometry_columns_and_full_spectrum',r.key(q),factor)


def check(r,q,m,seed,hs):
    d=np.random.default_rng(seed).standard_normal(len(q));d/=np.linalg.norm(d)
    Jv=m['J']@d;by_chain=r.evaluation(q,d)
    def relative(a,b):
        return float(np.linalg.norm(a-b)/max(np.linalg.norm(a),np.linalg.norm(b),1.e-12))
    analytic=relative(Jv,by_chain);ends=[]
    for h in hs:
        a=r.evaluation(q-h*d)['rows'];b=r.evaluation(q+h*d)['rows']
        fd=(b-a)/(2*h)
        ends.append(dict(h=h,minus=r.key(q-h*d),plus=r.key(q+h*d),relative=relative(fd,Jv)))
    return dict(seed=seed,direction=aid(d),analytic=analytic,signed=ends)


def proposal(r,q,m,kind,radius):
    def form():
        J=m['J'];res=r.evaluation_cache['rows'];s=m['s'];V=m['V']
        if kind in ('bounded_peak','direct_whole_shape_peak'):
            if kind=='direct_whole_shape_peak':
                ids=r.evaluation_cache['direct_rows'];J=J[ids];res=res[ids]
            n=min(384,len(res))
            ids=np.argpartition(abs(res),-n)[-n:];A=J[ids];v=res[ids]
            h=np.r_[np.zeros(len(q)),1.]
            M=np.vstack([np.column_stack([A,-np.ones(n)]),np.column_stack([-A,-np.ones(n)])])
            lp=linprog(h,A_ub=M,b_ub=np.r_[-v,v],bounds=[(-radius,radius)]*len(q)+[(0,None)],method='highs')
            if not lp.success:raise ValueError('bounded complete-column step: '+lp.message)
            d=lp.x[:-1]
        else:
            ridge=max(s[0]*float(kind),1.e-12)
            d=-V.T@((V@m['jtr'])/(s*s+ridge*ridge))
        return d*min(1.,radius/max(np.linalg.norm(d),1.e-16))
    return r.book.unit('R925_bounded_all_column_shape_proposal',[r.key(q),kind,radius],form)


def solve(book,root,opt,receipt,orig,st):
    cp=root/'checkpoint.json'
    def save():put(cp,st)
    def record(name,data):
        if data not in st[name]:st[name].append(data)
        save()
    static=book.unit('R925_canonical_complete_base_signed_radius_and_diameter',IDENT,geometry_receipt)
    st['geometry_base']=static;save()
    for n in range(st['level'],len(opt['levels'])):
        c=opt['levels'][n];frozen=st['frozen']
        if c.get('requires_frozen') and not frozen:
            record('levels',dict(level=n,reason='refinement of one common metric awaits a qualifying physical source'))
            st.update(level=n+1,it=0);save();continue
        labs=([tuple(x) for x in frozen['labels']] if frozen else labels(*c['modes']))
        if st.get('active_level')!=n:
            prior=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
            q=np.array([prior.get(x,0.) for x in labs])
            if frozen:q=np.asarray(frozen['q'],float)
            st.update(active_level=n,it=0,labels=list(map(list,labs)),q=q.tolist());save()
        q=np.asarray(st['q'],float);phase=list(np.linspace(0.,np.pi,c['phase_count']))
        readers=[Reader(book,labs,*grid,ind) for ind,grid in enumerate([c['work'],c['independent']])]
        # A changed q is a different complete induced metric, down to the hard caps.
        canon=None
        if frozen:
            fc=opt['levels'][frozen['first_level']]
            canon=Reader(book,labs,*fc['work'],False)
        st['mode']='fixed_phase_zero_metric_refinement' if frozen else 'joint_shape_and_induced_metric_choice'
        if n==0 and not st.get('seed_choice_done'):
            other=projection(labs,receipt,orig)
            other*=min(1.,.0004/max(.07*np.sum(abs(other)),1.e-15))
            choices=[]
            for a in (q,other):
                score=summaries(readers,a,phase,c['phase_steps'],canon);choices.append(score)
            if better(choices[1],choices[0]):q=other
            st.update(seed_choice_done=True,seed_observations=choices,q=q.tolist());save()
        for it in range(st['it'],c['iterations']+1):
            before=summaries(readers,q,phase,c['phase_steps'],canon);st['current_score']=before;save()
            if qualified(before,opt['target']):
                if not st['frozen']:
                    st['frozen']=dict(source=IDENT,labels=list(map(list,labs)),q=q.tolist(),
                        id=sha(raw([IDENT,list(map(list,labs)),aid(q)])),first_level=n,
                        velocity_reader=readers[0].key(q),phase_family='same reference interpolation on all later grids',
                        target='all coefficients of the complete Cartesian source pulled back at phase zero')
                save();break
            if frozen or it==c['iterations']:break
            models=[model(r,q) for r in readers];checks=[]
            for r,m in zip(readers,models,strict=True):
                for z in opt['seeds']:checks.append(check(r,q,m,z,opt['signed_scales']))
            record('operators',dict(level=n,it=it,keys=[r.key(q) for r in readers],
                   spectra=[m['s'].tolist() for m in models],checks=checks))
            if not all(np.isfinite(z['analytic']) and all(np.isfinite(x['relative']) for x in z['signed']) and
                       z['analytic']<opt['direction_tol'] and min(x['relative'] for x in z['signed'])<
                       opt['direction_tol'] for z in checks):break
            r=readers[0];r.evaluation_cache=r.evaluation(q);success=False
            for kind in opt['proposals']:
                try:d=proposal(r,q,models[0],kind,c['wide_trust'] if kind=='direct_whole_shape_peak' else c['trust'])
                except FAIL as e:
                    record('trials',dict(level=n,it=it,method=kind,accepted=False,reason=str(e)));continue
                for a in opt['steps']:
                    v=q+a*d
                    try:after=summaries(readers,v,phase,c['phase_steps'],canon);keep=better(after,before)
                    except FAIL as e:after=dict(error=str(e));keep=False
                    row=dict(level=n,it=it,method=kind,fraction=a,q=v.tolist(),scores=after,accepted=keep)
                    record('trials',row)
                    if keep:
                        q=v;st.update(q=q.tolist(),it=it+1);st['accepted'].append(row);save();success=True;break
                if success:break
            if not success:break
        record('levels',dict(level=n,q=aid(q),metric_mode=st['mode'],score=st['current_score'],
                             both_reader_gate=qualified(st['current_score'],opt['target'])))
        st.update(level=n+1,it=0);save()
    st['finite_schedule_complete']=True;save()


def main():
    a=argparse.ArgumentParser();a.add_argument('--config',type=Path,required=True)
    a.add_argument('--request-path',type=Path,required=True);args=a.parse_args()
    req=json.loads(args.request_path.read_bytes());opt=json.loads(args.config.read_bytes())
    if sha(args.config.read_bytes())!=req['source_sha256'][str(args.config)]:raise ValueError('different config')
    root=Path('r925-complete-state');root.mkdir(exist_ok=True)
    receipt=json.loads((root/'originals/r912-receipt.json').read_bytes())
    orig=json.loads((root/'originals/r912-final.json').read_bytes())['current']
    if receipt['pins']!=req['scope']['r912_complete']:raise ValueError('wrong real parent')
    ident=sha(raw([IDENT,opt,req['source_sha256'],receipt['pins']]))
    cp=root/'checkpoint.json'
    if not cp.exists():put(cp,dict(identity=ident,level=0,it=0,labels=[],q=[],levels=[],operators=[],
                                  accepted=[],trials=[],frozen=None,finite_schedule_complete=False))
    st=json.loads(cp.read_bytes())
    if st['identity']!=ident:raise ValueError('scientific identity mismatch')
    b=Book(root,ident,opt['seconds']);begin=monotonic_ns();err=None
    try:solve(b,root,opt,receipt,orig,st)
    except Pause:pass
    except FAIL as exc:err=type(exc).__name__+': '+str(exc)
    finally:
        st=json.loads(cp.read_bytes())
        out=dict(identity=ident,parent=receipt['pins'],inherited_scientific_recomputations=0,current=st,
            exact_next_operand=b.next,checked_error=err,new_units=b.new,reread_units=b.old,
            exclusive_scientific_ns=b.ns,archive_io_ns=b.io,wall_ns=monotonic_ns()-begin,
            whole_continuous_qualification=False)
        put(root/'final.json',out)
        shot=dict(out);shot['current']={k:v for k,v in st.items() if k not in ('operators','trials','seed_observations','accepted')}
        shot['accepted_count']=len(st['accepted'])
        print('R925_FINAL '+raw(shot).decode(),flush=True)
    if err:raise RuntimeError(err)

if __name__=='__main__':main()
