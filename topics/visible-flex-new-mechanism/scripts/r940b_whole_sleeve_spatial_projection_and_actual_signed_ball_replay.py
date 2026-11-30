"""Spatial projection of the current R940B shell onto its fixed metric and complete circle-area equations."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
import r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve as hoops
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import restore_b
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple,prepare_fields
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import pocket,jet_check,actual_jet_usable,principal_source_points
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import pocket137
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles,axis_projection,between,within
from r940b_measured_vector_area_and_its_true_Cartesian_spatial_derivative import build_flux
from r940b_forced_transverse_Frenet_ring_fields import Applied
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import MaterialSpace,directions,Field
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify

@measured('B_independent_fine_spatial_cloud_with_complete_phase_pairs_and_actual_held_support')
def enlarged(world,rows,angle_cut):
    X,N,H,K,kmax=hoops.cloud(world,angle_cut);Y,M,k0=principal_source_points(world,rows)
    X=np.vstack((X,Y));N=np.vstack((N,M));whole=np.vstack((X,H))
    d=float(np.max(pdist(whole[ConvexHull(whole).vertices])));tau=.1*d
    tx=cKDTree(X);th=cKDTree(H);xx=cKDTree(axis_projection(X));hh=cKDTree(axis_projection(H))
    pairs=[]
    for sign in (-1,1):
        for kind,val in (('moving-moving',within(X,tx,N,sign*tau)),('held-held',within(H,th,K,sign*tau)),
                          ('moving-held',between(axis_projection(X+sign*tau*N),hh,True)),
                          ('held-moving',between(axis_projection(H+sign*tau*K),xx,True))):
            pairs.append(dict(kind=kind,sign=sign,defect=tau*tau-val['distance2'],**val))
    rot=np.array([-1.,-1.,1.]);opp=np.vstack((X*rot,H));n=np.vstack((N*rot,K))
    trial=[]
    for tilt in (-.18,-.32,-5/12,-.53,-.68):
        for ang in (0.,.045,-.045):
            e=np.array([np.cos(ang),np.sin(ang),tilt]);e/=np.linalg.norm(e)
            i=int(np.argmax(whole@e));H0=whole[i]@e-np.max(opp@e);partner=np.min(np.linalg.norm(whole[i]-opp+tau*n,axis=1))-.4*d
            trial.append((H0,partner,i,e))
    held,partner,i,e=max(trial,key=lambda x:x[0]);mx=max(z['defect'] for z in pairs)
    ratio=tau*max(float(kmax),k0,max(r['max_principal'] for r in rows),.82)
    return dict(angle_cut=angle_cut,sampled_D=d,tau=tau,ratio=ratio,held=held,partner_margin=partner,
                held_axis=e,witness=whole[i],ball_defect=mx,all_phase_finite_pairs=pairs,
                passed=bool(held>.3*d and partner>=0 and mx<3e-8 and ratio<1 and 2.26>=.2*d))


def worst(rows):return max(z['eta'] for z in rows)


def main(src,out):
    w,parent=restore_b(src)
    path=next(src.rglob('r940b-joint-physical-and-two-coordinate-state.npz'))
    with np.load(path,allow_pickle=False) as p: old={k:p[k].copy() for k in p.files}
    if parent['material']!=base.MATERIAL or len(parent['accepted'])!=4:raise ValueError('missing original four spatial updates')
    out.mkdir(parents=True,exist_ok=True);arr=dict(old)
    s=dict(complete=False,material=base.MATERIAL,parent_run=46426894514,previous_four=parent['accepted'],
        rounds=[],accepted=[],continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        s['science']=SCIENCE;s['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        tmp=out/'partial';tmp.write_text(json.dumps(s,default=listify,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(out/'summary.json')
        np.savez_compressed(out/'r940b-distributed-periodic-second-form-and-area-state.npz',**arr)
    try:
        rules=[hoops.parent.Rule(n,k,h).blocks for n,k,h in ((26,47,.16),(38,103,.43),(47,137,.23),(51,149,.47),(57,157,.39))]
        a,b=pocket();t,p=pocket137();a,b=np.r_[a,t],np.r_[b,p]
        rules.append([('tube',a,b,base.target(a))])
        y,p=np.meshgrid(np.arange(41)/40,2*np.pi*np.arange(71)/71,indexing='ij');y,p=y.ravel(),p.ravel()
        rules.append([(k,y,p,base.frozen(y,p,k)) for k in ('upper','lower')])
        rows=simple(w,rules);geom=geometry_all_angles(w,rows);extra=enlarged(w,rows,67)
        for ours,idx in ((1,4),(2,6),(3,7)):
            if abs(rows[ours]['eta']-parent['final'][idx]['eta'])>4e-8:raise ValueError('original fixed-metric grid mismatch')
        s['initial']=dict(rows=rows,geometry=geom,extra=extra,original_paid_flux=parent['final_vector_area']);save()
        for i,(nr,np_) in enumerate(((16,14),(20,18),(24,22))):
            f_t=4.663043478260869
            breaks=np.unique(np.r_[np.linspace(0,6.5,nr),f_t-.12,f_t,f_t+.12])
            sp=MaterialSpace(breaks,np_);fields,rep=directions(w,sp,[rules[0],rules[2]],geom,f_t)
            data=prepare_fields(w,fields,rules);flux=build_flux(w,fields,65);oldF=flux.value(np.zeros(len(fields)),True)['rms']
            rec=dict(model=rep,beginning_flux=oldF,trials=[]);s['rounds'].append(rec);save()
            candidates=[];rank=[]
            for j,unit in enumerate(np.eye(len(fields))):
                for h in (1.,.72,.45,.25,.12,.055,.024,-.10):
                    cc=h*unit;rr=data.rows(cc);star=worst(rr);fr=flux.value(cc,True)['rms']
                    row=dict(field=j,gain=h,eta=star,area_rms=fr,ratio_using_parent_D=.1*extra['sampled_D']*max(r['max_principal'] for r in rr))
                    rec['trials'].append(row)
                    if star>worst(rows)+.001 or fr>oldF+.012:continue
                    rank.append((star+.12*fr,cc,rr,fr,row))
            for _,cc,rr,fr,row in sorted(rank,key=lambda x:x[0])[:12]:
                ww=Applied(w,fields,cc);gg=geometry_all_angles(ww,rr);ee=enlarged(ww,rr,67)
                row['geometry']=gg;row['extra']=ee;eta=worst(rr);baseline=worst(rows)
                if geom['passed'] and extra['passed']:
                    eligible=(gg['passed'] and ee['passed'] and (eta<baseline-2e-5 or (eta<=baseline+.0001 and fr<oldF-.006)))
                else:
                    violation=lambda g:max(0.,g['ratio']-1)+np.sqrt(max(0.,g['ball_defect']))+max(0.,.3-g['held']/g['sampled_D'])*5
                    eligible=(gg['passed'] and (ee['passed'] or violation(ee)<violation(extra)-.003) and eta<=baseline+.001)
                if not eligible:continue
                check=jet_check(ww);row['signed_position_derivatives']=check
                if actual_jet_usable(check):candidates.append((not ee['passed'],eta+.12*fr,ww,cc,rr,gg,ee,row))
                if candidates and candidates[-1][0] is False:break
            if not candidates:rec['exit']='no measured spatial candidate cleared the full replay';save();break
            _,_,w,cc,rows,geom,extra,row=min(candidates,key=lambda x:x[:2])
            j=str(i);arr['Bwide_breaks_'+j]=breaks;arr['Bwide_angular_'+j]=np_;arr['Bwide_co_'+j]=sum(a*f.co for a,f in zip(cc,fields,strict=True))
            s['accepted'].append(dict(spatial=True,new_material_map=False,field=row['field'],gain=row['gain'],
                                      actual_rows=rows,actual_area65=row['area_rms'],actual_geometry=extra));save()
        held=simple(w,[hoops.parent.Rule(65,173,.62).blocks]);newg=enlarged(w,rows+held,79)
        finalF=build_flux(w,[],113).value([],True)
        s.update(complete=True,final=rows,held_out=held[0],held_out_geometry=newg,final_area113=finalF)
    except Exception as exc:s['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=s['complete'],error=s.get('error'),accepted=s['accepted'],final=s.get('final'),
            original_area=s.get('initial',{}).get('original_paid_flux',{}).get('rms'),area113=s.get('final_area113',{}).get('rms'),
            held_out=s.get('held_out'),held_out_geometry=s.get('held_out_geometry'),exclusive_scientific_ns=s['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('src',type=Path);p.add_argument('out',type=Path);a=p.parse_args();main(a.src,a.out)
