"""Use the measured conserved path flow to change the physical R937 bridge on its own independent lineage."""
import argparse
import io
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r937_continue_the_independent_harmonic_area_shape_with_a_boundary_support_potential import (
    load_actual,BRANCH43,checked,member,SIZES,Grid,DualTest,Frozen,Sites,fixed_latitudes,
    TerminalObserver,PhysicalSurvey,fixed_labels,band_labels,CURVATURE,geometry_ok,strict_geometry,
    actual_contact_rows,save_state,native_json,phase_metric,phase_ok,physical,physical_debts,merit,score,
    near_peak,target_measure,distribution,sample,RULE,witness_step,proposal,Bundle,serialized)
from r937_boundary_path_support_graph_and_smooth_inverse_angles import smooth,AngularInverse
from r937_smooth_spectral_angle_on_the_actual_radial_graph_lineage import DensityInverse,compact_angular
from r937_positive_meridian_arclength_maps_on_the_actual_material_labels import Meridian,map_check
from r937_positive_triangular_coordinates_from_full_normal_circles import Chain,NormalMap
from r937_spatial_gradients_of_the_conserved_angular_path_costs import solve_with_flow,edge_aggregate,invariant_rows,active_walk
from r937_full_affine_replay_of_registered_path_graph_tangents import AffineGraph,operating_tolerance

def packmap(obj):
    if isinstance(obj,DensityInverse):return dict(type='periodic density inverse',n=obj.chart.n,q=obj.chart.q)
    if isinstance(obj,Chain):return dict(type='composition',first=packmap(obj.inner),second=packmap(obj.outer))
    return serialized(obj)

def reopen(d):
    t=d['type']
    if t=='periodic density inverse':return DensityInverse(d['n'],d['q'])
    if t=='composition':return Chain(reopen(d['first']),reopen(d['second']))
    if t=='inverse angular':return AngularInverse(reopen(d['chart']))
    if t=='two triangular maps':
        return NormalMap(d['left'],d['right'],np.asarray(d['knots']),np.asarray(d['radial']),np.asarray(d['angular']))
    if t=='radial':return Meridian(d['left'],d['right'],np.asarray(d['knots']),np.asarray(d['coefficients']))
    raise ValueError('unknown stored material map '+t)

def actual(a):
    W,S,C,p41,last43,_,_=load_actual(a)
    with checked(a.graph_parent,a.graph_sha) as z:
        last=json.loads(member(z,'summary.json'))
        if not last['complete'] or last.get('error') or last['parent']!=BRANCH43 or last['base_physical_steps']!=43:
            raise ValueError('incorrect independent angular path continuation')
        with np.load(io.BytesIO(member(z,'current-original-strip-coefficients.npz')),allow_pickle=False) as f:
            if str(f['physical_parent'])!=BRANCH43 or f['q'].shape!=S.q.shape or not np.array_equal(f['pivots'],S.g.pivots):
                raise ValueError('wrong actual strip basis')
            S=S.with_q(f['q'].copy())
        reg=reopen(json.loads(member(z,'current-registered-coordinate-map.json')))
        with np.load(io.BytesIO(member(z,'outgoing-physical-harmonic-pair.npz')),allow_pickle=False) as f:
            data=dict(r=f['r'].copy(),theta=f['theta'].copy(),primal=f['constant'][:,None].copy(),
                      conjugate=f['angle_radians'][:,None].copy(),winding=np.array([2*np.pi]))
    return W,S,C,p41,last,reg,data

def read(sites,S,C,reg):
    return [v.at(S,C,reg,False).score() for v in sites]

def eligible(new,old):
    return merit(new,old) and all(np.isfinite([x['eta'],x['rms']]).all() and x['eta']<=y['eta']+1.e-5
                                 for x,y in zip(new,old,strict=True))

def gradcheck(graph,eta,flow,S,C,reg,M,g,d):
    ad=g@d.ravel();report=[]
    for h in (1.e-5,2.5e-6,6.25e-7):
        try:
            a,b=[edge_aggregate(graph,eta,flow,S.with_q(S.q+s*h*d),C,reg,M,False) for s in (-1,1)]
        except ValueError:continue
        fd=(b-a)/(2*h);report.append(dict(h=h,analytic=float(ad),signed_center_difference=float(fd),
                                          relative=abs(fd-ad)/max(1.e-5,abs(fd),abs(ad))))
    return report

def constants(W,a,shape):
    with checked(a.true_peaks,CURVATURE) as z:hist=json.loads(member(z,'summary.json'))
    fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
           for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
    labels=fixed_labels(W.parent.base.edges,12,128);idx={v:i for i,v in enumerate(labels)}
    pairs=[(idx[tuple(map(Q,z['source']))],idx[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.)
           for z in W.radius_already_tested if z['reject']]
    mesh=[PhysicalSurvey(shape,r) for r in (labels,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
    return fixed,pairs,mesh

def main(a):
    W,S,C,p41,last,reg,data=actual(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    grids=[Grid(S,dual,*q) for q in SIZES]+fixed_latitudes(S,C,M,p41['final_actual'])
    sites=[Sites(v,C,M) for v in grids];cheap=[Sites(v,C,M,4) for v in grids]
    obs=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
    parent_count=43+sum(v['type']=='spatial' for v in last['accepted'])
    st=dict(complete=False,parent=a.graph_sha,base_physical_steps=parent_count,accepted=[],iterations=[],
            continuous_metric=False,continuous_reach=False,continuous_angular_exclusion=None)
    def save():save_state(a.out/'summary.json',st)
    def checkpoint():
        np.savez_compressed(a.out/'physical-strips.npz',q=S.q,pivots=S.g.pivots,physical_parent=a.graph_sha)
        save_state(a.out/'registration.json',packmap(reg))
        np.savez_compressed(a.out/'harmonic-pair.npz',r=w['r'],theta=w['theta'],constant=w['corrections'][:,0],
                            angle_radians=w['corrections'][:,1],energies=w['energy'])
    try:
        prior=read(sites,S,C,reg)
        if any(abs(x[k]-y[k])>1.e-7 for x,y in zip(prior,last['final_five'],strict=True) for k in ('rms','eta')):
            raise ArithmeticError('prior five-rule replay mismatch')
        w=sample(S,*RULE,data=data);reference=target_measure(16);cdf=distribution(w,reference,())[0]
        if abs(cdf['wasserstein']-last['final_distribution']['wasserstein'])>1.e-8:raise ArithmeticError('wrong harmonic state')
        original,sw,radius=physical(S,C,reg,obs);phases=phase_metric(S,C,M,reg)
        fixed,pairs,mesh=constants(W,a,S);dense=[v.dense(S,radius) for v in mesh];strict=last['final_strict']
        st['initial']=prior;st['initial_distribution']=cdf;checkpoint();save()
        for it in range(3):
            hg=AffineGraph(S,C,reg,M,37,40);graph=hg.at(None);eta,bracket=operating_tolerance(graph)
            inv1,inv2,iv=invariant_rows(graph,S,C,reg,M)
            record=dict(eta=eta,graph_bracket=bracket,initial_invariants=iv,physical_trials=[],material_trials=[])
            st['iterations'].append(record)
            first=[s.at(S,C,reg,True) for s in sites];groups=[r.bundle() for r in first]+[inv1,inv2]
            for j,m in enumerate(dense):
                b,checks,_=actual_contact_rows(S,m,pairs if j==0 else [],0);groups+=b
                if not all(x['passes'] for x in checks):raise ArithmeticError('actual contact directional replay')
            gradients=[];baseline=None;field=None
            if eta is not None:
                field,flow,dualinfo=solve_with_flow(graph,eta);baseline=dualinfo['value']
                record['active_walk']=active_walk(graph,flow,eta);record['dual_initial']={k:v for k,v in dualinfo.items() if k not in ('edge_ids','edge_flux')}
                np.savez_compressed(a.out/('dual-'+str(it)+'.npz'),edges=dualinfo['edge_ids'],flux=dualinfo['edge_flux'],potential=field,
                                    radial=graph.t,angular=graph.p,eta=eta)
                def add_cut(lam):
                    val,g=edge_aggregate(graph,eta,lam,S,C,reg,M)
                    if np.linalg.norm(g,np.inf)<1.e-9:return
                    d=np.sin(np.arange(1,S.q.size+1)*1.47).reshape(S.q.shape);d/=np.linalg.norm(d)
                    checks=gradcheck(graph,eta,lam,S,C,reg,M,g,d)
                    record.setdefault('signed_dual_directions',[]).append(dict(value=val,gradient_inf=float(np.linalg.norm(g,np.inf)),checks=checks))
                    if checks and min(v['relative'] for v in checks)<8.e-4:gradients.append((val,g))
                add_cut(flow)
                if abs(edge_aggregate(graph,eta,flow,S,C,reg,M,False)-baseline)>2.e-7:raise ArithmeticError('dual support-function replay mismatch')
            # Minimize the envelope of measured support variations. A second optimal
            # flow at a proposed shape is dual feasible also at the original shape.
            if gradients and baseline>-.01:
                for _ in range(3):
                    val,g=gradients[-1];v=witness_step(groups,g,.025,0.)
                    if v is None:break
                    dq=v.reshape(S.q.shape)*.25;cgraph=hg.at(dq)
                    if cgraph.bound+1.e-6>=eta:break
                    _,fl,du=solve_with_flow(cgraph,eta);before=len(gradients);add_cut(fl)
                    if before==len(gradients) or np.max(abs(gradients[-1][1]-g))<1.e-6:break
                if gradients:
                    vals=np.array([x[0] for x in gradients]);G=np.array([x[1] for x in gradients]);offset=.02-baseline
                    groups.append(Bundle(vals+offset,G,'fixed_metric',.02))
            if eta is not None and field is not None:
                candidates=[]
                spectral,detail=compact_angular(first,max(v['eta'] for v in prior));record['direct_smooth_angular']=detail
                for chart,m in list(smooth(graph,field))+spectral:
                    nxt=Chain(chart,reg);z=read(cheap,S,C,nxt)
                    candidates.append((score(z),nxt,m))
                for _,nxt,meta in sorted(candidates,key=lambda x:x[0])[:3]:
                    rr=read(sites,S,C,nxt);trial=dict(**meta,five=rr);record['material_trials'].append(trial)
                    if not eligible(rr,prior):continue
                    sign=map_check(S,C,nxt);trial['signed']=sign
                    if not all(v['passed'] for v in sign):continue
                    p,sp,rd=physical(S,C,nxt,obs);ph=phase_metric(S,C,M,nxt)
                    if not geometry_ok(p,sp,original,sw) or not phase_ok(ph,phases):continue
                    reg,prior,original,sw,radius,phases=nxt,rr,p,sp,rd,ph
                    dense=[v.dense(S,radius) for v in mesh]
                    st['accepted'].append(dict(type='registration',physical_shape_changed=False,iteration=it,fit=meta,five=rr))
                    checkpoint();save();break
                if st['accepted'] and st['accepted'][-1].get('iteration')==it and st['accepted'][-1]['type']=='registration':continue
            pool=[];seen=set()
            for tr in (.003,.011,.035,.085):
                proposals=[(mode,proposal(groups,0,tr,tr,mode)[0]) for mode in ('strain','both')]
                if gradients and baseline>-.01:proposals.append(('active edge flow',witness_step(groups,gradients[0][1],tr,0.)))
                proposals.append(('latitude Schur',witness_step(groups,inv1.jac[np.argmax(inv1.value)],tr,0.)))
                for mode,v in proposals:
                    if v is None:continue
                    for scale in (1.,.5,.25,.125,.0625,.03125):
                        dq=scale*v.reshape(S.q.shape);key=dq.tobytes()
                        if key in seen:continue
                        seen.add(key);rr=[r.score(dq) for r in first]
                        if not eligible(rr,prior):continue
                        cg=hg.at(dq)
                        if cg.bound>graph.bound+1.e-5:continue
                        if eta is not None and cg.bound+1.e-6>=eta:continue
                        pred=max(0.,max((v+g@dq.ravel() for v,g in gradients),default=0.))
                        pool.append((score(rr)+.30*cg.bound+pred,mode,tr,scale,dq,rr))
            gained=False
            for _,method,tr,scale,dq,quick in sorted(pool,key=lambda x:x[0])[:20]:
                cs=S.with_q(S.q+dq);rr=read(sites,cs,C,reg);row=dict(method=method,trust=tr,line=scale,five=rr)
                record['physical_trials'].append(row);save()
                if max(abs(x[k]-y[k]) for x,y in zip(rr,quick,strict=True) for k in ('eta','rms'))>3.e-8:raise ArithmeticError('affine spatial replay mismatch')
                if not eligible(rr,prior):row['rejected']='five metrics';continue
                cg=hg.at(dq)
                if eta is not None:
                    _,_,newinfo=solve_with_flow(cg,eta);row['reoptimized_finite_path_slack']=newinfo['value']
                    if newinfo['value']>max(0.,baseline)+3.e-6:row['rejected']='reoptimized path score';continue
                p,sp,rd=physical(cs,C,reg,obs)
                if not geometry_ok(p,sp,original,sw):row['geometry_rejection']=physical_debts(p,original,sp,sw);continue
                ph=phase_metric(cs,C,M,reg)
                if not phase_ok(ph,phases):row['phase_rejection']=ph;continue
                ds=[v.dense(cs,rd) for v in mesh]
                bad=[(j,k,z.stats[k],old.stats[k]) for j,(z,old) in enumerate(zip(ds,dense,strict=True))
                     for k,bar in (('curvature',1.),('ball_defect',0.)) if z.stats[k]>max(bar,old.stats[k])+5.e-5]
                if bad:row['dense_rejection']=bad;continue
                ex=strict_geometry(cs,mesh,ds,pairs,fixed);row['directed']=ex
                if any(Q(x['tau2_kappa2'][1])>=1 for x in ex['original_twenty']) or any(Q(x['defect'][1])>=0 for x in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                cw=sample(cs,*RULE);ncdf=distribution(cw,reference,())[0]
                if ncdf['wasserstein']>cdf['wasserstein']+1.e-6:row['radial_distribution_rejection']=ncdf;continue
                st['accepted'].append(dict(type='spatial',physical_shape_changed=True,iteration=it,method=method,
                    trust=tr,line=scale,five=rr,actual_graph_schur=cg.bound,reoptimized_path=row.get('reoptimized_finite_path_slack'),
                    initial_wasserstein=cdf['wasserstein'],wasserstein=ncdf['wasserstein'],old_peak=near_peak(dense),new_peak=near_peak(ds)))
                S,w,cdf,prior,original,sw,radius,phases,dense,strict=cs,cw,ncdf,rr,p,sp,rd,ph,ds,ex
                checkpoint();save();gained=True;break
            if not gained:break
        st.update(complete=True,final_five=prior,final_distribution=cdf,final_strict=strict,final_phase=phases)
    except Exception as exc:
        st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],final=st.get('final_five'),
                   iterations=[dict(invariants=r.get('initial_invariants'),slack=r.get('dual_initial'),physical=len(r['physical_trials']),
                                    material=len(r['material_trials'])) for r in st['iterations']]),default=native_json,allow_nan=False,separators=(',',':')),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run',
              'radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','out43','registration','graph_parent','graph_sha','out'):
        parser.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
