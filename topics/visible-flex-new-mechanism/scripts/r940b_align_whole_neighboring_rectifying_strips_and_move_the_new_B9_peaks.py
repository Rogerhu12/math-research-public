"""Continue the nine spatial B updates with multiple matching rectifying latitude fields."""
import argparse,json
from pathlib import Path
import numpy as np
from r940b_actual_nine_update_surface_and_overlapping_rectifying_latitudes import receive,banks
from r940b_finite_rectifying_circles_and_complete_fixed_material_transition_jets import Donor,Sewn
from r940b_sew_actual_rectifying_tube_circles_and_compare_the_full_original_metric import (
    World,system,paths,rank,frozen_peaks,make_rules,make_holdout)
from r940b_rectifying_sleeve_macro_support_diameter_and_inner_ball_center_rows import macros
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import parent
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import MATERIAL
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940c_actual_inverse_radius_and_physical_principal_curvature_recovery import SavedJets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


class Local:
    def __init__(self,field,phase,power):
        self.field0=field;self.phase=phase;self.power=power
    def field(self,k,t,p,Y):
        z=self.field0.field(k,t,p,Y)
        if k!='tube' or self.power==0:return z
        d=p-self.phase;a=(1+np.cos(d))*.5;b=-.5*np.sin(d);c=-.5*np.cos(d);n=self.power
        v=a**n;v1=n*a**(n-1)*b;v2=n*a**(n-1)*c
        if n>1:v2+=n*(n-1)*a**(n-2)*b*b
        out=v[:,None,None]*z;out[:,2]+=v1[:,None]*z[:,0]
        out[:,4]+=v1[:,None]*z[:,1];out[:,5]+=2*v1[:,None]*z[:,2]+v2[:,None]*z[:,0]
        return out
    def dump(self,arr,k):
        f=self.field0;d=f.donor;arr[k+'local']=np.array([self.phase,self.power,f.core,f.span])
        arr[k+'info']=np.r_[d.center,d.tstar,d.scaled,d.sign,d.a,d.vmax]
        arr[k+'c']=d.coeff
        for name in ('g','W','q','ell','clock'):
            z=getattr(d,name);arr[k+name+'_knots']=z.x;arr[k+name+'_coefficients']=z.c


@measured('B_nine_genuine_parent_peak_angles_and_short_latitude_data')
def local(w,rows):
    picks=[];seen=[]
    for z in sorted(rows,key=lambda z:z['eta'],reverse=True):
        k,t,p=z['eta_site']
        if k=='tube' and .19<t<6.3 and all(abs(t-tt)>.28 or abs(np.angle(np.exp(1j*(p-pp))))>1.1 for tt,pp in seen):
            seen.append((t,p))
    info=[]
    for t,p in seen[:7]:
        width=min(1.4,.94*t,.94*(6.5-t))
        try:d=Donor(w,t,5,.7,True,n=192)
        except ValueError as ex:info.append(dict(center=t,reason=str(ex)));continue
        b=Sewn(d,min(.22,.3*width),width)
        for power in (0,2):
            picks.append(Local(b,p,power));info.append(dict(offset=len(picks)-1,donor=d.info,
                peak=(t,p),core=b.core,width=width,angular_power=power))
    return picks,info


@measured('B_independent_ninth_body_latitudes_current_and_final_five_chart_rules')
def rule(n,p,s):
    return parent.Rule(n,p,s).blocks


def main(src,out):
    f=next(src.rglob('r940b-true-rectifying-sleeves-and-complete-physical-state.npz'))
    old=json.loads(f.with_name('summary.json').read_text())
    if old.get('material')!=MATERIAL or old.get('source_run')!=46473206444 or not old.get('complete') or len(old['accepted'])!=2:
        raise ValueError('two actual sewn changes on the nine-update B branch are required')
    w,arr=receive(f);out.mkdir(parents=True,exist_ok=True)
    st=dict(source_run=46480009836,fixed_material=MATERIAL,prior_spatial=9,prior_maps=3,prior_exclusive_ns=old['exclusive_scientific_ns'],
            complete=False,accepted=[],rounds=[],continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(s['exclusive_ns'] for s in SCIENCE.values())
        tmp=out/'summary.partial';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        np.savez_compressed(out/'r940b-nine-update-and-complete-neighboring-rectifying-atlas-state.npz',**arr)
    try:
        gs=make_rules()+[make_holdout(),rule(111,251,.397)];w=SavedJets(w,gs);rr=simple(w,gs);geo=enlarged(w,rr,117)
        if abs(rr[-2]['eta']-old['held_out']['eta'])>1e-8:raise ArithmeticError('the actual two stored donor banks do not reproduce the nine-update body')
        st['initial']=dict(rows=rr,geometry=geo);save()
        for it in range(2):
            fields,meta=banks(w);extra,loc=local(w,rr);na=len(fields);fields.extend(extra)
            rec=dict(atlas=meta,local=loc,number_of_atlases=na,number_of_local_fields=len(extra),trials=[]);st['rounds'].append(rec);save()
            if not fields:rec['exit']='no regular physical generating strip';break
            A,e,H,h=system(w,fields,[gs[0],gs[2],gs[-3],gs[-2],gs[-1]],geo)
            HM,hm,rec['opposite_partners']=macros(w,fields,rr,geo)
            opt=paths((A,e,np.vstack((H,HM)),np.r_[h,hm]))
            coeff,model,est,order=rank(w,fields,opt,gs,frozen_peaks(w,gs))
            rec['best_finite_metrics']=[dict(index=int(i),actual=est[:,i],controls=coeff[i],origin=model[i]) for i in order[:24]];save()
            current=max(r['eta'] for r in rr);picked=None
            for i in order:
                if est[:,i].max()>=current-1.2e-6 or len(rec['trials'])>=12:break
                if any(np.max(abs(coeff[i]-np.asarray(t['controls'])))<1e-8 for t in rec['trials']):continue
                z=World(w,fields,coeff[i]);rows=simple(z,gs);g=enlarged(z,rows,117);alt=geometry_all_angles(z,rows)
                replay=max(abs(a['eta']-b) for a,b in zip(rows,est[:,i],strict=True))
                if not np.isfinite(replay) or replay>2e-7:raise ArithmeticError('atlas direct and finite spectral trials disagree')
                trial=dict(index=int(i),controls=coeff[i],method=model[i],rows=rows,geometry=g,second_geometry=alt,replay=replay)
                rec['trials'].append(trial);save()
                if g['passed'] and alt['passed']:
                    picked=i;w=SavedJets(z,gs);rr=rows;geo=g;break
            if picked is None:rec['exit']='no accepted complete matched-atlas and local field';break
            code=str(it);arr['matched_B9_controls_'+code]=coeff[picked]
            arr['matched_B9_types_'+code]=np.array([0]*na+[1]*len(extra))
            for j,b in enumerate(fields):
                b.dump(arr,'matched_B9_'+code+'_'+str(j)+'_')
            st['accepted'].append(dict(spatial=True,material_map=False,rows=rr,geometry=geo,controls=coeff[picked]));save()
        held=simple(w,[rule(127,281,.246)])[0];st.update(complete=True,final=rr,held_out=held,geometry=enlarged(w,rr+[held],127))
    except Exception as ex:st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','accepted','held_out','geometry','exclusive_scientific_ns')},
                              default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('source',type=Path);parser.add_argument('out',type=Path)
    a=parser.parse_args();main(a.source,a.out)
