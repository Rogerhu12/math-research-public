"""Replay the actual eight spatial updates and solve the two observed curvature violations together."""
from pathlib import Path
import argparse,json
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import Registered,Source,ID
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import restore_b,quality,material_rule
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import Shoulder,SurfaceSpace
from r940c_mix_the_exact_upper_shoulder_and_refit_the_actual_six_spatial_state import groups
from r940c_finite_cartesian_curvature_cones_on_the_two_actual_violating_neighborhoods import cuts_for_space,pockets,fit_cones
from r940_common_center_support_and_inverse_radial_cartesian_shapes import Radial,Basis
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import prepare_fields,simple
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


def restore(src,donor):
    fn=next(src.rglob('r940c-repaired-upper-and-distributed-spatial-state.npz'))
    parent=json.loads(fn.with_name('summary.json').read_text())
    if not parent['complete'] or parent['material']!=ID or len(parent['accepted'])!=2:
        raise ValueError('wrong C shoulder and shared field parent')
    with np.load(fn,allow_pickle=False) as pack:a={k:pack[k].copy() for k in pack.files}
    w,_=restore_b(donor);w=Registered(Source(w),a['q'])
    for i in range(3):
        j=str(i);rec=[(str(k),*v) for k,v in zip(a['patch_'+j],a['radial_angular_parameters_'+j],strict=True)]
        w=Radial(w,Basis(rec),a['co_'+j],a['center_'+j])
    w=Applied(w,[Shoulder(w,float(a['mixed_shoulder_width']))],[float(a['mixed_shoulder_gain'])])
    sp=SurfaceSpace(a['Cglobal_breaks_0'],int(a['Cglobal_count_0']))
    return Applied(w,[Field(sp,a['Cglobal_shape_0'])],[1.]),a,parent


def order(z):
    return z['geometry_norm']+.24*z['eta']


@measured('C_new_rules_for_both_curvature_violations_and_independent_material_holdout')
def new_rules():
    return [material_rule(67,173,.58),pockets()]


def main(src,donor,out):
    w,arr,parent=restore(src,donor);out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,material=ID,parent_run=46437125506,previous_two=parent['accepted'],accepted=[],rounds=[],
               continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        path=out/'partial';path.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        path.replace(out/'summary.json');np.savez_compressed(out/'r940c-actual-two-curvature-cones-and-complete-spatial-state.npz',**arr)
    try:
        grids=groups()+new_rules();rows=simple(w,grids);g=observe(w,rows,83)
        if abs(rows[-2]['eta']-parent['held_out']['eta'])>5e-8:raise ValueError('previous C heldout does not replay')
        ir=parent['final'][-1]
        if tuple(ir['curvature_site'])!=('upper',7/16,0.0) or abs(rows[5]['max_principal']-ir['max_principal'])>4e-8:
            raise ValueError('the original upper positive principal direction disappeared from the input')
        state['initial']=dict(rows=rows,geometry=g);save()
        for it in range(4):
            cuts=cuts_for_space(it);angles=13+2*it;sp=SurfaceSpace(cuts,angles)
            fields,model=fit_cones(w,sp,[grids[0],grids[2],grids[-1],grids[5]],g)
            rec=dict(model=model,finite=[]);state['rounds'].append(rec);save()
            if not fields:rec['exit']='no finite Cartesian correction from the curvature model';save();break
            data=prepare_fields(w,fields,grids);z0=quality(rows,g);rank=[]
            E=np.eye(len(fields));mix=[(str(i),x) for i,x in enumerate(E)]
            if len(E)>1:mix.extend((f'{i}/{i+1}',.5*(E[i]+E[i+1])) for i in range(len(E)-1))
            for name,u in mix:
                for step in (1.,.70,.46,.29,.16,.085,.045,.02):
                    co=step*u;rr=data.rows(co);eta=max(q['eta'] for q in rr)
                    ratiom=g['tau']*max(q['max_principal'] for q in rr)
                    tr=dict(field=name,step=step,eta=eta,curvature_with_old_D=ratiom)
                    rec['finite'].append(tr)
                    if eta>z0['eta']+.018 or ratiom>max(1.,g['curvature_ratio'])+.01:continue
                    rank.append((max(0.,ratiom-.997)+.20*eta,co,rr,tr))
            actual=[]
            for _,co,rr,tr in sorted(rank,key=lambda v:v[0])[:14]:
                ww=Applied(w,fields,co);gg=observe(ww,rr,83);z=quality(rr,gg);tr['actual']=dict(geometry=gg,quality=z)
                if gg['held_fraction']<.3 or gg['partner_margin']<0 or not gg['grip_pass']:continue
                if g['finite_pass']:
                    ok=gg['finite_pass'] and z['eta']<z0['eta']-2e-5
                else:
                    ok=gg['finite_pass'] or (gg['curvature_ratio']<g['curvature_ratio']-.00025 and
                        gg['ball_defect']<=max(2.5e-8,g['ball_defect']+3e-9) and order(z)<order(z0)-.0001)
                if ok:actual.append((not gg['finite_pass'],order(z),ww,co,rr,gg,tr))
            if not actual:rec['exit']='none passed the real Gram, macro, ordered balls and curvature comparison';save();break
            _,_,w,co,rows,g,tr=min(actual,key=lambda x:x[:2]);j=str(it)
            arr['Ccone_knots_'+j]=cuts;arr['Ccone_angles_'+j]=angles
            arr['Ccone_shape_'+j]=sum(c*f.co for c,f in zip(co,fields,strict=True))
            state['accepted'].append(dict(spatial=True,new_material_map=False,field=tr['field'],gain=tr['step'],
                                          actual=quality(rows,g)));save()
        h=simple(w,[material_rule(79,197,.46)]);ff=observe(w,rows+h,97)
        state.update(complete=True,final=rows,held_out=h[0],held_out_geometry=ff)
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],final=state.get('final'),
            held_out=state.get('held_out'),geometry=state.get('held_out_geometry'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('donor',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.source,a.donor,a.out)
