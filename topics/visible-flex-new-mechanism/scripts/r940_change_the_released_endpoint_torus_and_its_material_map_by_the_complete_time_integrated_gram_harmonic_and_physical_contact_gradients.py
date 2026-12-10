"""Update the actual physical return using a joined full tensor, harmonic and shape derivative."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from affine_conformal_rows import DEN
from fixed_spatial_torus_full_Gram_Gauss_Newton import (load_world,load_actual,accepted,Projector,Frozen,digest,Basis,points,SH,quadrature_weights,unique_rows,context_at,stats,Values,mix,SectionDerivative,spectrum_rows,extended,temporal_support,motions,material,price,sample_H,class_directions,period_record,distances,ticks,material_ticks,det_margin,ND,preserved,report)
from actual_released_physical_bridges_and_terminal_periods import JointTarget
from full_tensor_harmonic_and_contact_operator import augmented,optimal_increment_frames
from selected_embedded_reference import frame
from projected_harmonic_tensor_control_space import correction

def independent_period_prices(p,quarter):
    from math import gcd
    from directed_energy_pairs import measure,distance,toplambda
    z=json.loads((p/'certified_quarter_marked_harmonic_matrices.json').read_text())
    if z['physical_branch']!='accepted_fixed_product_step':raise ArithmeticError('quarter matrix source')
    for k in (0,164):
        if digest(quarter[k])!=z['physical_hashes'][str(k)]:raise ArithmeticError('quarter endpoint matrix hash')
    A,B=[list(map(arb,z['H'][str(k)])) for k in (0,164)]
    bound=distance(A,B)[1].upper();rr=(bound*max(B[0].upper(),B[2].upper())*(A[0]+A[2])).upper()
    # det(H_A)=1 gives lambda_min(H_A)>=1/tr(A_trial) directly.
    n=0
    while not arb((n+1)**2)>rr:n+=1
    vectors=[(a,c) for a in range(-n,n+1) for c in range(-n,n+1) if gcd(a,c)==1 and not arb(a*a+c*c)>rr]
    lower=bound;upper=bound;mode=None;count=0
    for a,c in vectors:
        if a<0 or (a==0 and c<0):continue
        for b,d in vectors:
            if abs(a*d-b*c)!=1:continue
            count+=1
            u=a*a*A[0]+2*a*c*A[1]+c*c*A[2]
            v=a*b*A[0]+(a*d+b*c)*A[1]+c*d*A[2]
            w=b*b*A[0]+2*b*d*A[1]+d*d*A[2]
            t=u*B[2]+w*B[0]-2*v*B[1]
            lo=toplambda((t/(measure(A)*measure(B))).lower()).lower()
            hi=toplambda(t.upper()).upper()
            if lo<lower:lower=lo;mode=[a,b,c,d]
            upper=min(upper,hi)
    required=(lower*999999/1000001).lower()
    def passes(i):
        x=arb(i)/1000000
        return ((1+x)**2/(1-x)**2).upper()<required and (1/(1-2*x*(1/(1-x)+1/(1-x/5)))).upper()<required
    lo,hi=0,100000
    while lo+1<hi:
        mid=(lo+hi)//2
        if passes(mid):lo=mid
        else:hi=mid
    return dict(columns=len(vectors),dyadic_upper_for_column_norm_squared=str(rr),tested_modulo_common_minus=count,minimum_lower=str(lower),minimum_upper=str(upper),minimizing_lower_matrix=mode,
        necessary_product=str(required),hausdorff_floor_over_original_diameter_numerator=lo,hausdorff_floor_denominator=10000000)

def measured_physical_dilation(old,new,places,B):
    out=[]
    for j in (0,140,164,len(old)-1):
        a=B.jets(old[j]/DEN)[:,1:3];b=B.jets(new[j]/DEN)[:,1:3]
        L=np.linalg.inv(np.linalg.cholesky(a@a.swapaxes(-1,-2)));b=L@b
        ev=np.linalg.eigvalsh(b@b.swapaxes(-1,-2));k=np.sqrt(ev[:,1]/ev[:,0]);i=int(np.argmax(k))
        out.append(dict(knot=j,largest_sample=float(k[i]),material=places[i].tolist()))
    return out

def restore_selected_steps(p, manifest, K, layers, proof, proj, target, radius):
    current=K
    radii=[]
    for tag in manifest:
        record=json.loads((p/(tag+'_receipt.json')).read_text())
        with np.load(p/(tag+'_directions.npz')) as data:
            sha=digest(current)
            if record['previous_world_sha']!=sha or str(data['previous_sha'])!=sha:
                raise ArithmeticError(('unexpected physical predecessor',tag))
            if record['target_sha']!=target or str(data['target_sha'])!=target or record['chosen'] is None:
                raise ArithmeticError(('source fixed metric or missing physical acceptance',tag))
            chosen=record['trials'][int(record['chosen'])]
            layer_ticks=data['material_ticks'].copy()
            margins=det_margin(layer_ticks,radius)
            if chosen['geometry']>=1 or min(chosen['signed'])<=.3 or not arb(chosen['image'])>0 or np.min(margins)<=0:
                raise ArithmeticError(('source geometric or motion window',tag))
            current=proj.world(current,data['selected_ticks'])
            if digest(current)!=str(data['world_sha']) or digest(current)==sha:
                raise ArithmeticError(('accepted integer field identity',tag))
            layers.append(layer_ticks)
        proof=record['endpoint']
        radii.append(str(proof['initial_physical_diameter']))
    return current,proof,radii


def main(history=(), continue_frozen=False, physical_seed=None):
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    seed,ts,g,oldt=load_world();old,_,_,_,_=accepted();(half,_,_,_),_,_=load_actual();proj=Projector()
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    original=Frozen(p,seed,old,half,ts,g,prior)
    f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    quarter=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    if quarter['selected']!=2:raise ArithmeticError('certified quarter predecessor')
    K=proj.world(half,f['selected_ticks']);layers=[prior,f['material_ticks']];proof=quarter['actual_new_endpoint']
    certified_quarter=K
    # The two directed integrals and their full integer marking enumeration were completed
    # in the preceding run before its first global adjoint was called.
    im=dict(previous_run=48456245026,columns=32,tested_modulo_common_minus=116,
            minimum_lower='1.16569644767906',minimum_upper='1.16576094338868',
            hausdorff_floor_over_original_diameter_numerator=34786,hausdorff_floor_denominator=10000000)
    print('existing two true directed matrices under independent unimodular markings',im,flush=True)
    first=json.loads((p/'the_physical_full_three_gram_gauss_newton_correction_relative_to_one_fixed_positive_spatial_section_metric.json').read_text())
    if first['chosen'] is not None or first['previous_world_sha']!=digest(K):raise ArithmeticError('input is not the actual unaccepted first GN')
    br=json.loads((p/'prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json').read_text())
    ar=np.load(p/'the_changed_torus_bridges_and_both_released_endpoints_with_the_complete_accepted_integer_world_if_any.npz')
    if br['physical_parent']!=digest(K) or str(ar['physical_parent'])!=digest(K):raise ArithmeticError('released-endpoint parent')
    if br['selected'] is not None:
        K=ar['selected_full_integer_world'];proof=br['accepted_endpoint']
        if digest(K)!=br['selected_sha'] or digest(K)!=str(ar['selected_world_sha']):raise ArithmeticError('accepted bridge physical world')
    geo_time=ar['geometry_time']
    ref=original
    if br['frozen_target']!=original.sha:
        ref=JointTarget(original,p/'full_positive_additive_static_tensor_on_the_accepted_registered_quarter_step.npz',g['astar'],br['candidate_joint_target_index'])
    if br['frozen_target']!=ref.sha:raise ArithmeticError('fixed target identity')
    K,proof,radii=restore_selected_steps(p,history,K,layers,proof,proj,ref.sha,g['locks'].radius)
    seed_details=None
    if physical_seed is not None:
        K,seed_details=physical_seed(p,K,ref.sha)
    g['proof']=proof;g['D']=float(arb(proof['initial_physical_diameter']).upper())
    A=Basis(points((97,109),.437),*SH,1);g['BA']=A
    qheld=unique_rows(np.vstack((points((41,49),.417),points((53,59),.613),g['q'][::2])))
    g['held_quadrature_weights']=quadrature_weights(qheld,points((53,59),.613))
    Lwide=np.linalg.inv(np.linalg.cholesky(ref.at(qheld)))
    pre=np.unique(np.r_[ts[::6],ts[[0,1,2,3,23,140,144,164,168,192,193,194,292,-1]],(np.arange(43)+.43)/43])
    _,hotq,hott=stats(K,ts,g,layers,pre,qheld,A,Lwide)
    inds=[]
    for i in np.argsort(-hotq):
        if all(np.linalg.norm((qheld[i]-qheld[k]+.5)%1-.5)>.105 for k in inds):inds.append(int(i))
        if len(inds)==5:break
    centers=qheld[inds];coframe_time=np.unique(np.r_[ts,pre])
    if continue_frozen:
        coframes=[]  # This pass consumes only the complete tensor and world derivatives.
    elif history:
        actual=np.stack([frame(K,ts,t,context_at(g,ts,t,layers),centers,A)[0] for t in coframe_time])
        gtensor=ref.at(centers);coframes=[];probes=dict(time=coframe_time,centers=centers,metric=gtensor,physical_parent=digest(K))
        for j in range(len(inds)):
            try:
                a,Ds,Rs,quality=optimal_increment_frames(actual[:,j],gtensor[j])
                probes['increments_'+str(j)]=Ds;probes['rotations_'+str(j)]=Rs
                coframes.append(dict(station=centers[j].tolist(),norm=a,**quality))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                coframes.append(dict(station=centers[j].tolist(),failed=str(exc)))
        np.savez_compressed(o/'actual_coframe_initializers_for_local_rank_two_bent_auxiliary_loads.npz',**probes)
        print('actual full-phase spatial coframe initialization',coframes,flush=True)
    else:
        previous_coframes=p/'actual_coframe_initializers_for_local_rank_two_bent_auxiliary_loads.npz'
        from shutil import copyfile
        with np.load(previous_coframes) as bank:
            if digest(K)!=str(bank['physical_parent']) or not np.array_equal(centers,bank['centers']) or not np.array_equal(coframe_time,bank['time']):
                raise ArithmeticError('coframe bank belongs to different material sites or physical parent')
            coframes=[dict(station=x.tolist(),increment_array='increments_'+str(i)) for i,x in enumerate(centers)]
            if any(('rotations_'+str(i) not in bank or 'increments_'+str(i) not in bank) for i in range(len(centers))):
                raise ArithmeticError('partial increment bank')
        copyfile(previous_coframes,o/previous_coframes.name)
        print('restored the exact completed coframe bank from run 48456245026',coframes,flush=True)
    additional=hott.argsort()[-8:] if history else []
    q=unique_rows(np.vstack((points((21,25),.37),qheld[np.argsort(-hotq)[:96]])))
    g['area_quadrature_weights']=quadrature_weights(q,points((21,25),.37))
    g['q']=q;g['Hinv']=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    spots=f['actual_hotspots'];geo=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),spots[:,1:3])));g['BG']=Basis(geo,*SH,2)
    wide=dict(g,BG=Basis(unique_rows(np.vstack((geo,points((61,67),.749)))),*SH,2),q=qheld,Hinv=Lwide)
    peak_times=pre[np.argsort(-hott)[:12]]
    peak_indices=[np.argmin(abs(ts-t)) for t in peak_times]
    required=[0,1,2,3,23,24,139,140,141,144,168,191,192,193,194,195,227,230,235,292,327,-1]
    nodes=np.unique(np.concatenate((ts[::10],ts[required],ts[[328]] if continue_frozen else ts[:0],ts[peak_indices])))
    work=np.unique(np.r_[nodes,(np.arange(41)+.537)/41,spots[np.argsort(-spots[:,3])[:10],0],pre[np.asarray(additional,dtype=int)]])
    test=np.unique(np.r_[ts,oldt,(np.arange(93)+.487)/93])
    gt=np.unique(np.r_[work,ts[::3],geo_time,(np.arange(53)+.655)/53]);hg=(39,45);H=ref.period(hg)
    HH=sample_H(K,ts,work,g['BH'],g['hgrid']);Hsmall=ref.period(g['hgrid'])
    vs=class_directions(HH,Hsmall);_,ev=eigh(HH[-1],HH[0]);vs=np.vstack((vs,ev.T));vs/=np.linalg.norm(vs,axis=1)[:,None]
    if continue_frozen:
        where=np.flatnonzero(work==ts[328])
        if len(where)!=1:raise ArithmeticError('missing late marked knot')
        _,direction=eigh(HH[where[0]],HH[0])
        vs=np.vstack((vs,direction.T/np.linalg.norm(direction.T,axis=1)[:,None]))
    vref=np.log(np.einsum('ij,jk,ik->i',vs,Hsmall,vs))
    st=[];rows=[];ends=[];audits=[]
    for i,t in enumerate(work):
        a=context_at(g,ts,t,layers);v=Values(mix(ts,t,K),t,a,proj);J=SectionDerivative(K,ts,t,a,v,proj)
        if i in (0,len(work)//2,len(work)-1):audits.append(J.audit(940+i))
        e,de=spectrum_rows(K,ts,a,t,v);k,dk,_,_=v.geometric();h,dh=v.periods(vs)
        if i==0:d,dd,_=v.diam()
        else:d=np.zeros(1);dd=np.zeros((1,ND))
        rows.append((temporal_support(ts,t,nodes),(e,k,d,h),(de,extended(dk),extended(dd),extended(dh))))
        if i in (0,len(work)-1):ends.append(v)
        J.compress();st.append(J)
    motion=[(v,a,b,min(lim,.5*(v+.3003))) for v,a,b,lim in motions(ends,proj)]
    dirs=[];ls=[]
    for power,hweight,gweight in ((.5,1.45,.55),(3.,2.65,.95)):
        u,meta=augmented(st,rows,motion,ts,nodes,vref,power,hweight,gweight);dirs.append(u);ls.append(meta)
        print('tensor + marked moduli + endpoint contrast + geometry least squares',meta,flush=True)
    dx,qp,qp_raw=correction(rows,motion,st,ts,nodes,vref,dirs,.0075);del st,rows
    checkpoint=o/'partial_period_and_metric_directions_before_physical_line_search.npz'
    np.savez_compressed(checkpoint,**qp_raw,nodes=nodes,direction=dx,full_integrated_directions=np.stack(dirs),physical_parent=digest(K),frozen_target=ref.sha)
    print('period-informed constrained direction',qp,flush=True)
    def env(c,ls):
        a=dict(c);a['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,ls));return a
    workgeo=price(K,ts,gt,env(wide,layers),())[0];basegeo=float(workgeo[:,2:4].max())
    bh=Basis(points(hg),*SH,1)
    def hscore(Y):
        U=sample_H(Y,ts,gt,bh,hg);return [float(distances(U,H).max()),*period_record(U,gt,ts),float(distances(U[-1:],U[0])[0])]
    before=stats(K,ts,g,layers,test,qheld,A,Lwide)[0];hb=hscore(K)
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    original_L=np.linalg.inv(np.linalg.cholesky(original.at(qheld))) if ref is not original else Lwide
    old_metric=stats(K,ts,g,layers,test,qheld,A,original_L)[0] if ref is not original else before
    qm=points((53,61),.421);dilation_basis=Basis(qm,*SH,1)
    parent_dilation=measured_physical_dilation(certified_quarter,K,qm,dilation_basis)
    trials=[];sel=None;ep=None
    raw=dict(**qp_raw,nodes=nodes,direction=dx,full_integrated_directions=np.stack(dirs),previous_sha=digest(K),target_sha=ref.sha,
        work_material=q,work_time=work,held_material=qheld,held_time=test,geometry_time=gt,base_geometry=workgeo)
    for gain in ((.375,.1875,.09375,.046875,.0234375,.01171875) if continue_frozen else (1.,.5,.25,.125,.0625,.03125)):
        if not qp['feasible'] or abs(dx).max()<1e-9:break
        C=ticks(ts,nodes,dx[:,:ND],gain);M=material_ticks(ts,nodes,dx[:,ND:],gain);Y=proj.world(K,C);nextls=layers+[M]
        margins=det_margin(M,g['locks'].radius)
        if np.min(margins)<=0:
            trials.append(dict(gain=gain,margins=margins,material_regular=False));continue
        quick=stats(Y,ts,g,nextls,pre,qheld,A,Lwide)[0];hh=hscore(Y);u=dict(gain=gain,forecast=quick,period=hh,margins=margins,measured_cumulative_dilation=measured_physical_dilation(certified_quarter,Y,qm,dilation_basis));trials.append(u)
        print('actual candidate and endpoint-class prices',gain,quick,hh,flush=True)
        if quick['peak']>before['peak']+1e-5 or (not continue_frozen and quick['rms']>before['rms']+.002) or hh[0]>=hb[0] or hh[1]>=hb[1]:continue
        val=stats(Y,ts,g,nextls,test,qheld,A,Lwide)[0];u['held']=val
        if val['peak']>=before['peak']-1e-7 or (not continue_frozen and val['rms']>=before['rms']-1e-7):continue
        old=stats(Y,ts,g,nextls,test,qheld,A,original_L)[0] if ref is not original else val
        u['original_fixed_tensor']=old
        if old['peak']>old_metric['peak']+1e-7 or hh[-1]>hb[-1]+1e-7:continue
        end=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,proof)
        dd=float(arb(end['initial_physical_diameter']).upper());ss=[float(arb(a['lower']).lower()) for a in end['signed']]
        geom=price(Y,ts,gt,env(wide,nextls),())[0];k=float(geom[:,2:4].max()*dd/g['D'])
        u.update(geometry=k,diameter=dd,signed=ss,image=end['image_motion'])
        if k<1 and min(ss)>.3 and arb(end['image_motion'])>0:
            sel=len(trials)-1;ep=end;raw.update(selected_ticks=C,material_ticks=M,selected_geometry=geom,world_sha=digest(Y));break
    np.savez_compressed(o/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz',**raw)
    checkpoint.unlink(missing_ok=True)
    info=dict(physical_seed=seed_details,accepted_history=list(history),history_initial_diameter_bounds=radii,local_auxiliary_coframes=coframes,independently_marked_original_pair=im,bridge_selection=br['selected'],parent_dilation_from_certified_quarter=parent_dilation,original_fixed_metric=old_metric,previous_world_sha=digest(K),target_sha=ref.sha,
        audit=audits,least_squares=ls,reduced_program=qp,base=before,geometry=basegeo,baseline_H=hb,
        trials=trials,chosen=sel,endpoint=ep,material_sites=len(qheld),held_times=len(test))
    report(o,'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json',info)
    print('true period-informed full three-Gram physical and registration step',audits,qp,before,hb,trials,sel,flush=True)
if __name__=='__main__':main()
