"""Continue the actual nine-update C body with complete annular secants and released inherited physical directions."""
import argparse
import json
from pathlib import Path
import numpy as np
from r940c_actual_inverse_radius_and_physical_principal_curvature_recovery import (
    Applied,ControlCircle,Distal,Field,Profile,SurfaceSpace,ID,SavedJets,shape,error,rules,
    material_rule,fixed_support,observe,simple)
from r940c_local_normal_curvature_radial_rescue_on_actual_shifted_material_labels import LocalAugment,BOUNDS
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import target
from r940c_released_inherited_Cartesian_fields_and_tilted_meridian_controls import Bank,Correction,model,proposals,preview
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,measured,listify


def receive(src):
    f=next(src.rglob('r940c-spherical-direction-inverse-radius-and-physical-cones.npz'))
    st=json.loads(f.with_name('summary.json').read_text())
    if (st['material']!=ID or not st['complete'] or st['parent_run']!=46449482980 or
        st['spatial_parent_count']!=5 or len(st['accepted'])!=4):
        raise ValueError('expected the nine-update C source and its own complete controls')
    with np.load(f,allow_pickle=False) as z:arr={k:z[k].copy() for k in z.files}
    w=ControlCircle(Profile(arr['controlled_rate_cuts']),arr['controlled_rate_coefficients'],int(arr['controlled_center_cells']))
    sp=SurfaceSpace(arr['retained_tilt_Cglobal_breaks_0'],int(arr['retained_tilt_Cglobal_count_0']))
    lo,hi,d=arr['distal_guide_parameters']
    w=Applied(w,[Field(sp,arr['retained_tilt_Cglobal_shape_0']),Distal(lo,hi)],[1.,d])
    for i in range(3):
        j=str(i);sp=SurfaceSpace(arr['Cglobal_breaks_'+j],int(arr['Cglobal_count_'+j]))
        w=Applied(w,[Field(sp,arr['Cglobal_shape_'+j])],[1.])
    for i in range(4):
        k=str(i);sp=SurfaceSpace(arr['eliminated_radius_edges_'+k],int(arr['eliminated_radius_count_'+k]))
        records=[(str(name),*row) for name,row in zip(arr['local_parts_'+k],arr['local_parameters_'+k],strict=True)]
        w=shape(w,LocalAugment(sp,records),arr['eliminated_radius_controls_'+k],arr['eliminated_radius_center_'+k],
                bool(arr['eliminated_radius_direct_'+k]))
    return w,arr,st


def patches(samples):
    out=[]
    for k,block in samples.items():
        a=np.unique(np.vstack(block),axis=0);t,p=a[:,0].copy(),a[:,1].copy()
        out.append((k,t,p,target(k,t,p)))
    return out


@measured('entire_transition_radius_and_real_old_curvature_and_metric_neighborhoods')
def inherited_groups(parent):
    samples={}
    def add(k,t,p):
        tt,pp=np.meshgrid(t,p,indexing='ij')
        samples.setdefault(k,[]).append(np.column_stack((tt.ravel(),pp.ravel()%(2*np.pi))))
    x=np.linspace(-1,1,17);v=np.unique(np.r_[0.,np.sign(x)*abs(x)**2])
    for rd in parent['rounds']:
        for _,k,t,p in rd['seed_peaks']:
            lo,hi=BOUNDS[k];add(k,np.unique(np.clip(t+.025*(hi-lo)*v,lo,hi)),p+.24*v)
        for k,t,p,*_ in rd['local_records']:add(k,[t],[p])
    for row in parent['final']+[parent['held_out']]:
        for label in ('eta_site','curvature_site'):
            k,t,p=row[label];lo,hi=BOUNDS[k]
            add(k,np.clip(t+.008*(hi-lo)*v,lo,hi),p+.10*v)
    # Both new shoulder bands are independently resolved on full material circles.
    add('upper',np.unique(np.r_[np.linspace(.39,.66,73),np.linspace(.50,.545,57),.53125]),
        2*np.pi*(np.arange(113)+.231)/113)
    return rules()+[material_rule(97,227,.47),material_rule(113,251,.54),patches(samples)]


def growth(rows):
    samples={}
    for row in rows:
        for name in ('eta_site','curvature_site'):
            k,t,p=row[name];lo,hi=BOUNDS[k]
            a,b=np.meshgrid(np.clip(t+np.linspace(-.004,.004,9)*(hi-lo),lo,hi),p+np.linspace(-.095,.095,11),indexing='ij')
            samples.setdefault(k,[]).append(np.column_stack((a.ravel(),b.ravel()%(2*np.pi))))
    return patches(samples)


@measured('finite_metric_and_old_connection_physical_curvature_on_the_true_affine_previews')
def rank_controls(dat,xyz,choices,tau,old,prior):
    rows=[];result=[]
    for j,(q,info) in enumerate(choices):
        for gain in (1.,.65,.4,.25,.14,.07,.032,.012,.004,.0015):
            try:e,K,i=preview(dat,xyz,gain*q,old)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError):continue
            ratio=tau*K;rows.append([j,gain,e,ratio,i])
            if not np.isfinite([e,ratio]).all() or e>old+.006:continue
            if (prior>1 and ratio<prior-.0001) or (e<old-.00001 and ratio<=min(1.,prior+.0002)):
                result.append((max(ratio-.993,0.)+1.15*e,j,gain,gain*q))
    return sorted(result,key=lambda h:h[0]),rows


def main(src,out):
    out.mkdir(parents=True,exist_ok=True);arr={}
    state=dict(material=ID,parent_run=46452476486,spatial_parent_count=9,parent_maps=0,rounds=[],accepted=[],complete=False,
               continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        state['science']=SCIENCE;state['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        path=out/'summary.partial';path.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        path.replace(out/'summary.json')
        np.savez_compressed(out/'r940c-nine-parent-global-meridian-and-shoulder-controls.npz',**arr)
    try:
        initial,arr,parent=receive(src);gs=inherited_groups(parent);w=SavedJets(initial,gs)
        bank=Bank(arr,w);center=arr['eliminated_radius_center_0']
        rr=simple(w,gs);geom=observe(w,rr,111)
        state['initial']=dict(rows=rr,geometry=geom,support=fixed_support(w,[gs[0],gs[-1]],center),
                              modes=bank.count,prior_science_ns=parent['exclusive_scientific_ns']);save()
        for it in range(4):
            more=growth(rr);gs=gs+[more];w=SavedJets(w,gs)
            rr=rr+simple(w,[more]);geom=observe(w,rr,111);old=error(rr);prior=geom['curvature_ratio']
            selected=[gs[i] for i in (0,2,5,9)]+gs[-(it+2):]
            dat,xyz,J,sites=model(w,bank,selected);choices,trace=proposals(dat,xyz,J,sites,old,geom['tau'])
            r=dict(physical_labels=sites,cone_models=trace,zero_rows=rr[-1],zero_geometry=geom,full_trials=[])
            state['rounds'].append(r);save()
            rank,r['previews']=rank_controls(dat,xyz,choices,geom['tau'],old,prior)
            # Retain physically different winners. Local-shoulder proposals always keep a separate slot.
            tested=set();offers=[]
            for row in rank:
                if row[1] not in tested:offers.append(row);tested.add(row[1])
            shortlist=offers[:8]+[v for v in offers[8:] if choices[v[1]][1].get('physical_preexisting_basis',-1)>=bank.base_count][:3]
            win=[]
            for _,j,gain,q in shortlist:
                ww=Applied(w,[Correction(bank,q)],[1.]);new=simple(ww,gs);eta=error(new)
                tr=dict(which=j,details=choices[j][1],gain=gain,eta=eta);r['full_trials'].append(tr)
                if eta>old+.006:continue
                g=observe(ww,new,111);support=fixed_support(ww,[gs[0],gs[-1]],center)
                tr.update(geometry=g,support=support)
                if (not g['grip_pass'] or g['held_fraction']<.30 or g['partner_margin']<0 or
                    g['ball_defect']>2e-8 or support['minimum']<=g['tau']):continue
                if g['finite_pass']:ok=(prior>1 or eta<old-.000001)
                else:ok=prior>1 and g['curvature_ratio']<prior-.00012
                if ok:win.append((not g['finite_pass'],max(g['curvature_ratio']-.993,0.)+1.15*eta,ww,q,tr,new,g))
            if not win:r['exit']='no retained full-geometry physical trial';save();break
            _,_,w,q,tr,rr,geom=min(win,key=lambda v:v[:2]);arr['broad_physical_'+str(it)]=q
            state['accepted'].append(dict(physical=True,material_map=False,trial=tr));save()
        held=simple(w,[material_rule(127,271,.619)])[0]
        state.update(complete=True,final=rr,held_out=held,geometry=observe(w,rr+[held],119))
    except Exception as exc:state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:state.get(k) for k in ('complete','error','accepted','final','held_out','geometry','exclusive_scientific_ns')},
              default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.source,a.out)
