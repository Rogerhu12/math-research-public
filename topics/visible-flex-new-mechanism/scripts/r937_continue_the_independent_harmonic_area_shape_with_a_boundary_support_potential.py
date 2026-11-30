"""Continue independently from the accepted 43rd physical strip step and optimize the angular potential."""
import argparse
import io
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from r937_follow_the_radial_harmonic_area_distribution_on_the_independent_forty_two_step_surface import (
    restore,CHILD,RULE,Dictionary,PortionAffine,SIZES,Grid,DualTest,Frozen,checked,member,closed,merit,proposal,Bundle,near_peak,
    TerminalObserver,PhysicalSurvey,fixed_labels,band_labels,CURVATURE,geometry_ok,strict_geometry,
    actual_contact_rows,save_state,native_json,fixed_latitudes,Sites,phase_metric,phase_ok,target_measure,distribution,
    one_adjoint,sample,witness_step)
from r937_positive_meridian_arclength_maps_on_the_actual_material_labels import Meridian,map_check
from r937_positive_triangular_coordinates_from_full_normal_circles import Chain
from r937_boundary_path_support_graph_and_smooth_inverse_angles import Graph,smooth,AngularInverse
from r937_normal_circle_shooting_and_spatial_quadratics_after_the_actual_meridian_registration import (
    PARENT44,physical_debts,physical,serialize as serialize_base,score)


BRANCH43='2c8fa98015983f87e760592d4ca61b700513f5beb57398626b52aac81824aaa7'


def load_actual(a):
    W,S,C,p41,p42,_=restore(a)
    with checked(a.out43,BRANCH43) as z:
        current=json.loads(member(z,'summary.json'))
        if current['parent_sha256']!=CHILD or current['physical_parent_steps']!=42 or not current['complete'] or len(current['accepted'])!=1:
            raise ValueError('wrong outgoing independent 43-step branch')
        with np.load(io.BytesIO(member(z,'current-physical-strip-coefficients.npz')),allow_pickle=False) as f:
            if str(f['parent_sha256'])!=CHILD or not np.array_equal(f['origin'],S.g.pivots) or not np.array_equal(f['endpoints'],[(str(a),str(b)) for a,b in S.g.intervals]):
                raise ValueError('independent strip basis mismatch')
            S=S.with_q(f['q'].copy())
        with np.load(io.BytesIO(member(z,'solved-harmonic-fields-on-the-outgoing-shape.npz')),allow_pickle=False) as f:
            saved=dict(r=f['r'].copy(),theta=f['theta'].copy(),primal=f['constant'][:,None].copy(),
                 conjugate=f['angle_radians'][:,None].copy(),winding=np.array([2*np.pi]))
    with checked(a.registration,PARENT44) as z:
        doc=json.loads(member(z,'summary.json'))
        if doc['base_spatial_steps']!=43 or not doc['complete'] or [q['type'] for q in doc['accepted']]!=['material registration','spatial']:
            raise ValueError('unexpected external material-map donor')
        with np.load(io.BytesIO(member(z,'actual-current-registered-shape.npz')),allow_pickle=False) as f:
            l,r=f['meridian_endpoints'];knots=f['meridian_knots'].copy();co=f['meridian_coefficients'].copy()
    return W,S,C,p41,current,saved,(l,r,knots,co)


def serialized(x):
    if isinstance(x,AngularInverse):return dict(type='inverse angular',chart=serialize_base(x.chart))
    if isinstance(x,Chain):return dict(type='composition',first=serialized(x.inner),second=serialized(x.outer))
    return serialize_base(x)


def main(a):
    W,S,C,p41,last43,saved,d=load_actual(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    l,r,knots,co=d;warp=Meridian(l,r,knots,0*co)
    grids=[Grid(S,dual,*q) for q in SIZES]+fixed_latitudes(S,C,M,p41['final_actual'])
    sites=[Sites(z,C,M) for z in grids];fast=[Sites(z,C,M,5 if i<3 else 3) for i,z in enumerate(grids)]
    st=dict(complete=False,base_physical_steps=43,lineage='independent radial harmonic area',parent=BRANCH43,
            borrowed_registration_only=PARENT44,accepted=[],radial=[],path_graph=[],spatial=[],continuous_metric=False,continuous_reach=False)
    def save():save_state(a.out/'summary.json',st)
    def operand():
        np.savez_compressed(a.out/'current-original-strip-coefficients.npz',q=S.q,pivots=S.g.pivots,physical_parent=BRANCH43)
        save_state(a.out/'current-registered-coordinate-map.json',serialized(warp))
    def read(model,reg,sites):return [z.at(model,C,reg,False).score() for z in sites]
    def eligible(new,ref):
        return merit(new,ref) and all(x['eta']<=y['eta']+1.e-5 for x,y in zip(new,ref,strict=True))
    try:
        prior=read(S,warp,sites);cheap=read(S,warp,fast)
        if any(abs(x[k]-y[k])>1.e-7 for x,y in zip(prior,last43['final_metric'],strict=True) for k in ('rms','eta')):
            raise ArithmeticError('wrong material baseline on the independent branch')
        w=sample(S,*RULE,data=saved);ref=target_measure(16)
        original=distribution(w,ref,())[0]
        if abs(original['wasserstein']-last43['final_distribution']['wasserstein'])>1.e-8:raise ArithmeticError('wrong harmonic data')
        st['initial_metric']=prior;st['initial_distribution']=original;operand();save()
        obs=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        base,sw,radius=physical(S,C,warp,obs);phases=phase_metric(S,C,M,warp)
        candidates=[];ranks=[]
        for factor in (.45,.72,1.,1.30,1.60,1.90):
            try:rad=Meridian(l,r,knots,co*factor)
            except ValueError:continue
            cr=read(S,rad,fast);row=dict(factor=factor,coarse_eta=[x['eta'] for x in cr],radial_floor=str(rad.floor))
            st['radial'].append(row);ranks.append((score(cr),rad,row))
        tested=[]
        for _,rad,row in sorted(ranks,key=lambda v:v[0])[:3]:
            rr=read(S,rad,sites);row['five']=rr;tested.append((score(rr),rad,row))
            if eligible(rr,prior):candidates.append((score(rr),rad,row,rr))
        if tested:_,rad,row=min(tested,key=lambda v:v[0])
        else:rad, row=warp,dict(factor=0.)
        graph=Graph(S,C,rad,M,43,36);st['graph_pointwise_schur_lower']=graph.bound;save()
        # Choose tolerances from the actual Schur floor; graphs and fitted
        # curves are independent proposals and carry no continuum exclusion.
        left=max(.18,graph.bound+2.e-5);right=.985
        history=[];allfits=[];solved=0
        if left<right:
            for j in range(8):
                eta=right if j==0 else (left+right)/2
                f,report=graph.solve(eta);history.append(report)
                if f is None:
                    left=eta
                    if j==0:break
                    continue
                right=eta;solved+=1
                if j==0 or j>=3:
                    for m,fit in smooth(graph,f):
                        join=Chain(m,rad);cr=read(S,join,fast)
                        allfits.append((score(cr),join,dict(type='path support',factor=row['factor'],graph_eta=eta,**fit)))
                    if solved>=3 and len(allfits)>=16:break
        st['path_graph']=history;st['angular_fits']=[];save()
        for _,join,meta in sorted(allfits,key=lambda v:v[0])[:5]:
            rr=read(S,join,sites);meta['five']=rr;st['angular_fits'].append(meta)
            if eligible(rr,prior):candidates.append((score(rr),join,meta,rr))
        for _,nxt,meta,rr in sorted(candidates,key=lambda v:v[0])[:6]:
            signed=map_check(S,C,nxt);meta['signed']=signed
            if not all(z['passed'] for z in signed):continue
            p,sp,rd=physical(S,C,nxt,obs)
            if not geometry_ok(p,sp,base,sw):meta['geometry_rejection']=physical_debts(p,base,sp,sw);continue
            ph=phase_metric(S,C,M,nxt)
            if not phase_ok(ph,phases):meta['phase_rejection']=ph;continue
            warp,prior,base,sw,radius,phases=nxt,rr,p,sp,rd,ph
            st['accepted'].append(dict(type='registration',physical_shape_changed=False,method=meta.get('type','transferred radial'),
                    donor_factor=meta['factor'],five=prior));operand();save();break
        with checked(a.true_peaks,CURVATURE) as z:hist=json.loads(member(z,'summary.json'))
        fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
               for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        labels=fixed_labels(W.parent.base.edges,12,128);idx={v:i for i,v in enumerate(labels)}
        six=[(idx[tuple(map(Q,z['source']))],idx[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,x) for x in (labels,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
        dense=[v.dense(S,radius) for v in surveys];strict=last43['final_strict']
        for it in range(2):
            cdf,ff=distribution(w,ref);_,witness=ff[0];J,g=one_adjoint(S,w,ref,witness)
            # These are the same 84 coefficient directions as the parent. The
            # witness depends on the current CDF and gets a fresh signed replay.
            rng=np.random.default_rng(9374391+it);dt=rng.normal(size=S.q.shape);dt/=np.linalg.norm(dt)
            ad=float(g@dt.ravel());fd=[]
            for e in (1.e-5,2.5e-6):
                vals=[]
                for sg in (-1.,1.):
                    cs=S.with_q(S.q+sg*e*dt)
                    vals.append(one_adjoint(cs,sample(cs,*RULE),ref,witness,False))
                vd=(vals[1]-vals[0])/(2*e);fd.append(abs(vd-ad)/max(1.e-4,abs(ad)))
            rec=dict(iteration=it,current_distribution=cdf,derivative_relative_errors=fd,attempts=[]);st['spatial'].append(rec)
            gr=[q.at(S,C,warp,True) for q in sites];groups=[q.bundle() for q in gr]
            for j,ds in enumerate(dense):
                b,ch,_=actual_contact_rows(S,ds,six if j==0 else [],0);groups+=b
                if not all(z['passes'] for z in ch):raise ArithmeticError('signed contact derivative failed')
            pool=[];seen=set()
            for step in (.002,.008,.025,.05):
                opts=[(tag,proposal(groups,0,step,step,tag)[0]) for tag in ('strain','both')]
                if min(fd)<8.e-4:opts.append(('radial-area',witness_step(groups,g,step,0.)))
                for tag,v in opts:
                    if v is None:continue
                    for scale in (1.,.5,.25,.125,.0625,.03125):
                        dq=scale*v.reshape(S.q.shape);k=dq.tobytes()
                        if k in seen:continue
                        seen.add(k);rr=[x.score(dq) for x in gr]
                        if eligible(rr,prior):pool.append((score(rr)+float(g@dq.ravel()),tag,step,scale,dq,rr))
            gained=False
            for _,tag,step,scale,dq,quick in sorted(pool,key=lambda v:v[0])[:12]:
                cs=S.with_q(S.q+dq);rr=read(cs,warp,sites)
                row=dict(method=tag,step=step,scale=scale,five=rr);rec['attempts'].append(row);save()
                if max(abs(x[k]-y[k]) for x,y in zip(rr,quick,strict=True) for k in ('eta','rms'))>3.e-8:raise ArithmeticError('affine strip mismatch')
                if not eligible(rr,prior):row['reject']='full fixed metric';continue
                p,sp,rd=physical(cs,C,warp,obs)
                if not geometry_ok(p,sp,base,sw):row['geometry_rejection']=physical_debts(p,base,sp,sw);continue
                ph=phase_metric(cs,C,M,warp)
                if not phase_ok(ph,phases):row['phase_rejection']=ph;continue
                ds=[v.dense(cs,rd) for v in surveys]
                bad=[(j,k,z.stats[k],v.stats[k]) for j,(z,v) in enumerate(zip(ds,dense,strict=True))
                     for k,bar in (('curvature',1.),('ball_defect',0.)) if z.stats[k]>max(bar,v.stats[k])+5.e-5]
                if bad:row['dense_rejection']=bad;continue
                ex=strict_geometry(cs,surveys,ds,six,fixed);row['directed']=ex
                if any(Q(i['tau2_kappa2'][1])>=1 for i in ex['original_twenty']) or any(Q(i['defect'][1])>=0 for i in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                cw=sample(cs,*RULE);new=distribution(cw,ref,())[0]
                if new['wasserstein']>=cdf['wasserstein']-1.e-7:row['distribution_rejection']=new;continue
                st['accepted'].append(dict(type='spatial',method=tag,trust=step,line=scale,old_distribution=cdf,new_distribution=new,
                                           five=rr,old_peak=near_peak(dense),new_peak=near_peak(ds)))
                S,w,prior,base,sw,radius,phases,dense,strict=cs,cw,rr,p,sp,rd,ph,ds,ex;operand();save();gained=True;break
            if not gained:break
        st.update(complete=True,final_five=prior,final_distribution=distribution(w,ref,())[0],final_strict=strict,final_phase=phases)
        np.savez_compressed(a.out/'outgoing-physical-harmonic-pair.npz',r=w['r'],theta=w['theta'],constant=w['corrections'][:,0],
                            angle_radians=w['corrections'][:,1],energies=w['energy'])
    except Exception as e:
        st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],
                final=st.get('final_five'),distribution=st.get('final_distribution'),graph=st.get('path_graph')),
                allow_nan=False,default=native_json,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run',
              'radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','out43','registration','out'):
        parser.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
