"""Start a distinct R940C spatial branch from its own broad cap; release the full circle interfaces immediately."""
from pathlib import Path
import argparse,json
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import material_rule,quality
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940c_mix_the_exact_upper_shoulder_and_refit_the_actual_six_spatial_state import groups,run_space
from r940c_budgeted_plane_tilts_and_actual_spatial_meridian_integrals import Curves,Bent,balance
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


@measured('C_tilt_same_position_field_and_six_jet_refinement_on_all_true_cap_charts')
def compare(w,other):
    discrepancies=[]
    for k,lo,hi in (('upper-flat',1.13,1.66),('upper',0.,1.),('tube',0.,6.5),('lower',0.,1.),('lower-flat',.02,.32)):
        t,p=np.meshgrid(np.linspace(lo,hi,143),np.arange(13)*2*np.pi/13,indexing='ij');t,p=t.ravel(),p.ravel()
        a=w.six(k,t,p);b=other.six(k,t,p)
        discrepancies.append(dict(patch=k,difference=np.max(np.linalg.norm(a-b,axis=2),axis=0)))
    return discrepancies


def main(out):
    out.mkdir(parents=True,exist_ok=True);arrays=dict(material=ID);state=dict(complete=False,material=ID,
        branch='independent-tilted-C-meridian-and-actual-noncircular-complete-interface',inherited_accepts=0,
        positive_metric_reference_macro=0,accepted=[],rounds=[],circular_seeds=[],
        continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'partial';tmp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'r940c-independent-tilt-and-whole-spatial-state.npz',**arrays)
    try:
        grid=groups();coarse=Curves(132);fine=Curves(264);choices=[]
        for eta in (.04,.065,.09,.12,.16,.22,.29,.38,.50):
            for stop in (1.2,3.15,5.6):
                model=Bent(coarse,eta,stop);rr=simple(model,[grid[0],grid[-1]]);gg=observe(model,rr,31)
                z=quality(rr,gg)
                rec=dict(eta_budget=eta,stop=stop,tilt=float(model.terminal[0]),D=gg['D0'],
                    held=gg['held'],ratio=gg['curvature_ratio'],ball_defect=gg['ball_defect'],actual=z)
                state['circular_seeds'].append(rec)
                choices.append((not gg['finite_pass'],gg['held_fraction']<.3,z['geometry_norm']+.25*z['eta'],eta,stop,rec))
            save()
        finalists=[]
        for _,_,_,eta,stop,rec in sorted(choices,key=lambda x:x[:3])[:8]:
            model=Bent(fine,eta,stop);rr=simple(model,grid);gg=observe(model,rr,69);z=quality(rr,gg)
            rec['fine']=dict(rows=rr,geometry=gg);finalists.append((not gg['finite_pass'],gg['held_fraction']<.3,
                z['geometry_norm']+.25*z['eta'],model,rr,gg,eta,stop))
        _,_,_,w,rows,g,eta,stop=min(finalists,key=lambda x:x[:3])
        arrays.update(eta_budget=eta,tilt_stop=stop,meridian_subdivisions=264)
        state['selected_circular_initializer']=dict(eta_budget=eta,stop=stop,terminal=w.terminal.copy(),rows=rows,
            geometry=g,Gram_balance=balance(w,[grid[0],grid[-1]]),finite_interpolation_refinement=compare(w,Bent(coarse,eta,stop)),
            source=w.diagnostics)
        save()
        w,rows,g=run_space(w,rows,g,grid,state,arrays,save)
        h=simple(w,[material_rule(71,179,.60)]);ff=observe(w,rows+h,81)
        state.update(complete=True,final=rows,held_out=h[0],held_out_geometry=ff)
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),material=ID,
            first=state.get('selected_circular_initializer'),accepted=state['accepted'],final=state.get('final'),
            held_out=state.get('held_out'),geometry=state.get('held_out_geometry'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);a=p.parse_args();main(a.out)
