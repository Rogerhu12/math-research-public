"""Continue the measured spatial state with hard-clamped harmonic bending and finite Gram-cone steps."""
import argparse,io,json,time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import Basis,Chart,Frozen,actual_strain_witness
from r937_alternate_genuine_two_dimensional_registration_and_cartesian_shape_at_the_original_metric import (
    Grid,DualTest,stats,merit,replay_at_phases)
from r937_correct_the_two_certified_curvature_peaks_by_spatial_neighbor_averages import CURVATURE
from r937_polish_the_two_retained_neighbor_displacements_and_witness_the_actual_diameter import (
    Bands,band_labels,fixed_labels,pair_certificate,peak_certificates,diameter_certificate)
from r937_global_cartesian_and_retained_peak_columns_at_one_material_state import SpatialDictionary,Coupled,PhysicalSurvey,Registered,verify_registered_second
from r937_clamped_two_rim_fourier_bending_directions_on_the_actual_material import Bending,projected_directions,hard_lens_rows
from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import (
    eigen_rows,directional_metric_check,actual_contact_rows,proposal,PolarSamples,polar_step)
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import TAU2,replay_curvature
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit
from r937_repair_the_actual_bvp_contact_and_curvature import costs


def native_json(value):
    # Preserve numerical observations and true/false verdicts in the public checkpoint.
    if isinstance(value,np.generic):
        return value.item()
    if isinstance(value,np.ndarray):
        return value.tolist()
    raise TypeError(f'unsupported checkpoint value {type(value).__name__}')


def save_state(path,state):
    payload=json.dumps(state,separators=(',',':'),allow_nan=False,default=native_json)
    tmp=path.with_suffix('.tmp');tmp.write_text(payload+'\n');tmp.replace(path)


def receive(args,B,Z):
    with checked(args.chart_archive,args.chart_sha) as z:
        a=json.loads(member(z,'summary.json'))
        if a.get('actual_input_steps')!=29 or not a['complete'] or a.get('error'):raise ValueError('wrong two-dimensional chart parent')
        c=np.zeros((2,B.size));broad=np.zeros((Z.size,3))
        if a['accepted']:
            with np.load(io.BytesIO(member(z,'actual-fixed-material-chart-and-shape.npz')),allow_pickle=False) as v:
                if not np.array_equal(v['chart_knots'],B.x) or not np.array_equal(v['space_knots'],Z.x):raise ValueError('the parent splines changed')
                c=v['chart'].copy();broad=v['spatial'].copy()
            if not np.array_equal(a['accepted'][-1]['radial_and_angular'],c) or not np.array_equal(a['accepted'][-1]['cartesian_coefficients'],broad):
                raise ValueError('wrong final actual chart or spatial coefficients')
    with checked(args.polish_archive,args.polish_sha) as z:
        b=json.loads(member(z,'summary.json'))
        if b.get('actual_input_steps')!=29 or not b['complete'] or b.get('error'):raise ValueError('wrong two-smoothing-field parent')
        small=np.zeros((6,3)) if not b['accepted'] else np.asarray(b['accepted'][-1]['output_matrix_updates']).reshape(6,3)
        collapsed=None
        if b['accepted']:
            with np.load(io.BytesIO(member(z,'actual-two-band-spatial-operand.npz')),allow_pickle=False) as v:
                collapsed=(v['sources'].astype(str).tolist(),v['q'].copy())
    if a['chart_updates']!=1 or a['shape_updates']!=1 or len(b['accepted'])!=5:
        raise ValueError('expected the real one-joint-update branch and five-step reach branch')
    parent=dict(two_dimensional=dict(digest=args.chart_sha,shape_steps=a['shape_updates'],chart_steps=a['chart_updates']),
                peak_fields=dict(digest=args.polish_sha,spatial_steps=len(b['accepted'])))
    return c,broad,small,collapsed,parent


def strict_geometry(S,surveys,dense,known,old_vectors):
    _,exact=S.collapsed()
    r2,rim=diameter_certificate(surveys[0].labels,dense[0].P,exact)
    cur,pairs=peak_certificates(surveys[-1].labels,dense[-1],exact,r2)
    old=[replay_curvature(exact,(t,p),v) for t,p,v in old_vectors]
    contacts=[pair_certificate(exact,surveys[0].labels[i],surveys[0].labels[j],side,TAU2) for i,j,side,sign,_ in known]
    return dict(diameter=rim,curvature=cur,pairs=pairs,original_twenty=old,original_six=contacts,
                strict_curvature=any(z['actual_radius_reject'] for z in cur),strict_pair=any(z['reject'] for z in pairs))


def closed(S,C,observers):
    X,_=S.collapsed();phase=np.linspace(0.,np.pi,11)
    obs,sweep=measure(X,observers,phase)
    signed=verify_registered_second(X,C)
    if not all(z['passed'] for z in signed):raise ArithmeticError('registered two-jet signed derivative failed: '+str(signed))
    if np.any(C.q):
        registered,sweep_registered=measure(Registered(X,C),observers,phase)
        obs=obs+registered;sweep=sweep+sweep_registered
    else:
        obs=obs+obs;sweep=sweep+sweep
    r=max(np.sqrt(float(TAU2)),max(z['tau'] for z in sweep))
    return costs(obs),sweep,r,signed


def geometry_ok(obs,sweep,old,prior):
    for x,y in zip(obs,old,strict=True):
        if not np.isfinite([x[k] for k in ('k','ball','held','D')]).all():return False
        if x['k']>max(1.,y['k'])+1.e-6 or x['ball']<min(-1.e-10,y['ball']) or x['held']<.3*x['D']:return False
    return all(np.isfinite([x['k'],x['ball']]).all() and x['k']<=max(1.,y['k'])+1e-6 and
               x['ball']>=min(-1.e-10,y['ball']) for x,y in zip(sweep,prior,strict=True))


def near_peak(d):
    return max(max(v.stats['curvature']-1.,v.stats['ball_defect']) for v in d)


def selected_steps(S,curves,full=False):
    n=S.q.size;directions=[]
    for curve in curves:
        for selection in ('whole',0,1,2):
            z=np.zeros_like(S.q)
            if selection=='whole':z[6:]=curve
            else:z[6:,selection]=curve[:,selection]
            top=np.max(abs(z))
            if top>1e-12:directions.append(z.ravel()*min(1.,.045/top))
    for i in range(18):
        row=np.zeros(n);row[i]=.12;directions.append(row)
    if full:
        for i in range(18,n):
            row=np.zeros(n);row[i]=.0015;directions.append(row)
    return np.array(directions).T


def run(a):
    W=restore(a,a.radius_sha);bands=Bands(W,a.parent);B=Basis(15,3);Z=Basis(13,2);M=Frozen()
    chart,broad,small,collapsed,parents=receive(a,B,Z);dictionary=SpatialDictionary(bands,Z)
    if collapsed is not None:
        narrow,_=bands.with_q(small).collapsed()
        if [[str(x) for x in row] for row in narrow.sources]!=collapsed[0] or not np.array_equal(narrow.q,collapsed[1]):
            raise ValueError('two-band output does not reproduce its official operand')
    # Select one actually accepted spatial lineage. The other branch can supply
    # a registration or a subsequent proposal, never an untested composite step.
    if parents['peak_fields']['spatial_steps']:
        q=np.vstack((small,np.zeros_like(broad)))
        parent_name='peak_fields';warm_space=broad if np.any(broad) else None
    else:
        q=np.vstack((np.zeros_like(small),broad));warm_space=None
        parent_name='two_dimensional' if parents['two_dimensional']['shape_steps'] else 'common_29'
    S=Coupled(dictionary,q);identity=Chart(B,np.zeros_like(chart));C=identity
    dual=DualTest(a.thomson_archive,a.thomson_sha)
    nets=[Grid(S,dual,*x) for x in ((16,29,.13),(22,37,.51),(29,43,.83))]
    old=stats(nets,S,C,M,True)
    inherited=False
    if np.any(chart):
        other=Chart(B,chart);test=stats(nets,S,other,M,True)
        if not parents['peak_fields']['spatial_steps'] or merit(test,old):C=other;old=test;inherited=True
    with checked(a.true_peaks,CURVATURE) as z:history=json.loads(member(z,'summary.json'))
    fixed=[(Q(z['label'][0]),Q(z['label'][1]),np.array([float(Q(x)) for x in z['tangent']])) for b in history['radial_bands']
           for z in b['localized_real_kappa']['fixed_point_certificate'] if z['reject']]
    labels=fixed_labels(W.parent.base.edges,12,128);ix={x:i for i,x in enumerate(labels)}
    six=[(ix[tuple(map(Q,r['source']))],ix[tuple(map(Q,r['target']))],r['reflected'],r['sign'],0.) for r in W.radius_already_tested if r['reject']]
    surveys=[PhysicalSurvey(S,labels),PhysicalSurvey(S,band_labels(history,22,111,Q(1,3))),PhysicalSurvey(S,band_labels(history,31,131,Q(2,5)))]
    observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
    obs,sweep,r,registered_checks=closed(S,C,observers);dense=[s.dense(S,r) for s in surveys];strict=strict_geometry(S,surveys,dense,six,fixed)
    st=dict(complete=False,fixed_material='original R937 eight-angle',base_steps=29,parents=parents,actual_spatial_parent=parent_name,
            other_chart_replayed=inherited,initial=old,initial_strict=strict,initial_registered_twojet=registered_checks,steps=[],accepted=[],continuous_metric=False,continuous_reach=False)
    save=lambda:save_state(a.out/'summary.json',st)
    def operand():
        np.savez(a.out/'current-chart-and-spatial-operand.npz',chart=C.q,two_bands=S.q[:6],broad=S.q[6:],chart_knots=B.x,spatial_knots=Z.x)
    save();operand();started=time.monotonic()
    try:
        clamped=Bending(C,S,M,order=4,angular=96,degree=12)
        for it in range(4):
            rec=dict(iteration=it,before=old,measured=[d.stats for d in dense],trials=[],models=[])
            st['steps'].append(rec);save()
            groups=[];signed=[];local=[]
            for g in nets:
                b,d=eigen_rows(g,S,C,M);groups.append(b);signed.extend(directional_metric_check(g,S,C,M,d))
            for j,d in enumerate(dense):
                res,checks,sample=actual_contact_rows(S,d,six if j==0 else [],C.q.size)
                groups.extend(res);local.extend(checks)
            rec['signed_metric']=signed;rec['signed_contacts']=local;save()
            if not all(v['passes'] for v in signed+local):raise ArithmeticError('signed spectral or contact derivative failed')
            directions=[]
            for mode,ct,sp in (('geometry',.001,.001),('strain',.004,.001),('both',.004,.0015)):
                v,model=proposal(groups,C.q.size,ct,sp,mode);rec['models'].append(model)
                if v is not None:directions.append(('joint-'+mode,v))
            curves,doc=projected_directions(C,S,M,Z,31,48,.29,clamped)
            rec['clamped_extension']=doc
            if it==0 and warm_space is not None:
                z=np.zeros_like(S.q);z[6:]=warm_space
                directions.insert(0,('other-branch-spatial-replay',np.r_[np.zeros(C.q.size),z.ravel()]))
                directions.insert(0,('other-branch-joint-replay',np.r_[(chart-C.q).ravel(),z.ravel()]))
            physical=[(b.name,b.value,b.jac[:,C.q.size:],b.bound) for b in groups if b.name!='fixed_metric']
            polar=[PolarSamples(g,S,C,M) for g in nets]
            rec['hard_port_constraints']=[]
            for grid,table in zip(nets,old,strict=True):
                row,details=hard_lens_rows(grid,S,C,clamped,table['eta'])
                physical.append(row)
                rec['hard_port_constraints'].append(details)
            for lower,full in (('polar',False),('squared_tangent',False),('polar',True)):
                subspace=selected_steps(S,curves,full)
                proposed,info=polar_step(polar,physical,subspace,.08,.00005,lower,8 if full else 12)
                rec['models'].append(dict(lower=lower,whole_cartesian=full,history=info))
                for v,meta in proposed:directions.append((lower+('-full' if full else '-bending'),np.r_[np.zeros(C.q.size),v]))
            # A directed bending direction may help even when its conservative finite cone is empty.
            for i,curve in enumerate(curves):
                z=np.zeros_like(S.q);z[6:]=curve
                if np.max(abs(z))>0:directions.append(('clamped-mode-'+str(i),np.r_[np.zeros(C.q.size),z.ravel()]))
            save();pool=[];old_peak=near_peak(dense);seen=set()
            for tag,d in directions:
                for line in (1.,.5,.25,.125,.0625,.03125,.015625):
                    try:nc=Chart(B,C.q+line*d[:C.q.size].reshape(C.q.shape))
                    except ArithmeticError:continue
                    if min(nc.floors)<Q(1,100):continue
                    ns=S.with_q(S.q+line*d[C.q.size:].reshape(S.q.shape))
                    key=(nc.q.tobytes(),ns.q.tobytes())
                    if key in seen:continue
                    seen.add(key)
                    result=stats(nets,ns,nc,M,False)
                    fast=rec.get('proposal_surrogate')
                    if fast is None:fast=stats(nets,S,C,M,False);rec['proposal_surrogate']=fast
                    if any(x['eta']>y['eta']+.001 or x['rms']>y['rms']+.0005 for x,y in zip(result,fast,strict=True)):continue
                    newdense=[u.dense(ns,r) for u in surveys];pk=near_peak(newdense)
                    if any(z.stats[k]>max(c,dd.stats[k])+.00005 for k,c in [('curvature',1.),('ball_defect',0.)]
                           for z,dd in zip(newdense,dense,strict=True)):continue
                    metric_gain=max(v['eta'] for v in fast)-max(v['eta'] for v in result)
                    peak_gain=old_peak-pk
                    if not (metric_gain>1e-5 or peak_gain>2e-6 or merit(result,fast)):continue
                    score=max(0.,pk)/max(.002,old_peak)+max(v['eta'] for v in result)/max(.02,max(v['eta'] for v in fast))
                    pool.append((score,tag,line,nc,ns))
            done=False
            for _,tag,line,nc,ns in sorted(pool,key=lambda z:z[0])[:9]:
                actual=stats(nets,ns,nc,M,True);test=dict(tag=tag,line=line,actual=actual);rec['trials'].append(test);save()
                if any(x['eta']>y['eta']+.0003 or x['rms']>y['rms']+.0002 for x,y in zip(actual,old,strict=True)):continue
                new_obs,new_sweep,nr,registered_checks=closed(ns,nc,observers)
                test['signed_registered_twojet']=registered_checks
                if not geometry_ok(new_obs,new_sweep,obs,sweep):continue
                ds=[w.dense(ns,nr) for w in surveys];pk=near_peak(ds)
                if any(z.stats[k]>max(c,dd.stats[k])+.00005 for k,c in [('curvature',1.),('ball_defect',0.)]
                       for z,dd in zip(ds,dense,strict=True)):continue
                if not (merit(actual,old) or pk<old_peak-max(2e-6,min(2e-4,.005*max(0.,old_peak)))):continue
                ex=strict_geometry(ns,surveys,ds,six,fixed)
                test.update(geometry=new_obs,swept=new_sweep,strict=ex);save()
                if any(Q(v['tau2_kappa2'][1])>=1 for v in ex['original_twenty']) or any(Q(v['defect'][1])>=0 for v in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                if strict['strict_curvature'] and max(Q(z['actual_radius_kappa_squared'][1]) for z in ex['curvature'])>max(Q(z['actual_radius_kappa_squared'][1]) for z in strict['curvature'])+Q(1,100000):continue
                item=dict(iteration=it,tag=tag,line=line,chart_changed=not np.array_equal(C.q,nc.q),shape_changed=not np.array_equal(S.q,ns.q),
                          old_peak=old_peak,new_peak=pk,measured_etas=[x['eta'] for x in actual],strict_curvature=ex['strict_curvature'],strict_pair=ex['strict_pair'])
                C,S,old,strict,dense,obs,sweep,r=nc,ns,actual,ex,ds,new_obs,new_sweep,nr
                st['accepted'].append(item);operand();save();done=True
                print('clamped joint actual step',item,flush=True);break
            if not done or time.monotonic()-started>3400:break
        _,exact=S.collapsed()
        st['phases']=replay_at_phases(S,C,M)
        st['selected_metric_witness']=[]
        for v in old:
            try:result=actual_strain_witness(S,exact,C,M,*v['location'])
            except ArithmeticError as exc:result=dict(unresolved=str(exc))
            st['selected_metric_witness'].append(result)
        st.update(final_actual=old,final_strict=strict,complete=True)
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),physical_parent=parent_name,accepted=st['accepted'],
                                    final_measured=st.get('final_actual')),separators=(',',':'),allow_nan=False,default=native_json),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','chart_archive','chart_sha','polish_archive','polish_sha','out'):
        ap.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);run(a)
