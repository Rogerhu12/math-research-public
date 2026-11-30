"""Continue the independent C branch with curvature-controlled full-meridian tilt and noncircular fields."""
from pathlib import Path
import argparse,json
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID,target
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import material_rule,quality
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940c_mix_the_exact_upper_shoulder_and_refit_the_actual_six_spatial_state import groups,run_space
from r940c_shared_material_space_over_both_upper_joins_and_the_entire_constricted_sleeve import SurfaceSpace
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import Field
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940c_budgeted_plane_tilts_and_actual_spatial_meridian_integrals import Curves,Bent,balance
from r940c_independent_tilted_sleeve_and_noncircular_whole_spatial_release import compare
from r940c_complete_meridian_tilt_rate_and_principal_curvature_intervals import ControlCircle,designs,arc
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


class Distal:
    def __init__(self,lo,hi):self.lo=lo;self.hi=hi
    def six(self,k,t,p):
        s,st,stt=arc(k,t) if not k.startswith('lower') else (np.full(len(t),self.hi+1),0.*t,0.*t)
        d=self.hi-self.lo;x=np.clip((s-self.lo)/d,0.,1.);v=x**4*(35+x*(-84+x*(70-20*x)))
        vx=140*x**3*(1-x)**3/d;vxx=420*x*x*(1-x)**2*(1-2*x)/d**2
        a=np.zeros((len(t),6,3));a[:,0,0]=v;a[:,1,0]=vx*st;a[:,3,0]=vxx*st**2+vx*stt
        return a


@measured('C_original_tilt_witnesses_and_the_entire_problematic_upper_plane_band')
def fresh():
    a,p=np.meshgrid(np.unique(np.r_[np.linspace(1.13,1.66,105),1.14,1.21,1.28]),2*np.pi*np.arange(73)/73,indexing='ij')
    a,p=a.ravel(),p.ravel();return [('upper-flat',a,p,target('upper-flat',a,p))]


def main(src,out):
    f=next(src.rglob('r940c-independent-tilt-and-whole-spatial-state.npz'))
    parent=json.loads(f.with_name('summary.json').read_text())
    if not parent['complete'] or parent['material']!=ID or len(parent['accepted'])!=1:raise ValueError('wrong tilted C parent')
    with np.load(f,allow_pickle=False) as a:arr={k:a[k].copy() for k in a.files}
    old_field=Field(SurfaceSpace(arr['Cglobal_breaks_0'],int(arr['Cglobal_count_0'])),arr['Cglobal_shape_0'])
    for k in ('Cglobal_breaks_0','Cglobal_count_0','Cglobal_shape_0'):arr['retained_tilt_'+k]=arr.pop(k)
    seed=Bent(Curves(int(arr['meridian_subdivisions'])),float(arr['eta_budget']),float(arr['tilt_stop']))
    w=Applied(seed,[old_field],[1.]);out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,material=ID,parent_run=46441058353,parent_accepted=parent['accepted'],accepted=[],rounds=[],
            continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        tmp=out/'partial';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'r940c-controlled-tilt-and-retained-noncircular-global-state.npz',**arr)
    try:
        grid=groups()+[material_rule(71,179,.60),fresh()]
        rows=simple(w,grid);g=observe(w,rows,73)
        if abs(rows[-2]['eta']-parent['held_out']['eta'])>3e-8:raise ValueError('the original noncircular update does not replay')
        z0=quality(rows,g);st['actual_parent']=dict(rows=rows,geometry=g);save()
        ps,models=designs();st['controls']=[info for _,info in models];st['offers']=[];rank=[]
        for i,(co,info) in enumerate(models):
            base=ControlCircle(ps,co,132)
            for lo,hi,d in ((.35,7.0,0.),(.35,7.0,.22),(.35,7.0,.45),(.85,7.5,.72),(.35,8.4,.95)):
                dp=Distal(lo,hi);ww=Applied(base,[old_field,dp],[1.,d])
                rr=simple(ww,[grid[0],grid[-1]]);gg=observe(ww,rr,43);z=quality(rr,gg)
                item=dict(model=i,lo=lo,hi=hi,distal=d,geometry=gg,score=z);st['offers'].append(item)
                rank.append((not gg['finite_pass'],z['geometry_norm']+.32*z['eta'],i,lo,hi,d))
            save()
        actual=[];st['full']=[]
        for _,_,i,lo,hi,d in sorted(rank,key=lambda a:a[:2])[:10]:
            co,info=models[i];base=ControlCircle(ps,co,264);ww=Applied(base,[old_field,Distal(lo,hi)],[1.,d])
            rr=simple(ww,grid);gg=observe(ww,rr,79);z=quality(rr,gg)
            rec=dict(model=i,lo=lo,hi=hi,distal=d,quality=z,geometry=gg,terminal=base.terminal,
                complete_composed_jets_against_132=compare(ww,Applied(ControlCircle(ps,co,132),[old_field,Distal(lo,hi)],[1.,d])))
            st['full'].append(rec)
            if (gg['finite_pass'] or (gg['held_fraction']>=.275 and gg['partner_margin']>0 and gg['grip_pass'] and
                        z['geometry_norm']+.32*z['eta']<z0['geometry_norm']+.32*z0['eta']-.01)):
                actual.append((not gg['finite_pass'],z['geometry_norm']+.32*z['eta'],ww,rr,gg,co,rec))
        if actual:
            _,_,w,rows,g,co,rec=min(actual,key=lambda q:q[:2]);arr['controlled_rate_cuts']=ps.cuts;arr['controlled_rate_coefficients']=co
            arr['distal_guide_parameters']=np.array([rec['lo'],rec['hi'],rec['distal']]);arr['controlled_center_cells']=264
            st['accepted'].append(dict(kind='complete_shared_tilt_rate_and_actual_center_with_retained_nonround_field',
                spatial=True,new_material_map=False,selection=rec));save()
        w,rows,g=run_space(w,rows,g,grid,st,arr,save)
        h=simple(w,[material_rule(83,199,.52)]);ff=observe(w,rows+h,89)
        st.update(complete=True,final=rows,held_out=h[0],held_out_geometry=ff)
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],held_out=st.get('held_out'),
            final=st.get('final'),geometry=st.get('held_out_geometry'),exclusive_scientific_ns=st['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
