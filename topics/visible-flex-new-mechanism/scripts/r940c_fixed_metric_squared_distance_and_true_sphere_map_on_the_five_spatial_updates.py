"""Continue the physical five-update R940C state by changing its squared radius and spherical map together."""
import argparse
import json
from pathlib import Path
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID,target
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import SurfaceSpace,end
from r940c_complete_meridian_tilt_rate_and_principal_curvature_intervals import Profile,ControlCircle
from r940c_real_tilt_rate_control_and_the_retained_noncircular_spatial_field import Distal,fresh
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940c_mix_the_exact_upper_shoulder_and_refit_the_actual_six_spatial_state import groups
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import material_rule
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940c_inverse_radial_macro_and_thickness_repair_on_the_actual_third_spatial_state import collect
from r940_common_center_support_and_inverse_radial_cartesian_shapes import choose_center
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import RadialDirection,offers,diagnose,check
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


def restore(src):
    f=next(src.rglob('r940c-controlled-tilt-and-retained-noncircular-global-state.npz'))
    report=json.loads(f.with_name('summary.json').read_text())
    if not report['complete'] or report['material']!=ID or len(report['accepted'])!=4:
        raise ValueError('wrong controlled R940C spatial state')
    with np.load(f,allow_pickle=False) as z:arr={k:z[k].copy() for k in z.files}
    ps=Profile(arr['controlled_rate_cuts'])
    w=ControlCircle(ps,arr['controlled_rate_coefficients'],int(arr['controlled_center_cells']))
    old=SurfaceSpace(arr['retained_tilt_Cglobal_breaks_0'],int(arr['retained_tilt_Cglobal_count_0']))
    lo,hi,d=arr['distal_guide_parameters']
    w=Applied(w,[Field(old,arr['retained_tilt_Cglobal_shape_0']),Distal(lo,hi)],[1.,d])
    for it in range(3):
        j=str(it);sp=SurfaceSpace(arr['Cglobal_breaks_'+j],int(arr['Cglobal_count_'+j]))
        w=Applied(w,[Field(sp,arr['Cglobal_shape_'+j])],[1.])
    return w,arr,report


@measured('C_replay_rules_and_old_peak_neighborhoods_on_the_true_original_material')
def rules():
    return groups()+[material_rule(71,179,.60),fresh(),material_rule(83,199,.52)]


@measured('C_whole_open_neighborhoods_at_actual_three_Gram_principal_and_scalar_peaks')
def screening(grids,rows,ds):
    by={}
    for group,row,diag in zip(grids,rows,ds,strict=True):
        for k,t,p,g in group:
            bank=by.setdefault(k,[])
            for j in np.linspace(0,len(t)-1,min(21,len(t)),dtype=int):bank.append((t[j],p[j]))
        for key in ('eta_site','curvature_site'):
            k,t,p=row[key];by[k].append((t,p))
        for d in diag:
            k=d['patch']
            for key in ('scalar_peak','cone_peak','minimum_material_label'):by[k].append(tuple(d[key]))
    blocks=[]
    for k,pts in by.items():
        # Labels in every input list belong to that actual open or closed chart.
        mins=min(v[0] for v in pts);maxs=max(v[0] for v in pts)
        tt,pp=np.unique(np.asarray(pts),axis=0).T
        shift=.002*(maxs-mins)
        t=np.concatenate((tt,np.maximum(mins,tt-shift),np.minimum(maxs,tt+shift),tt,tt))
        p=np.mod(np.concatenate((pp,pp,pp,pp-.017,pp+.017)),2*np.pi)
        blocks.append((k,t,p,target(k,t,p)))
    return [blocks]


class SavedJets:
    def __init__(self,world,grids):
        self.world=world
        self.labels={(k,id(t),id(p)):(t,p) for group in grids for k,t,p,_ in group}
        self.jets={}
    def six(self,k,t,p):
        key=(k,id(t),id(p))
        if key not in self.labels:return self.world.six(k,t,p)
        if key not in self.jets:self.jets[key]=self.world.six(k,t,p)
        return self.jets[key]


def scalar_score(ds):
    x=[z for group in ds for z in group]
    return (sum(z['sites']*z['scalar_rms']**2 for z in x)/sum(z['sites'] for z in x))**.5


def error(rows):return max(z['eta'] for z in rows)


@measured('C_full_phase_true_physical_support_at_the_same_chosen_center')
def fixed_support(w,grids,c):
    X,N,H,K,_=collect(w,grids)
    a=np.min(np.sum((X-c)*N,axis=1))
    b=np.min(np.sum(H*K,axis=1)-c[2]*K[:,2]-np.linalg.norm(c[:2])*np.linalg.norm(K[:,:2],axis=1))
    return dict(moving=float(a),stationary_all_phase=float(b),minimum=float(min(a,b)))


@measured('C_hard_collar_and_lower_free_end_shared_scalar_angular_spline_space')
def basis(it):
    edge=end()
    knots=np.unique(np.r_[np.linspace(0,edge,18+3*it),.04,.12,.25,.42,.66,.88,1.12,1.40,2.07,2.65,4.15,6.12])
    count=13+2*it
    return SurfaceSpace(knots,count),knots,count


def main(src,out,partial):
    out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,material=ID,parent_run=46443983025,implicit_parent_spatial_updates=5,material_maps=0,
            rounds=[],accepted=[],continuous_metric_verified=False,continuous_reach_verified=False)
    arr={}
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        f=out/'summary.partial';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        f.replace(out/'summary.json')
        np.savez_compressed(out/'r940c-squared-distance-and-spherical-map-physical-state.npz',**arr)
    try:
        w,arr,parent=restore(src);grid=rules();w=SavedJets(w,grid)
        previous=json.loads(next(partial.rglob('summary.json')).read_text())
        if previous['accepted'] or previous['material']!=ID or previous['parent_run']!=46443983025 or previous.get('error')!="NameError: name 'Jacobian' is not defined":
            raise ValueError('wrong original incomplete spherical-direction job')
        initial=previous['initial'];rows=initial['rows'];g=initial['geometry'];cp=initial['center'];c=np.array(cp['c'])
        ds=initial['diagnostics'];subset=[grid[0],grid[5],grid[-2],grid[-1]]
        if abs(rows[-1]['eta']-parent['held_out']['eta'])>5e-8 or abs(g['D0']-parent['held_out_geometry']['D0'])>5e-8:
            raise ValueError('stored parent controls do not match the completed original observations')
        st.update(initial=initial,previous_failed_run=46448811632,previous_exclusive_scientific_ns=previous['exclusive_scientific_ns'],
                  inherited_first_model_report=previous['rounds'][0]['model'],
                  regenerated_operand='the previous partial stored the first model report but did not store its four direction coefficients')
        save()
        for it in range(3):
            small=screening(grid,rows,ds);base=SavedJets(w,grid+small)
            sp,knots,count=basis(it);model_grids=[grid[0],grid[1],grid[5],grid[-2]]
            fields,rep=offers(base,sp,model_grids,c,g['tau'])
            eb=error(rows);sb=scalar_score(ds);start_small=diagnose(base,small,c,g['tau']);sms=scalar_score(start_small)
            arr['direction_proposals_'+str(it)]=np.stack(fields)
            arr['proposal_cuts_'+str(it)]=knots;arr['proposal_count_'+str(it)]=count
            rec=dict(model=rep,direction_checks=[],previews=[],trials=[]);st['rounds'].append(rec);save()
            candidates=[]
            for i,field in enumerate(fields):
                fd=check(base,sp,field,c,small,g['tau']);rec['direction_checks'].append(fd)
                if not np.isfinite(fd['maximum']) or fd['maximum']>5e-5:continue
                for variant in ('joint','radius','angular'):
                    co=field.copy()
                    if variant=='radius':co[:,1:]=0.
                    if variant=='angular':co[:,0]=0.
                    for gain in (1.,.52,.23,.095,.035,-.09):
                        ww=RadialDirection(base,sp,gain*co,c);rr=simple(ww,small)
                        d=diagnose(ww,small,c,g['tau']);e=error(rr);s=scalar_score(d)
                        ratio=g['tau']*max(z['max_principal'] for z in rr)
                        v=dict(field=i,variant=variant,gain=gain,eta=e,scalar_rms=s,curvature_with_previous_diameter=ratio)
                        rec['previews'].append(v)
                        if e<=eb+.002 and ratio<=1.001 and np.isfinite([e,s,ratio]).all():
                            candidates.append((e+.018*s/max(sms,1e-10),i,variant,gain,gain*co))
            passed=[]
            for _,i,kind,gain,co in sorted(candidates,key=lambda a:a[0])[:9]:
                ww=RadialDirection(base,sp,co,c);rr=simple(ww,grid)
                gg=observe(ww,rr,89);ed=error(rr)
                d=diagnose(ww,grid,c,gg['tau']);ss=scalar_score(d)
                support=fixed_support(ww,subset,c)
                keep_star=(cp['margin']<=0 or support['minimum']>=gg['tau']-1e-9)
                note=dict(field=i,variant=kind,gain=gain,eta=ed,scalar_rms=ss,geometry=gg,physical_support=support)
                rec['trials'].append(note)
                improves=(ed<eb-2e-5 or (ed<eb+.0002 and ss<.975*sb))
                if gg['finite_pass'] and keep_star and improves and np.isfinite([ed,ss,support['minimum']]).all():
                    passed.append((ed+.018*ss/max(sb,1.e-10),co,rr,gg,d,note))
            if not passed:rec['exit']='no physical trial passed the whole geometry and residual comparison';save();break
            _,co,rows,g,ds,item=min(passed,key=lambda z:z[0]);j=str(it)
            w=RadialDirection(w,sp,co,c)
            arr['distance_cuts_'+j]=knots;arr['direction_count_'+j]=count
            arr['distance_and_direction_coefficients_'+j]=co;arr['distance_center_'+j]=c
            st['accepted'].append(dict(spatial=True,material_map=False,step=item));save()
        h=simple(w,[material_rule(97,227,.47)]);ff=observe(w,rows+h,103)
        st.update(complete=True,final=rows,held_out=h[0],held_out_geometry=ff,
                  fixed_g_scalar_final=ds,selected_center=c,final_center=fixed_support(w,subset,c))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],
            initial_center=st.get('initial',{}).get('center'),previous_exclusive_scientific_ns=st.get('previous_exclusive_scientific_ns'),
            initial_fixed_squared_support_min=min((q['min_fixed_g_squared_support'] for b in st.get('initial',{}).get('diagnostics',[]) for q in b),default=None),
            final=st.get('final'),held_out=st.get('held_out'),
            geometry=st.get('held_out_geometry'),final_center=st.get('final_center'),exclusive_scientific_ns=st['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);p.add_argument('partial',type=Path);a=p.parse_args();main(a.source,a.out,a.partial)
