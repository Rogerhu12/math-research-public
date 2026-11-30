"""Continue the three B Cartesian refits on their true output, with both material coordinates free."""
import argparse,json
from pathlib import Path
import numpy as np
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
import r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve as hoops
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import MaterialSpace,Field,directions
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_actual_peak_repair_and_joint_positive_latitude_cartesian_step import recover
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import RingRepair,pocket137
from r940b_compact_ambient_strains_and_full_support_diameter import Ambient,Changed
from r940b_positive_latitude_graphs_and_real_normal_flux_transport import Space,Graph
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import pocket,real_principal,jet_check,actual_jet_usable
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux
from r940b_sparse_fixed_metric_minimax_with_two_positive_material_coordinates import offers,TwoMaps
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


def restore(path):
    w,pack=recover(path)
    if 'repair_ab' in pack:
        a,b=pack['repair_ab'];rep=RingRepair(w,a,b,float(pack['repair_angle']),int(pack['repair_power']),pack['repair_Fourier'])
        w=Applied(w,[rep],[float(pack['repair_gain'])])
    for i in range(3):
        j=str(i)
        if 'ambient_coeff_'+j not in pack:break
        co=pack['ambient_coeff_'+j]
        am=Ambient(co,pack['ambient_centers_'+j],pack['ambient_radii_'+j],pack['ambient_linear_'+j],pack['ambient_offset_'+j])
        w=Graph(Changed(w,am,co),Space(),pack['positive_graph_'+j])
    for i in range(3):
        j=str(i)
        if 'Bwide_co_'+j not in pack:break
        sp=MaterialSpace(pack['Bwide_breaks_'+j],int(pack['Bwide_angular_'+j]))
        w=Applied(w,[Field(sp,pack['Bwide_co_'+j])],[1.])
    return w,pack


@measured('B_actual_material_peaks_and_both_principal_values_for_spatial_and_map_previews')
def peaks(w,g):
    blocks=[]
    for k,t,p,target in g:
        Y=w.six(k,t,p);A=Y[:,1:3]/np.sqrt(target)[:,:,None];eta=np.max(abs(np.linalg.eigvalsh(A@A.swapaxes(1,2))-1),axis=1)
        _,K=real_principal(Y);sel=np.unique(np.r_[np.argsort(eta)[-55:],np.argsort(np.max(abs(K),axis=1))[-25:],
                                                    np.linspace(0,len(t)-1,120,dtype=int)])
        blocks.append((k,t[sel],p[sel],target[sel]))
    return blocks


def main(src,out):
    file=next(src.rglob('r940b-distributed-periodic-second-form-and-area-state.npz'))
    old=json.loads(file.with_name('summary.json').read_text())
    if old['material']!=base.MATERIAL or not old['complete'] or len(old['accepted'])!=3:
        raise ValueError('wrong R940B distributed spatial parent')
    w,pack=restore(file);out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,material=base.MATERIAL,parent_run=46433959307,previous_three=old['accepted'],rounds=[],accepted=[],
            continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        p=out/'partial';p.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        p.replace(out/'summary.json');np.savez_compressed(out/'r940b-sparse-minimax-combined-physical-and-two-graph-state.npz',**pack)
    try:
        groups=[hoops.parent.Rule(a,b,c).blocks for a,b,c in ((30,53,.18),(38,103,.43),(57,157,.39),(65,173,.62),(69,181,.29))]
        t,p=pocket();a,b=pocket137();t,p=np.r_[t,a],np.r_[p,b];groups.append([('tube',t,p,base.target(t))])
        u,v=np.meshgrid(np.unique(np.r_[np.arange(51)/50,.35,.45]),2*np.pi*np.arange(79)/79,indexing='ij')
        u,v=u.ravel(),v.ravel();groups.append([(k,u,v,base.frozen(u,v,k)) for k in ('upper','lower')])
        rows=simple(w,groups);g=enlarged(w,rows,79);g1=geometry_all_angles(w,rows)
        if abs(rows[3]['eta']-old['held_out']['eta'])>5e-8:raise ValueError('retained B holdout differs')
        st['initial']=dict(rows=rows,geometry=g,retained113=old['final_area113']);save()
        for it in range(3):
            br=np.unique(np.r_[np.linspace(0,6.5,18+3*it),4.54,4.663043478260869,4.79]);num=16+3*it
            sp=MaterialSpace(br,num);gs=Space(spans=9+it,modes=3)
            opt,diag=offers(w,sp,gs,[groups[0],groups[3],groups[5]],g1)
            small=[peaks(w,groups[3]),groups[5]];base_flux=build_flux(w,[],65).value([],True)['rms']
            rec=dict(model=diag,start_area65=base_flux,previews=[],full=[]);st['rounds'].append(rec);save()
            ranked=[];eta0=max(r['eta'] for r in rows)
            def screen(offers0):
                for co,ar,ap,info in offers0:
                    for kind,x,y,z in (('joint',co,ar,ap),('physical',co,0*ar,0*ap),('map',0*co,ar,ap)):
                        if max(np.max(abs(x)),np.max(abs(y)),np.max(abs(z)))<1e-9:continue
                        for h in (1.,.55,.26,.12,.055):
                            ww=TwoMaps(Applied(w,[Field(sp,x)],[h]),gs,h*y,h*z)
                            rr=simple(ww,small);e=max(q['eta'] for q in rr)
                            rec['previews'].append(dict(kind=kind,radius=info['spatial_box'],step=h,eta=e))
                            if e<eta0+.006:ranked.append((e,ww,h*x,h*y,h*z,kind,h))
            screen(opt)
            if not ranked:
                extra,old_report=directions(w,sp,[groups[0],groups[2]],g1,4.663043478260869)
                rec['fallback_on_new_shape']=old_report
                screen([(f.co,np.zeros(gs.size),np.zeros(gs.size),{'spatial_box':0.}) for f in extra])
            passing=[]
            for _,ww,x,y,z,kind,h in sorted(ranked,key=lambda v:v[0])[:10]:
                rr=simple(ww,groups);eta=max(q['eta'] for q in rr);ff=build_flux(ww,[],65).value([],True)['rms']
                trial=dict(kind=kind,step=h,eta=eta,flux65=ff);rec['full'].append(trial)
                if eta>eta0+.00015 or ff>base_flux+.009 or not (eta<eta0-3e-5 or ff<base_flux-.006):continue
                gg=enlarged(ww,rr,79);gg1=geometry_all_angles(ww,rr);trial['physical']=gg
                if not (gg['passed'] and gg1['passed']) or (kind=='map' and not (g['passed'] and g1['passed'])):continue
                if kind=='joint':
                    raw_rows=simple(ww.w,groups);raw_geo=enlarged(ww.w,raw_rows,79);raw_all=geometry_all_angles(ww.w,raw_rows)
                    trial['same_material_labels_before_the_new_map']=dict(rows=raw_rows,full=raw_geo,all_angle=raw_all)
                    if not (raw_geo['passed'] and raw_all['passed']):continue
                chk=jet_check(ww);trial['signed']=chk
                if not actual_jet_usable(chk):continue
                passing.append((eta+.15*ff,ww,x,y,z,kind,h,rr,gg,gg1,ff))
            if not passing:rec['exit']='no full coupled replay passed';save();break
            _,w,x,y,z,kind,h,rows,g,g1,ff=min(passing,key=lambda t:t[0]);j=str(it)
            pack['maxspace_knots_'+j]=br;pack['maxspace_angles_'+j]=num;pack['maxspace_co_'+j]=x
            pack['two_graph_spans_'+j]=9+it;pack['two_graph_modes_'+j]=3;pack['two_graph_br_'+j]=y;pack['two_graph_bp_'+j]=z
            st['accepted'].append(dict(kind=kind,spatial=bool(np.any(x)),new_material_map=bool(np.any(y) or np.any(z)),
                gain=h,actual_eta=max(q['eta'] for q in rows),area65=ff,geometry=g));save()
        hold=simple(w,[hoops.parent.Rule(77,193,.32).blocks]);fin=enlarged(w,rows+hold,89)
        st.update(complete=True,final=rows,held_out=hold[0],held_out_geometry=fin,area127=build_flux(w,[],127).value([],True))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],final=st.get('final'),
            held_out=st.get('held_out'),geometry=st.get('held_out_geometry'),area127=st.get('area127',{}).get('rms'),
            exclusive_scientific_ns=st['exclusive_scientific_ns']),default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    main(a.source,a.out)
