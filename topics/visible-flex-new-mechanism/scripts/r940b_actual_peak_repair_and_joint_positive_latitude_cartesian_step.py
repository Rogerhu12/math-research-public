"""Continue the actual metric-labelled R940B shell with simultaneous ambient and material fields."""
import argparse
import json
from pathlib import Path
import numpy as np
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
import r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve as hoops
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import restore,simple,prepare_fields
from r940b_two_ended_positive_meridional_arclength_registration import Registered,RadialMap
from r940b_cartesian_integral_of_true_polar_gradient_after_meridian_alignment import FourierSpline
from r940b_exact_screw_frames_and_full_circle_Gaussian_acceleration import Screw,Moved
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles,cap_read
from r940b_complete_Frenet_sleeve_on_the_retained_spatial_repair import worst,quality,acceptance
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import pocket,jet_check,actual_jet_usable
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import make,pocket137
from r940b_compact_ambient_strains_and_full_support_diameter import Ambient,Changed,fit_anchors
from r940b_positive_latitude_graphs_and_real_normal_flux_transport import Space,Graph
from r940b_joint_true_latitude_and_extrinsic_strain_constraints import propose,check
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


@measured('signed_radial_second_jet_of_actual_137_angle_curvature_pocket')
def new_pocket_derivative(model):
    s0=np.array([4.663043478260869]);p0=np.array([3.129209733641337])
    Y=model.six('tube',s0,p0);fd=[]
    for h in (1.6e-4,8e-5,4e-5):
        x1=model.six('tube',s0+h,p0)[:,0];x2=model.six('tube',s0-h,p0)[:,0]
        fd.append(float(np.max(abs((x1-2*Y[:,0]+x2)/h**2-Y[:,3]))))
    return fd


def recover(path):
    surf,pkg=restore(path)
    if 'clock_gain' in pkg:
        C=RadialMap(pkg['clock_nodes'],pkg['clock_Q'],pkg['clock_W'])
        surf=Registered(surf,C,float(pkg['clock_gain']))
    if 'normal_area_screw' in pkg:
        surf=Moved(surf,Screw(pkg['normal_area_cuts'],pkg['normal_area_screw']))
    if 'polar_coeff' in pkg:
        fields=[FourierSpline(pkg['polar_knots_'+str(i)],pkg['polar_Fourier_'+str(i)],pkg['polar_tail_'+str(i)])
            for i in range(len(pkg['polar_coeff']))]
        surf=Applied(surf,fields,pkg['polar_coeff'])
    return surf,pkg


def main(src,out,run,artifact):
    path=next(src.rglob('r940b-material-and-polar-Cartesian-candidate.npz'))
    parent=json.loads(path.with_name('summary.json').read_text())
    if not parent['complete']:raise ValueError('expected completed same-material parent')
    world,pkg=recover(path);out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,source_run=run,source_artifact=artifact,material=base.MATERIAL,
        inherited_updates=parent['accepted'],rounds=[],accepted=[],
        continuous_metric_verified=False,continuous_reach_verified=False)
    saved=dict(pkg)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'partial';tmp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'r940b-joint-physical-and-two-coordinate-state.npz',**saved)
    try:
        mesh=[hoops.parent.Rule(n,k,off).blocks for n,k,off in ((21,32,.28),(27,48,.15),(32,73,.56),
            (35,89,.31),(38,103,.43),(43,127,.71),(47,137,.23),(51,149,.47))]
        u,v=pocket();a,b=pocket137();t,p=np.r_[u,a],np.r_[v,b];mesh.append([('tube',t,p,base.target(t))])
        rows=simple(world,mesh);geom=geometry_all_angles(world,rows);before=quality(rows,geom)
        if np.max(abs(np.array([r['eta'] for r in rows[:7]])-np.array([r['eta'] for r in parent['final'][:7]])))>3e-8:
            raise ValueError('inherited seven rules do not replay')
        state['initial']=dict(rows=rows,geometry=geom)
        oldflux=parent['normal_area_final_89']
        state['retained_area_measurement']=dict(rms=oldflux['rms'],worst_t=oldflux['worst_t'],
            worst=oldflux['worst_residual'],first=oldflux['area_vectors'][0],last=oldflux['area_vectors'][-1],
            maximum_from_initial=oldflux['maximum_from_initial'])
        state['repair_trials']=[];save()
        if not geom['passed']:
            fields=make(world,rows);data=prepare_fields(world,fields,mesh);units=np.eye(len(fields));pool=[]
            for idx,col in enumerate(units):
                for gain in (.3,.65,1.,1.25):
                    coeff=gain*col;rr=data.rows(coeff);peak=worst(rr)
                    kc=geom['tau']*max(r['max_principal'] for r in rr)
                    z=dict(index=idx,gain=gain,eta=peak,relative_curvature=kc)
                    state['repair_trials'].append(z)
                    if peak<=before['eta']+.005 and kc<before['max_radial_ratio']-.012:pool.append((kc,peak,coeff,rr,z))
            done=[]
            for _,_,cc,rr,z in sorted(pool,key=lambda v:(max(0.,v[0]-.985),v[1],v[0]))[:12]:
                field=fields[z['index']];model=Applied(world,[field],[z['gain']])
                gg=geometry_all_angles(model,rr);vv=quality(rr,gg);z['geometry']=gg
                reasons=acceptance(vv,before)
                if reasons:
                    jj=jet_check(model);z['signed_previous_pocket']=jj
                    fd=new_pocket_derivative(model)
                    z['actual_new_pocket_radial_difference']=fd
                    if actual_jet_usable(jj) and min(fd)<3e-4:
                        done.append((model,field,rr,gg,vv,z,reasons))
                if done and done[-1][3]['passed']:break
            if done:
                world,field,rows,geom,before,z,reason=min(done,key=lambda x:(not x[3]['passed'],x[4]['max_radial_ratio']))
                saved.update(repair_ab=np.array([field.a,field.b]),repair_angle=field.p0,repair_power=field.power,
                             repair_Fourier=field.coeff,repair_gain=z['gain'])
                state['accepted'].append(dict(spatial=True,new_material_map=False,kind='true-radial-Cartesian-curvature-repair',
                    reason=reason,gain=z['gain'],interval=[field.a,field.b],angle=field.p0,power=field.power,actual=before))
            save()
        for ii in range(3):
            g=Space();amb,tags=fit_anchors(mesh[-2],world)
            proposals,diag=propose(world,g,amb,mesh,rows)
            rnd=dict(physical_anchor_fields=tags,model=diag,finite_trials=[])
            state['rounds'].append(rnd);save()
            if not proposals:rnd['exit']='active joint cones gave no offer';break
            shortlist=[]
            for b,c,params in proposals:
                signed=check(world,g,amb,b,c)
                metric_ok=any(np.isfinite(a['full_metric']) and a['full_metric']<1.5e-5 for a in signed)
                model=dict(parameters=params,signed=signed,metric_columns_replayed=metric_ok)
                if not metric_ok:rnd['finite_trials'].append(model);continue
                for typ,bb,cc in (('coupled',b,c),('spatial',np.zeros_like(b),c),('map',b,np.zeros_like(c))):
                    for gain in (1.,.5,.22,.085):
                        bc=gain*bb;xc=gain*cc
                        if max(np.max(abs(bc)),np.max(abs(xc)))<2e-8:continue
                        trial=Graph(Changed(world,amb,xc),g,bc)
                        rr=simple(trial,mesh);rec=dict(model=model,kind=typ,gain=gain,
                            eta=[r['eta'] for r in rr],cover_slope=g.bound(bc),registered_rms=[r['rms'] for r in rr])
                        rnd['finite_trials'].append(rec)
                        kc=geom['tau']*max(q['max_principal'] for q in rr)
                        recovery=(not geom['passed'] and worst(rr)<before['eta']+.002 and kc<before['max_radial_ratio']-.012 and np.any(xc))
                        if worst(rr)<before['eta']-2e-6 or recovery:
                            shortlist.append(((max(0.,kc-.99),worst(rr)),trial,bc,xc,rr,rec))
            selected=[]
            for _,trial,b,c,rr,rec in sorted(shortlist,key=lambda z:z[0])[:10]:
                geom2=geometry_all_angles(trial,rr);v=quality(rr,geom2);rec['geometry']=geom2
                if not acceptance(v,before) or (not np.any(c) and not geom['passed']):continue
                signed=jet_check(trial);rec['six_jet_check']=signed
                if not actual_jet_usable(signed):continue
                selected.append((trial,b,c,rr,geom2,v,rec));break
            if not selected:rnd['exit']='no replay cleared the actual shell tests';save();break
            world,b,c,rows,geom,before,rec=selected[0];j=str(ii)
            saved['ambient_centers_'+j]=amb.centers;saved['ambient_radii_'+j]=amb.radii
            saved['ambient_linear_'+j]=amb.linear;saved['ambient_offset_'+j]=amb.offset
            saved['ambient_coeff_'+j]=c;saved['positive_graph_'+j]=b
            state['accepted'].append(dict(iteration=ii,spatial=bool(np.any(c)),new_material_map=bool(np.any(b)),
                kind=rec['kind'],gain=rec['gain'],actual=before,
                global_graph_derivative_lower=1-g.bound(b),global_ambient_Lipschitz_bound=amb.Lipschitz(c)))
            save()
        state.update(complete=True,final=rows,final_geometry=geom,final_cap=cap_read(world,pkg['q']),
            final_vector_area=build_flux(world,[],89).value([],True))
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],
            final=state.get('final'),final_geometry=state.get('final_geometry'),retained_normal_area=state.get('retained_area_measurement'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--run',type=int,required=True);p.add_argument('--artifact',type=int,required=True)
    a=p.parse_args();main(a.source,a.out,a.run,a.artifact)
