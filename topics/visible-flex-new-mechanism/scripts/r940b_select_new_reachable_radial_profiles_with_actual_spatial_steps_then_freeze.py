"""Continue B from its completed material-only decision with a coupled full shell and smooth target solve."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from r940b_full_spatial_minimax_and_two_true_material_maps_on_the_distributed_state import restore
from r940b_select_a_complete_positive_radial_metric_and_an_actual_spatial_shape import rules,cut
from r940b_released_radial_three_component_metric_and_shared_spatial_cones import Global,Material,Tables,gram,matrix,values,orientation
from r940b_joint_curvature_and_spectrum_on_the_smooth_radial_material_and_two_spatial_caps import directions
from r940b_frozen_radial_metric_intrinsic_curvature_and_joint_whole_Cartesian_jet_fits import characteristics,fit,reference_check
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import parent
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import MATERIAL
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


@measured('B_finite_true_signed_three_Gram_trials_from_shared_sparse_tangent_fields')
def candidates(ops,co,mat,sp,tables,it):
    allq=[];rows=[]
    for x,dq in ops:
        for a,b in (((1.,1.),(1.,.5),(1.,0.),(.5,1.)) if np.any(dq) else ((1.,0.),)):
            for gain in (1.,.52,.24,.095,.035,.012):
                q=co+gain*b*dq
                if mat.positive(q):allq.append((gain*a,gain*b,x,dq))
    for group in tables.parts:
        group_eta=np.full(len(allq),-np.inf);group_site=[None]*len(allq)
        for k,t,p,A,P,M0 in group:
            for first in range(0,len(t),1800):
                sl=slice(first,first+1800);tt,pp,AA,B=t[sl],p[sl],A[sl],P[sl]
                raw=sp.at(k,tt,pp);g0=np.sum(reference_rows(k,tt,pp)**2,axis=2)
                s1=orientation(k)/np.sqrt(g0[:,0]);s2=1/np.sqrt(g0[:,1])
                cache={};fixed=matrix(B,co);base=gram(AA)
                for j,(hs,hm,x,dq) in enumerate(allq):
                    token=id(x)
                    if token not in cache:
                        change=np.stack(((raw[1]@x)*s1[:,None],(raw[2]@x)*s2[:,None]),axis=1)
                        mixed=change@AA.swapaxes(1,2);Q=B@dq
                        cache[token]=(mixed+mixed.swapaxes(1,2),gram(change),Q)
                    mixed,quadratic,Q=cache[token];H=base+hs*mixed+hs**2*quadratic
                    a=fixed[:,0,0]+hm*Q[:,0];b=fixed[:,0,1]+hm*Q[:,1];d=fixed[:,1,1]+hm*Q[:,2]
                    det=a*d-b*b
                    tr=(H[:,0,0]*d+H[:,1,1]*a-2*H[:,0,1]*b)/det
                    prod=(H[:,0,0]*H[:,1,1]-H[:,0,1]**2)/det
                    gap=np.sqrt(np.maximum(0.,tr*tr-4*prod))
                    err=.5*np.maximum(abs(tr-gap-2),abs(tr+gap-2))
                    m=int(np.argmax(err))
                    if err[m]>group_eta[j]:group_eta[j]=float(err[m]);group_site[j]=(k,float(tt[m]),float(pp[m]))
        rows.append((group_eta,group_site))
    records=[]
    for j,(hs,hm,x,dq) in enumerate(allq):
        e=[float(pair[0][j]) for pair in rows]
        records.append((max(e),j,e))
    return allq,sorted(records),[dict(eta=e,sites=s) for e,s in rows]


def reference_rows(k,t,p):
    from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
    return reference(k,t,p,False)[:,1:3]


def frozen(w,a,mat,co,gs,design,out):
    out.mkdir(parents=True,exist_ok=True);frozen_co=co.copy()
    st=dict(complete=False,fixed_material=design['proposed_material_identity'],source_of_joint_design=46469808465,material_selected_in_this_run=True,
            prior_design_history=design['accepted_design_updates'],accepted=[],rounds=[],continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        pp=out/'summary.partial';pp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        pp.replace(out/'summary.json');np.savez_compressed(out/'r940b-new-frozen-metric-and-the-complete-spatial-continuation.npz',**a)
    try:
        for i in range(3):
            gs=gs+[parent.Rule(97+8*i,223+16*i,.571+.018*i).blocks]
            before=Tables(w,mat,gs,[]);rr=before.results(co);raw=simple(w,gs);geometry=enlarged(w,raw,109+2*i)
            if i==0:
                discrepancy=reference_check(w,mat,co,gs)
                if not np.isfinite(discrepancy) or discrepancy>1e-8:raise ArithmeticError('inconsistent frozen radial frame')
                st['initial']=dict(geometry=geometry,rows=rr,frame_error=discrepancy);save()
            edges=cut(19+3*i);n=10+2*i;sp=Global(edges,n)
            vec,info=fit(w,sp,mat,co,[gs[j] for j in (0,1,4,5,-1)],geometry['sampled_D'],i)
            val,rank,_=candidates([(x,0*co) for x in vec],co,mat,sp,before,i)
            rec=dict(model=info,ranked=rank,measurements=[]);st['rounds'].append(rec);save();accepted=False
            for eta,j,each in rank:
                if eta>=max(z['eta'] for z in rr)-2e-6 or len(rec['measurements'])>=8:break
                gain,_,x,_=val[j];candidate=Applied(w,[Field(sp,x)],[gain])
                direct=Tables(candidate,mat,gs,[]).results(co);r=simple(candidate,gs)
                geom=enlarged(candidate,r,109+2*i);other=geometry_all_angles(candidate,r)
                diff=max(abs(z['eta']-e) for z,e in zip(direct,each,strict=True))
                if diff>2e-7:raise ArithmeticError('incompatible finite fixed reconstruction')
                rec['measurements'].append(dict(gain=gain,direct=direct,geometry=geom,alternate=other))
                if not (geom['passed'] and other['passed']):continue
                w=candidate;accepted=True;k=str(i);a['frozen_jet_edges_'+k]=edges;a['frozen_jet_count_'+k]=n;a['frozen_jet_co_'+k]=gain*x
                st['accepted'].append(dict(spatial=True,material=False,error=eta,gain=gain));save();break
            if not accepted:break
        h=parent.Rule(121,277,.683).blocks;st['held_out']=Tables(w,mat,[h],[]).results(co)[0]
        st['geometry']=enlarged(w,simple(w,gs+[h]),125)
        st.update(complete=True,frozen_unchanged=np.array_equal(frozen_co,co))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','fixed_material','accepted','held_out','geometry','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


def main(source,out):
    f=next(source.rglob('r940b-released-radial-design-and-physical-state.npz'));prior=json.loads(f.with_name('summary.json').read_text())
    if (prior.get('original_frozen_B')!=MATERIAL or not prior.get('complete') or prior.get('accepted_new_target_for_separate_fixed_metric_followup') or
        prior.get('previous_checkpoint_exclusive_ns')!=52124326694 or prior['exclusive_scientific_ns']!=40630393315 or
        len(prior['accepted_design_updates'])!=1 or prior['accepted_design_updates'][0]['spatial']):
        raise ValueError('expected the completed real one-design, seven-spatial B source')
    w,a=restore(f);mat=Material(a['design_radial_edges']);co=a['design_radial_controls'].copy()
    directory=out/'design';directory.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,source_run=46469808465,original_frozen_B=MATERIAL,prior_proposal=prior['accepted_design_updates'],
        rounds=[],accepted_design_updates=list(prior['accepted_design_updates']),accepted_new_target_for_separate_fixed_metric_followup=False,
        continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        pp=directory/'summary.partial';pp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        pp.replace(directory/'summary.json');np.savez_compressed(directory/f.name,**a)
    try:
        gs=rules()+[parent.Rule(89,211,.57).blocks];kind={k for group in gs for k,t,p,g in group}
        raw=simple(w,gs);geo=enlarged(w,raw,97);alt=geometry_all_angles(w,raw)
        baseline=Tables(w,mat,gs,[]);rr=baseline.results(co);zero=baseline.results(0*co)
        if abs(zero[-1]['eta']-prior['original_material_holdout']['eta'])>2e-7:raise ValueError('source material/shape readback mismatch')
        st['initial']=dict(geometry=geo,alternate=alt,design=rr,original=zero);save()
        for it in range(3):
            edges=cut(14+it*3);modes=8+2*it;sp=Global(edges,modes)
            dirs,model=directions(w,sp,mat,co,[gs[0],gs[1],gs[4],gs[5]],geo['tau'],it)
            val,rank,reads=candidates(dirs,co,mat,sp,baseline,it)
            base=max(v['eta'] for v in rr);record=dict(model=model,ranked=rank,all_true_metric_sites=reads,physical=[])
            st['rounds'].append(record);save();picked=None
            for eta,j,each in rank:
                if eta>=base-2e-5 or len(record['physical'])>=8:break
                hs,hm,x,dq=val[j];candidate=Applied(w,[Field(sp,x)],[hs])
                actual=simple(candidate,gs);gg=enlarged(candidate,actual,97);other=geometry_all_angles(candidate,actual)
                real=Tables(candidate,mat,gs,[]);q=co+hm*dq;new=real.results(q)
                discrepancy=max(abs(a0['eta']-b0) for a0,b0 in zip(new,each,strict=True))
                if discrepancy>2e-7:raise ArithmeticError('finite sparse tangent replay differs from direct full two jets')
                old=real.results(0*q);cc=characteristics(mat,q,kind,gg['sampled_D'])
                row=dict(index=j,eta=eta,spatial_gain=hs,material_gain=hm,original=old,selected=new,geometry=gg,
                         alternate=other,curvature=cc,replay_error=discrepancy)
                record['physical'].append(row)
                if gg['passed'] and other['passed']:
                    picked=(w,co,candidate,q,gg,other,new,real,old,cc,hs,hm,x,dq,eta);break
            if picked is None:record['reason']='this coupled tangent fit had no improving physically retained step';save();break
            _,_,w,co,geo,alt,rr,baseline,zero,cc,hs,hm,x,dq,eta=picked
            key=str(it);a['design_shape_edges_'+key]=edges;a['design_shape_angular_'+key]=modes;a['design_shape_co_'+key]=hs*x
            a['design_radial_controls']=co.copy()
            st['accepted_design_updates'].append(dict(spatial=True,material=bool(hm and np.any(dq)),eta=eta,space_gain=hs,material_gain=hm))
            save()
        h=parent.Rule(105,241,.613).blocks;test=Tables(w,mat,[h],[]);hold=test.results(co)[0];original=test.results(co*0)[0]
        cc=characteristics(mat,co,kind,geo['sampled_D']);phys=simple(w,gs+[h]);checked=enlarged(w,phys,107)
        st.update(complete=True,final=rr,original_final=zero,geometry=geo,holdout_geometry=checked,held_out=hold,held_original=original,
                  target_K=cc,candidate_material_holdout=rr[-1],selection_reason='comparison with retained original g on exactly this final spatial state')
        if (len(st['accepted_design_updates'])>1 and geo['passed'] and alt['passed'] and checked['passed'] and
            cc['curvature_times_current_tau_squared']<1 and max(v['eta'] for v in rr)<max(v['eta'] for v in zero)-.001 and hold['eta']<original['eta']-.001):
            st['accepted_new_target_for_separate_fixed_metric_followup']=True
            st['proposed_material_identity']=hashlib.sha256(b'R940B-released-profile-v1\0'+MATERIAL.encode()+mat.edges.astype('<f8').tobytes()+co.astype('<f8').tobytes()).hexdigest()
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','accepted_design_updates','accepted_new_target_for_separate_fixed_metric_followup',
            'proposed_material_identity','held_out','held_original','holdout_geometry','target_K','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)
    if st['accepted_new_target_for_separate_fixed_metric_followup']:
        SCIENCE.clear();frozen(w,a,mat,co,gs,st,out/'fixed')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('source',type=Path);parser.add_argument('out',type=Path)
    args=parser.parse_args();main(args.source,args.out)
