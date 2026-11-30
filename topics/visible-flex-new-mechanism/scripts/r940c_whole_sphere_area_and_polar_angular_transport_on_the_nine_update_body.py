"""Move the free C sphere by prescribed material radii and positive two-dimensional spherical-area coordinates."""
import argparse
import json
from pathlib import Path
import numpy as np
from r940c_continue_nine_spatial_updates_with_whole_annular_curvature_repairs import (
    receive,inherited_groups,growth,patches)
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import Meridian,Physical,PositiveMap
from r940c_spherical_mass_calibration_and_positive_disk_transport_on_the_actual_body import offers
from r940c_actual_inverse_radius_and_physical_principal_curvature_recovery import (
    ID,SavedJets,material_rule,error,simple,observe,fixed_support)
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import target
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


@measured('C_previous_physical_directions_through_the_positive_two_coordinate_inverse')
def anchored(mer,chart,rows):
    by={}
    for item in rows:
        for name in ('eta_site','curvature_site'):
            k,t,p=item[name];x=mer.chart(k,np.asarray([t]))[0]
            di=np.linspace(-.0005,.0005,5);dj=np.linspace(-.035,.035,5)
            s,u=np.meshgrid(np.clip(x[0]+di,0.,1.),p+dj,indexing='ij')
            X,P=chart.inverse(s.ravel(),u.ravel())
            for sec,ix,v,*_ in mer.split(X):
                by.setdefault(sec,[]).append(np.column_stack((v,P[ix]%(2*np.pi))))
    return patches(by)


@measured('C_material_chart_and_actual_recovered_spherical_position_signed_two_jet_check')
def signed_check(world):
    record=[]
    for k,a,width in [('tube',.554,.14),('upper',.5327,.023),('upper-flat',1.431,.057),('lower',.563,.043)]:
        t=a+width*np.asarray([-.17,.11,.47]);p=np.asarray([.172,3.02,4.28]);ref=world.six(k,t,p);h=1e-6
        for axis in (0,1):
            sa=world.six(k,t+(h if axis==0 else 0.),p+(h if axis else 0.))
            sb=world.six(k,t-(h if axis==0 else 0.),p-(h if axis else 0.))
            fd=(sa[:,:3]-sb[:,:3])/(2*h);cols=(1,3,4) if axis==0 else (2,4,5)
            exact=ref[:,cols];err=abs(fd-exact)/np.maximum(1.,np.maximum(abs(fd),abs(exact)))
            record.append(dict(patch=k,axis=axis,max=float(err.max())))
    return record


@measured('C_small_original_material_and_previous_spherical_direction_trial_labels')
def subrule(gs,rows):
    by={}
    for grid in gs:
        for k,t,p,_ in grid:
            i=np.linspace(0,len(t)-1,min(21,len(t)),dtype=int)
            by.setdefault(k,[]).append(np.column_stack((t[i],p[i])))
    for k,t,p,_ in growth(rows):
        by.setdefault(k,[]).append(np.column_stack((t,p)))
    return patches(by)


@measured('C_positive_density_jacobian_controls_and_all_spherical_radial_shape_previews')
def preview(base,mer,opts,center,sm,original,ref_ratio,tau):
    rows=[];rank=[]
    for j,(chart,label,amplitude,info) in enumerate(opts):
        for scale in (1.,.27,.07):
            p=PositiveMap(chart.cuts,scale*chart.co);w=Physical(base,mer,p,center,label,scale*amplitude)
            try:
                r=simple(w,[sm])[0];v=r['eta'];k=r['max_principal']*tau
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                rows.append(dict(i=j,scale=scale,failed=str(exc)));continue
            rows.append(dict(i=j,scale=scale,eta=v,ktau=k))
            if not np.isfinite([v,k]).all() or v>original+.005 or k>ref_ratio+.035:continue
            rank.append((max(k-.993,0.)+.95*v,j,scale,p,scale*amplitude))
    return sorted(rank,key=lambda a:a[0]),rows


def main(src,out):
    out.mkdir(parents=True,exist_ok=True);arr={}
    st=dict(material=ID,parent_run=46452476486,spatial_parent_count=9,branch='independent whole spherical area',
            accepted=[],rounds=[],complete=False,continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        path=out/'summary.partial';path.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        path.replace(out/'summary.json');np.savez_compressed(out/'r940c-full-spherical-area-and-both-angular-coordinate-state.npz',**arr)
    try:
        w,arr,par=receive(src);mer=Meridian();center=arr['eliminated_radius_center_0'].copy()
        gs=inherited_groups(par);w=SavedJets(w,gs);rr=simple(w,gs);gg=observe(w,rr,111)
        st['initial']=dict(rows=rr,geometry=gg,center=center,previous_official_science_ns=par['exclusive_scientific_ns']);save()
        for it in range(3):
            sm=subrule(gs,rr);w=SavedJets(w,gs+[sm]);base_eta=error(rr);prior=gg['curvature_ratio']
            opts,details=offers(w,mer,center,it)
            r=dict(density=details,trials=[],size=len(opts));st['rounds'].append(r);save()
            rank,r['previews']=preview(w,mer,opts,center,sm,base_eta,prior,gg['tau'])
            picks=[];seen=set()
            for item in rank:
                if item[1] not in seen:seen.add(item[1]);picks.append(item)
            winners=[]
            for _,j,scale,p,amp in picks[:7]:
                _,label,_,meta=opts[j];ww=Physical(w,mer,p,center,label,amp)
                keep=anchored(mer,p,rr);newgs=gs+[keep]
                nr=simple(ww,newgs);er=error(nr)
                row=dict(label=label,source=j,scale=scale,radius_amplitude=amp,chart=meta,eta=er,
                         parent_physical_directions=nr[-1]);r['trials'].append(row)
                if er>base_eta+.005:continue
                ng=observe(ww,nr,111);su=fixed_support(ww,[gs[0],gs[-1],keep],center)
                row.update(geometry=ng,support=su)
                metric_better=(er<base_eta-.000015 and ng['curvature_ratio']<=min(1.,prior+.0002))
                repaired=prior>1 and ng['curvature_ratio']<prior-.00015
                if (not (metric_better or repaired) or not ng['grip_pass'] or ng['held_fraction']<.30 or
                    ng['partner_margin']<0 or ng['ball_defect']>2e-8 or su['minimum']<=ng['tau']):continue
                checked=signed_check(ww);row['position_two_jets']=checked
                if max(v['max'] for v in checked)>5e-4:continue
                winners.append((not ng['finite_pass'],max(ng['curvature_ratio']-.993,0.)+.95*er,
                                ww,p,amp,label,nr,ng,newgs,row))
            if not winners:r['exit']='no full physical radius and sphere-map trial met the measured conditions';save();break
            _,_,w,p,amp,label,rr,gg,gs,rec=min(winners,key=lambda v:v[:2]);k=str(it)
            arr['sphere_transport_cuts_'+k]=p.cuts;arr['sphere_transport_controls_'+k]=p.co
            arr['sphere_transport_radius_label_'+k]=np.asarray(label);arr['sphere_transport_radius_amplitude_'+k]=amp
            st['accepted'].append(dict(spatial_field=True,pure_relabel=False,trial=rec));save()
        h=simple(w,[material_rule(129,277,.641)])[0]
        st.update(complete=True,final=rr,held_out=h,geometry=observe(w,rr+[h],121))
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','accepted','held_out','geometry','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.source,a.out)
