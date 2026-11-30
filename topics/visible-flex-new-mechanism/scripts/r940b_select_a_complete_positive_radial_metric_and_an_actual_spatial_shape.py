"""Material-selection stage from the unchanged seven-spatial B shell; its fixed-B history is retained."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np
from r940b_full_spatial_minimax_and_two_true_material_maps_on_the_distributed_state import restore
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import parent
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import MATERIAL,target,frozen
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import pocket
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import pocket137
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_released_radial_three_component_metric_and_shared_spatial_cones import (
    Global,Material,Tables,read,outer_coordinate,offers,latitude_diagnostics,mean_profile)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


@measured('B_radial_material_selection_compute_complete_original_normalization_on_real_grids')
def rules():
    out=[parent.Rule(n,k,s).blocks for n,k,s in ((37,71,.28),(51,113,.43),(65,173,.62),(77,193,.32))]
    t,p=pocket();a,b=pocket137();t,p=np.r_[t,a],np.r_[p,b];out.append([('tube',t,p,target(t))])
    v,p=np.meshgrid(np.unique(np.r_[np.linspace(0,1,61),.35,.45]),2*np.pi*np.arange(83)/83,indexing='ij')
    v,p=v.ravel(),p.ravel();out.append([(k,v,p,frozen(v,p,k)) for k in ('upper','lower')]);return out


def cut(n):
    hi=outer_coordinate()
    return np.unique(np.r_[np.linspace(0.,hi,n),.035,.24,.52,1.22,2.04,3.55,5.92,6.92,hi-.37])


def maxerr(q):return max(z['eta'] for z in q)


def main(src,out):
    f=next(src.rglob('r940b-sparse-minimax-combined-physical-and-two-graph-state.npz'))
    old=json.loads(f.with_name('summary.json').read_text())
    if old['material']!=MATERIAL or not old['complete'] or old['accepted']:raise ValueError('wrong true B seven-update body')
    w,arr=restore(f);out.mkdir(parents=True,exist_ok=True);edges=cut(32);mat=Material(edges)
    c=np.zeros((mat.n,3));arr['design_radial_edges']=edges;arr['design_radial_controls']=c
    st=dict(complete=False,stage='material selection',original_frozen_B=MATERIAL,parent_run=46438956185,
        source='actual seven spatial and three materials, then zero accepted in joint minimax',
        accepted_design_updates=[],rounds=[],continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(a['exclusive_ns'] for a in SCIENCE.values())
        tmp=out/'partial';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'r940b-released-radial-design-and-physical-state.npz',**arr)
    try:
        grid=rules();raw=simple(w,grid);g=enlarged(w,raw,89);gg=geometry_all_angles(w,raw)
        if abs(raw[3]['eta']-old['held_out']['eta'])>6e-8:raise ValueError('77 by 193 physical B holdout mismatch')
        st['initial_geometry']=g;st['original_metric']=raw;st['initial_latitudes_113']=latitude_diagnostics(w,grid[1]);save()
        tab=Tables(w,mat,grid,[]);rows=tab.results(c);original=maxerr(rows)
        initial=[mean_profile(w,mat,grid[:2])]
        mm,trace=offers(w,None,mat,c,grid[:3],g,[original*.76,original*.50,original*.30],0.)
        initial.extend(q for _,q in mm)
        options=[];st['profile_model']=trace;st['profile_candidates']=[]
        for i,q in enumerate(initial):
            for h in (1.,.67,.37):
                rr=tab.results(h*q);st['profile_candidates'].append(dict(candidate=i,step=h,rows=rr))
                if maxerr(rr)<maxerr(rows)-1e-5:options.append((maxerr(rr),h*q,rr,i,h))
        if options:
            _,c,rows,i,h=min(options,key=lambda a:a[0]);arr['design_radial_controls']=c
            st['accepted_design_updates'].append(dict(spatial=False,material=True,candidate=i,gain=h,actual=maxerr(rows)))
        save()
        for it in range(3):
            knots=cut(20+3*it);angular=14+2*it;sp=Global(knots,angular)
            eta0=maxerr(rows);proposals,rep=offers(w,sp,mat,c,[grid[0],grid[1],grid[2]],g,
                [eta0*v for v in (.90,.74,.59)],(.045,.08,.12)[it])
            loop=dict(model=rep,trials=[],physical=[]);st['rounds'].append(loop);save()
            if not proposals:break
            fields=[u for u,q in proposals];tabs=Tables(w,mat,grid,fields);choices=[]
            for i,(field,dc) in enumerate(proposals):
                for kind,hs,hm in (('coupled',1.,1.),('physical',1.,0.),('material',0.,1.)):
                    for h in (1.,.62,.36,.19,.095):
                        if hs and hm==0 and np.max(abs(field.co))<1e-10:continue
                        nc=c+h*hm*dc
                        if not mat.positive(nc):continue
                        rr=tabs.results(nc,i,h*hs);e=maxerr(rr)
                        loop['trials'].append(dict(proposal=i,kind=kind,h=h,actual=e))
                        if e<eta0-4e-5:choices.append((e,i,h*hs,h*hm,rr,kind))
            win=[]
            for e,i,hs,hm,rr,kind in sorted(choices,key=lambda p:p[0])[:12]:
                ww=Applied(w,[fields[i]],[hs]) if hs else w
                if hs:
                    r0=simple(ww,grid);g0=enlarged(ww,r0,89);g1=geometry_all_angles(ww,r0)
                else:r0,g0,g1=raw,g,gg
                tr=dict(candidate=i,kind=kind,space_gain=hs,metric_gain=hm,geometry=g0);loop['physical'].append(tr)
                if g0['passed'] and g1['passed']:
                    win.append((e,i,hs,hm,ww,rr,r0,g0,g1,kind));break
            if not win:loop['exit']='no fully replayed design change under the physical conditions';save();break
            e,i,hs,hm,w,rows,raw,g,gg,kind=win[0];c=c+hm*proposals[i][1];arr['design_radial_controls']=c
            j=str(it)
            if hs:
                arr['design_shape_edges_'+j]=knots;arr['design_shape_angular_'+j]=angular
                arr['design_shape_co_'+j]=hs*fields[i].co
            st['accepted_design_updates'].append(dict(spatial=bool(hs),material=bool(hm),kind=kind,
                space_gain=hs,metric_gain=hm,actual=e,geometry=g));save()
        held=parent.Rule(89,211,.57).blocks;orig=simple(w,[held]);new=read(w,mat,c,[held]);g0=enlarged(w,raw+orig,97)
        st['final_latitudes_211']=latitude_diagnostics(w,held)
        changed=bool(np.any(c));digest=hashlib.sha256(b'R940B-released-profile-v1\0'+MATERIAL.encode()+edges.astype('<f8').tobytes()+c.astype('<f8').tobytes()).hexdigest()
        qualify=bool(changed and maxerr(new)<maxerr(orig)-.015 and maxerr(rows)<original-.015 and g0['passed'])
        st.update(complete=True,accepted_new_target_for_separate_fixed_metric_followup=qualify,
            proposed_material_identity=digest if qualify else None,original_material_holdout=orig[0],
            candidate_material_holdout=new[0],final_training=rows,final_geometry=g0,
            same_metric_refinement_after_selection='not yet performed')
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted_design_updates'],
            original=st.get('original_material_holdout'),proposed=st.get('candidate_material_holdout'),
            material_identity=st.get('proposed_material_identity'),geometry=st.get('final_geometry'),exclusive_scientific_ns=st['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
