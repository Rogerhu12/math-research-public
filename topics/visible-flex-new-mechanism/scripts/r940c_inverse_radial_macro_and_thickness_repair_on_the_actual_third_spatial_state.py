"""Continue the actual third C spatial state with full-radius, curvature and support fields."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_first_full_registered_spatial_fit_on_the_independent_constricted_material import restore_b,quality,material_rule
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import ID,Source,Registered,target
from r940c_true_whole_cap_geometry_and_complete_phase_pairs import observe
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal,assess
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import cloud
from r940b_curvature_replacement_on_the_measured_full_ring_and_its_neighborhood import pocket137
from r940_common_center_support_and_inverse_radial_cartesian_shapes import choose_center,Radial,coefficients,normals,SIGN
from r940c_convex_curvature_and_common_support_rows_on_true_inverse_radial_spaces import fit,choose_fields
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify


@measured('C_new_physical_cloud_for_support_center_and_the_true_curvature_locations')
def collect(w,groups):
    X,N,H,Hn,unused=cloud(w,61);loc=[]
    for blocks in groups:
        for k,t,p,g in blocks:
            Y=w.six(k,t,p);n=normals(Y,k);X=np.vstack((X,Y[:,0]));N=np.vstack((N,n))
            _,K=real_principal(Y);i=np.argmax(np.max(abs(K),axis=1));loc.append((float(np.max(abs(K[i]))),k,t[i],p[i]))
    loc.sort(reverse=True)
    return X,N,H,Hn,loc[:12]


@measured('C_actual_inverse_radial_whole_two_jet_and_normal_speed_formula')
def verify(w,basis,c,co,groups):
    r=Radial(w,basis,co,c);worst=np.zeros(4)
    for blocks in groups:
        for k,t,p,g in blocks:
            idx=np.unique(np.linspace(0,len(t)-1,min(12,len(t)),dtype=int));t=t[idx];p=p[idx]
            Y=w.six(k,t,p);F=basis.at(k,t,p);v=coefficients(Y,F,c,SIGN[k]);Z=r.six(k,t,p)
            u=1+v['scale']@co;a=1+v['normal_coefficient']@co;grad=np.einsum('nia,a->ni',v['z'],co)
            V=a[:,None]*v['n']+v['h'][:,None]*grad;m=np.linalg.norm(V,axis=1)
            N=normals(Z,k);B=v['tangents']+np.einsum('nijk,k->nij',v['first_numerator'],co)
            II=(v['II']+np.einsum('nka,a->nk',v['curvature_numerator'],co))/(u*m)[:,None]
            observed=np.einsum('nki,ni->nk',Z[:,[3,4,5]],N)
            G=B@B.swapaxes(1,2)/u[:,None,None]**4;actual=Z[:,1:3]@Z[:,1:3].swapaxes(1,2)
            err=[np.max(abs(N-V/m[:,None])),np.max(abs(II-observed)/(1+abs(observed))),
                 np.max(abs(G-actual)/(1+abs(actual))),np.max(abs(np.sum((Z[:,0]-c)*N,axis=1)-v['h']/m))]
            worst=np.maximum(worst,err)
    return dict(normal=worst[0],second_form=worst[1],metric=worst[2],support=worst[3],
                passed=bool(np.all(np.isfinite(worst)) and np.max(worst)<5e-9))


def main(parent,donor,out):
    cp=next(parent.rglob('r940c-frozen-material-physical-and-angular-state.npz'))
    saved=json.loads(cp.with_name('summary.json').read_text())
    pack=np.load(cp,allow_pickle=False);q=pack['q'].copy()
    if not saved['complete'] or saved['material']!=ID or not np.array_equal(q,saved['final_q']):
        raise ValueError('C material or retained C shape differs')
    donor_world,_=restore_b(donor);w=Registered(Source(donor_world),q)
    out.mkdir(parents=True,exist_ok=True);state=dict(complete=False,material=ID,parent_run=46430081435,
        inherited_joint_updates=saved['accepted'],separate_B_donor_run=46424068826,rounds=[],accepted=[],
        continuous_metric_verified=False,continuous_reach_verified=False);arrays=dict(q=q,material=ID)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(x['exclusive_ns'] for x in SCIENCE.values())
        tmp=out/'partial';tmp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'r940c-actual-inverse-radial-spatial-state.npz',**arrays)
    try:
        groups=[material_rule(n,k,s) for n,k,s in ((34,53,.42),(43,79,.26),(49,101,.38),(53,137,.17))]
        t,p=pocket137();groups.append([('tube',t,p,target('tube',t,p))])
        # Directly admit the measured pair and the intervening shoulder into the new physical model.
        a,b=np.meshgrid(np.r_[np.linspace(.31,.49,13),7/20,9/20],np.r_[0.,.035,-.035,.09,-.09,.18,-.18],indexing='ij')
        a,b=a.ravel(),b.ravel();groups.append([('upper',a,b,target('upper',a,b))])
        rows=assess(w,groups);geom=observe(w,rows,61);old=quality(rows,geom)
        if abs(rows[2]['eta']-saved['held_out']['eta'])>3e-7:raise ValueError('original C holdout did not replay')
        state['initial']=dict(rows=rows,geometry=geom,quality=old);save()
        limits={'tube':(0.,6.5),'upper':(0.,1.),'lower':(0.,1.),'upper-flat':(1.13,1.66),'lower-flat':(0.,.32)}
        for it in range(3):
            X,N,H,Hn,kpeak=collect(w,groups);star=choose_center(X,N,H,Hn,geom['D0']);c=star['c']
            tags=[('upper',9/20,0.),('upper',7/20,0.)]+[z['eta_site'] for z in rows]+[z['curvature_site'] for z in rows]+[x[1:] for x in kpeak[:6]]
            bas=choose_fields(list(dict.fromkeys(tuple(z) for z in tags)),limits)
            options,diagnostics=fit(w,groups,bas,c,old['eta'],geom['curvature_ratio'],geom['D0'],H,Hn,geom)
            rec=dict(before=old,center=star,field_count=len(bas.records),true_peak_site=kpeak,
                     cuts=diagnostics,trials=[]);state['rounds'].append(rec);save()
            offers=[]
            for inc,diag in options:
                for gain in (1.,.6,.28,.12):
                    co=inc*gain;new=Radial(w,bas,co,c)
                    rr=assess(new,groups);eta=max(z['eta'] for z in rr);k=geom['tau']*max(z['max_principal'] for z in rr)
                    trial=dict(gain=gain,width=diag['width'],eta=eta,actual_rule_curvature=k)
                    rec['trials'].append(trial)
                    if eta<=old['eta']+.012 and k<=max(1.,geom['curvature_ratio'])+.005:
                        offers.append((max(0.,k-1.)+.35*eta,co,new,rr,trial))
            good=[]
            for _,co,new,rr,trial in sorted(offers,key=lambda x:x[0])[:9]:
                gg=observe(new,rr,61);zz=quality(rr,gg);trial['physical']=gg;trial['quality']=zz
                if geom['finite_pass']:
                    passed=gg['finite_pass'] and zz['eta']<old['eta']-2e-5
                else:
                    passed=(gg['grip_pass'] and gg['held_fraction']>.3 and gg['partner_margin']>=0 and
                            zz['eta']<=old['eta']+.012 and
                            (gg['finite_pass'] or zz['geometry_norm']+.35*zz['eta']<old['geometry_norm']+.35*old['eta']-.00015))
                if not passed:continue
                test=verify(w,bas,c,co,groups);trial['formula']=test
                if test['passed']:good.append((not gg['finite_pass'],zz['geometry_norm']+.35*zz['eta'],co,new,rr,gg,zz,trial))
            if not good:rec['exit']='no actual spatial step passed';save();break
            _,_,co,w,rows,geom,old,rec2=min(good,key=lambda x:x[:2])
            state['accepted'].append(dict(spatial=True,material_map=False,gain=rec2['gain'],width=rec2['width'],actual=old))
            j=str(it);arrays['center_'+j]=c;arrays['co_'+j]=co;arrays['patch_'+j]=np.array([r[0] for r in bas.records])
            arrays['radial_angular_parameters_'+j]=np.array([r[1:] for r in bas.records]);save()
        last_rule=material_rule(59,151,.61);independent=assess(w,[last_rule]);newg=observe(w,rows+independent,69)
        X,N,H,Hn,peaks=collect(w,groups+[last_rule]);last_center=choose_center(X,N,H,Hn,newg['D0'])
        state.update(complete=True,final=rows,held_out=independent[0],held_out_geometry=newg,final_support=last_center)
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),material=ID,
            inherited=len(state['inherited_joint_updates']),accepted=state['accepted'],
            centers=[r['center'] for r in state['rounds']],final=state.get('final'),held_out=state.get('held_out'),
            geometry=state.get('held_out_geometry'),final_support=state.get('final_support'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('parent',type=Path);ap.add_argument('donor',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();main(a.parent,a.donor,a.out)
